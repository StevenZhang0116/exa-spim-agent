"""Two runs of the rule search side by side: their chosen rules on the same brains.

No rule is run. Everything is counted from what ``choose_and_test.py`` left in the two runs'
folders (the chosen rule's stored output per brain, in the rule's own order) and from the declared
rule's stored candidates, with the evaluator's own functions. For every group of brains both runs
have:

* recall with N candidates kept (N is what the declared rule produces on a brain) and with the
  whole output, per brain, and the seconds each rule took (with a note when the two runs had a
  different number of solutions evaluated at a time, ``choose_and_test.py --jobs``);
* the difference of mean recall between the two runs, with the 2.5 and 97.5 percentiles when the
  ground-truth neurons of each brain are resampled. The draws are those of
  ``choose_and_test.difference``, so each run's difference to the declared rule must come out as
  in its summary, which is checked;
* the errors left without a candidate by class, with N and by the whole output: the second is
  what a rule never generates, the rest of the first is generated and placed after N;
* what the two kept lists share: candidates kept by both, errors reached by both or by one, and
  the union of the two lists beside each rule alone with as many candidates as the union holds.

On the brains that choose and on the test brain this describes two finished runs. Choosing
between runs by it would make those brains part of a search.

The runs are those whose rule was chosen with N kept or at shares of N. A merge run since
2026-12-03 (and a split run since 2026-12-08, of which there is none yet) is chosen by all its
rule returns (``rule_evaluator.PRICE``), its summary counts the whole list, and the script stops
for one: that comparison is not made yet.

Run on a compute node in panda, from the repository root (prints Markdown):

    python candidate/discovery/compare_runs.py split_trial01 split_trial02
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import DRAWS, GROUP_WORDS, WHOLE, WORK, score_of  # noqa: E402

SAME = 1e-9                 # a difference to the declared rule computed here and the one in a run's summary


def compare(first, second):
    """What the docstring of the module lists, as ``{"kind", "runs", "words", "groups": {group: ...}}``."""
    names = (first, second)
    runs = {name: evaluator.RESULTS / "runs" / name for name in names}
    capsule_version.use_of_runs(runs.values())           # the packs of the version both were searched with; two versions: stops
    summaries = {name: json.loads((run / "summary.json").read_text()) for name, run in runs.items()}
    kind = summaries[first]["kind"]
    if summaries[second]["kind"] != kind:
        sys.exit("the two runs are not of one kind")
    for name, summary in summaries.items():              # a summary's counts are then those of a whole list, not of its first N
        if score_of(summary)[0] in WHOLE:
            sys.exit(f"{name} was chosen by the recall of all a rule returns less the price of their number (merge since "
                     "2026-12-03): the comparison here is of rules with N candidates kept and is not made for such a run yet")
    lines = ("declared", *names)
    chosen = {name: {row["brain"]: row for row in summary["rows"] if row["line"] == "chosen"} for name, summary in summaries.items()}
    out = {"kind": kind, "runs": list(names), "groups": {},
           "words": {name: f"{summary['engine_words']}, {summary['chosen_place']}" for name, summary in summaries.items()},
           # solutions evaluated at a time when the run's rule was chosen (one, before a summary said so)
           "jobs": {name: int(summary.get("jobs", 1)) for name, summary in summaries.items()}}
    for group, brains in evaluator.GROUPS.items():
        if any(group not in summary for summary in summaries.values()):
            continue
        rows, tables, reached = [], [], np.zeros(4, dtype=int)    # reached by both, the first only, the second only, neither
        classes = {(cut, line): {} for cut in ("N", "whole") for line in lines}
        for brain in brains:
            folder = evaluator.brain_folder(brain)
            truth = evaluator.load_truth(folder, kind)
            arrays = {"segment": np.load(folder / "graph" / "segment.npy")}
            paths = {"declared": folder / "truth" / f"declared_{kind}.npy",
                     **{name: run / WORK[group].format(step=summaries[name]["chosen_step"]) / brain / "candidates.npy"
                        for name, run in runs.items()}}
            rank, size, kept = {}, {}, {}
            for line, path in paths.items():
                raw = evaluator.stored_list(brain, path)
                rank[line], size[line] = evaluator.first_reach(kind, raw, folder, truth, arrays)
                mine = evaluator.kept_candidates(kind, raw, arrays["segment"], truth.kept)
                kept[line] = set(map(tuple, mine.reshape(len(mine), -1).tolist()))
            with_n = {line: values <= truth.kept for line, values in rank.items()}
            whole = {line: np.isfinite(values) for line, values in rank.items()}
            for name in names:
                if int(with_n[name].sum()) != chosen[name][brain]["reached"]:
                    sys.exit(f"{brain}: the stored output of {name} does not reach what its summary says")
            union, either = len(kept[first] | kept[second]), with_n[first] | with_n[second]
            reached += [int((with_n[first] & with_n[second]).sum()), int((with_n[first] & ~with_n[second]).sum()),
                        int((~with_n[first] & with_n[second]).sum()), int((~either).sum())]
            for line in lines:
                for cut, hit in (("N", with_n[line]), ("whole", whole[line])):
                    for label, (lost, total) in evaluator.missed_by_class(kind, truth, hit).items():
                        before = classes[(cut, line)].get(label, (0, 0))
                        classes[(cut, line)][label] = (before[0] + lost, before[1] + total)
            neurons, index = np.unique(truth.errors["neuron"].to_numpy(), return_inverse=True)
            tables.append(np.stack([np.bincount(index, minlength=len(neurons)).astype(float)]
                                   + [np.bincount(index, weights=with_n[line].astype(float), minlength=len(neurons)) for line in lines]))
            rows.append({"brain": brain, "errors": len(truth.errors), "kept": int(truth.kept),
                         "recall": {line: float(with_n[line].mean()) for line in lines},
                         "whole": {name: float(whole[name].mean()) for name in names},
                         "size": {name: size[name] / truth.kept for name in names},
                         "seconds": {name: chosen[name][brain]["seconds"] for name in names},
                         "kept_by_both": len(kept[first] & kept[second]), "union": union, "union_recall": float(either.mean()),
                         "alone": {name: float((rank[name] <= union).mean()) for name in names}})

        rng = np.random.default_rng(0)                   # the draws of choose_and_test.difference
        draws = [[rng.integers(0, table.shape[1], table.shape[1]) for table in tables] for _ in range(DRAWS)]

        def difference(low, high):
            """Mean recall of line ``high`` minus that of line ``low``, with the interval over the draws."""
            def mean(pick):
                return float(np.mean([(table[1 + high, cells].sum() - table[1 + low, cells].sum()) / table[0, cells].sum()
                                      for table, cells in zip(tables, pick)]))
            values = [mean(pick) for pick in draws]
            return {"difference": mean([np.arange(table.shape[1]) for table in tables]),
                    "low": float(np.percentile(values, 2.5)), "high": float(np.percentile(values, 97.5))}

        for place, name in enumerate(names, start=1):
            mine = difference(0, place)
            if any(abs(mine[key] - summaries[name][group][key]) > SAME for key in mine):
                sys.exit(f"{group}: the difference of {name} to the declared rule is not that of its summary")
        out["groups"][group] = {"rows": rows, "neurons": int(sum(table.shape[1] for table in tables)),
                                "second_minus_first": difference(1, 2), "reached": [int(value) for value in reached],
                                "classes": {f"{cut} {line}": counts for (cut, line), counts in classes.items()}}
    return out


def markdown(result):
    first, second = result["runs"]
    lines, groups = ("declared", first, second), result["groups"]

    def mean(group, pick):
        return float(np.mean([pick(row) for row in groups[group]["rows"]]))

    text = [f"# {second} beside {first}: the two chosen {result['kind']} rules on the same brains", "",
            "Counted from the stored outputs of the two chosen rules; no rule was run. N is the number of candidates the "
            "declared rule produces on a brain.", "", *(f"* {name}: {result['words'][name]}" for name in (first, second)), "",
            "| Recall with N candidates, mean of the brains | " + " | ".join(GROUP_WORDS[group] for group in groups) + " |",
            "|---|" + "---|" * len(groups)]
    for line in lines:
        text.append(f"| {line} | " + " | ".join(f"{mean(group, lambda row: row['recall'][line]):.4f}" for group in groups) + " |")
    text.append(f"| {second} minus {first} | " + " | ".join(
        f"{part['second_minus_first']['difference']:+.4f} ({part['second_minus_first']['low']:+.4f} to "
        f"{part['second_minus_first']['high']:+.4f}, {part['neurons']} neurons)" for part in groups.values()) + " |")
    text += ["", f"| Brain | group | errors | N | declared | {first} | {second} | {second} minus {first} | whole output, {first} "
             f"(times N) | whole output, {second} (times N) | seconds, {first} | seconds, {second} | kept by both, of N |",
             "|---|" + "---|" * 12]
    for group, part in groups.items():
        for row in part["rows"]:
            text.append(f"| {row['brain']} | {group} | {row['errors']:,} | {row['kept']:,} | "
                        + " | ".join(f"{row['recall'][line]:.4f}" for line in lines)
                        + f" | {row['recall'][second] - row['recall'][first]:+.4f} | "
                        + " | ".join(f"{row['whole'][name]:.4f} ({row['size'][name]:.2f})" for name in (first, second)) + " | "
                        + " | ".join(f"{row['seconds'][name]:.0f}" for name in (first, second))
                        + f" | {row['kept_by_both'] / row['kept']:.1%} |")
    if len(set(result["jobs"].values())) > 1:
        text += ["", "The seconds of the two runs were not measured under one load on the search brains and on the brains that "
                 f"choose: {first} had {result['jobs'][first]} of its solutions evaluated at a time and {second} "
                 f"{result['jobs'][second]} (a solution is a process per brain). On the test brain every run makes one "
                 "evaluation at a time."]
    text += ["", "Errors left without a candidate: with N candidates kept, and by the whole output (never generated). The "
             "difference of the two is generated and placed after N.", "",
             f"| Group | class | errors | declared, N | {first}, N | {second}, N | {first}, whole output | {second}, whole output |",
             "|---|" + "---|" * 7]
    for group, part in groups.items():
        counts = part["classes"]
        labels = list(counts["N declared"])
        for label in [*labels, None]:
            def cell(key):
                return f"{sum(counts[key][one][0] for one in ([label] if label else labels)):,}"
            total = sum(counts["N declared"][one][1] for one in ([label] if label else labels))
            text.append(f"| {GROUP_WORDS[group]} | {label or 'all'} | {total:,} | " + " | ".join(
                cell(key) for key in ("N declared", f"N {first}", f"N {second}", f"whole {first}", f"whole {second}")) + " |")
    text += ["", f"| Group | errors reached by both, N | by {first} only | by {second} only | by neither | candidates kept by both, of N "
             f"| union of the two kept lists, times N | recall of the union | {first} alone with as many | {second} alone with as many |",
             "|---|" + "---|" * 9]
    for group, part in groups.items():
        kept = sum(row["kept"] for row in part["rows"])
        text.append(f"| {GROUP_WORDS[group]} | " + " | ".join(f"{value:,}" for value in part["reached"])
                    + f" | {sum(row['kept_by_both'] for row in part['rows']) / kept:.1%} | "
                    + f"{sum(row['union'] for row in part['rows']) / kept:.2f} | {mean(group, lambda row: row['union_recall']):.4f} | "
                    + " | ".join(f"{mean(group, lambda row: row['alone'][name]):.4f}" for name in (first, second)) + " |")
    text += ["", "Recall in the last three columns is the mean of the brains; every brain keeps as many candidates of a rule "
             "alone as the union of the two kept lists holds on it."]
    return "\n".join(text) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("first", help="a run's folder under results/runs")
    parser.add_argument("second", help="the run set beside it")
    options = parser.parse_args()
    print(markdown(compare(options.first, options.second)))


if __name__ == "__main__":
    main()
