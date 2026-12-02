"""Join kept split candidates of a found rule, and write the graphs for the capsule.

``candidate/`` put the declared rule's candidates through an edit (``build_capsule_inputs.py``,
section 4 of ``candidate/README.md``): every candidate labeled 1 joined by an edge between its two
nodes, and the capsule run on the joined graph. This script does the same with the chosen rule of a
finished search, so that the two stand side by side. No rule is run: the candidates are the stored
output of the chosen rule, cut as the score cuts it (the first N of a brain, N being the number the
declared rule produces).

* **Label.** A kept candidate is labeled 1 when ground truth puts its two pieces next to each other
  on one neuron (``join_split_candidates.piece_truth``, the reading ``labels``): the label of the
  evolution runs, which the search for a rule never read. ``supported`` adds the condition that each
  piece labels at least 50 um of the neuron's ground truth.
* **At a capsule split.** A kept candidate is at a capsule split when it pairs two of the segments at
  the sides of one: what the score of the search counts as reaching, whatever the label.
* **Joins.** The chosen candidates, closest first, each by an edge between the two nodes the rule
  gave; a join between two pieces that earlier joins already connect is skipped
  (``build_capsule_inputs.join``). Three graphs per rule and brain: ``joined`` (all labeled 1) and
  ``joined_s50`` (the supported ones), as ``candidate/`` made them for the declared rule, and
  ``joined_at_splits`` (every kept candidate at a capsule split).
* **The declared rule.** Its graphs ``joined`` and ``joined_s50`` and their capsule runs are those
  of ``candidate/results/<brain>/`` and are not made again. Before anything is written, the script
  selects and joins the declared rule's stored candidates by the steps above and stops unless that
  gives the candidates labeled 1 and the numbers of joins of the stored experiment. Its graph
  ``joined_at_splits`` is written here like a found rule's (line ``declared``).
* **Beside the joins**, per rule and brain (``labels.json``): how many kept candidates are labeled
  1 and how many are at a capsule split; how many of the capsule's splits have a kept candidate
  labeled 1 at their sides; and the same under the second reading of ground truth, ``graph``, in
  which a ground-truth node belongs to the nearest piece of its segment within 20 um and to nothing
  when the cache has no fragment of the segment (``join_split_candidates.py --truth graph``).
* ``--random-place`` is a control of what the capsule can see: the same joins, each placed between a
  random node of either fragment instead of the rule's two nodes (``<run>_random_place``, the graph
  ``joined`` only).

Written under ``results/replay/<run>/<brain>/``: ``labels.json`` and, per graph,
``<graph>/fragments.zip``, ``fragments.json``, ``fragments_joins.csv`` and
``fragments_connections.txt``. ``replay_brain.sh`` then runs the capsule on each graph.
``--summarize`` reads every capsule run found there and writes ``results/replay/summary.csv`` and
``summary.md``.

Search brains only: on the brains that choose and on the test brain this would be a new use of them.

Run on a compute node in panda, from the repository root (normally through ``replay_brain.sh``):

    python -u candidate/discovery/replay_joins.py --brain 754613 --runs split_trial01 split_trial02
    python candidate/discovery/replay_joins.py --summarize
"""
import argparse
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for folder in (REPO, REPO / "evaluation", REPO / "candidate", HERE):
    sys.path.insert(0, str(folder))
import rule_evaluator as evaluator  # noqa: E402
from build_capsule_inputs import CAPSULE_ANISOTROPY, SUPPORT_UM, join  # noqa: E402
from choose_and_test import WORK  # noqa: E402
from compare_capsule_runs import load, site_positions  # noqa: E402
from compare_with_capsule import split_effect  # noqa: E402
from export_cache_fragments import cache_record, load_cache, read_segments, write_fragments  # noqa: E402
from join_split_candidates import ground_truth_pieces, node_state, piece_truth  # noqa: E402
from plot_merge_policy_cuts import totals  # noqa: E402
from position_audit import EDGES, STRETCHES, class_of, kept_nodes  # noqa: E402
from proofreader_evolve.harness import candidate_pools  # noqa: E402

OUT = evaluator.RESULTS / "replay"
# graph: (the column that selects its joins; in labels.json, the kept candidates it joins and the capsule's splits with one; in words)
GRAPHS = {"joined": ("named_on_pieces", "labeled_1", "places_labeled_1", "label 1"),
          "joined_s50": ("supported", "supported", "places_supported", f"label 1, {SUPPORT_UM:g} um on both pieces"),
          "joined_at_splits": ("at_split", "at_split", "places_with_a_candidate", "at a capsule split, whatever the label")}
STORED = ("joined", "joined_s50")       # the declared rule's graphs that candidate/results/ holds with their capsule runs
CONTROL = "_random_place"
COUNTED = ("kept", "labeled_1", "supported", "named_by_graph", "at_split", "at_split_labeled_1", "at_split_named_by_graph",
           "at_split_named_by_neither", "places", "places_with_a_candidate", "places_labeled_1", "places_supported",
           "places_named_by_graph")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", choices=evaluator.SEARCH)
    parser.add_argument("--runs", nargs="+", default=[], help="runs of results/runs whose chosen rule is replayed")
    parser.add_argument("--graphs", nargs="+", choices=list(GRAPHS), default=list(GRAPHS), help="the joined graphs to write")
    parser.add_argument("--random-place", action="store_true",
                        help="the control: the joins of each run placed at random nodes of the two fragments")
    parser.add_argument("--summarize", action="store_true", help="write summary.csv and summary.md from the capsule runs")
    options = parser.parse_args()
    if options.summarize == bool(options.brain):
        parser.error("either --summarize, or --brain with --runs")
    return options


def labeled(nodes, xyz, segment, piece, truth, supported, by_graph):
    """A rule's kept candidates as the rows of a join, in the rule's order: the two nodes, their
    distance, their pieces, and whether ground truth names the two pieces: by the labels, with and
    without the support condition, and by the reading ``graph``."""
    a = np.fromiter((pair[0] for pair in nodes.values()), dtype=np.int64, count=len(nodes))
    b = np.fromiter((pair[1] for pair in nodes.values()), dtype=np.int64, count=len(nodes))
    pairs = list(zip(np.minimum(piece[a], piece[b]).tolist(), np.maximum(piece[a], piece[b]).tolist()))
    return pd.DataFrame({"candidate_id": np.arange(len(a)), "node_id_a": a, "node_id_b": b,
                         "segment_id_a": segment[a], "segment_id_b": segment[b],
                         "gap_um": np.linalg.norm(xyz[a] - xyz[b], axis=1),
                         "piece_a": [pair[0] for pair in pairs], "piece_b": [pair[1] for pair in pairs],
                         "named_on_pieces": [int(pair in truth) for pair in pairs],
                         "supported": [int(pair in supported) for pair in pairs],
                         "named_by_graph": [int(pair in by_graph) for pair in pairs]})


def segment_pairs(rows):
    low, high = np.minimum(rows["segment_id_a"], rows["segment_id_b"]), np.maximum(rows["segment_id_a"], rows["segment_id_b"])
    return list(zip(low.tolist(), high.tolist()))


def at_capsule_splits(places, rows):
    """Per kept candidate, 1 when it pairs two of the segments at the sides of a capsule split: the
    candidates ``rule_evaluator.score_split`` counts as ``at_error``."""
    pairs = segment_pairs(rows)
    kept, used = set(pairs), set()
    for names in places["segments"].fillna(""):
        used.update(pair for pair in combinations(sorted(int(name) for name in names.split(";") if name), 2) if pair in kept)
    return np.array([int(pair in used) for pair in pairs], dtype=np.int64)


def places_by_label(places, klass, rows):
    """Of the capsule's splits: those with a kept candidate at their sides, with one labeled 1, with
    a supported one, and with one the reading ``graph`` names; in all and by class of split
    (``klass``, per place)."""
    said = dict(zip(segment_pairs(rows), zip(rows["named_on_pieces"].tolist(), rows["supported"].tolist(),
                                              rows["named_by_graph"].tolist())))
    found = np.zeros((len(places), 4), dtype=bool)
    for index, names in enumerate(places["segments"].fillna("")):
        there = [said[pair] for pair in combinations(sorted(int(name) for name in names.split(";") if name), 2) if pair in said]
        found[index] = bool(there), any(one[0] for one in there), any(one[1] for one in there), any(one[2] for one in there)
    keys = ("places_with_a_candidate", "places_labeled_1", "places_supported", "places_named_by_graph")
    return {"places": len(places), **{key: int(found[:, column].sum()) for column, key in enumerate(keys)},
            "by_class": {name: {"places": int((klass == name).sum()),
                                **{key: int(found[klass == name, column].sum()) for column, key in enumerate(keys)}}
                         for name in dict.fromkeys(klass.tolist())}}


def counted(rows, places):
    """What ``labels.json`` holds of a line on a brain: its kept candidates by what ground truth says of
    them, and the capsule's splits by the candidates at their sides."""
    at, one, graph = rows["at_split"] == 1, rows["named_on_pieces"] == 1, rows["named_by_graph"] == 1
    return {"kept": len(rows), "labeled_1": int(one.sum()), "supported": int(rows["supported"].sum()),
            "named_by_graph": int(graph.sum()), "at_split": int(at.sum()), "at_split_labeled_1": int((at & one).sum()),
            "at_split_named_by_graph": int((at & graph).sum()), "at_split_named_by_neither": int((at & ~one & ~graph).sum()),
            **places}


def chosen_for(rows, graph_name):
    return rows[rows[GRAPHS[graph_name][0]] == 1].sort_values(["gap_um", "candidate_id"])


def same_as_stored(brain, source, rows, graph, state, places):
    """Stop unless the steps of this script, on the declared rule's stored candidates, give the
    experiment of ``candidate/``: its candidates labeled 1, its joins made and skipped, and, where
    ``candidate/results/summary.csv`` has the brain, its splits with a candidate labeled 1."""
    table = pd.read_csv(source / "split_candidates.csv.gz", usecols=["node_id_a", "node_id_b", "label"])
    stored = {frozenset(pair) for pair in table.loc[table["label"] == 1, ["node_id_a", "node_id_b"]].to_numpy().tolist()}
    mine = {frozenset(pair) for pair in rows.loc[rows["named_on_pieces"] == 1, ["node_id_a", "node_id_b"]].to_numpy().tolist()}
    if stored != mine:
        sys.exit(f"{brain}: the declared candidates this script labels 1 are not those labeled 1 in {source}/split_candidates.csv.gz "
                 f"({len(mine)} here, {len(stored)} there, {len(mine & stored)} in both)")
    for name in STORED:
        record = json.loads((source / name / "fragments.json").read_text())["joins"]
        chosen = chosen_for(rows, name)
        joins, added, loops = join(graph, chosen, state)
        nx.Graph.remove_edges_from(graph, added)
        if (len(chosen), len(joins), loops) != (record["chosen"], record["made"], record["skipped_as_loops"]):
            sys.exit(f"{brain}, {name}: {len(chosen)} chosen, {len(joins)} joins and {loops} skipped here; "
                     f"{record['chosen']}, {record['made']} and {record['skipped_as_loops']} in {source}/{name}/fragments.json")
    summary = REPO / "candidate" / "results" / "summary.csv"
    table = pd.read_csv(summary, dtype={"brain": str}).set_index("brain") if summary.exists() else pd.DataFrame()
    if brain in table.index and int(table.loc[brain, "split_places_labeled_1"]) != places["places_labeled_1"]:
        sys.exit(f"{brain}: {places['places_labeled_1']} splits with a declared candidate labeled 1 here, "
                 f"{int(table.loc[brain, 'split_places_labeled_1'])} in {summary}")
    print(f"declared: {len(mine):,} candidates labeled 1, the joins of both stored graphs and {places['places_labeled_1']:,} splits "
          f"with one, as stored in {source}", flush=True)


def build(options):
    brain, folder = options.brain, evaluator.brain_folder(options.brain)
    places = evaluator.load_truth(folder, "split")
    source = Path(places.meta["source"])
    cache, payload = load_cache(brain, 100)
    if places.meta["cache"]["bytes"] != cache.stat().st_size:
        sys.exit(f"{cache} is not the file the arrays of {folder} were written from")
    if tuple(payload["anisotropy"]) != CAPSULE_ANISOTROPY:
        sys.exit(f"the cache has {payload['anisotropy']} um per voxel, the capsule reads labels with {CAPSULE_ANISOTROPY}")
    graph = payload["fragments_graph"]
    if not np.array_equal(np.load(folder / "graph" / "fragment.npy"), np.asarray(graph.node_component_id, dtype=np.int64)):
        sys.exit(f"the nodes of {folder} are not those of the cache graph")
    wanted = read_segments(source / "capsule_segments/segments_under_gt.txt")
    state = node_state(graph, [])
    component_of, segment, present, _, piece, _ = state
    xyz, rules = np.asarray(graph.node_xyz, dtype=float), candidate_pools.rules()
    canonical, gt_piece, _ = ground_truth_pieces(payload, xyz, segment, present, piece, "labels")
    truth, _ = piece_truth(rules, payload, canonical, gt_piece, "labels", 0.0)
    supported, _ = piece_truth(rules, payload, canonical, gt_piece, "labels", SUPPORT_UM)
    canonical, gt_piece, _ = ground_truth_pieces(payload, xyz, segment, present, piece, "graph")
    by_graph, _ = piece_truth(rules, payload, canonical, gt_piece, "graph", 0.0)
    pack_segment, klass = np.load(folder / "graph" / "segment.npy"), class_of(places)
    rng = np.random.default_rng(0)
    by_component = np.argsort(component_of, kind="stable")
    starts = np.searchsorted(component_of[by_component], np.arange(int(component_of.max()) + 2))

    def read(line, raw):
        """A line's kept candidates as rows, and what ``labels.json`` says of them; the splits with a
        kept candidate and the candidates at a split must number what the evaluator counts."""
        nodes = kept_nodes(raw, pack_segment, places.kept)
        rows = labeled(nodes, xyz, segment, piece, truth, supported, by_graph)
        if not (rows[["segment_id_a", "segment_id_b"]].to_numpy() == np.array(list(nodes), dtype=np.int64).reshape(-1, 2)).all():
            sys.exit("the segments of the cache graph are not those of the brain's arrays")
        rows["at_split"] = at_capsule_splits(places.errors, rows)
        labels = counted(rows, places_by_label(places.errors, klass, rows))
        scored = evaluator.score("split", raw, folder, places, {"segment": pack_segment})[0]
        if (labels["places_with_a_candidate"], labels["at_split"]) != (scored["reached"], scored["at_error"]):
            sys.exit(f"{line}: {labels['places_with_a_candidate']} splits with a kept candidate and {labels['at_split']} candidates at "
                     f"a split here; the evaluator counts {scored['reached']} and {scored['at_error']}")
        print(f"{line}: {len(rows):,} kept candidates, {labels['labeled_1']:,} labeled 1 ({labels['supported']:,} supported), "
              f"{labels['at_split']:,} at a capsule split ({labels['at_split_labeled_1']:,} of them labeled 1, "
              f"{labels['at_split_named_by_graph']:,} named by the reading graph, {labels['at_split_named_by_neither']:,} by neither); "
              f"of {labels['places']:,} splits {labels['places_with_a_candidate']:,} have a kept candidate, "
              f"{labels['places_labeled_1']:,} one labeled 1, {labels['places_named_by_graph']:,} one the reading graph names", flush=True)
        return rows, labels

    def write(out, line, rows, labels, graph_name, extra):
        """One joined graph of a line under ``out``, with its record, its joins and its connections."""
        chosen = chosen_for(rows, graph_name)
        if options.random_place:            # the same pairs of pieces, each joined between a random node of either fragment
            chosen = chosen.copy()
            for column in ("node_id_a", "node_id_b"):
                component = component_of[chosen[column].to_numpy()]
                chosen[column] = by_component[rng.integers(starts[component], starts[component + 1])]
            chosen["gap_um"] = np.linalg.norm(xyz[chosen["node_id_a"].to_numpy()] - xyz[chosen["node_id_b"].to_numpy()], axis=1)
        joins, added, loops = join(graph, chosen, state)
        target = out / graph_name / "fragments.zip"
        record = {**cache_record(brain, cache, payload), "run": line, **extra,
                  "placed": "at a random node of either fragment" if options.random_place else "at the rule's two nodes",
                  "candidates": {**{key: labels[key] for key in ("kept", "labeled_1", "supported", "at_split")},
                                 "min_support_um": SUPPORT_UM},
                  "joins": {"selection": GRAPHS[graph_name][3], "chosen": len(chosen), "made": len(joins),
                            "skipped_as_loops": loops, "named_on_pieces": sum(item["named_on_pieces"] for item in joins)},
                  **write_fragments(graph, wanted, target)}
        with target.with_name("fragments_joins.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(joins[0]) if joins else ["candidate_id"])
            writer.writeheader()
            writer.writerows(joins)
        target.with_name("fragments_connections.txt").write_text("".join(f"{item['swc_a']}, {item['swc_b']}\n" for item in joins))
        target.with_suffix(".json").write_text(json.dumps(record, indent=2))
        nx.Graph.remove_edges_from(graph, added)
        print(f"{line}, {graph_name}: {len(joins):,} joins made, {loops} skipped as loops, "
              f"{record['components_written']:,} fragments written", flush=True)

    declared, labels = read("declared", np.load(folder / "truth" / "declared_split.npy"))
    same_as_stored(brain, source, declared, graph, state, labels)
    if not options.random_place:
        out = OUT / "declared" / brain
        out.mkdir(parents=True, exist_ok=True)
        (out / "labels.json").write_text(json.dumps({"brain": brain, "run": "declared", **labels}, indent=2))
        for graph_name in options.graphs:
            if graph_name not in STORED:
                write(out, "declared", declared, labels, graph_name, {})
    for name in options.runs:
        run = evaluator.RESULTS / "runs" / name
        summary = json.loads((run / "summary.json").read_text())
        if summary["kind"] != "split":
            sys.exit(f"{name} is not a split run")
        rows, labels = read(name, np.load(run / WORK["search"].format(step=summary["chosen_step"]) / brain / "candidates.npy"))
        out = OUT / (name + CONTROL if options.random_place else name) / brain
        out.mkdir(parents=True, exist_ok=True)
        (out / "labels.json").write_text(json.dumps({"brain": brain, "run": name, "chosen_step": summary["chosen_step"], **labels},
                                                    indent=2))
        for graph_name in (["joined"] if options.random_place else options.graphs):
            write(out, name, rows, labels, graph_name, {"chosen_step": summary["chosen_step"]})


def summarize():
    """One row per line, brain and graph that has a capsule run; the declared rule's stored graphs
    from ``candidate/results``."""
    rows, said = [], {}
    for brain in evaluator.SEARCH:
        source = Path(evaluator.load_truth(evaluator.brain_folder(brain), "split").meta["source"])
        base_results, base_sites = load(source / "unedited/capsule")
        before, sites_before = totals(base_results), site_positions(base_sites)
        for line in sorted(path.name for path in OUT.iterdir() if (path / brain / "labels.json").exists()):
            labels = said.setdefault(line, {}).setdefault(brain, json.loads((OUT / line / brain / "labels.json").read_text()))
            for graph_name in GRAPHS:
                directory = (source if line == "declared" and graph_name in STORED else OUT / line / brain) / graph_name
                if not (directory / "capsule/original/original_results.csv").exists():
                    continue
                effect = split_effect(directory, base_results, sites_before)
                rows.append({"line": line, "brain": brain, "graph": graph_name, **{key: labels.get(key) for key in COUNTED},
                             **{f"unedited_{key}": value for key, value in before.items()}, **effect})
    if not rows:
        sys.exit(f"no capsule run under {OUT}")
    said = {line: brains for line, brains in said.items() if set(brains) == set(evaluator.SEARCH)}     # lines with all the search brains
    table = pd.DataFrame(rows)
    table.to_csv(OUT / "summary.csv", index=False)
    text = markdown(table, said)
    (OUT / "summary.md").write_text(text)
    print(text)


def markdown(table, said):
    def share(part, whole):
        return f"{part:,} ({part / whole:.1%})"

    text = ["# What joining a rule's kept candidates does, by the capsule", "",
            "Kept candidates of a rule are joined on the cache graph and the capsule is run on the result. `joined`: every "
            f"kept candidate that ground truth labels 1. `joined_s50`: only those in which each piece labels at least {SUPPORT_UM:g} um "
            "of the neuron. `joined_at_splits`: every kept candidate that pairs two of the segments at the sides of a capsule "
            "split, whatever its label. The declared rule's rows of `joined` and `joined_s50` are the runs of `candidate/results/`. "
            f"A line whose name ends in `{CONTROL}` is the control: the same joins at random nodes of the two fragments.", "",
            "## The kept candidates at a capsule split, by what ground truth says of them (the search brains together)", "",
            "The reading `graph` gives a ground-truth node to the nearest piece of its segment within 20 um and to nothing when "
            "the cache has no fragment of the segment; the labels keep the segment of every node.", "",
            "| Line | Kept candidates | labeled 1 | named by the reading `graph` | at a capsule split | of those, labeled 1 "
            "| named by the reading `graph` | by neither | Capsule splits | with a kept candidate | with one labeled 1 "
            "| with one the reading `graph` names |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for line, brains in said.items():
        if any("at_split" not in labels for labels in brains.values()):
            continue
        total = {key: sum(labels[key] for labels in brains.values()) for key in COUNTED}
        text.append(f"| {line} | {total['kept']:,} | {total['labeled_1']:,} | {total['named_by_graph']:,} | {total['at_split']:,} | "
                    + " | ".join(share(total[key], total["at_split"]) for key in ("at_split_labeled_1", "at_split_named_by_graph",
                                                                                  "at_split_named_by_neither"))
                    + f" | {total['places']:,} | "
                    + " | ".join(share(total[key], total["places"]) for key in ("places_with_a_candidate", "places_labeled_1",
                                                                                "places_named_by_graph")) + " |")
    text += ["", "## The capsule's splits by class: with a kept candidate at their sides, with one that ground truth labels 1, with "
             "a supported one, and with one the reading `graph` names (the search brains together)", "",
             "| Line | Class | Capsule splits | with a kept candidate | with one labeled 1 | with a supported one "
             "| with one the reading `graph` names |", "|---|---|---:|---:|---:|---:|---:|"]
    for line, brains in said.items():
        for name in (EDGES, *(name for name, _, _ in STRETCHES)):
            keys = [key for key in ("places", "places_with_a_candidate", "places_labeled_1", "places_supported", "places_named_by_graph")
                    if all(key in labels["by_class"][name] for labels in brains.values())]
            counts = {key: sum(labels["by_class"][name][key] for labels in brains.values()) for key in keys}
            text.append(f"| {line} | {name} | {counts['places']:,} | "
                        + " | ".join(share(counts[key], counts["places"]) if key in counts else "" for key in (
                            "places_with_a_candidate", "places_labeled_1", "places_supported", "places_named_by_graph")) + " |")
    text.append("")
    for graph_name, (_, chosen, with_one, words) in GRAPHS.items():
        part = table[table["graph"] == graph_name]
        if part.empty:
            continue
        complete = [line for line in dict.fromkeys(part["line"]) if set(part.loc[part["line"] == line, "brain"]) == set(evaluator.SEARCH)]
        text += [f"## `{graph_name}` (the kept candidates joined: {words}): the search brains together", "",
                 "| Line | Kept candidates | of them joined at most | Capsule splits | with a kept candidate | with one of those joined "
                 "| Joins made | Splits after | removed | per join | Merge sites added | per 1,000 joins | gone | Merges before | after |",
                 "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for line in complete:
            total = part[part["line"] == line][["kept", chosen, "places", "places_with_a_candidate", with_one, "joins_made", "splits",
                                                "unedited_splits", "merge_sites_added", "merge_sites_gone", "merges",
                                                "unedited_merges"]].sum()
            total = {key: int(value) for key, value in total.items()}
            removed = total["unedited_splits"] - total["splits"]
            text.append(f"| {line} | {total['kept']:,} | {total[chosen]:,} | {total['places']:,} "
                        f"| {share(total['places_with_a_candidate'], total['places'])} | {share(total[with_one], total['places'])} "
                        f"| {total['joins_made']:,} | {total['splits']:,} | {share(removed, total['unedited_splits'])} "
                        f"| {removed / total['joins_made']:.2f} | {total['merge_sites_added']:,} "
                        f"| {1000 * total['merge_sites_added'] / total['joins_made']:.1f} | {total['merge_sites_gone']:,} "
                        f"| {total['unedited_merges']:,} | {total['merges']:,} |")
        text += ["", f"## `{graph_name}`: per brain (edge figures are unweighted means over the neurons of a brain)", "",
                 "| Line | Brain | Joins made | Splits before | after | Merge sites added | Merges before | after "
                 "| % merged edges before | after | Edge accuracy before | after | ERL before, um | after |",
                 "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for row in part.sort_values(["line", "brain"]).itertuples():
            text.append(f"| {row.line} | {row.brain} | {row.joins_made:,} | {row.unedited_splits:,} | {row.splits:,} | {row.merge_sites_added:,} "
                        f"| {row.unedited_merges:,} | {row.merges:,} | {row.unedited_merged_edges_pct:.2f} | {row.merged_edges_pct:.2f} "
                        f"| {row.unedited_edge_accuracy:.2f} | {row.edge_accuracy:.2f} | {row.unedited_erl_um:,.0f} | {row.erl_um:,.0f} |")
        text.append("")
    return "\n".join(text)


def main():
    options = parse_args()
    if options.summarize:
        summarize()
    else:
        build(options)


if __name__ == "__main__":
    main()
