"""Where the two nodes of a split candidate lie, measured against the sides of the capsule's splits.

A split rule is scored on pairs of segments: a split is reached when a kept candidate pairs two of
the segments at its sides, wherever on the two fragments its two nodes are
(``rule_evaluator.score_split``). Two rules can pair the same segments at places far apart and score
the same. This script measures the places. No rule is run: it reads the stored candidates of the
declared rule and of the chosen rule of each run named, and counts with the evaluator's functions.

For every split a rule reaches with its first N candidates, and for the kept candidate that pairs two
of its sides (node ``a`` on segment A, node ``b`` on segment B):

* the distance from ``a`` to the edge of the split on A's side, and from ``b`` to the edge on B's
  side. The edge is the labeled ground-truth node next to the split in the capsule's labeled graph:
  a labeled neighbour of the unlabeled stretch, or an end of the edge between two fragments. A join
  is as good as its worse node, so the tables give the larger of the two distances;
* the distance from the middle of the two nodes to the centre of the split, the measure of
  ``candidate/README.md`` (section 4), kept beside the first for comparison.

A split with three or more segments at its sides takes, for each measure, the best of the kept
candidates that pair two of them.

The nodes at the edges are not in a brain's truth tables. ``run_capsule_original.py --split-places``
writes them (``split_sides.csv``) when the capsule is run once more on the brain's unedited graph,
into ``results/position/sides/<brain>/``; the places of that run must be those of the truth table,
neuron by neuron (the order of the neurons changes from one capsule run to the next). The table
stays outside the folder a search may read, so a search sees what it saw before.

By default the search brains. On the brains that choose and on the test brain this would describe
finished runs from their stored candidates; their edge nodes have not been written.

Written: ``results/position/audit.csv.gz`` (one row per line, brain and reached split) and
``results/position/audit.md``. Run on a compute node in panda, from the repository root:

    python candidate/discovery/position_audit.py --runs split_trial01 split_trial02
"""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import GROUP_WORDS, WORK  # noqa: E402

OUT = evaluator.RESULTS / "position"
WITHIN_UM = (20.0, 50.0)    # 20: the capsule gives a ground-truth node to a fragment within 20 um; 50: the figure of candidate/README.md
FAR_UM = 100.0
POSITION = ["x_um", "y_um", "z_um"]
ALL = "all splits reached"
EDGES = "edges between two fragments"
# the classes of rule_evaluator.missed_by_class, in its order: (name, lower, upper length of the unlabeled stretch)
STRETCHES = [(f"unlabeled stretches {low:g}-{high:g} um" if np.isfinite(high) else f"unlabeled stretches over {low:g} um", low, high)
             for low, high in zip(evaluator.LENGTH_BINS_UM[:-1], evaluator.LENGTH_BINS_UM[1:])]


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", nargs="*", default=[], help="runs of results/runs whose chosen rule is measured, beside the declared rule")
    parser.add_argument("--groups", nargs="+", choices=list(evaluator.GROUPS), default=["search"])
    return parser.parse_args()


def edge_nodes(brain, truth):
    """Per split of a brain's truth table, in the table's order, the labeled ground-truth nodes at its
    edge as ``(segments, xyz)``. The capsule loads the neurons in an order that changes from run to
    run and lists the splits of a neuron in one order, so the places of the run the nodes were kept
    in are matched to the truth table neuron by neuron; stops unless they are the same places."""
    folder = OUT / "sides" / brain
    if not (folder / "split_sides.csv").exists():
        sys.exit(f"{folder}/split_sides.csv is missing: the capsule on the brain's unedited graph with --split-places "
                 "(candidate/discovery/README.md, procedure)")
    places = pd.read_csv(folder / "split_places.csv", dtype={"neuron": str, "sides": str})
    places["segments"] = [";".join(sorted({label.split(".")[0] for label in sides.split(";") if label}, key=int))
                          for sides in places["sides"].fillna("")]
    places = places.assign(place=np.arange(len(places)), within=places.groupby("neuron").cumcount())
    mine = truth.errors.assign(row=np.arange(len(truth.errors)), within=truth.errors.groupby("neuron").cumcount())
    both, measures = places.merge(mine, on=["neuron", "within"], suffixes=("", "_truth")), POSITION + ["length_um"]
    if not (len(places) == len(mine) == len(both) and (both["kind"] == both["kind_truth"]).all()
            and (both["segments"] == both["segments_truth"].fillna("")).all()
            and np.allclose(both[measures].to_numpy(dtype=float), both[[f"{name}_truth" for name in measures]].to_numpy(dtype=float),
                            rtol=0, atol=1e-6)):
        sys.exit(f"{folder}: the places of this capsule run are not those of the truth table of {brain}")
    row_of = np.empty(len(places), dtype=np.int64)
    row_of[both["place"].to_numpy()] = both["row"].to_numpy()
    sides = pd.read_csv(folder / "split_sides.csv", dtype={"label": str})
    sides["place"] = row_of[sides["place"].to_numpy()]
    order = np.argsort(sides["place"].to_numpy(), kind="stable")
    place = sides["place"].to_numpy()[order]
    segment = np.array([int(label.split(".")[0]) for label in sides["label"].to_numpy()[order]], dtype=np.int64)
    xyz = sides[POSITION].to_numpy(dtype=float)[order]
    starts = np.searchsorted(place, np.arange(len(mine) + 1))
    return [(segment[low:high], xyz[low:high]) for low, high in zip(starts[:-1], starts[1:])]


def kept_nodes(raw, segment, kept):
    """The kept candidates of a rule's output with their nodes, in the rule's order: ``{(lower segment,
    higher segment): (node on the lower, node on the higher)}``, for the rows
    ``rule_evaluator.kept_candidates`` keeps (per pair of segments the first row, cut at ``kept``)."""
    raw = np.asarray(raw, dtype=np.int64)
    a, b = segment[raw[:, 0]], segment[raw[:, 1]]
    valid = np.flatnonzero((a > 0) & (b > 0) & (a != b))
    _, first = np.unique(np.stack([np.minimum(a, b)[valid], np.maximum(a, b)[valid]], axis=1), axis=0, return_index=True)
    rows = valid[np.sort(first)][:kept]
    swap = a[rows] > b[rows]
    low, high = np.where(swap, raw[rows, 1], raw[rows, 0]), np.where(swap, raw[rows, 0], raw[rows, 1])
    pairs = np.stack([segment[low], segment[high]], axis=1)
    if not np.array_equal(pairs, evaluator.kept_candidates("split", raw, segment, kept)):
        sys.exit("the rows kept here are not those the evaluator keeps")
    return {(int(s), int(t)): (int(i), int(j)) for (s, t), i, j in zip(pairs.tolist(), low.tolist(), high.tolist())}


def class_of(truth):
    """The class of each split, with the names and the bins of ``rule_evaluator.missed_by_class``."""
    errors = truth.errors
    name_of = np.full(len(errors), "", dtype=object)
    name_of[(errors["kind"] == "edge").to_numpy()] = EDGES
    stretch, length = (errors["kind"] == "stretch").to_numpy(), errors["length_um"].to_numpy(dtype=float)
    for name, low, high in STRETCHES:
        above = length >= low if low == 0 else length > low
        name_of[stretch & above & (length <= high)] = name
    counted = evaluator.missed_by_class("split", truth, np.ones(len(errors), dtype=bool))
    if (name_of == "").any() or any(int((name_of == name).sum()) != total for name, (_, total) in counted.items()):
        sys.exit("the classes here are not those of rule_evaluator.missed_by_class")
    return name_of


def audit(raw, truth, segment, xyz, edges):
    """One row per split a rule reaches with N candidates kept: the distance of the worse and of the
    better node to its side of the split, the distance between the two nodes, and the distance from
    their middle to the split's centre (um)."""
    nodes = kept_nodes(raw, segment, truth.kept)
    centre = truth.errors[POSITION].to_numpy(dtype=float)
    rows = []
    for index, names in enumerate(truth.errors["segments"].fillna("")):
        best, middle = None, np.inf
        edge_segment, edge_xyz = edges[index]
        for pair in combinations(sorted(int(name) for name in names.split(";") if name), 2):
            if pair not in nodes:
                continue
            mine, to_edge = [xyz[node] for node in nodes[pair]], []
            for side, position in zip(pair, mine):
                theirs = edge_xyz[edge_segment == side]
                if not len(theirs):
                    sys.exit(f"split {index}: no node at its edge is labeled by segment {side}")
                to_edge.append(float(np.linalg.norm(theirs - position, axis=1).min()))
            found = (max(to_edge), min(to_edge), float(np.linalg.norm(mine[0] - mine[1])))
            best = found if best is None or found < best else best
            middle = min(middle, float(np.linalg.norm((mine[0] + mine[1]) / 2 - centre[index])))
        if best is not None:
            rows.append((index, *best, middle))
    return pd.DataFrame(rows, columns=["place", "worse_um", "better_um", "gap_um", "middle_um"])


def measured(options):
    """The rows of every line, group and brain asked for, after the checks against the evaluator."""
    lines = {"declared": None}
    for name in options.runs:
        run = evaluator.RESULTS / "runs" / name
        summary = json.loads((run / "summary.json").read_text())
        if summary["kind"] != "split":
            sys.exit(f"{name} is not a split run")
        lines[name] = (run, summary)
    tables = []
    for group in options.groups:
        for brain in evaluator.GROUPS[group]:
            folder = evaluator.brain_folder(brain)
            truth = evaluator.load_truth(folder, "split")
            segment = np.load(folder / "graph" / "segment.npy")
            xyz = np.load(folder / "graph" / "xyz.npy").astype(np.float64)
            edges, klass = edge_nodes(brain, truth), class_of(truth)
            length = truth.errors["length_um"].to_numpy(dtype=float)
            for line, source in lines.items():
                if source is None:
                    path = folder / "truth" / "declared_split.npy"
                elif group not in source[1]:
                    sys.exit(f"{line} has no result on the {GROUP_WORDS[group]}")
                else:
                    path = source[0] / WORK[group].format(step=source[1]["chosen_step"]) / brain / "candidates.npy"
                raw = np.load(path)
                table = audit(raw, truth, segment, xyz, edges)
                _, reached, _ = evaluator.score("split", raw, folder, truth, {"segment": segment})
                if not np.array_equal(np.flatnonzero(reached), table["place"].to_numpy()):
                    sys.exit(f"{brain}, {line}: the splits reached here are not those the evaluator reaches")
                place = table["place"].to_numpy()
                tables.append(table.assign(line=line, group=group, brain=brain, klass=klass[place], length_um=length[place]))
                print(f"{brain}, {line}: {len(table):,} of {len(truth.errors):,} splits reached, as the evaluator counts", flush=True)
    return pd.concat(tables, ignore_index=True)


def markdown(table):
    lines = list(dict.fromkeys(table["line"]))
    classes, longest = [EDGES, *(name for name, _, _ in STRETCHES)], STRETCHES[-1][0]
    text = ["# Where the two nodes of a split candidate lie", "",
            "Per split a rule reaches with N candidates kept: the distance from each node of the reaching candidate to its "
            "side of the split (the labeled ground-truth node at the split's edge on that node's segment). A join is as good "
            "as its worse node, so the columns give the larger of the two distances. The last column is the measure of "
            "`candidate/README.md`: the middle of the two nodes against the centre of the split.", ""]
    for group in dict.fromkeys(table["group"]):
        part = table[table["group"] == group]
        text += [f"## {GROUP_WORDS[group].capitalize()} ({', '.join(dict.fromkeys(part['brain']))}), splits of the brains together", "",
                 "| Line | Class | Splits reached | Worse node to its side, median, um | 90th percentile, um | "
                 + " | ".join(f"both nodes within {limit:g} um" for limit in WITHIN_UM)
                 + f" | worse node over {FAR_UM:g} um | middle within 50 um of the centre |", "|---|---|---:|---:|---:|" + "---:|" * (len(WITHIN_UM) + 2)]
        for line in lines:
            mine = part[part["line"] == line]
            for name in (ALL, *classes):
                rows = mine if name == ALL else mine[mine["klass"] == name]
                if not len(rows):
                    continue
                worse = rows["worse_um"].to_numpy()
                text.append(f"| {line} | {name} | {len(rows):,} | {np.median(worse):.1f} | {np.percentile(worse, 90):.1f} | "
                            + " | ".join(f"{(worse <= limit).mean():.1%}" for limit in WITHIN_UM)
                            + f" | {(worse > FAR_UM).mean():.1%} | {(rows['middle_um'].to_numpy() <= 50).mean():.1%} |")
        brains = list(dict.fromkeys(part["brain"]))
        for words, picked in ((ALL, part), (longest, part[part["klass"] == longest])):
            if not len(picked):
                continue
            text += ["", f"Share with both nodes within {WITHIN_UM[0]:g} um of their sides, per brain ({words}):", "",
                     "| Line | " + " | ".join(brains) + " | mean of the brains |", "|---|" + "---:|" * (len(brains) + 1)]
            for line in lines:
                shares = [(picked[(picked["line"] == line) & (picked["brain"] == brain)]["worse_um"] <= WITHIN_UM[0]).mean() for brain in brains]
                text.append(f"| {line} | " + " | ".join(f"{share:.1%}" for share in shares) + f" | {np.mean(shares):.1%} |")
        text.append("")
    return "\n".join(text)


def main():
    options = parse_args()
    table = measured(options)
    OUT.mkdir(parents=True, exist_ok=True)
    columns = ["line", "group", "brain", "place", "klass", "length_um", "worse_um", "better_um", "gap_um", "middle_um"]
    table[columns].round(3).to_csv(OUT / "audit.csv.gz", index=False)
    (OUT / "audit.md").write_text(markdown(table))
    print((OUT / "audit.md").read_text())


if __name__ == "__main__":
    main()
