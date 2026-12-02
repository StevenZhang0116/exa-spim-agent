"""Set the reference metric beside the candidates and beside the capsule: merge sites and split count.

The labels of the candidates follow the repository's reference metric, the older
``segmentation_skeleton_metrics`` of panda (``notebooks/evaluate_skeleton_metrics.py``, on every
fragment SWC of the segmentation; outputs in ``metrics_out/<brain>/<segmentation>/``). The capsule
is a later version of that package with another merge search and another split count. The capsule
is the folder's standard (``compare_with_capsule.py``); this step tells how much of the distance
between the candidates labeled 1 and what the capsule counts is the distance between the two
versions.

Merge, by position:

* the reference sites against the merge candidates, by position (a candidate of the site's segment
  within 20 um, the radius of the labels; the first class that applies of labeled 1, labeled 0, not
  judgeable, none), and the candidates labeled 1 against the reference sites. The capsule's sites
  are judged by what a cut does (``merge_reach.py``), which takes a site that is a node of the
  cache graph; a reference site is not;
* whether the cache holds the site's segment at all (the reference metric reads every fragment, the
  cache keeps fragments of at least 100 um), from the distance to the segment's nearest cache node;
* the reference sites against the capsule's sites on the unedited cache graph, matched one to one
  by position within 20 um: the sites in both lists, those in one only, and for the latter whether
  the other list has any site on that segment.

Split, by count (the reference metric gives no positions). The reference metric counts, per neuron, the
segments that label its ground truth minus one. That count is computed here from the labels the
cache stores (``gt_node_canonical_label``), for every segment and for the segments the cache holds
a fragment of, which are the only ones a candidate can name; then again with the segments of each
join made in ``joined/`` and ``joined_s50/`` taken as one. Beside it stand the reference run's own
total on the raw SWCs and the capsule's count on the same three graphs.

The reference output is the one input that is not computed in this folder. The run read must be
the one of the cache's segmentation (its folder name has to be part of the cache's fragments path),
and its folder, size, date and SHA-256 are written into ``reference_comparison.json``. A reference
site's position is its ``Voxel`` column, (x, y, z) in voxels, times the cache's anisotropy; the
file's ``World`` column has its axes permuted and is not used.

Written: per brain ``reference_merge_sites_vs_candidates.csv`` (one row per reference site, with
the capsule site matched to it), ``reference_split_count.csv`` (one row per neuron) and
``reference_comparison.json``; for all brains ``candidate/results/reference_summary.csv`` and
``reference_summary.md``. A brain needs the outputs of ``enumerate_candidates.py``; what is set
against the capsule also needs those of the capsule runs and of ``compare_with_capsule.py`` and is
left empty without them.

Run on a compute node in panda, from the repository root, after ``compare_with_capsule.py`` (one
cache is loaded per worker; eight brains side by side took about 100 GB):

    python candidate/compare_with_reference.py
"""
import argparse
import ast
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from functools import partial
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
for folder in ("evaluation", "candidate"):
    sys.path.insert(0, str(REPO / folder))
from compare_capsule_runs import load, match_sites  # noqa: E402
from compare_with_capsule import BRAINS, POSITION, RADIUS_UM, SITE_CLASSES, merge_overlap, nearest_on_segment  # noqa: E402
from export_cache_fragments import load_cache, segment_of  # noqa: E402

WIDE_RADIUS_UM = 100.0
GRAPHS = ("unedited", "joined", "joined_s50")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brains", nargs="+", default=list(BRAINS))
    parser.add_argument("--results", type=Path, default=RESULTS)
    parser.add_argument("--workers", type=int, default=8, help="Brains side by side, one cache each (default 8)")
    return parser.parse_args()


def reference_run(brain, record):
    """The reference metric's run of the cache's segmentation: its merge sites with positions in the
    cache's um, its table of neurons, and what identifies the file that was read."""
    found = sorted((REPO / "metrics_out" / brain).glob("*/merge_sites.csv"))
    if len(found) != 1:
        sys.exit(f"{brain}: {len(found)} reference runs in metrics_out/{brain}/, expected one")
    path = found[0]
    run, fragments = path.parent.name, record["cache_fields"]["fragments_path"]
    if f"/{run}/" not in fragments + "/":
        sys.exit(f"{brain}: the reference run {run} is not of the cache's segmentation ({fragments})")
    sites = pd.read_csv(path)
    voxel = np.array([ast.literal_eval(value) for value in sites["Voxel"]], dtype=float).reshape(-1, 3)
    um = voxel * np.asarray(record["cache_fields"]["anisotropy"], dtype=float)
    sites["World"] = [str(tuple(row)) for row in um.tolist()]            # replaces the file's permuted column
    stat = path.stat()
    source = {"run": run, "merge_sites": str(path.relative_to(REPO)), "bytes": stat.st_size,
              "modified": datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(timespec="seconds"),
              "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return sites, pd.read_csv(path.with_name("results.csv"), index_col=0), source


def distance_to_cache_node(graph, xyz, segment):
    """Per site, the distance to the nearest cache node of its segment (inf: the cache lacks the segment)."""
    component_ids, inverse = np.unique(np.asarray(graph.node_component_id, dtype=np.int64), return_inverse=True)
    names = graph.component_id_to_swc_id
    node_segment = np.array([int(segment_of(names[c])) for c in component_ids.tolist()], dtype=np.int64)[inverse]
    nodes = np.fromiter(graph.nodes, dtype=np.int64, count=graph.number_of_nodes())
    node_xyz, node_segment = np.asarray(graph.node_xyz, dtype=float)[nodes], node_segment[nodes]
    wanted = np.isin(node_segment, np.unique(segment))
    return nearest_on_segment(xyz, segment, node_xyz[wanted], node_segment[wanted])


def against_capsule(results, site_table, held):
    """The reference sites against the capsule's, one to one by position; the counts and, per
    reference site, the capsule site matched to it."""
    capsule = pd.read_csv(results / "merge_sites_vs_candidates.csv")
    xyz, segment = site_table[POSITION].to_numpy(dtype=float), site_table["segment_id"].to_numpy(dtype=np.int64)
    found = site_table["candidate_there"].to_numpy()
    capsule_xyz, capsule_segment = capsule[POSITION].to_numpy(dtype=float), capsule["segment_id"].to_numpy(dtype=np.int64)
    capsule_found = capsule["candidate_there"].to_numpy()
    pairs = match_sites(capsule_xyz, xyz, RADIUS_UM)
    capsule_matched, matched = np.zeros(len(capsule), dtype=bool), np.zeros(len(xyz), dtype=bool)
    merge_id = np.full(len(xyz), "", dtype=object)
    for i, j in pairs:
        capsule_matched[i], matched[j], merge_id[j] = True, True, capsule["merge_id"].iloc[i]
    only_capsule, only_reference = ~capsule_matched, ~matched
    lacking = json.loads((results / "comparison.json").read_text())["gt_neurons"]["only_in_cache"]
    counts = {
        "capsule_sites": len(capsule), "in_both": len(pairs),
        "in_both_same_segment": int(sum(capsule_segment[i] == segment[j] for i, j in pairs)),
        "in_both_at_100_um": len(match_sites(capsule_xyz, xyz, WIDE_RADIUS_UM)),
        "only_capsule": int(only_capsule.sum()), "only_reference": int(only_reference.sum()),
        "only_capsule_segment_without_a_reference_site": int((only_capsule & ~np.isin(capsule_segment, segment)).sum()),
        "only_reference_segment_without_a_capsule_site": int((only_reference & ~np.isin(segment, capsule_segment)).sum()),
        "only_reference_segment_not_in_cache": int((only_reference & ~held).sum()),
        "only_reference_on_a_neuron_the_capsule_lacks":
            int((only_reference & site_table["gt_neuron"].isin(lacking).to_numpy()).sum()),
        # the class of the capsule's site for the sites in both lists; each list's own class otherwise
        **{f"in_both_{name.replace(' ', '_')}": int((capsule_matched & (capsule_found == name)).sum()) for name in SITE_CLASSES},
        **{f"only_capsule_{name.replace(' ', '_')}": int((only_capsule & (capsule_found == name)).sum()) for name in SITE_CLASSES},
        **{f"only_reference_{name.replace(' ', '_')}": int((only_reference & (found == name)).sum()) for name in SITE_CLASSES}}
    return counts, merge_id


def find(parent, item):
    while parent.setdefault(item, item) != item:
        parent[item] = parent[parent[item]]
        item = parent[item]
    return item


def joined_segments(joins_path):
    """Union-find over the segments of the joins a graph was built with."""
    joins = pd.read_csv(joins_path, usecols=["swc_a", "swc_b"], dtype=str)
    parent = {}
    for a, b in zip(joins["swc_a"], joins["swc_b"]):
        root_a, root_b = find(parent, int(segment_of(a))), find(parent, int(segment_of(b)))
        if root_a != root_b:
            parent[root_a] = root_b
    return parent, len(joins)


def split_counts(results, payload, official):
    """The reference metric's split count from the cache's labels, per neuron: over every segment
    that labels the neuron, over those the cache holds, and after the joins; with the capsule's
    count on the same graphs where it was run."""
    gt, fragments = payload["gt_graph"], payload["fragments_graph"]
    names = fragments.component_id_to_swc_id
    held = {int(segment_of(name)) for name in (names.values() if isinstance(names, dict) else names)}
    nodes = np.fromiter(gt.nodes, dtype=np.int64, count=gt.number_of_nodes())
    component = np.asarray(gt.node_component_id, dtype=np.int64)[nodes]
    label = np.asarray(payload["gt_node_canonical_label"]).astype(np.int64)[nodes]
    neuron_of = gt.component_id_to_swc_id
    labels = {}
    for value in np.unique(component).tolist():
        found = np.unique(label[component == value])
        labels.setdefault(str(neuron_of[value]), set()).update(found[found != 0].tolist())

    table = pd.DataFrame({
        "segments": {neuron: len(found) for neuron, found in labels.items()},
        "segments_held": {neuron: len(found & held) for neuron, found in labels.items()}}).sort_index()
    table.index.name = "neuron"
    table["splits"] = (table["segments"] - 1).clip(lower=0)
    table["splits_held"] = (table["segments_held"] - 1).clip(lower=0)
    table["official_splits_raw_swcs"] = official["# Splits"].reindex(table.index)
    counts = {"official_splits_raw_swcs": int(official["# Splits"].sum()),
              "segments_under_gt": int(table["segments"].sum()), "segments_held": int(table["segments_held"].sum()),
              "splits_from_cache_labels": int(table["splits"].sum()), "splits_held": int(table["splits_held"].sum())}
    for name in GRAPHS[1:]:
        joins_path = results / name / "fragments_joins.csv"
        if not joins_path.exists():
            continue
        parent, made = joined_segments(joins_path)
        table[f"splits_held_{name}"] = [max(len({find(parent, item) for item in labels[neuron] & held}) - 1, 0)
                                        for neuron in table.index]
        counts.update({f"joins_{name}": made, f"splits_held_{name}": int(table[f"splits_held_{name}"].sum())})
    if all((results / name / "capsule/original/original_results.csv").exists() for name in GRAPHS):
        for name in GRAPHS:
            table[f"capsule_splits_{name}"] = load(results / name / "capsule")[0]["# Splits"].reindex(table.index)
            counts[f"capsule_splits_{name}"] = int(table[f"capsule_splits_{name}"].sum())
        seen = table["capsule_splits_unedited"].notna()                 # neurons the capsule's ground truth has
        counts["neurons_in_both"] = int(seen.sum())
        counts.update({f"{column}_on_capsule_neurons": int(table.loc[seen, column].sum())
                       for column in table.columns if column.startswith("splits_held")})
        if seen.sum() > 2:
            counts["per_neuron_correlation_held_and_capsule"] = float(
                np.corrcoef(table.loc[seen, "splits_held"], table.loc[seen, "capsule_splits_unedited"])[0, 1])
    return table, counts


def compare(brain, results_root):
    results = Path(results_root) / brain
    record = json.loads((results / "candidates.json").read_text())
    sites, neurons, source = reference_run(brain, record)
    site_table, _, counts = merge_overlap(sites, pd.read_csv(results / "merge_candidates.csv.gz"),
                                          pd.read_csv(results / "gt_merge_sites.csv"))
    xyz, segment = site_table[POSITION].to_numpy(dtype=float), site_table["segment_id"].to_numpy(dtype=np.int64)
    _, payload = load_cache(brain, 100)
    to_node = distance_to_cache_node(payload["fragments_graph"], xyz, segment)
    held = np.isfinite(to_node)
    site_table["um_to_cache_node"] = to_node
    split_table, splits = split_counts(results, payload, neurons)

    in_cache, in_reference = set(record["graph"]["gt_neuron_names"]), set(map(str, neurons.index))
    comparison = {
        "brain": brain, "radius_um": RADIUS_UM, "reference": source,
        "cache": {key: record["cache"][key] for key in ("bytes", "modified", "sha256")},
        "gt_neurons": {"cache": len(in_cache), "reference": len(in_reference),
                       "only_in_cache": sorted(in_cache - in_reference), "only_in_reference": sorted(in_reference - in_cache)},
        "reference_totals": {"merges": int(neurons["# Merges"].sum()), "splits": int(neurons["# Splits"].sum())},
        "sites": {"reference_sites": len(site_table),
                  **{f"sites_{name.replace(' ', '_')}": counts[f"sites_{name.replace(' ', '_')}"] for name in SITE_CLASSES},
                  "sites_none_segment_not_in_cache": int(((site_table["candidate_there"].to_numpy() == "none") & ~held).sum()),
                  "sites_on_a_cache_segment": int(held.sum()),
                  "median_um_to_cache_node": float(np.median(to_node[held])) if held.any() else None,
                  "max_um_to_cache_node": float(to_node[held].max()) if held.any() else None,
                  "sites_with_a_cache_site": counts["sites_with_a_cache_site"], "cache_sites": counts["cache_sites"],
                  "cache_sites_at_a_reference_site": counts["cache_sites_at_a_capsule_site"],
                  "labeled_1": counts["labeled_1"], "labeled_1_at_a_reference_site": counts["labeled_1_at_a_capsule_site"]},
        "splits": splits}
    site_table["capsule_merge_id"] = ""
    if (results / "merge_sites_vs_candidates.csv").exists():
        comparison["capsule"], site_table["capsule_merge_id"] = against_capsule(results, site_table, held)
    else:
        print(f"{brain}: no capsule sites, reference sites against the candidates only", flush=True)
    site_table.to_csv(results / "reference_merge_sites_vs_candidates.csv", index=False)
    split_table.to_csv(results / "reference_split_count.csv")
    (results / "reference_comparison.json").write_text(json.dumps(comparison, indent=2))
    return comparison


def flat(comparison):
    """One row of reference_summary.csv."""
    row = {"brain": comparison["brain"], "reference_run": comparison["reference"]["run"],
           "gt_neurons_cache": comparison["gt_neurons"]["cache"], "gt_neurons_reference": comparison["gt_neurons"]["reference"],
           "gt_neurons_only_in_cache": ";".join(comparison["gt_neurons"]["only_in_cache"]),
           "gt_neurons_only_in_reference": ";".join(comparison["gt_neurons"]["only_in_reference"]),
           "reference_merges": comparison["reference_totals"]["merges"]}
    row.update(comparison["sites"])
    row.update(comparison.get("capsule", {}))
    row.update(comparison["splits"])
    return row


def markdown(table):
    """The tables of the README, from the rows of reference_summary.csv."""
    def rows(frame, columns):
        lines = ["| " + " | ".join([str(row["brain"])] + [f"{row[name]:,.0f}" for name in columns]) + " |"
                 for _, row in frame.iterrows()]
        return lines + ["| all | " + " | ".join(f"{frame[name].sum():,.0f}" for name in columns) + " |"]

    candidates = ["reference_sites", "sites_labeled_1", "sites_labeled_0", "sites_not_judgeable", "sites_none",
                  "sites_none_segment_not_in_cache", "sites_with_a_cache_site", "labeled_1", "labeled_1_at_a_reference_site"]
    lists = ["reference_sites", "capsule_sites", "in_both", "only_capsule", "only_capsule_segment_without_a_reference_site",
             "only_reference", "only_reference_segment_without_a_capsule_site"]
    labels = ["in_both", "in_both_labeled_1", "only_capsule", "only_capsule_labeled_1", "only_capsule_labeled_0",
              "only_capsule_none", "only_reference", "only_reference_labeled_1", "only_reference_labeled_0", "only_reference_none"]
    scope = ["official_splits_raw_swcs", "splits_from_cache_labels", "segments_under_gt", "segments_held", "splits_held",
             "capsule_splits_unedited"]
    joins = ["joins_joined", "splits_held_on_capsule_neurons", "splits_held_joined_on_capsule_neurons", "capsule_splits_unedited",
             "capsule_splits_joined", "joins_joined_s50", "splits_held_joined_s50_on_capsule_neurons", "capsule_splits_joined_s50"]
    judged = table[table["capsule_sites"].notna()] if "capsule_sites" in table else table.iloc[:0]
    counted = table[table["capsule_splits_unedited"].notna()] if "capsule_splits_unedited" in table else table.iloc[:0]
    notes = [f"* {row.brain}: the cache's ground truth has {row.gt_neurons_only_in_cache.replace(';', ', ')}, the reference's has not."
             for row in table.itertuples() if row.gt_neurons_only_in_cache]
    notes += [f"* {row.brain}: the reference's ground truth has {row.gt_neurons_only_in_reference.replace(';', ', ')}, the cache's has not."
              for row in table.itertuples() if row.gt_neurons_only_in_reference]
    notes += [f"* {row.brain}: {row.only_reference_on_a_neuron_the_capsule_lacks:.0f} of the sites only the reference has are "
              "on a neuron the capsule's ground truth lacks." for row in judged.itertuples()
              if row.only_reference_on_a_neuron_the_capsule_lacks]
    notes += [f"* {row.brain}: the capsule's ground truth has {row.neurons_in_both:.0f} of the cache's {row.gt_neurons_cache} "
              f"neurons; the count between held segments is {row.splits_held:,.0f} on all of them and "
              f"{row.splits_held_on_capsule_neurons:,.0f} on those the capsule has." for row in counted.itertuples()
              if row.neurons_in_both != row.gt_neurons_cache]
    notes += [f"* {row.brain}: no capsule results; the reference against the candidates only." for row in table.itertuples()
              if row.brain not in set(judged["brain"])]
    return "\n".join([
        f"Merge: the reference metric's sites against the candidates ({RADIUS_UM:g} um, same segment)", "",
        "| Brain | Reference merge sites | a candidate labeled 1 there | labeled 0 | not judgeable | no candidate "
        "| of those, the cache lacks the segment | a recorded cache site there | Candidates labeled 1 | at a reference site |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(table, candidates), "",
        f"Merge: the reference metric's sites against the capsule's (one to one within {RADIUS_UM:g} um)", "",
        "| Brain | Reference sites | Capsule sites | in both | only the capsule | of those, on a segment without a reference site "
        "| only the reference | of those, on a segment without a capsule site |",
        "|---|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, lists), "",
        "Merge: the candidate at the sites of each group", "",
        "| Brain | In both | a candidate labeled 1 there | Only the capsule | labeled 1 | labeled 0 | no candidate "
        "| Only the reference | labeled 1 | labeled 0 | no candidate |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, labels), "",
        "Split: the reference metric's count, and the part of it between segments the cache holds", "",
        "| Brain | Reference splits on the raw SWCs | the same count from the cache's labels | Segments that label ground truth "
        "| held by the cache | Reference count between held segments | Capsule splits on the cache graph |",
        "|---|---:|---:|---:|---:|---:|---:|", *rows(counted, scope), "",
        "Split: the two counts before and after the candidates labeled 1 are joined (neurons both sides have)", "",
        "| Brain | Joins made | Reference count between held segments | after the joins | Capsule splits | after the joins "
        "| Joins made, 50 um | reference count after | capsule splits after |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(counted, joins), "",
        *notes, ""])


def main():
    options = parse_args()
    ready = [brain for brain in options.brains if (options.results / brain / "candidates.json").exists()]
    for brain in sorted(set(options.brains) - set(ready)):
        print(f"{brain}: nothing yet, left out")
    if not ready:
        sys.exit("no brain has results")
    with ProcessPoolExecutor(max_workers=min(options.workers, len(ready))) as pool:
        table = pd.DataFrame([flat(comparison) for comparison in pool.map(partial(compare, results_root=options.results), ready)])
    table.to_csv(options.results / "reference_summary.csv", index=False)
    text = markdown(table)
    (options.results / "reference_summary.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
