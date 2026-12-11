"""Several found rules of one kind made one: the candidates at least m of them return.

Rules found by searches made apart return mostly the same right candidates and different wrong ones
(README, "The pairs several split rules return"), so the candidates several of them return are a
shorter list that reaches nearly as much. This script takes the chosen rules of several runs of one
kind and keeps a candidate when at least ``m`` of them return it. A candidate is what the evaluator
counts: a pair of segments for split, a node for merge.

    python candidate/discovery/combine_runs.py --kind split                  # every run of the kind that can take part
    python candidate/discovery/combine_runs.py --kind split --trials 7 9     # the runs of these numbers
    python candidate/discovery/combine_runs.py --kind split --least 2        # m by hand: a smaller m returns more and reaches more
    python candidate/discovery/combine_runs.py --kind split --verify         # run the rule file written, on the search brains
    python candidate/discovery/combine_runs.py --kind split --choice         # on the brains that choose, once
    python candidate/discovery/combine_runs.py --kind split --test           # on the test brain, once, after --choice
    python candidate/discovery/combine_runs.py --kind split --plot           # the figure of the counts, every m counted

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
is printed and nothing is written, unless ``--least`` gave its m. The score takes the m of a short
list; an m given below it keeps more of what the rules return and reaches more errors (the
candidates at least two rules return, say), and that combination is written with what it scores.

``--verify`` runs the written file through the evaluator on the search brains, in closed processes,
and stops unless it returns on every brain the rows counted from the stored candidates.

``--choice`` counts the same combination, that m and no other, from the candidates the chosen
rules left on the brains that choose (``.../choice/step_<n>/``), writes
``<the same name>.choice.json`` and adds a line to ``results/hidden_use.log``. It is made once for a
combination: when the file exists it is printed and nothing is counted or logged. The brains that
choose do not choose m.

``--test`` does the same on the test brain, from the candidates each run's own test left there
(``.../test/chosen/``), into ``<the same name>.test.json``: once, logged, and only after the count on
the brains that choose. It says what the combination taken on the search brains does on that brain;
it is not there to choose between combinations.

``--plot`` draws ``figures_combined/<kind>_<numbers>.png`` from those files, no brain read: the
declared rule, each rule and every combination of these rules that has both counts (one row for
each m, with where the m is from) on the brains that choose and on the test brain, by recall, by
the number returned and by the score. The title of each of the two says how many errors of the kind
the capsule counts on its brains (from the brains' packs, as the declared rule's N).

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
from choose_and_test import DRAWS, SAME, WORK, note_use, score_of, searched_with, test_folder  # noqa: E402
from reference_lines import line_folder  # noqa: E402

COMBINED = evaluator.RESULTS / "combined"
FIGURES = HERE / "figures_combined"
GROUP_WORDS = {"search": "search brains", "choice": "brains that choose", "test": "test brain"}
UNIT = {"split": "pairs for every 100 nodes", "merge": "% of the nodes"}
WHAT = {"split": "pairs of segments", "merge": "nodes"}
# in the figure: a column's title, and the row of a group of brains
RETURNED = {"split": "Candidates returned (pairs)", "merge": "Candidates returned (nodes)"}
PRICED = {"split": "pair returned per 100 nodes", "merge": "1% of the nodes returned"}
ROW = {"choice": "Brains that choose: mean of {brains} ({errors} together)", "test": "Test brain: {brains} ({errors})"}
ERRORS = {"split": "split errors", "merge": "merge errors"}       # the capsule's errors of a kind, as a row's title counts them
# in the figure, under a combination's name: where its m is from (True: it was given, a record's "least_from")
HOW_M = {True: "m given by hand", False: "m chosen on search brains"}
CHOOSES = "m is chosen on the search brains\nor given, not on the brains shown here"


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
                        "scores highest on the search brains. A combination with a given m is written whatever it scores")
    parser.add_argument("--verify", action="store_true", help="run the rule file written on the search brains and stop unless "
                        "it returns the rows counted from the stored candidates")
    parser.add_argument("--choice", action="store_true", help="count the combination on the brains that choose, once (a use of "
                        "the hidden brains, logged)")
    parser.add_argument("--test", action="store_true", help="count the combination on the test brain, once, after --choice (a use "
                        "of the test brain, logged)")
    parser.add_argument("--note", default="", help="words added to the line of results/hidden_use.log (with --choice or --test)")
    parser.add_argument("--plot", action="store_true", help="draw figures_combined/<kind>_<trial numbers>.png from the counts on "
                        "the brains that choose and on the test brain, a row for every m counted (no brain is read)")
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
    a group, from the candidates the chosen rules left there. ``(members, by_m, neurons, rows,
    declared)``: ``{run: {brain: scored}}``, ``{m: {brain: scored}}``, each brain's ``(the neuron of
    each error, the number of neurons)``, ``{m: {brain: the rows kept}}`` and the declared rule's mean
    recall, number and score, from its stored candidates (the reference line's; on the test brain
    those the first run's test left, every test having run the one file there)."""
    brains = evaluator.GROUPS[group]
    by_m = {m: {} for m in ([only] if only else range(1, len(taken) + 1))}
    members, neurons, rows, declared = {run.name: {} for run, _ in taken.values()}, {}, {}, {}
    lines = test_folder(next(iter(taken.values()))[0], "declared") if group == "test" else line_folder(kind, "declared")
    for brain in brains:
        folder = evaluator.brain_folder(brain)
        truth, segment = evaluator.load_truth(folder, kind), np.load(folder / "graph" / "segment.npy")
        names, index = np.unique(truth.errors["neuron"].to_numpy(), return_inverse=True)
        neurons[brain] = (index, len(names))
        declared[brain] = scored(kind, brain, np.load(lines / brain / "candidates.npy"), truth, segment)
        lists = []
        for run, step in taken.values():
            lists.append(np.load(run / WORK[group].format(step=step) / brain / "candidates.npy"))
            members[run.name][brain] = scored(kind, brain, lists[-1], truth, segment)
        kept, count = votes(kind, lists, segment)
        for m in by_m:
            by_m[m][brain] = scored(kind, brain, kept[count >= m], truth, segment)
            rows.setdefault(m, {})[brain] = kept[count >= m]
    declared = mean_of(declared, brains)
    for run, _ in taken.values():
        entry = json.loads((run / "summary.json").read_text())[group]
        if abs(mean_of(members[run.name], brains)["score"] - entry["score"]) > SAME:
            sys.exit(f"the stored candidates of {run.name} on the {GROUP_WORDS[group]} do not give its recorded score "
                     f"{entry['score']:.6f}")
        if "score_difference" not in entry:
            continue
        beside = entry["score"] - entry["score_difference"]["difference"]       # the declared rule's score, as the run recorded it
        if abs(declared["score"] - beside) > 4 * SAME:   # the difference of two numbers of six decimals
            sys.exit(f"the declared rule's stored candidates on the {GROUP_WORDS[group]} give {declared['score']:.6f}, not the "
                     f"{beside:.6f} that {run.name} recorded")
    return members, by_m, neurons, rows, declared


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


def record_of(kind, group, taken, least, how, members, by_m, neurons, declared):
    """What is written for a group of brains: the table, and the combination of ``least`` beside every rule."""
    brains = evaluator.GROUPS[group]
    return {"kind": kind, "group": GROUP_WORDS[group], "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "runs": [{"run": run.name, "step": step} for run, step in taken.values()], "least": least, "least_from": how,
            "declared": declared,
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
    declared = record["declared"]                        # a record of the script's first day holds no number for it
    print(f"  {'the declared rule':22s} {declared['recall']:.4f}  "
          + (f"{declared['share']:5.2f}" if "share" in declared else "     ") + f"  {declared['score']:.6f}")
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


def outside(kind, group, name, taken, least, how, note):
    """The combination on a group of brains outside the search, once: ``<name>.<group>.json`` and a
    line of ``results/hidden_use.log``. A count that exists is printed; nothing is counted or logged."""
    path = COMBINED / f"{name}.{group}.json"
    if path.exists():
        print(f"\n{path.name} exists: this combination was counted on the {GROUP_WORDS[group]} on "
              f"{json.loads(path.read_text())['date']}; nothing is counted or logged again")
        say(json.loads(path.read_text()), kind)
        return
    if group == "test":
        if not (COMBINED / f"{name}.choice.json").exists():
            sys.exit(f"{name} has not been counted on the brains that choose (--choice): the test brain comes after them")
        for run, _ in taken.values():
            if "test" not in json.loads((run / "summary.json").read_text()) or not all(
                    (run / WORK["test"] / brain / "candidates.npy").exists() for brain in evaluator.TEST):
                sys.exit(f"{run.name} holds no candidates of its chosen rule on the test brain: its own test was not made")
    note_use(Path(name), "combination of chosen rules counted from their stored candidates (combine_runs.py), once"
             + (f"; {note}" if note else ""), evaluator.GROUPS[group], [f"{step} of {run.name}" for run, step in taken.values()])
    members, by_m, neurons, _, declared = count_group(kind, group, taken, least)
    record = record_of(kind, group, taken, least, how, members, by_m, neurons, declared)
    path.write_text(json.dumps(record, indent=2))
    say(record, kind)
    print(f"\nwritten: {path}")


def plot(kind, stem):
    """``figures_combined/<stem>.png``: the declared rule, every rule and every combination of these
    rules that was counted on both groups (``<stem>_m<m>``, the largest m first) on the brains that
    choose and on the test brain, a row of panels each: recall, the number of candidates returned,
    the score. Drawn from the records of ``outside``; the declared rule is a dot where it lies no
    farther from the others than they lie apart, and a number at the panel's edge where it does not.
    The number of candidates is that of a row's brains together (the score prices a brain's share of
    nodes, which the records hold too), on a scale of the row's own; the declared rule's is N, from
    the brains' packs. A row's title names its brains and how many errors of the kind the capsule
    counts on them, from the packs too. Under a combination's name stands where its m is from, the
    score on the search brains or a hand; a note says that the brains shown choose no m."""
    counted = {}
    for path in COMBINED.glob(f"{stem}_m*.choice.json"):
        match = re.fullmatch(rf"{re.escape(stem)}_m(\d+)\.choice\.json", path.name)
        if match and (COMBINED / f"{stem}_m{match.group(1)}.test.json").exists():
            counted[int(match.group(1))] = {group: json.loads((COMBINED / f"{stem}_m{match.group(1)}.{group}.json").read_text())
                                            for group in ROW}
    if not counted:
        sys.exit(f"no combination {stem}_m<m> has been counted on the brains that choose and on the test brain (--choice, "
                 "--test): the figure shows those counts")
    several = sorted(counted, reverse=True)
    records = counted[several[0]]                        # the declared rule and the rules stand in every record alike
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter, MaxNLocator
    from plot_trial import CHOSEN, DECLARED, INK, PAPER, QUIET, short    # the folder's figures: one face, one set of colours

    def together(entry):                                 # the candidates of a record's brains, all of them together
        return float(sum(brain["count"] for brain in entry["brains"].values()))

    def declared_together(group):                        # N of the group's brains together, from their packs
        return float(sum(json.loads((evaluator.brain_folder(brain) / "truth" / "meta.json").read_text())["declared_candidates"][kind]
                         for brain in evaluator.GROUPS[group]))

    def errors_together(group):                          # the capsule's errors of the kind on the group's brains, from their packs
        return sum(json.loads((evaluator.brain_folder(brain) / "truth" / "meta.json").read_text())["declared"][kind]["errors"]
                   for brain in evaluator.GROUPS[group])

    strong, pale, _ = CHOSEN[kind]
    runs = [entry["run"] for entry in next(iter(records.values()))["runs"]]
    labels = ["declared rule", *runs, *(f"combined: ≥ {least} of {len(runs)}" for least in several)]
    hows = [HOW_M[counted[least]["choice"]["least_from"] == "given"] for least in several]
    places = [0.0, *range(1, len(runs) + 1), *(len(runs) + 1.35 + 1.3 * row for row in range(len(several)))]    # the combinations stand apart
    apart = len(runs) + 1                                # the first row of a combination
    columns = (("recall", 100.0, "Recall (%)", "{:.2f}".format), ("count", 1.0, RETURNED[kind], short),
               ("score", 100.0, "Score (%)", "{:.2f}".format))
    priced = f"recall less {100 * evaluator.PRICE[kind]:g} points for every\n{PRICED[kind]}"
    summed = "; ".join(f"{'ab'[line]}: the {len(evaluator.GROUPS[group])} brains together"
                       for line, group in enumerate(records) if len(evaluator.GROUPS[group]) > 1)
    height, between = 1.02 + 0.21 * (places[-1] + 1.4) * len(records), 0.37      # inches: the figure, and between two rows of panels
    with plt.rc_context(PAPER):
        figure, axes = plt.subplots(len(records), len(columns), figsize=(7.0, height))
        tall = (height - 1.0 - between * (len(records) - 1)) / len(records)
        figure.subplots_adjust(left=0.18, right=0.985, top=1 - 0.30 / height, bottom=0.70 / height, wspace=0.16,
                               hspace=between / tall)
        for column, (key, scale, words, form) in enumerate(columns):
            if key == "count":                                           # a number of candidates: a row's brains together
                rows = {group: [declared_together(group), *(together(record["rules"][run]) for run in runs),
                                *(together(counted[least][group]["at_least"][str(least)]) for least in several)]
                        for group, record in records.items()}
            else:
                rows = {group: ([scale * record["declared"][key] if key in record["declared"] else None]
                                + [scale * record["rules"][run]["mean"][key] for run in runs]
                                + [scale * counted[least][group]["at_least"][str(least)]["mean"][key] for least in several])
                        for group, record in records.items()}
            spans = {}
            for group in rows:                                           # the rows of a column on one scale; counts on a row's own
                among = [rows[group]] if key == "count" else list(rows.values())
                others = [value for values in among for value in values[1:]]
                low, high = min(others), max(others)
                near = [values[0] for values in among if values[0] is not None and low - (high - low) <= values[0] <= high + (high - low)]
                spans[group] = min([low, *near]), max([high, *near])
            for line, (group, values) in enumerate(rows.items()):
                ax = axes[line][column]
                low, high = spans[group]
                ax.axhspan(places[apart] - 0.5, places[-1] + 0.5, color=pale, linewidth=0, zorder=0)
                for row, (place, value, label) in enumerate(zip(places, values, labels)):
                    mine = row >= apart
                    colour = strong if mine else DECLARED if label == labels[0] else INK
                    if value is None:
                        continue
                    if not low <= value <= high:                      # the declared rule, off the panel's scale: its number at the edge
                        ax.text(0.03, place, ("← " if value < low else "→ ") + form(value), transform=ax.get_yaxis_transform(),
                                ha="left", va="center", fontsize=6.6, color=QUIET, style="italic")
                        continue
                    if not mine:                                      # a line to read a row along, not a length: the scale has no zero
                        ax.axhline(place, color="#e6e6e6", linewidth=0.5, zorder=1)
                    ax.plot(value, place, "o", color=colour, markersize=5.6 if mine else 4.4, markeredgewidth=0, zorder=3)
                    ax.annotate(form(value), (value, place), xytext=(5.5, 0), textcoords="offset points", ha="left",
                                va="center_baseline", fontsize=6.8, color=QUIET if label == labels[0] else INK,
                                fontweight="bold" if mine else "normal", zorder=2,
                                bbox=None if mine else dict(facecolor="white", edgecolor="none", pad=0.8))
                ax.set_xlim(low - 0.12 * (high - low), high + 0.44 * (high - low))
                if key == "count":
                    ax.xaxis.set_major_locator(MaxNLocator(3))
                    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: short(value)))
                elif line < len(records) - 1:                         # the scale is that of the row below
                    ax.tick_params(labelbottom=False)
                ax.set_ylim(places[-1] + 0.75, -0.65)
                ax.set_yticks(places)
                ax.set_yticklabels(labels if column == 0 else [])
                ax.tick_params(axis="y", length=0)
                ax.spines["left"].set_visible(False)
                if column == 0:
                    for label in ax.get_yticklabels()[apart:]:
                        label.set_fontweight("bold")
                    for place, how in zip(places[apart:], hows):      # under a combination's name: where its m is from
                        ax.annotate(how, (0, place), xycoords=ax.get_yaxis_transform(), xytext=(-plt.rcParams["ytick.major.pad"], -7.8),
                                    textcoords="offset points", ha="right", va="center", fontsize=6.0, style="italic",
                                    color=QUIET if how == HOW_M[True] else strong, annotation_clip=False)
                    brains = evaluator.GROUPS[group]
                    ax.text(-0.42, 1.045, "ab"[line], transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom")
                    ax.text(-0.42 + 0.075, 1.045, ROW[group].format(brains=" · ".join(brains),
                                                                    errors=f"{errors_together(group):,} {ERRORS[kind]}"),
                            transform=ax.transAxes, fontsize=8, va="bottom")
                if line == len(records) - 1:
                    ax.set_xlabel(words)
                    # what a number is, under its name; under the first, what chooses m
                    note = priced if key == "score" else summed if key == "count" else CHOOSES
                    if note:
                        ax.annotate(note, (0.5, 0), xycoords="axes fraction", xytext=(0, -31), textcoords="offset points",
                                    ha="center", va="top", fontsize=6.4, color=QUIET, style="italic", linespacing=1.3)
        FIGURES.mkdir(exist_ok=True)
        figure.savefig(FIGURES / f"{stem}.png", dpi=300, facecolor="white")
        plt.close(figure)
    print(f"\nfigure: {FIGURES / f'{stem}.png'} ({', '.join(f'{stem}_m{least}' for least in several)})")


def main():
    options = parse_args()
    kind = options.kind
    taken = runs_of(kind, options.trials)
    print(f"{kind}: {len(taken)} runs take part: " + ", ".join(f"{run.name} (step {step})" for run, step in taken.values()))
    members, by_m, neurons, rows, declared = count_group(kind, "search", taken)
    if options.least is not None and not 1 <= options.least <= len(taken):
        sys.exit(f"--least must be from 1 to {len(taken)}")
    means = {m: mean_of(by_m[m], evaluator.SEARCH)["score"] for m in by_m}
    least = options.least or max(means, key=lambda m: (round(means[m], 9), m))
    how = "given" if options.least else "the highest score on the search brains"
    record = record_of(kind, "search", taken, least, how, members, by_m, neurons, declared)
    say(record, kind)
    stem = f"{kind}_{'_'.join(f'{number:02d}' for number in taken)}"
    name = f"{stem}_m{least}"
    best = max(record["rules"], key=lambda rule: record["rules"][rule]["mean"]["score"])
    if means[least] <= record["rules"][best]["mean"]["score"] + SAME:
        below = (f"on the search brains the {WHAT[kind]} at least {least} of the rules return score {means[least]:.6f}, which is "
                 f"not above {best} by itself ({record['rules'][best]['mean']['score']:.6f})")
        if not options.least:
            if options.verify or options.choice or options.test or options.plot:
                sys.exit("nothing is written: " + below)
            print("\nnothing is written: " + below)
            return
        print(f"\n{below}; its m was given, and it is written as it is")
    COMBINED.mkdir(parents=True, exist_ok=True)
    text = rule_file(kind, taken, least)
    (COMBINED / f"{name}.py").write_text(text)
    (COMBINED / f"{name}.search.json").write_text(json.dumps(record, indent=2))
    print(f"\nwritten: {COMBINED / f'{name}.py'} and {name}.search.json")
    if options.verify:
        verify(kind, name, text, rows[least])
    for group in ("choice", "test"):
        if getattr(options, group):
            outside(kind, group, name, taken, least, how, options.note)
    if options.plot:
        plot(kind, stem)


if __name__ == "__main__":
    main()
