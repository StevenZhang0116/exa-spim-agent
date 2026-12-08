"""Score one candidate program of a ShinkaEvolve search.

ShinkaEvolve has this file's ``main`` run once per candidate (``--program_path``,
``--results_dir``) and reads two files back from the results folder: ``metrics.json``
(``combined_score``, ``public``, ``private``, ``text_feedback``) and ``correct.json`` (``correct``,
``error``). Inside the search's boundary no program can be executed, so ``engine_shinka.py`` calls
``main`` in a forked child instead of letting the engine start a new Python; from a shell the file
runs as a command. The engine's own helper for writing the two files imports the candidate and
calls it in the evaluating process; this file does not.
The candidate's source is handed to ``rule_evaluator``, which executes it on the four search
brains in closed processes that see nothing but a graph, as it does for every engine. The score
is the evaluator's, the mean of the search brains' scores: the recall of all a rule returns less
the price of their number (``rule_evaluator.PRICE``; split since 2026-12-08, by the recall with
as many candidates kept as the declared rule produces before). It is handed to the engine in
percent, because the engine shows a model its scores with two decimals; the text handed back with
it is the evaluator's report. Beside the score the engine shows a few figures (``public``): each
brain's score; the two things that score is made of, the mean recall and the mean share of a
brain's nodes that is returned (for split the pairs returned for every 100 nodes of a brain;
until 2026-12-06, when the merge price was for every N: the mean number returned in N); the
precision, the errors without a candidate and the seconds of the slowest brain.
The engine leaves the code a candidate was changed from beside it (``original.py``). Inside a
search (``CANDIDATE_REACHED``) that source goes to the evaluator too, whose report then sets the
candidate beside its parent.
"""
import argparse
import json
import os
import shutil
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402

PERCENT = 100.0             # combined_score = PERCENT x the evaluator's score on the search brains


def scored(source, kind, work, made_from=None):
    """``(metrics, correct, error)`` of a candidate's source, in the form ShinkaEvolve stores.
    ``made_from`` is the source of the program the candidate was changed from: inside a search the
    report sets the candidate beside it (the errors newly reached and no longer reached)."""
    try:
        result = evaluator.evaluate(source, kind, evaluator.SEARCH, work, timeout_s=evaluator.SEARCH_TIMEOUT_S,
                                    store=os.environ.get("CANDIDATE_REACHED"), made_from=made_from)
    except Exception:                                    # the evaluator itself, not the candidate
        error = traceback.format_exc()[-1500:]
        return {"combined_score": 0.0, "public": {}, "private": {}, "text_feedback": error}, False, error
    finally:
        shutil.rmtree(work, ignore_errors=True)          # the candidates of every program would fill the run's folder
    failed = [row["error"] for row in result["brains"].values() if "error" in row]
    ran = {brain: row for brain, row in result["brains"].items() if "error" not in row}
    # a brain's figure is its part of the score, so that the brains' figures average to combined_score: its score
    # where a rule is scored by all it returns (both kinds), with the two things that score is made of beside it,
    # the mean recall and the mean share of a brain's nodes returned; its recall with N kept where that is the score
    figure = "score" if result["whole"] else "recall"
    public = {f"{figure} of brain {brain}, percent": PERCENT * row[figure] for brain, row in ran.items()}
    if ran and result["whole"]:
        public["recall, mean of the brains, percent"] = PERCENT * sum(row["recall"] for row in ran.values()) / len(ran)
        returned = ("pairs returned, mean of the brains, for every 100 nodes of a brain" if kind == "split"
                    else "nodes returned, mean of the brains, percent of a brain's nodes")
        public[returned] = PERCENT * sum(row["listed"] / row["nodes"] for row in ran.values()) / len(ran)
    if ran:
        public["precision, mean of the brains, percent"] = PERCENT * sum(row["precision"] for row in ran.values()) / len(ran)
        public["seconds_slowest_brain"] = max(row["seconds"] for row in ran.values())
    for name, (lost, _) in result["missed"].items():
        public[f"without a candidate: {name}"] = int(lost)
    metrics = {"combined_score": 0.0 if failed else PERCENT * result["score"], "public": public, "private": {},
               "text_feedback": evaluator.report_text(result)}
    return metrics, not failed, failed[0][-1500:] if failed else ""


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--program_path", required=True, type=Path)
    parser.add_argument("--results_dir", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=evaluator.KINDS)
    options = parser.parse_args(arguments)
    options.results_dir.mkdir(parents=True, exist_ok=True)
    original = options.program_path.with_name("original.py")       # the engine leaves the parent's code beside its child
    metrics, correct, error = scored(options.program_path.read_text(), options.kind, options.results_dir / "work",
                                     original.read_text() if original.exists() else None)
    (options.results_dir / "metrics.json").write_text(json.dumps(metrics, indent=2))
    (options.results_dir / "correct.json").write_text(json.dumps({"correct": correct, "error": error}, indent=2))
    print(metrics["text_feedback"], flush=True)
    print("SEARCH_SCORE: " + (f"{metrics['combined_score'] / PERCENT:.6f}" if correct else "failed"), flush=True)


if __name__ == "__main__":
    main()
