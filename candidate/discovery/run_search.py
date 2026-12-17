"""Search for a candidate rule with a search engine, inside a filesystem boundary.

The engine writes and improves candidate rules; what a rule is, how it is scored and what the
search may see are the same for every engine:

* The task text is ``task_<kind>.md`` with the numbers of the four search brains filled in (their
  sizes, what the declared rule reaches and misses, the reference lines of ``reference_lines.py``).
  The parts of the text that speak to one engine's way of working stand between ``[[only <engine>]]``
  and ``[[end]]``. The text as the search read it is saved in the run's folder.
* Before the first step the process closes itself in with the repository's Landlock boundary
  (``model_sandbox.restrict_filesystem``): readable are the Python environment, the folder of the
  search brains (``results/visible``), the evaluator and the sandbox module; writable is the run's
  folder. The brains that choose, the test brain, ``candidate/results`` and the rest of the
  repository cannot be opened by the engine or by any code it writes. The network stays open, for
  the model.
* A rule itself runs one level further in: ``rule_evaluator`` executes it in closed processes that
  see nothing but a graph.
* The evaluator keeps the errors each rule reached on the search brains in the run's folder
  (``reached/``, named to it by ``CANDIDATE_REACHED``), so that its report can set a rule beside the
  rule it was made from. A closed process cannot read that folder.

The engines (``--engine``), one module each: ``aide`` (``engine_aide.py``, a tree search over whole
solutions) and ``shinka`` (``engine_shinka.py``, ShinkaEvolve: an evolving archive of programs).
Whatever score an engine records guides its search and is not reported: ``choose_and_test.py``
scores the solutions again from their code.

Run on a compute node in the engine's environment, from the repository root:

    python -u candidate/discovery/run_search.py --kind split --engine aide --steps 40 --metric old

Runs are numbered: ``<kind>_trial<NN>``. A name is used once; without ``--name`` the run takes the
number after the highest one in ``results/runs``.

``--self-test`` checks the boundary, the evaluator inside it and the engine's own start, and makes
no search; with ``--api`` it also sends short requests to the model.

``--findings <file>`` puts the file's text into the task text as a section of its own, before
"Limits": what an analysis of the search brains found before the search (``run_autodiscovery.py``),
checked by our own code. Without it the task text is the same to the byte. The file is that of the
version of the metric package the search reads (``--metric``), named as a task text is
(``findings_<kind>_4d3b20a.md`` for ``new``, no such ending for the capsule's own): its figures were
measured against that version's truth, and the file of another version stops the script.

The run's ``engine.json`` says what the search had: the engine, the model, the score, the findings
and (since 2026-12-15, ``metric``) the commit of the capsule's metric package that the truth of its
packs is of, read from the packs (``candidate/capsule_version.py``). A run from before that entry
was searched on packs of the capsule's own version.

``--metric old|new`` (2026-12-15) names that version: the packs of the search brains, the reference
lines and the readable folder of the boundary are the version's (``results/visible_4d3b20a`` for
``new``), and the task text is ``task_<kind>_4d3b20a.md`` where the kind has one (merge: what a merge
site is differs; split has one text). The choice and the test follow a run's ``engine.json``.
Without the option the version is ``new`` since 2026-12-16 (``old``, the capsule's own, until then:
every run kept until that day). A split search takes ``--metric old``: reference lines of split
exist by that version alone, and the script stops without them.
"""
import argparse
import hashlib
import importlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import reference_lines  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from reference_lines import LINES, line_folder, line_score  # noqa: E402

MODEL = "claude-opus-5-5"
ENGINES = ("aide", "shinka")
NETWORK_FILES = ("/etc/resolv.conf", "/etc/hosts", "/etc/nsswitch.conf", "/etc/host.conf", "/etc/gai.conf",
                 "/etc/ssl", "/etc/pki", "/etc/crypto-policies")
# the files of this folder that a search and the programs it writes may read
MODULES = ("rule_evaluator.py",)
REFERENCE_WORDS = {
    "gap order": "the N pairs with the shortest gap among every segment within 80 um of a tip, without the limit of 2 "
                 "partner segments",
    "random order": "N of the same pairs at random",
    "random nodes": "N nodes of the graph at random",
}


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=evaluator.KINDS)
    parser.add_argument("--engine", default="aide", choices=ENGINES)
    parser.add_argument("--name", default=None, help="the run's folder under results/runs (default <kind>_trial<NN> with "
                        "the next number; selftest for --self-test)")
    parser.add_argument("--steps", type=int, default=40, help="the number of solutions the engine writes and has scored")
    parser.add_argument("--model", default=MODEL, help="the model that writes the solutions")
    parser.add_argument("--findings", type=Path, default=None, help="a text file that becomes a section of the task text, "
                        "before Limits (what an analysis of the search brains found); the file of the --metric version, "
                        "whose name ends in _<commit> for another version than the capsule's own")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--api", action="store_true", help="with --self-test: short requests to the model")
    capsule_version.add_option(parser)
    return parser.parse_args()


def next_name(kind):
    """``<kind>_trial<NN>``, one above the highest number a run of the kind has in ``results/runs``."""
    runs = evaluator.RESULTS / "runs"
    numbers = [int(match.group(1)) for path in (runs.iterdir() if runs.exists() else [])
               if (match := re.match(rf"{kind}_trial(\d+)", path.name))]
    return f"{kind}_trial{max(numbers, default=0) + 1:02d}"


def for_engine(text, engine):
    """The task text of one engine: the lines between ``[[only <engines>]]`` and ``[[end]]`` are kept
    when the engine is named, and dropped otherwise; the two marker lines never stay."""
    kept, wanted = [], True
    for line in text.splitlines(keepends=True):
        mark = re.fullmatch(r"\[\[only ([a-z ]+)\]\]", line.strip())
        if mark:
            wanted = engine in mark.group(1).split()
        elif line.strip() == "[[end]]":
            wanted = True
        elif wanted:
            kept.append(line)
    return "".join(kept)


def task_file(kind):
    """The file of a kind's task text. Where another version of the capsule's metric package counts
    an error by another definition, the text of that version stands beside the first, as
    ``task_<kind>_<commit>.md`` (merge at ``4d3b20a``: the paragraph that says what a merge site is);
    a kind without such a file has one text for every version."""
    own = HERE / f"{evaluator.of_metric(f'task_{kind}')}.md"
    return own if own.exists() else HERE / f"task_{kind}.md"


def task_text(kind, engine, tokens):
    """The task description for an engine, with the numbers of the search brains. ``tokens`` are
    the engine's own entries (``engine.task_tokens``). The scores of the declared rule and of the
    reference lines are the evaluator's, read from their stored candidates. Packs, lines and text
    are those of the version of the metric package in use (``capsule_version.use``)."""
    rows, recalls, missed = [], [], {}
    for brain in evaluator.SEARCH:
        folder = evaluator.brain_folder(brain)
        truth = evaluator.load_truth(folder, kind)
        counts, reached, _ = evaluator.score(kind, np.load(folder / "truth" / f"declared_{kind}.npy"), folder, truth)
        graph = truth.meta["graph"]
        of_nodes = f", {evaluator.of_nodes(kind, truth.kept, graph['nodes'])}" if kind in evaluator.PRICE else ""    # what a price is counted in
        rows.append(f"- brain {brain}: {graph['nodes']:,} nodes in {graph['fragments']:,} fragments; N = {truth.kept:,}{of_nodes}; "
                    f"{counts['errors']:,} {'split errors' if kind == 'split' else 'merge sites'}, of which the present "
                    f"rule reaches {counts['reached']:,} (recall {counts['recall']:.4f})")
        recalls.append(counts["recall"])
        for name, (lost, total) in evaluator.missed_by_class(kind, truth, reached).items():
            before = missed.get(name, (0, 0))
            missed[name] = (before[0] + lost, before[1] + total)
    if not reference_lines.table(kind).exists():
        sys.exit(f"{reference_lines.table(kind)} is missing: run reference_lines.py for the kind and the version first, "
                 "or name with --metric the version that has the kind's lines")
    references = pd.read_csv(reference_lines.table(kind), dtype={"brain": str})
    references = references[references["group"] == "search"]
    declared = references.loc[references["line"] == "declared", "recall"].mean()
    if abs(declared - np.mean(recalls)) > 1e-9:
        sys.exit(f"results/{reference_lines.table(kind).name} is not of the present packs: run reference_lines.py again "
                 "for the kind and the version (--metric)")
    scores = {line: line_score(kind, line, evaluator.SEARCH)[0] for line in LINES[kind]}    # from the lines' stored candidates
    lines = [f"- {REFERENCE_WORDS[line]}: {scores[line]:.4f}" for line in LINES[kind] if line != "declared"]
    priced = kind in evaluator.PRICE                     # scored by all a rule returns, not with N kept
    reference = ("For comparison, " + ("by the same score" if priced else "with the same number of candidates kept") + ":\n\n"
                 + "\n".join(lines) + "\n\nA rule is of interest only if it beats the present rule and these lines.")
    source = task_file(kind)
    text = for_engine(source.read_text(), engine)
    shared = {"<<BRAIN_TABLE>>": "\n".join(rows), "<<DECLARED_SCORE>>": f"{scores['declared']:.4f}",
              "<<REFERENCE_LINES>>": reference, "<<TIME_LIMIT>>": str(evaluator.SEARCH_TIMEOUT_S // 60),
              "<<MISSED>>": "; ".join(f"{name} {lost:,} of {total:,}" for name, (lost, total) in missed.items())}
    if priced:                                           # the declared rule brain by brain: its recall, and its score with the price of its N candidates
        stored = line_folder(kind, "declared")
        shared["<<DECLARED_BY_BRAIN>>"] = evaluator.by_brain(
            evaluator.stored_rows(kind, evaluator.SEARCH, lambda brain: stored / brain / "candidates.npy"))
    for token, value in {**shared, **tokens}.items():
        if token not in text:
            sys.exit(f"{source.name} has no {token} for the engine {engine}")
        text = text.replace(token, value)
    left = re.findall(r"<<[A-Z_]+>>|\[\[(?:only [a-z ]+|end)\]\]", text)
    if left:
        sys.exit(f"{source.name} keeps {sorted(set(left))} for the engine {engine}")
    return text


def of_version(path, chosen):
    """Stops unless a findings file is that of the version of the metric package in use. A file is
    named as a task text is: ``<name>_<commit>.md`` for another version than the capsule's own, whose
    file has no such ending. Its figures were measured against the errors of that version."""
    endings = [ending for name in capsule_version.VERSIONS if (ending := capsule_version.version(name)["packs"])]
    named = next((ending for ending in endings if path.stem.endswith(ending)), "")
    if named != chosen["packs"]:
        def words(ending):
            return f"the metric package at {ending[1:]}" if ending else "the capsule's own version of the metric package"
        sys.exit(f"{path.name} holds findings measured by {words(named)}, and --metric {chosen['name']} reads the packs of "
                 f"{words(chosen['packs'])}: give the findings file of that version")


def with_findings(task, path):
    """The task text with the text of ``path`` as a section before "Limits", and what the run's
    ``engine.json`` says of it."""
    section = path.read_text().strip()
    head, mark, rest = task.partition("\n## Limits\n")
    if not mark or not section.startswith("## "):
        sys.exit(f"{path} must begin with a heading (## ...), and the task text must have a section Limits")
    return head + "\n" + section + "\n" + mark + rest, {"findings": {
        "file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}}


def close_in(run):
    """From here on the process and its children read the environment, the search brains and the
    modules they need, write the run's folder, and nothing else."""
    sandbox = evaluator._sandbox()
    readable = [*sandbox.runtime_paths(), sys.prefix, *(str(HERE / name) for name in MODULES), str(evaluator.SANDBOX),
                str(evaluator.RESULTS / evaluator.of_metric("visible")), *NETWORK_FILES]
    sandbox.restrict_filesystem(readable, [str(run), "/dev/null", "/dev/shm"])


def attempt(label, action):
    try:
        outcome = action()
    except Exception as error:
        outcome = f"{type(error).__name__}: {str(error)[:120]}"
    print(f"{label}: {outcome}", flush=True)
    return outcome


def self_test(options, run, engine, state):
    """The boundary from the inside: what must be closed is closed, the model's address answers, the
    declared rule gets its known score through the evaluator, and the engine's own test passes."""
    hidden = evaluator.brain_folder(evaluator.CHOICE[0]) / "truth" / "meta.json"
    stored = evaluator.REPO / "candidate" / "results" / "summary.csv"
    source = (HERE / "rules" / f"declared_{options.kind}.py").read_text()
    expected, _ = line_score(options.kind, "declared", ["754613"])
    close_in(run)
    closed = [attempt(f"reads {path.relative_to(evaluator.REPO)}", lambda path=path: len(path.read_text()))
              for path in (hidden, stored, evaluator.REPO / "README.md")]
    closed.append(attempt("lists the hidden brains", lambda: sorted(os.listdir(hidden.parents[2]))))
    closed.append(attempt("lists the home directory", lambda: len(os.listdir(Path.home()))))

    def reach():
        try:
            return urllib.request.urlopen("https://api.anthropic.com/", timeout=15).status
        except urllib.error.HTTPError as error:
            return error.code
    reached = attempt("https request to the model's address", reach)
    result = evaluator.evaluate(source, options.kind, ["754613"], run / "selftest")
    print(evaluator.report_text(result), flush=True)
    passed = (all(isinstance(outcome, str) and outcome.startswith("PermissionError") for outcome in closed)
              and isinstance(reached, int) and result["score"] is not None and abs(result["score"] - expected) < 1e-12)
    passed = passed and bool(engine.self_test(options, run, state))
    print("SELF-TEST " + ("PASSED" if passed else "FAILED"), flush=True)
    return passed


def main():
    options = parse_args()
    chosen = capsule_version.use(options.metric)         # the packs, the reference lines and the task text of this version
    engine = importlib.import_module(f"engine_{options.engine}")
    name = options.name or ("selftest" if options.self_test else next_name(options.kind))
    run = evaluator.RESULTS / "runs" / name
    if ((run / "engine.json").exists() or (run / "logs").exists()) and not options.self_test:
        sys.exit(f"{run} holds a run already; give another --name")
    visible = evaluator.RESULTS / evaluator.of_metric("visible")     # the packs of the search brains: all the search reads of them
    metric = capsule_version.of_packs([visible / brain for brain in evaluator.SEARCH])
    if metric != chosen["commit"]:
        sys.exit(f"the packs of {visible} are of {capsule_version.PACKAGE} at {metric[:7]}, not of --metric {chosen['name']}")
    if options.findings:
        of_version(options.findings, chosen)             # before the run's folder is made
    (run / "tmp").mkdir(parents=True, exist_ok=True)
    task, findings = task_text(options.kind, options.engine, engine.task_tokens(options.kind)), {}
    if options.findings:
        task, findings = with_findings(task, options.findings)
    (run / "task.md").write_text(task)
    (run / "engine.json").write_text(json.dumps({
        "name": name, "kind": options.kind, "engine": options.engine, "model": options.model,
        **evaluator.score_entry(options.kind),               # the score the search has: with N kept, or by all a rule returns at a price
        **findings,                                          # the section an analysis of the search brains added to the task text
        "metric": metric,                                    # the commit of the capsule's metric package the packs' truth is of
        "started": datetime.now().astimezone().isoformat(timespec="seconds")}, indent=2))
    os.environ["CANDIDATE_VISIBLE"] = str(visible)
    (run / "reached").mkdir(exist_ok=True)               # what each rule of the search reached, for the report of the rules after it
    os.environ["CANDIDATE_REACHED"] = str(run / "reached")
    os.environ["TMPDIR"] = str(run / "tmp")
    state = engine.prepare(options, run, task)

    if options.self_test:
        sys.exit(0 if self_test(options, run, engine, state) else 1)

    engine.before_boundary(state)
    close_in(run)
    print(f"run {name}: {options.steps} steps of {engine.WORDS} with {options.model}", flush=True)
    started = time.time()
    facts = engine.search(options, run, state)
    minutes = round((time.time() - started) / 60, 1)
    (run / "done.json").write_text(json.dumps({
        "name": name, "kind": options.kind, "engine": options.engine, "model": options.model, **facts,
        "minutes": minutes}, indent=2))
    print(f"finished: {facts.get('steps')} solutions in {minutes:.0f} min", flush=True)


if __name__ == "__main__":
    main()
