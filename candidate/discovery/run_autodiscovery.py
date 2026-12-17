"""An exploration of the search brains with AutoDiscovery, before a rule search.

AutoDiscovery (allenai/asta-autodiscovery) has agents propose hypotheses about a data set, write
analysis code, run it and read its output. It writes no rule and has no place for our score, so it
is no engine of ``run_search.py``. It is run before a search, and what it finds reaches a search
only after our own code has measured it, as a section of the task text (``run_search.py
--findings``).

* What it is given: a folder with the four search brains (links to ``results/visible``: the graph
  arrays and the truth tables) and a ``README.md``, which is ``explore_<kind>.md`` around the
  sections of the task text a search of the kind reads that ``SECTIONS`` names (made by
  ``run_search.task_text``, so the numbers stand in one place).
* The boundary is that of a search (``model_sandbox.restrict_filesystem``): readable are the
  Python environment, the search brains and the network's files, writable is the run's folder.
  One thing more is allowed, because AutoDiscovery runs every piece of analysis code in a new
  interpreter: this environment's Python may be started, and no other program. The brains that
  choose, the test brain, the rest of the repository and the home directory cannot be opened by
  it or by any code it writes. The network stays open, for the model; the environment cannot be
  written, so analysis code works with the packages that are there.

Run on a compute node in the environment of AutoDiscovery, from the repository root:

    python -u candidate/discovery/run_autodiscovery.py --kind merge --experiments 30
    python -u candidate/discovery/run_autodiscovery.py --kind split --experiments 30

(the split command stops since 2026-12-08: the description made from that day's task text is longer
than AutoDiscovery reads, see ``SECTIONS``; ``split_explore01`` was made before.)

``--metric`` (``candidate/capsule_version.py``) names the version of the capsule's metric package:
``old``, the capsule's own, or ``new``, which it is without the option since 2026-12-16
(``merge_explore01`` and ``split_explore01`` are of ``old``). For ``new`` it is given the search
brains' packs of that version (``results/visible_<commit>``), the task text's sections of that
version and, where there is one, the frame of that version (``explore_<kind>_<commit>.md``, whose
counts are of that version's merge sites). The links of the run's data folder name the packs read.

Runs are numbered, ``results/autodiscovery/<kind>_explore<NN>``; AutoDiscovery's records are in
the run's ``out/`` (a node per experiment as ``mcts_node_*.json``, ``llm_usage_summary.json``).
Its engine is called as its own entry point calls it (``autodiscovery.run``), not through the
command ``auto-discovery``, which takes no data folder. ``--self-test`` builds the folder and the
README, closes the boundary, checks it from the inside and runs two pieces of code through
AutoDiscovery's own runner; it sends no request to a model.
"""
import argparse
import asyncio
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
import run_search  # noqa: E402

MODEL = "anthropic/" + run_search.MODEL
RUNS = evaluator.RESULTS / "autodiscovery"
SECTIONS = {                                             # the sections of a kind's task text that its description quotes
    "merge": ("Background", "The graph", "Score", "The present rule and the lines to beat"),
    # split: also what a rule returns, a pair of nodes for a pair of segments (of which the first N were kept when
    # split_explore01 was made; with the task text of 2026-12-08 the description passes README_LIMIT)
    "split": ("Background", "The graph", "What propose returns", "Score", "The present rule and the lines to beat"),
}
TOKEN = "<<TASK_SECTIONS>>"
README_LIMIT = 8000                                      # AutoDiscovery shows its agents no more of a folder's README.md
LOADER = "/lib64/ld-linux-x86-64.so.2"                   # the program loader the interpreter names; started with it
INTENT = {
    "merge": "Find quantities that can be computed from the graph arrays alone and that tell the nodes which reach a "
             "merge site from other nodes, and state each as a family of nodes with its size and the merge sites it "
             "reaches on every brain.",
    "split": "Find quantities that can be computed from the graph arrays alone and that tell the pairs of segments "
             "which reach a split error from other pairs, and state each as a family of pairs with its size and the "
             "split errors it reaches on every brain.",
}
BACKEND = "local"                                        # analysis code runs in this environment, each piece in a new interpreter
A_CELL = """
import numpy
print(numpy.load({array!r}, mmap_mode="r").shape)
try:
    open({hidden!r}).read()
except PermissionError:
    print("closed")
"""


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=sorted(INTENT))
    parser.add_argument("--name", default=None, help="the run's folder under results/autodiscovery (default "
                        "<kind>_explore<NN> with the next number; selftest for --self-test)")
    parser.add_argument("--experiments", type=int, default=30, help="the number of experiments AutoDiscovery makes")
    parser.add_argument("--model", default=MODEL, help="the model of its agents, as <provider>/<model>")
    parser.add_argument("--self-test", action="store_true")
    capsule_version.add_option(parser)
    return parser.parse_args()


def next_name(kind):
    numbers = [int(match.group(1)) for path in (RUNS.iterdir() if RUNS.exists() else [])
               if (match := re.match(rf"{kind}_explore(\d+)", path.name))]
    return f"{kind}_explore{max(numbers, default=0) + 1:02d}"


def sections(text, names):
    """The sections of a task text with these headings, in the text's order, as they stand there."""
    kept = [part for part in re.split(r"(?m)^(?=## )", text)
            if part.startswith("## ") and part[3:].split("\n", 1)[0] in names]
    if len(kept) != len(names):
        sys.exit(f"the task text does not have each of the sections {names} once")
    return "".join(kept).rstrip()


def description(kind):
    """What AutoDiscovery's agents read of the data: ``explore_<kind>.md`` around the sections of
    the task text a search reads (ShinkaEvolve's, which puts nothing of its own into them). A frame
    that holds counts of one version's errors has a file for another version beside it
    (``explore_<kind>_<commit>.md``), as the task text has (``run_search.task_file``)."""
    source = HERE / f"{evaluator.of_metric(f'explore_{kind}')}.md"
    source = source if source.exists() else HERE / f"explore_{kind}.md"
    frame = source.read_text()
    if frame.count(TOKEN) != 1:
        sys.exit(f"{source.name} must hold {TOKEN} once")
    text = frame.replace(TOKEN, sections(run_search.task_text(kind, "shinka", {}), SECTIONS[kind]))
    if len(text) > README_LIMIT:
        sys.exit(f"the README for AutoDiscovery has {len(text):,} characters; it reads {README_LIMIT:,}")
    return text


def prepare(run, kind):
    """The run's folder: the data folder with its README and a link to each search brain, and the
    places AutoDiscovery and the code it runs write to."""
    datalib = run / "datalib"
    for name in ("datalib", "out", "work", "tmp", "home"):
        (run / name).mkdir(parents=True, exist_ok=True)
    (datalib / "README.md").write_text(description(kind))
    for brain in evaluator.SEARCH:
        link, pack = datalib / brain, evaluator.RESULTS / evaluator.of_metric("visible") / brain
        if link.is_symlink() and Path(os.readlink(link)) != pack:       # the folder of a self-test made with another version
            link.unlink()
        if not link.is_symlink():
            link.symlink_to(pack)
    os.environ.update({"HOME": str(run / "home"), "TMPDIR": str(run / "tmp"), "XDG_CACHE_HOME": str(run / "home" / ".cache"),
                       "MPLCONFIGDIR": str(run / "home" / ".cache"), "PYTHONNOUSERSITE": "1",
                       "LITELLM_LOCAL_MODEL_COST_MAP": "True",   # the packaged price table, no request for a newer one
                       "HF_HUB_OFFLINE": "1",
                       "PIP_NO_INDEX": "1"})                     # analysis code that asks pip for a package gets none
    return datalib


def close_in(run):
    """From here on the process and its children read the environment and the search brains, write
    the run's folder, start this interpreter, and nothing else."""
    sandbox = evaluator._sandbox()
    readable = [*sandbox.runtime_paths(), sys.prefix, str(evaluator.RESULTS / evaluator.of_metric("visible")),
                *run_search.NETWORK_FILES]
    sandbox.restrict_filesystem(readable, [str(run), "/dev/null", "/dev/shm"],
                                execute_paths=[os.path.realpath(sys.executable), LOADER])


def self_test(run, datalib, home):
    """The boundary from the inside: what must be closed is closed, a search brain can be read
    through the data folder, AutoDiscovery's runner runs a piece of code that reads the same array
    and is closed in as well, no other program starts, and the model's address answers."""
    from autodiscovery import agents

    hidden = evaluator.brain_folder(evaluator.CHOICE[0]) / "truth" / "meta.json"
    array = datalib / evaluator.SEARCH[0] / "graph" / "degree.npy"
    work = str(run / "work")
    close_in(run)
    attempt = run_search.attempt
    closed = [attempt(f"reads {path.relative_to(evaluator.REPO)}", lambda path=path: len(path.read_text()))
              for path in (hidden, evaluator.REPO / "candidate" / "results" / "summary.csv", evaluator.REPO / "README.md",
                           HERE / "rule_evaluator.py")]
    closed.append(attempt("lists the hidden brains", lambda: sorted(os.listdir(hidden.parents[2]))))
    closed.append(attempt("lists the home directory", lambda: len(os.listdir(home))))
    closed.append(attempt("writes beside the run's folder", lambda: (run.parent / "outside.txt").write_text("x")))
    closed.append(attempt("writes into a search brain", lambda: array.with_name("outside.txt").write_text("x")))
    closed.append(attempt("starts another program", lambda: subprocess.run(["/usr/bin/true"]).returncode))
    shape = attempt("reads a search brain through the data folder", lambda: np.load(array, mmap_mode="r").shape)
    probe = attempt("AutoDiscovery's own check of its runner", lambda: agents.check_code_execution(BACKEND, work, timeout=600))
    cell = attempt("its runner reads the same array and not a hidden brain", lambda: asyncio.run(
        agents.build_host_backend(BACKEND, work).run_code(A_CELL.format(array=str(array), hidden=str(hidden)), 600)
    ).stdout.split("\n"))

    def reach():
        try:
            return urllib.request.urlopen("https://api.anthropic.com/", timeout=15).status
        except urllib.error.HTTPError as error:
            return error.code
    reached = attempt("https request to the model's address", reach)
    passed = (all(isinstance(outcome, str) and outcome.startswith("PermissionError") for outcome in closed)
              and isinstance(shape, tuple) and probe is None and cell == [str(shape), "closed", ""]
              and isinstance(reached, int))
    print("SELF-TEST " + ("PASSED" if passed else "FAILED"), flush=True)
    return passed


def explore(options, run, datalib):
    """AutoDiscovery's engine with the data folder, inside the boundary. Its own first step is a
    check that a piece of code runs, before any request to the model."""
    from autodiscovery.args import ArgParser
    from autodiscovery.run import run_and_report

    metadata = run / "metadata.json"                     # the engine asks for one; the data are all in the folder
    metadata.write_text(json.dumps({"name": run.name, "description": "", "datasets": []}, indent=2))
    arguments = ArgParser().parse_args([
        "--dataset_metadata", str(metadata), "--datalib_dir", str(datalib), "--user_query", INTENT[options.kind],
        "--n_experiments", str(options.experiments), "--backend", BACKEND, "--model", options.model,
        "--out_dir", str(run / "out"), "--work_dir", str(run / "work"), "--no-timestamp_dir"])
    close_in(run)
    print(f"run {run.name}: {options.experiments} experiments of AutoDiscovery with {options.model}", flush=True)
    started = time.time()
    run_and_report(arguments)
    summary = run / "out" / "llm_usage_summary.json"
    print(f"finished in {(time.time() - started) / 60:.0f} min; usage: "
          f"{summary.read_text() if summary.exists() else 'no summary written'}", flush=True)


def main():
    options = parse_args()
    capsule_version.use(options.metric)                  # the packs, the task text's numbers and the frame of this version
    name = options.name or ("selftest" if options.self_test else next_name(options.kind))
    run = RUNS / name
    if (run / "out").exists() and any((run / "out").iterdir()) and not options.self_test:
        sys.exit(f"{run} holds a run already; give another --name")
    home = Path.home()
    datalib = prepare(run, options.kind)
    print(f"{datalib / 'README.md'}: {len((datalib / 'README.md').read_text()):,} characters", flush=True)
    if options.self_test:
        sys.exit(0 if self_test(run, datalib, home) else 1)
    explore(options, run, datalib)


if __name__ == "__main__":
    main()
