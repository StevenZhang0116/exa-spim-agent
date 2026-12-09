"""Several found rules of one kind made one: the candidates at least m of them return.

Rules found by searches made apart return mostly the same right candidates and different wrong ones
(README, "The pairs two split rules both return"), so the candidates several of them return are a
shorter list that reaches nearly as much. This script takes the chosen rules of several runs of one
kind and keeps a candidate when at least ``m`` of them return it. A candidate is what the evaluator
counts: a pair of segments for split, a node for merge.

    python candidate/discovery/combine_runs.py --kind split                  # every run of the kind that can take part
    python candidate/discovery/combine_runs.py --kind split --trials 7 9     # the runs of these numbers
    python candidate/discovery/combine_runs.py --kind split --least 3        # m by hand
    python candidate/discovery/combine_runs.py --kind split --verify         # run the rule file written, on the search brains
    python candidate/discovery/combine_runs.py --kind split --choice         # on the brains that choose, once

A run can take part when it found a rule, was searched and chosen with the evaluator's present score
of its kind, and still holds its chosen rule and that rule's candidates. Without ``--trials`` every
such run of the kind takes part; with it, the runs named, and a named run that cannot take part
stops the script.

What is counted, with no rule run: the candidates each chosen rule left on the search brains
(``results/runs/<run>/rescored/step_<n>/``). For every m from 1 to the number of rules the script
scores the candidates at least m rules return, as the evaluator scores a rule (the recall of all of
them less the price of their number), and prints them beside each rule by itself. ``m`` is the one
that scores highest on the search brains, the larger of two that score alike, unless ``--least``
gives it. A combination that scores above each of its rules there is then written as a rule file
like any other, ``results/combined/<kind>_<numbers>_m<m>.py``: its ``propose`` runs every chosen
rule, each unchanged in a namespace of its own, and keeps the candidates by the function ``votes``
of this script, whose source is written into the file. Beside it, ``<the same name>.search.json``
holds the table and the combination's score less each rule's, with the interval of that difference
when each brain's neurons are resampled. A combination that does not score above each of its rules
is printed and nothing is written.

``--verify`` runs the written file through the evaluator on the search brains, in closed processes,
and stops unless it returns on every brain the rows counted from the stored candidates.

``--choice`` counts the same combination, that m and no other, from the candidates the chosen
rules left on the brains that choose (``.../choice/step_<n>/``), writes
``<the same name>.choice.json`` and adds a line to ``results/hidden_use.log``. It is made once for a
combination: when the file exists it is printed and nothing is counted or logged. The brains that
choose do not choose m, and the test brain is not read by this script.

Run it with the engines' environment and ``-I -B``; it changes nothing in a run's folder.
"""
import argparse
import ast
import inspect
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import DRAWS, SAME, WORK, note_use, score_of, searched_with  # noqa: E402
from reference_lines import line_score  # noqa: E402

COMBINED = evaluator.RESULTS / "combined"
GROUP_WORDS = {"search": "search brains", "choice": "brains that choose"}
UNIT = {"split": "pairs for every 100 nodes", "merge": "% of the nodes"}
WHAT = {"split": "pairs of segments", "merge": "nodes"}


def votes(kind, lists, segment):
    """``(rows, count)``: every candidate any of ``lists`` returns, once, and how many of the lists
    return it. ``lists`` are the outputs of rules on one brain and ``segment`` the segment of each of
    its nodes. A candidate is a node of a segment (merge) or a pair of two different segments
    (split), as the evaluator counts them; ``rows`` holds each as the row of the first list that
    returns it, the lists in turn and each in its own order."""
    keys, rows = [], []
    for found in lists:
        found = np.asarray(found, dtype=np.int64)
        if kind == "merge":
            found = found.reshape(-1)
            found = found[segment[found] > 0]
            key = found.reshape(-1, 1)
        else:
            found = found.reshape(-1, 2)
            a, b = segment[found[:, 0]], segment[found[:, 1]]
            valid = (a > 0) & (b > 0) & (a != b)
            found, key = found[valid], np.stack([np.minimum(a, b)[valid], np.maximum(a, b)[valid]], axis=1)
        _, first = np.unique(key, axis=0, return_index=True)        # a list counts a candidate once
        first = np.sort(first)
        keys.append(key[first])
        rows.append(found[first])
    rows = np.concatenate(rows)
    if not len(rows):
        return rows, np.zeros(0, dtype=np.int64)
    _, where, count = np.unique(np.concatenate(keys), axis=0, return_inverse=True, return_counts=True)
    _, first = np.unique(where.reshape(-1), return_index=True)
    order = np.argsort(first)
    return rows[first[order]], count[order]


RULE_FILE = '''"""The {what} at least {least} of {many} found {kind} rules return.

Made by candidate/discovery/combine_runs.py from the chosen rules of
{runs} (``results/runs/<run>/chosen_rule.py``, each unchanged and
run in a namespace of its own, as the evaluator runs a rule): a candidate is returned when at least
{least} of the {many} rules return it, as the row of the first rule that returns it.
"""
import gc

import numpy as np

KIND = {kind!r}
LEAST = {least}
RULES = {{
{rules}}}


{votes}

def propose(graph):   # noqa: E302 (the line above is the end of votes, written in by combine_runs.py)
    lists = []
    for name, source in RULES.items():
        namespace = {{"__name__": "candidate_rule"}}
        exec(compile(source, name + ".py", "exec"), namespace)
        lists.append(np.asarray(namespace["propose"](type(graph)(**vars(graph)))))
        del namespace
        gc.collect()
    rows, count = votes(KIND, lists, graph.segment)
    return rows[count >= LEAST]
'''


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=evaluator.KINDS)
    parser.add_argument("--trials", type=int, nargs="+", help="the numbers of the runs that take part (7 for <kind>_trial07); "
                        "without it, every run of the kind that can")
    parser.add_argument("--least", type=int, help="m, the number of rules that must return a candidate; without it, the m that "
                        "scores highest on the search brains")
    parser.add_argument("--verify", action="store_true", help="run the rule file written on the search brains and stop unless "
                        "it returns the rows counted from the stored candidates")
    parser.add_argument("--choice", action="store_true", help="count the combination on the brains that choose, once (a use of "
                        "the hidden brains, logged)")
    parser.add_argument("--note", default="", help="words added to the line of results/hidden_use.log (with --choice)")
    return parser.parse_args()


def why_not(run, kind):
    """Why a run cannot take part, or None when it can."""
    path = run / "summary.json"
    if not path.exists():
        return "has no summary: no choice was made"
    summary, now = json.loads(path.read_text()), score_of(evaluator.score_entry(kind))
    if searched_with(run) != now or score_of(summary) != now:
        return f"was searched or chosen with another score than the present {kind} score"
    if not summary.get("found"):
        return "found no rule"
    step = summary["chosen_step"]
    if not (run / "chosen_rule.py").exists():
        return "holds no chosen_rule.py"
    for group, brains in (("search", evaluator.SEARCH), ("choice", evaluator.CHOICE)):
        if not all((run / WORK[group].format(step=step) / brain / "candidates.npy").exists() for brain in brains):
            return f"does not hold its chosen rule's candidates on the {GROUP_WORDS[group]}"
    return None


def runs_of(kind, trials):
    """``{number: (run folder, chosen step)}`` of the runs that take part, in the order of their numbers."""
    named = {int(match.group(1)): folder for folder in sorted((evaluator.RESULTS / "runs").iterdir())
             if folder.is_dir() and (match := re.fullmatch(rf"{kind}_trial(\d+)", folder.name))}
    taken = {}
    for number in sorted(set(trials) if trials else named):
        if number not in named:
            sys.exit(f"there is no run {kind}_trial{number:02d} in {evaluator.RESULTS / 'runs'}")
        reason = why_not(named[number], kind)
        if reason and trials:
            sys.exit(f"{named[number].name} cannot take part: it {reason}")
        if reason:
            print(f"not taking part: {named[number].name} {reason}")
            continue
        taken[number] = (named[number], int(json.loads((named[number] / "summary.json").read_text())["chosen_step"]))
    if len(taken) < 2:
        sys.exit(f"{len(taken)} run of kind {kind} can take part; a combination needs two")
    return taken


def scored(kind, brain, raw, truth, segment):
    """A list of rows on a brain as the evaluator scores a rule's output: its recall, its number beside
    the brain's nodes, what the number costs, the score and the errors reached."""
    folder, arrays = evaluator.brain_folder(brain), {"segment": segment}
    counts, reached, kept = evaluator.score(kind, raw, folder, truth, arrays, True)
    places = evaluator.along_list(kind, raw, folder, truth, reached, arrays, True)[0]
    nodes = truth.meta["graph"]["nodes"]
    return {"recall": counts["recall"], "count": int(len(kept)), "share": 100.0 * len(kept) / nodes,
            "paid": evaluator.paid(kind, len(kept), nodes), "score": evaluator.brain_score(kind, places), "reached": reached}


def mean_of(rows, brains):
    return {key: float(np.mean([rows[brain][key] for brain in brains])) for key in ("recall", "share", "score")}


def count_group(kind, group, taken, only=None):
    """Every rule by itself and the candidates at least m of the rules return, for every m (for the m
    ``only`` alone when it is given: the brains that choose are not shown another), on the brains of
    a group, from the candidates the chosen rules left there. ``(members, by_m, neurons, rows)``:
    ``{run: {brain: scored}}``, ``{m: {brain: scored}}``, each brain's ``(the neuron of each error,
    the number of neurons)`` and ``{m: {brain: the rows kept}}``."""
    brains = evaluator.GROUPS[group]
    by_m = {m: {} for m in ([only] if only else range(1, len(taken) + 1))}
    members, neurons, rows = {run.name: {} for run, _ in taken.values()}, {}, {}
    for brain in brains:
        folder = evaluator.brain_folder(brain)
        truth, segment = evaluator.load_truth(folder, kind), np.load(folder / "graph" / "segment.npy")
        names, index = np.unique(truth.errors["neuron"].to_numpy(), return_inverse=True)
        neurons[brain] = (index, len(names))
        lists = []
        for run, step in taken.values():
            lists.append(np.load(run / WORK[group].format(step=step) / brain / "candidates.npy"))
            members[run.name][brain] = scored(kind, brain, lists[-1], truth, segment)
        kept, count = votes(kind, lists, segment)
        for m in by_m:
            by_m[m][brain] = scored(kind, brain, kept[count >= m], truth, segment)
            rows.setdefault(m, {})[brain] = kept[count >= m]
    for run, _ in taken.values():
        recorded = json.loads((run / "summary.json").read_text())[group]["score"]
        if abs(mean_of(members[run.name], brains)["score"] - recorded) > SAME:
            sys.exit(f"the stored candidates of {run.name} on the {GROUP_WORDS[group]} do not give its recorded score {recorded:.6f}")
    return members, by_m, neurons, rows


def less(brains, mine, other, neurons):
    """The score of one list less that of another, mean of the brains, with the 2.5 and 97.5
    percentiles of the difference when each brain's ground-truth neurons are resampled (as
    ``choose_and_test.difference`` resamples; what a list's number costs does not move)."""
    rng, tables = np.random.default_rng(0), []
    for brain in brains:
        index, many = neurons[brain]
        tables.append(np.stack([np.bincount(index, minlength=many), np.bincount(index, weights=mine[brain]["reached"], minlength=many),
                                np.bincount(index, weights=other[brain]["reached"], minlength=many)]))
    paid = float(np.mean([mine[brain]["paid"] - other[brain]["paid"] for brain in brains]))

    def mean_difference(pick):
        return float(np.mean([(table[1, at].sum() - table[2, at].sum()) / table[0, at].sum() for table, at in zip(tables, pick)])) - paid
    observed = mean_difference([np.arange(table.shape[1]) for table in tables])
    draws = [mean_difference([rng.integers(0, table.shape[1], table.shape[1]) for table in tables]) for _ in range(DRAWS)]
    return {"difference": observed, "low": float(np.percentile(draws, 2.5)), "high": float(np.percentile(draws, 97.5))}


def without_masks(rows, brains):
    return {"mean": mean_of(rows, brains), "brains": {brain: {key: value for key, value in rows[brain].items() if key != "reached"}
                                                      for brain in brains}}


def record_of(kind, group, taken, least, how, members, by_m, neurons):
    """What is written for a group of brains: the table, and the combination of ``least`` beside every rule."""
    brains = evaluator.GROUPS[group]
    declared = line_score(kind, "declared", brains)
    return {"kind": kind, "group": GROUP_WORDS[group], "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "runs": [{"run": run.name, "step": step} for run, step in taken.values()], "least": least, "least_from": how,
            "declared": {"score": declared[0], "recall": declared[1]},
            "rules": {name: without_masks(rows, brains) for name, rows in members.items()},
            "at_least": {str(m): without_masks(rows, brains) for m, rows in by_m.items()},
            "less_each_rule": {name: less(brains, by_m[least], rows, neurons) for name, rows in members.items()}}


def say(record, kind):
    many = len(record["runs"])
    print(f"\n{record['group']}: recall, {UNIT[kind]}, score (mean of the brains), then the score of each brain")

    def line(name, entry, mark=""):
        mean = entry["mean"]
        print(f"  {name:22s} {mean['recall']:.4f}  {mean['share']:5.2f}  {mean['score']:.6f}   "
              + "  ".join(f"{row['score']:.4f}" for row in entry["brains"].values()) + mark)
    print(f"  {'the declared rule':22s} {record['declared']['recall']:.4f}         {record['declared']['score']:.6f}")
    for name, entry in record["rules"].items():
        line(name, entry)
    for m, entry in record["at_least"].items():
        line(f"at least {m} of {many}", entry, f"   <- m ({record['least_from']})" if int(m) == record["least"] else "")
    print(f"  the {WHAT[kind]} at least {record['least']} of the {many} rules return, less each rule (score; 95% interval over "
          "resampled neurons):")
    for name, row in record["less_each_rule"].items():
        print(f"    {name}: {row['difference']:+.4f} ({row['low']:+.4f} to {row['high']:+.4f})")


def rule_file(kind, taken, least):
    """The combination as the source of a rule: the chosen rules, unchanged, and ``votes``."""
    sources = {run.name: (run / "chosen_rule.py").read_text() for run, _ in taken.values()}

    def quoted(source):                                  # readable where a raw string can hold the source as it is
        return f"r'''{source}'''" if "'''" not in source and not source.endswith(("\\", "'")) and "\r" not in source else repr(source)
    text = RULE_FILE.format(what=WHAT[kind], least=least, many=len(taken), kind=kind,
                            runs=", ".join(sources), votes=inspect.getsource(votes),
                            rules="".join(f"    {name!r}: {quoted(source)},\n" for name, source in sources.items()))
    held = next(node.value for node in ast.parse(text).body if isinstance(node, ast.Assign) and node.targets[0].id == "RULES")
    if ast.literal_eval(held) != sources:
        sys.exit("the rule file written would not hold the chosen rules unchanged")
    return text


def verify(kind, name, text, rows):
    """Run the rule file on the search brains and stop unless it returns the rows counted from the stored candidates."""
    work = evaluator.RESULTS / "work" / f"{name}_{kind}_verify"
    result = evaluator.evaluate(text, kind, evaluator.SEARCH, work)
    if result["score"] is None:
        sys.exit(f"the rule file failed on a search brain\n{evaluator.report_text(result)}")
    for brain in evaluator.SEARCH:
        returned = np.load(work / brain / "candidates.npy")
        if returned.shape != rows[brain].shape or not np.array_equal(returned, rows[brain]):
            sys.exit(f"brain {brain}: the rule file returns {len(returned):,} rows that are not the {len(rows[brain]):,} counted "
                     f"from the stored candidates (kept in {work})")
    seconds = ", ".join(f"{result['brains'][brain]['seconds']:.0f}" for brain in evaluator.SEARCH)
    shutil.rmtree(work)
    print(f"\nverified: on every search brain the rule file returns the rows counted from the stored candidates; "
          f"score {result['score']:.6f}; {seconds} s by brain")


def main():
    options = parse_args()
    kind = options.kind
    taken = runs_of(kind, options.trials)
    print(f"{kind}: {len(taken)} runs take part: " + ", ".join(f"{run.name} (step {step})" for run, step in taken.values()))
    members, by_m, neurons, rows = count_group(kind, "search", taken)
    if options.least is not None and not 1 <= options.least <= len(taken):
        sys.exit(f"--least must be from 1 to {len(taken)}")
    means = {m: mean_of(by_m[m], evaluator.SEARCH)["score"] for m in by_m}
    least = options.least or max(means, key=lambda m: (round(means[m], 9), m))
    how = "given" if options.least else "the highest score on the search brains"
    record = record_of(kind, "search", taken, least, how, members, by_m, neurons)
    say(record, kind)
    name = f"{kind}_{'_'.join(f'{number:02d}' for number in taken)}_m{least}"
    best = max(record["rules"], key=lambda rule: record["rules"][rule]["mean"]["score"])
    if means[least] <= record["rules"][best]["mean"]["score"] + SAME:
        nothing = (f"nothing is written: on the search brains the {WHAT[kind]} at least {least} of the rules return score "
                   f"{means[least]:.6f}, which is not above {best} by itself ({record['rules'][best]['mean']['score']:.6f})")
        if options.verify or options.choice:
            sys.exit(nothing)
        print("\n" + nothing)
        return
    COMBINED.mkdir(parents=True, exist_ok=True)
    text = rule_file(kind, taken, least)
    (COMBINED / f"{name}.py").write_text(text)
    (COMBINED / f"{name}.search.json").write_text(json.dumps(record, indent=2))
    print(f"\nwritten: {COMBINED / f'{name}.py'} and {name}.search.json")
    if options.verify:
        verify(kind, name, text, rows[least])
    if options.choice:
        path = COMBINED / f"{name}.choice.json"
        if path.exists():
            print(f"\n{path.name} exists: this combination was counted on the brains that choose on "
                  f"{json.loads(path.read_text())['date']}; nothing is counted or logged again")
            say(json.loads(path.read_text()), kind)
            return
        note_use(Path(name), "combination of chosen rules counted from their stored candidates (combine_runs.py), once"
                 + (f"; {options.note}" if options.note else ""), evaluator.CHOICE,
                 [f"{step} of {run.name}" for run, step in taken.values()])
        record = record_of(kind, "choice", taken, least, how, *count_group(kind, "choice", taken, least)[:3])
        path.write_text(json.dumps(record, indent=2))
        say(record, kind)
        print(f"\nwritten: {path}")


if __name__ == "__main__":
    main()
