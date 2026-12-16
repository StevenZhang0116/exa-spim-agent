"""AIDE as the engine of the rule search (``run_search.py --engine aide``).

AIDE (WecoAI/aideml) searches a tree of solutions: a few first drafts, then at each step the best
solution so far is improved, or a failed one is repaired. A solution here is one Python file that
defines ``propose(graph)`` and ends by calling ``rule_evaluator.run``, which prints the score AIDE
reads. Its agent, prompts and search policy are used as they are; this module supplies the
configuration and the loop of ``aide.run`` without its full-screen display. AIDE does not tell a
solution which solution it was made from, so the evaluator's report sets a solution beside the
best-scoring one before it, which is the one AIDE improves.

The score AIDE records is read by a model from a solution's output. It guides the search and is
not reported: ``choose_and_test.py`` scores the solutions again from their code.

An engine module gives ``run_search.py`` and ``choose_and_test.py`` the same things: ``WORDS``
(its name in a summary), ``task_tokens(kind)`` (what it puts into the task text),
``prepare(options, run, task)`` and, for a search only, ``before_boundary(state)``, both before the
boundary is closed; ``self_test(options, run, state)`` and ``search(options, run, state)`` inside
it; and afterwards ``solutions(run)``, a table with the columns step, failed, recorded, parent,
seconds, plan and code, with the run's kind, and ``place(step, table)``, a step in words. The
engine's own package is imported inside the functions that need it, so that reading a run's
solutions needs no engine installed.
"""
import json
import logging
import sys
import time
import traceback
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402

NAME, WORDS = "aide", "AIDE"
FOOTER = '\n\nif __name__ == "__main__":\n    import rule_evaluator\n    rule_evaluator.run(propose, kind="{kind}")\n'


def task_tokens(kind):
    """What this engine puts into the task text: the declared rule as a program AIDE could have written."""
    example = (HERE / "rules" / f"declared_{kind}.py").read_text().rstrip() + FOOTER.format(kind=kind)
    return {"<<EXAMPLE>>": example.rstrip()}


def prepare(options, run, task):
    """AIDE's configuration for the run, and its requests and replies into ``aide.log``."""
    from aide.utils.config import load_cfg

    sys.argv = [sys.argv[0], f"data_dir={evaluator.RESULTS / evaluator.of_metric('visible')}", f"desc_file={run / 'task.md'}",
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
    return configuration


def self_test(options, run, configuration):
    """With ``--api``: two short requests to the model, one for text and one for the review of an output."""
    if not options.api:
        return True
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
    return isinstance(review, dict) and isinstance(review.get("metric"), float)


def search(options, run, configuration):
    """The search, one line per step on the console. Called with the boundary closed."""
    from omegaconf import OmegaConf
    from aide.agent import Agent, add_task_metric, determine_task_metric
    from aide.interpreter import Interpreter
    from aide.journal import Journal
    from aide.utils.config import load_task_desc, save_run

    task = load_task_desc(configuration)
    metric = determine_task_metric(task, configuration.agent)
    task = add_task_metric(task, metric)
    journal = Journal(metric_maximize=metric.maximize)
    agent = Agent(task_desc=task, cfg=configuration, journal=journal)
    interpreter = Interpreter(configuration.workspace_dir, **OmegaConf.to_container(configuration.exec))
    print(f"log {run / 'aide.log'}", flush=True)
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
    return {"steps": len(journal), "failures_at_end": failures,
            "best_recorded_score": None if best is None else best.metric.value, "logs": str(configuration.log_dir)}


def before_boundary(configuration):
    """Link the search brains into AIDE's workspace; the links are made while the folders can still be named."""
    from aide.utils.config import prep_agent_workspace

    prep_agent_workspace(configuration)


def place(step, table):
    """A step of the journal in words: AIDE counts its solutions from 0."""
    return f"solution {step + 1} of {len(table)}"


def solutions(run):
    """The solutions of a run's journal (steps counted from 0, as AIDE counts them), with the run's kind."""
    folders = [folder for folder in sorted((run / "logs").iterdir()) if (folder / "journal.json").exists()]
    if len(folders) != 1:
        sys.exit(f"{run / 'logs'} holds {len(folders)} journals, expected one")
    journal = json.loads((folders[0] / "journal.json").read_text())
    parents = journal.get("node2parent", {})
    by_id = {node["id"]: node["step"] for node in journal["nodes"]}
    table = pd.DataFrame([{
        "step": node["step"], "failed": bool(node["is_buggy"]),
        "recorded": None if node["is_buggy"] or not node.get("metric") else node["metric"]["value"],
        "parent": by_id.get(parents.get(node["id"])), "seconds": node.get("exec_time"),
        "plan": " ".join((node.get("plan") or "").split()), "code": node["code"]} for node in journal["nodes"]])
    return table, folders[0].name.split("-", 1)[1]
