"""Search for a candidate rule with AIDE, inside a filesystem boundary.

AIDE (WecoAI/aideml) searches a tree of solutions: a few first drafts, then at each step the best
solution so far is improved, or a failed one is repaired. A solution here is one Python file that
defines ``propose(graph)`` and ends by calling ``rule_evaluator.run``, which prints the score AIDE
reads. Its agent, prompts and search policy are used as they are; this script supplies the task
text, the configuration and the loop of ``aide.run`` without its full-screen display.

What the search can and cannot see:

* The task text is ``task_<kind>.md`` with the numbers of the four search brains filled in (their
  sizes, what the declared rule reaches and misses, the reference lines of ``reference_lines.py``)
  and the declared rule's file as a working example. It is saved in the run's folder.
* Before the first step the process closes itself in with the repository's Landlock boundary
  (``model_sandbox.restrict_filesystem``): readable are the Python environment, the folder of the
  search brains (``results/visible``), the evaluator and the sandbox module; writable is the run's
  folder. The brains that choose, the test brain, ``candidate/results`` and the rest of the
  repository cannot be opened by AIDE or by any code it writes. The network stays open, for the
  model.
* A rule itself runs one level further in: ``rule_evaluator`` executes it in closed processes that
  see nothing but a graph.

The score AIDE records is read by a model from a solution's output. It guides the search and is
not reported: ``choose_and_test.py`` scores every solution again from its code.

Run on a compute node in the environment of AIDE, from the repository root:

    python -u candidate/discovery/run_search.py --kind split --steps 40 --name split_trial02

Runs are numbered: ``<kind>_trial<NN>``. A name is used once; without ``--name`` the run takes the
number after the highest one in ``results/runs``.

``--self-test`` checks the boundary and the evaluator inside it and makes no search; with
``--api`` it also sends two short requests to the model.
"""
import argparse
import json
import logging
import os
import re
import sys
import time
import traceback
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402

MODEL = "claude-opus-5-5"
NETWORK_FILES = ("/etc/resolv.conf", "/etc/hosts", "/etc/nsswitch.conf", "/etc/host.conf", "/etc/gai.conf",
                 "/etc/ssl", "/etc/pki", "/etc/crypto-policies")
FOOTER = '\n\nif __name__ == "__main__":\n    import rule_evaluator\n    rule_evaluator.run(propose, kind="{kind}")\n'
REFERENCE_WORDS = {
    "gap order": "every segment within 80 um of a tip, without the limit of 2 partner segments, in order of the gap "
                 "(the shortest first)",
    "random order": "the same pairs in random order",
    "random nodes": "nodes of the graph at random",
}


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=evaluator.KINDS)
    parser.add_argument("--name", default=None, help="the run's folder under results/runs (default <kind>_trial<NN> with "
                        "the next number; selftest for --self-test)")
    parser.add_argument("--steps", type=int, default=40)
    parser.add_argument("--model", default=MODEL, help="the model that writes the solutions and reads their output")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--api", action="store_true", help="with --self-test: two short requests to the model")
    return parser.parse_args()


def next_name(kind):
    """``<kind>_trial<NN>``, one above the highest number a run of the kind has in ``results/runs``."""
    runs = evaluator.RESULTS / "runs"
    numbers = [int(match.group(1)) for path in (runs.iterdir() if runs.exists() else [])
               if (match := re.match(rf"{kind}_trial(\d+)", path.name))]
    return f"{kind}_trial{max(numbers, default=0) + 1:02d}"


def example_program(kind):
    return (HERE / "rules" / f"declared_{kind}.py").read_text().rstrip() + FOOTER.format(kind=kind)


def task_text(kind):
    """The task description, with the numbers of the search brains."""
    rows, recalls, missed = [], [], {}
    for brain in evaluator.SEARCH:
        folder = evaluator.brain_folder(brain)
        truth = evaluator.load_truth(folder, kind)
        counts, reached, _ = evaluator.score(kind, np.load(folder / "truth" / f"declared_{kind}.npy"), folder, truth)
        graph = truth.meta["graph"]
        rows.append(f"- brain {brain}: {graph['nodes']:,} nodes in {graph['fragments']:,} fragments; N = {truth.kept:,}; "
                    f"{counts['errors']:,} {'split errors' if kind == 'split' else 'merge sites'}, of which the present "
                    f"rule reaches {counts['reached']:,} (recall {counts['recall']:.4f})")
        recalls.append(counts["recall"])
        for name, (lost, total) in evaluator.missed_by_class(kind, truth, reached).items():
            before = missed.get(name, (0, 0))
            missed[name] = (before[0] + lost, before[1] + total)
    references = pd.read_csv(evaluator.RESULTS / f"references_{kind}.csv", dtype={"brain": str})
    references = references[references["group"] == "search"]
    declared = references.loc[references["line"] == "declared", "recall"].mean()
    if abs(declared - np.mean(recalls)) > 1e-9:
        sys.exit("results/references_<kind>.csv is not of the present packs: run reference_lines.py again")
    lines = [f"- {REFERENCE_WORDS[line]}: {table['recall'].mean():.4f}"
             for line, table in references.groupby("line", sort=False) if line != "declared"]
    reference = ("For comparison, with the same number of candidates kept:\n\n" + "\n".join(lines) +
                 "\n\nA rule is of interest only if it beats the present rule and these lines.")
    text = (HERE / f"task_{kind}.md").read_text()
    for token, value in {"<<BRAIN_TABLE>>": "\n".join(rows), "<<DECLARED_SCORE>>": f"{np.mean(recalls):.4f}",
                         "<<REFERENCE_LINES>>": reference, "<<TIME_LIMIT>>": str(evaluator.SEARCH_TIMEOUT_S // 60),
                         "<<MISSED>>": "; ".join(f"{name} {lost:,} of {total:,}" for name, (lost, total) in missed.items()),
                         "<<EXAMPLE>>": example_program(kind).rstrip()}.items():
        if token not in text:
            sys.exit(f"task_{kind}.md has no {token}")
        text = text.replace(token, value)
    return text


def close_in(run):
    """From here on the process and its children read the environment, the search brains and the two
    modules they need, write the run's folder, and nothing else."""
    sandbox = evaluator._sandbox()
    readable = [*sandbox.runtime_paths(), sys.prefix, str(HERE / "rule_evaluator.py"), str(evaluator.SANDBOX),
                str(evaluator.RESULTS / "visible"), *NETWORK_FILES]
    sandbox.restrict_filesystem(readable, [str(run), "/dev/null", "/dev/shm"])


def attempt(label, action):
    try:
        outcome = action()
    except Exception as error:
        outcome = f"{type(error).__name__}: {str(error)[:120]}"
    print(f"{label}: {outcome}", flush=True)
    return outcome


def self_test(options, run, configuration):
    """The boundary from the inside: what must be closed is closed, the model's address answers, and the
    declared rule gets its known score through the evaluator."""
    hidden = evaluator.RESULTS / "hidden" / evaluator.CHOICE[0] / "truth" / "meta.json"
    stored = evaluator.REPO / "candidate" / "results" / "summary.csv"
    source = (HERE / "rules" / f"declared_{options.kind}.py").read_text()
    expected = evaluator.load_truth(evaluator.brain_folder("754613"), options.kind).meta["declared_recall"][options.kind]
    close_in(run)
    closed = [attempt(f"reads {path.relative_to(evaluator.REPO)}", lambda path=path: len(path.read_text()))
              for path in (hidden, stored, evaluator.REPO / "README.md")]
    closed.append(attempt("lists the hidden brains", lambda: sorted(os.listdir(evaluator.RESULTS / "hidden"))))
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
    if options.api and passed:
        from aide import backend
        from aide.agent import review_func_spec
        from aide.utils.config import stage_query_kwargs
        text = backend.query(system_message="Answer with the single word: ready", user_message=None,
                             **stage_query_kwargs(configuration.agent.code))
        print(f"model, text request: {text.strip()[:60]!r}", flush=True)
        review = backend.query(system_message="Review this output of a program:\n\nSEARCH_SCORE: 0.843712\n",
                               user_message=None, func_spec=review_func_spec,
                               **stage_query_kwargs(configuration.agent.feedback))
        print(f"model, review request: {review}", flush=True)
        passed = isinstance(review, dict) and isinstance(review.get("metric"), float)
    print("SELF-TEST " + ("PASSED" if passed else "FAILED"), flush=True)
    return passed


def main():
    options = parse_args()
    name = options.name or ("selftest" if options.self_test else next_name(options.kind))
    run = evaluator.RESULTS / "runs" / name
    if (run / "logs").exists() and not options.self_test:
        sys.exit(f"{run} holds a run already; give another --name")
    (run / "tmp").mkdir(parents=True, exist_ok=True)
    (run / "task.md").write_text(task_text(options.kind))
    os.environ["CANDIDATE_VISIBLE"] = str(evaluator.RESULTS / "visible")
    os.environ["TMPDIR"] = str(run / "tmp")

    from omegaconf import OmegaConf
    from aide.agent import Agent, add_task_metric, determine_task_metric
    from aide.interpreter import Interpreter
    from aide.journal import Journal
    from aide.utils.config import load_cfg, load_task_desc, prep_agent_workspace, save_run

    sys.argv = [sys.argv[0], f"data_dir={evaluator.RESULTS / 'visible'}", f"desc_file={run / 'task.md'}",
                f"log_dir={run / 'logs'}", f"workspace_dir={run / 'workspaces'}", f"exp_name={options.kind}",
                "copy_data=false", "preprocess_data=false", "generate_report=false",
                f"exec.timeout={evaluator.SEARCH_TIMEOUT_S + 600}", f"agent.steps={options.steps}",
                "agent.k_fold_validation=1", "agent.data_preview=false", "agent.metric_maximize=true",
                f"agent.code.model={options.model}", "agent.code.max_tokens=20000",
                f"agent.feedback.model={options.model}", "agent.feedback.max_tokens=8000",
                "agent.feedback.reasoning_effort=low"]
    configuration = load_cfg()
    record = logging.getLogger("aide")                   # every request and reply goes to a file, warnings also to the console
    record.propagate = False
    record.setLevel(logging.INFO)
    handler = logging.FileHandler(run / "aide.log")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    record.addHandler(handler)
    console = logging.StreamHandler()
    console.setLevel(logging.WARNING)
    record.addHandler(console)

    if options.self_test:
        sys.exit(0 if self_test(options, run, configuration) else 1)

    task = load_task_desc(configuration)
    metric = determine_task_metric(task, configuration.agent)
    task = add_task_metric(task, metric)
    prep_agent_workspace(configuration)                  # links the search brains into the workspace; before the boundary
    close_in(run)
    journal = Journal(metric_maximize=metric.maximize)
    agent = Agent(task_desc=task, cfg=configuration, journal=journal)
    interpreter = Interpreter(configuration.workspace_dir, **OmegaConf.to_container(configuration.exec))
    print(f"run {name}: {options.steps} steps with {options.model}; log {run / 'aide.log'}", flush=True)
    started, failures = time.time(), 0
    while len(journal) < options.steps and failures < 5:
        try:
            agent.step(exec_callback=interpreter.run)
        except Exception:
            failures += 1
            print(f"a step failed ({failures} in a row):\n{traceback.format_exc()[-1500:]}", flush=True)
            time.sleep(30)
            continue
        failures = 0
        save_run(configuration, journal)
        node = journal.nodes[-1]
        best = journal.get_best_node()
        print(f"step {len(journal):3d} {node.stage_name:8s} "
              + ("failed        " if node.is_buggy else f"score {node.metric.value:.6f}")
              + ("  best     none" if best is None else f"  best {best.metric.value:.6f}")
              + f"  {node.exec_time or 0:5.0f} s  {(time.time() - started) / 60:5.0f} min  | {' '.join((node.plan or '').split())[:150]}",
              flush=True)
    interpreter.cleanup_session()
    best = journal.get_best_node()
    (run / "done.json").write_text(json.dumps({
        "name": name, "kind": options.kind, "model": options.model, "steps": len(journal), "failures_at_end": failures,
        "minutes": round((time.time() - started) / 60, 1), "best_recorded_score": None if best is None else best.metric.value,
        "logs": str(configuration.log_dir)}, indent=2))
    print(f"finished: {len(journal)} solutions in {(time.time() - started) / 60:.0f} min", flush=True)


if __name__ == "__main__":
    main()
