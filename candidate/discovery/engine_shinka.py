"""ShinkaEvolve as the engine of the rule search (``run_search.py --engine shinka``).

ShinkaEvolve (SakanaAI/ShinkaEvolve, version 0.0.8) evolves one program. It keeps every scored
program in a database and the best of them, at most 40, in an archive spread over a few islands.
At each step it samples a parent among one island's programs of the archive (by the score against
their median, so that a program well below it is practically never taken, and the much-used ones
less), shows a model the parent with its score and report and one or two other programs of the
same island and archive, and asks for a patch, a rewrite or a crossover. The new program is scored
and joins the archive while it has room, afterwards in place of its worst program when it is
better. Its sampling, prompts and patching are used as they are; this module supplies the starting
program, the configuration and the reading of the result.

What is ours in a ShinkaEvolve run:

* The starting program is the declared rule (``rules/declared_<kind>.py``), all of it between the
  engine's markers, so that every line of it may be changed.
* The score comes from ``shinka_evaluate.py``, once per program. It hands the program's source to
  ``rule_evaluator`` and never imports it, so a candidate runs only in the evaluator's closed
  processes. The engine is given the evaluator's score on the search brains in percent (it shows
  scores with two decimals) and the evaluator's report as text. The engine leaves the code a
  program was changed from beside it (``original.py``); that goes to the evaluator too, whose
  report sets a program beside its parent.
* The engine would start that evaluation as a new Python process. Inside the search's boundary no
  program can be executed, so its local launcher is replaced here by one that forks
  (``forked_evaluation``): the same call, the same files and logs, no new program. This reaches
  into the engine (``shinka.launch.scheduler.submit_local``) and is tied to the version below.
* The settings that differ from the engine's defaults are the constants below.

An engine module gives ``run_search.py`` and ``choose_and_test.py`` the same things (see
``engine_aide.py``). The package ``shinka`` is imported inside the functions that need it.
"""
import importlib
import json
import os
import shutil
import signal
import sqlite3
import sys
import threading
import time
import traceback
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402
import shinka_evaluate  # noqa: E402
from reference_lines import line_score  # noqa: E402
from shinka_evaluate import PERCENT  # noqa: E402  (the engine is given the score in percent)

NAME, WORDS = "shinka", "ShinkaEvolve"
VERSION = "0.0.8"           # the version whose launcher is replaced below
MARKS = ("# EVOLVE-BLOCK-START", "# EVOLVE-BLOCK-END")

ISLANDS = 2                 # the engine's default: two populations, each started from the starting program
# Migration between the islands, as the engine's paper describes its method (the engine's default
# is none; these are the values of its "small" preset). After every MIGRATION_EVERY programs each
# island moves max(1, 10% of its programs) to the other: one program while an island holds fewer
# than twenty, chosen at random among its working programs, never its best.
MIGRATION_EVERY = 10
MIGRATION_RATE = 0.1
PROGRAMS_AT_A_TIME = 1      # proposals and evaluations in turn; a proposal is shown programs of its own island
# Reasoning and reply share the limit, and the engine does not recognise a reply cut at it: the patch
# only fails to apply and is asked for again. 32,000 until 2026-12-09, raised for searches of 200 programs:
# in the five merge searches of 80 programs with the findings 14 of 400 replies took 28,000 tokens or more
# (the largest 31,717), nine of the ten largest a rewrite of a whole program of 28,000 to 45,000 characters,
# and the programs grow with a search (the longest of a search's last sixteen has 31,000 to 62,000 characters).
# The engine's client waits 1,200 s for a reply (SHINKA_LLM_TIMEOUT); the reply of 31,717 tokens took 300 s.
MAX_TOKENS = 64000
EFFORT = "high"             # reasoning effort of the model that writes; the engine's own default would be low
META_EVERY = 10             # the engine summarises what it has learnt every so many programs, with the same model
# No embedding model: the engine's default is one of another provider, to which every program would be sent. The
# embeddings are read by its check for near-copies and its display alone, and that check also needs a model that
# judges (novelty_llm_models), which neither the engine's defaults nor its presets name: the search is the same.
EMBEDDING_MODEL = None
EVALUATION_LIMIT_S = evaluator.SEARCH_TIMEOUT_S + 600    # per program, as for the other engine; a brain alone has SEARCH_TIMEOUT_S
# The engine starts no proposal beyond this. 60 until 2026-12-09, for searches of up to 100 programs (35 to 50 USD);
# raised for searches of 200 programs: the five merge searches of 80 programs with the findings cost 41 to 49 USD,
# 0.38 to 0.67 USD a program after program 48, which makes 200 programs about 90 to 135 USD.
COST_LIMIT_USD = 180.0


def task_tokens(kind):
    return {}


def seed_program(kind):
    """The declared rule as the program the search starts from, all of it between the engine's markers."""
    return f"{MARKS[0]}\n{(HERE / 'rules' / f'declared_{kind}.py').read_text().rstrip()}\n{MARKS[1]}\n"


def prepare(options, run, task):
    """The run's folder for the engine and the engine's package, before the boundary is closed.

    ``shinka`` reads a ``.env`` file of the working directory when it is imported, so the working
    directory becomes the run's folder first. Its price catalog is the packaged one (no request to
    models.dev), and whatever it caches stays in the run's folder."""
    home = run / "shinka"
    (home / "cache").mkdir(parents=True, exist_ok=True)
    os.chdir(run)
    os.environ.update({"SHINKA_PRICING_MODE": "offline", "SHINKA_CACHE_DIR": str(home / "cache"),
                       "XDG_CACHE_HOME": str(home / "cache"), "MPLCONFIGDIR": str(home / "cache")})
    (home / "initial.py").write_text(seed_program(options.kind))
    for module in ("shinka.core", "shinka.database", "shinka.launch"):       # their module-level work, outside the boundary
        importlib.import_module(module)
    state = {"home": home, "results": home / "results", "task": task}
    if options.self_test:                                # the declared rule's score, read while its stored list can be opened
        state["declared_score"] = line_score(options.kind, "declared", evaluator.SEARCH)[0]
    return state


def before_boundary(state):
    pass


class Forked:
    """An evaluation in a forked child of the search, with the part of ``subprocess.Popen`` that the
    engine uses. The child's output goes where the engine's own launcher would have put it."""

    def __init__(self, arguments, folder):
        self.returncode, self._lock = None, threading.Lock()
        sys.stdout.flush()
        sys.stderr.flush()
        self.pid = os.fork()
        if self.pid:
            return
        code = 1
        try:
            for number, name in ((1, "job_log.out"), (2, "job_log.err")):
                os.dup2(os.open(folder / name, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644), number)
            sys.stdout = os.fdopen(1, "w", buffering=1, closefd=False)
            sys.stderr = os.fdopen(2, "w", buffering=1, closefd=False)
            shinka_evaluate.main(arguments)
            code = 0
        except BaseException:
            traceback.print_exc()
        finally:
            try:
                sys.stdout.flush()
                sys.stderr.flush()
            finally:
                os._exit(code)

    def poll(self):
        with self._lock:
            if self.returncode is None:
                done, status = os.waitpid(self.pid, os.WNOHANG)
                if done:
                    self.returncode = os.waitstatus_to_exitcode(status)
            return self.returncode

    def wait(self, timeout=None):
        while self.poll() is None:
            time.sleep(0.2)
        return self.returncode

    def kill(self):
        with self._lock:
            if self.returncode is None:
                os.kill(self.pid, signal.SIGKILL)       # the rules it runs end with it (PR_SET_PDEATHSIG)


def forked_evaluation(log_dir, cmd, verbose=False, env_overrides=None):
    """In the place of the engine's ``submit`` for local jobs. ``cmd`` is the command the engine
    would execute (python, ``shinka_evaluate.py``, its arguments); the arguments go to
    ``shinka_evaluate.main`` in a forked child. The environment is left as the search has it: the
    engine's overrides would give every evaluation as many numeric threads as the node has cores."""
    from shinka.launch.local import ProcessWithLogging

    folder = Path(log_dir)
    folder.mkdir(parents=True, exist_ok=True)
    return ProcessWithLogging(Forked(list(cmd[2:]), folder), (), ())


def runner(options, state, programs, summaries=True):
    """The engine's runner for ``programs`` programs in all, the starting program included."""
    import shinka
    import shinka.launch.scheduler as scheduler
    from shinka.core import EvolutionConfig, ShinkaEvolveRunner
    from shinka.launch import LocalJobConfig

    if shinka.__version__ != VERSION:
        sys.exit(f"shinka {shinka.__version__} is installed; the launcher replaced here is that of {VERSION}")
    scheduler.submit_local = forked_evaluation
    writing = {"max_tokens": MAX_TOKENS, "reasoning_efforts": EFFORT}
    summarised = bool(summaries and META_EVERY)
    evolution = EvolutionConfig(
        task_sys_msg=state["task"], init_program_path=str(state["home"] / "initial.py"), results_dir=str(state["results"]),
        num_generations=programs, language="python", job_type="local",
        llm_models=[options.model], llm_kwargs=dict(writing),
        meta_rec_interval=META_EVERY if summarised else None, meta_llm_models=[options.model] if summarised else None,
        meta_llm_kwargs=dict(writing),
        embedding_model=EMBEDDING_MODEL, novelty_llm_models=None, use_text_feedback=True, max_api_costs=COST_LIMIT_USD)
    job = LocalJobConfig(eval_program_path=str(HERE / "shinka_evaluate.py"), extra_cmd_args={"kind": options.kind},
                         python_executable=sys.executable, time=time.strftime("%H:%M:%S", time.gmtime(EVALUATION_LIMIT_S)))
    return ShinkaEvolveRunner(evo_config=evolution, job_config=job, db_config=database_settings(),
                              banner_style="minimal", verbose=True, max_evaluation_jobs=PROGRAMS_AT_A_TIME,
                              max_proposal_jobs=PROGRAMS_AT_A_TIME, max_db_workers=1)


def database_settings(**more):
    """The engine's database settings of a run (islands, migration); everything not named here is the engine's default."""
    from shinka.database import DatabaseConfig

    return DatabaseConfig(num_islands=ISLANDS, migration_interval=MIGRATION_EVERY, migration_rate=MIGRATION_RATE, **more)


def self_test(options, run, state):
    """The engine with the starting program alone, inside the boundary and without a request to a
    model: it starts, has the declared rule scored by ``shinka_evaluate.py`` and stores it, and the
    stored score must be the declared rule's on the search brains. With ``--api``, one short
    request through the engine's own client and settings."""
    shutil.rmtree(state["results"], ignore_errors=True)
    runner(options, state, programs=1, summaries=False).run()      # with summaries the engine would ask the model at the end
    table, _ = solutions(run)
    expected = state["declared_score"]
    stored = None if table.empty else table["recorded"].iloc[0]
    passed = len(table) == 1 and stored is not None and abs(stored - expected) < 1e-9
    print(f"engine, starting program alone: {len(table)} program stored, score {stored} (declared rule {expected:.6f})", flush=True)
    if options.api and passed:
        from shinka.llm import LLMClient

        reply = LLMClient(model_names=[options.model], max_tokens=MAX_TOKENS, reasoning_efforts=EFFORT, verbose=False).query(
            msg="Answer with the single word: ready", system_msg="You answer in one word.")
        print(f"model, through the engine's client: {(reply.content if reply else '').strip()[:60]!r}", flush=True)
        passed = bool(reply and reply.content.strip())
    return passed


def search(options, run, state):
    """The search: the starting program and ``options.steps`` programs of the engine. Called with the
    boundary closed. The engine logs to the console and to ``shinka/results/evolution_run.log``;
    one line per program follows at the end."""
    runner(options, state, programs=options.steps + 1).run()
    table, _ = solutions(run)
    best = None
    for row in table.itertuples():
        best = row.recorded if row.recorded is not None and (best is None or row.recorded > best) else best
        print(f"step {row.step:3d} " + ("failed        " if row.failed else f"score {row.recorded:.6f}")
              + ("  best     none" if best is None else f"  best {best:.6f}")
              + f"  {row.seconds or 0:5.0f} s  | {row.plan[:150]}", flush=True)
    written = table[table["step"] > 0]
    return {"steps": int(len(written)), "failed_programs": int(written["failed"].sum()), "best_recorded_score": best,
            "logs": str(state["results"])}


def place(step, table):
    """A step in words: step 0 is the program the search started from, the others are the engine's
    (a generation whose proposals all failed leaves no program, so the last step is not the count)."""
    return "the declared rule the search started from" if step == 0 else f"program {step} of {int(table['step'].max())}"


def solutions(run):
    """The programs of a run's database, with the run's kind. A step is the engine's generation:
    step 0 is the declared rule the search started from, the steps after it are the engine's."""
    path = run / "shinka" / "results" / "programs.sqlite"
    with sqlite3.connect(f"file:{path}?mode=ro", uri=True) as database:
        rows = database.execute("SELECT id, code, parent_id, generation, combined_score, correct, metadata, public_metrics "
                                "FROM programs ORDER BY generation, timestamp").fetchall()
    generation = {row[0]: row[3] for row in rows}
    table, seen = [], set()
    for _, code, parent, step, score, correct, metadata, public in rows:
        if (step, code) in seen:                         # the engine copies the starting program to every island
            continue
        seen.add((step, code))
        metadata, public = json.loads(metadata or "{}"), json.loads(public or "{}")
        plan = ("the declared rule, the program the search started from" if step == 0 else
                " ".join(f"{metadata.get('patch_type', '')} {metadata.get('patch_name', '')}: "
                         f"{metadata.get('patch_description', '')}".split()))
        table.append({"step": int(step), "failed": not correct,
                      "recorded": float(score) / PERCENT if correct and score is not None else None,
                      "parent": generation.get(parent), "seconds": public.get("seconds_slowest_brain"), "plan": plan, "code": code})
    table = pd.DataFrame(table, columns=["step", "failed", "recorded", "parent", "seconds", "plan", "code"])
    if table["step"].duplicated().any():
        sys.exit(f"{path} holds more than one program for a generation")
    return table, json.loads((run / "engine.json").read_text())["kind"]
