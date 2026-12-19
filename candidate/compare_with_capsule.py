"""Judge the candidates by what the capsule counts, and write the tables of all brains.

Reads what the other steps left in ``candidate/results/<brain>/``; nothing is enumerated or
evaluated here.

The capsule is this folder's standard (the user, 2026-11-28): a merge is a merge site the capsule
reports, a split is one of the places its split count is made of. The labels of the evolution
runs, which follow an older version of the metric, are set beside it.

Merge candidates, by what a cut does. The capsule lists the merge sites of the unedited cache
graph with their fragment. A candidate is at a site when a cut at the candidate removes the site's
merge by the capsule's own rule: it is one of the nodes that reach the site (``merge_reach.py``:
within 12 um of path of a site that is a branch point, within 50 um along the unbranched path of
any other site). By the capsule a candidate is a merge when it is at a site; those candidates are
counted and listed, with the label each of them carries, and the sites are counted by whether the
rule put a candidate there. Against the labels, each site falls in one class, the first that
applies: a candidate labeled 1 is there; a candidate labeled 0; a candidate ground truth cannot
judge; no candidate. In the other direction each candidate labeled 1 is at a capsule site or not.
The merge sites the cache records (the source of the labels) are set against the capsule's by
position (the same segment, within 20 um, Euclidean), which tells a difference between the two
site lists from a site the candidate rule does not reach. The Euclidean distances from a site to
the segment's nearest candidates are kept as columns; they decide nothing.

Split candidates, by the segments at a split's sides. The capsule's files give a split count per
neuron and, with its own version of the metric package, no positions;
``run_capsule_original.py --split-places`` keeps the places its count is
made of, each with the fragments at its sides. A split candidate is a pair of segments, so a
split is reached when a candidate pairs two of the segments at its sides, and falls in the first
class that applies: such a candidate labeled 1; labeled 0; one ground truth cannot judge; none. A
place with one segment at all its sides cannot be paired by any candidate and is counted apart.
In the other direction the candidates are counted that pair the sides of at least one split.

Split candidates, by effect: what the capsule's count does when the candidates labeled 1 are
joined (``build_capsule_inputs.py``): the splits that disappear, the merges that appear, and the
merge sites that were not there before (matched one to one within 20 um).

Ground truth. The cache and the capsule read the tracings from two folders of the bucket
(``voxel/`` and ``world/``). The neurons of the two are compared by name; what belongs to a
neuron the capsule does not have is counted, because the capsule cannot see it.

Written: per brain ``merge_sites_vs_candidates.csv`` (one row per capsule site),
``merge_candidates_at_capsule_sites.csv`` (one row per candidate at a capsule site),
``merge_labeled_1_vs_capsule.csv`` (one row per candidate labeled 1),
``split_places_vs_candidates.csv`` (one row per capsule split),
``split_candidates_at_capsule_splits.csv`` (one row per candidate that pairs the sides of a
split) and ``comparison.json``;
for all brains ``candidate/results/summary.csv`` and ``summary.md``. A brain without capsule
results keeps its candidate counts in both; one whose capsule run on a joined graph has not been
made (2026-12-16) keeps that graph's columns empty, which the notes of ``summary.md`` name.

``--metric`` (``capsule_version.py``) names the version of the package whose capsule runs are read
for both kinds: its merge sites with their ``merge_reach.csv``, its split places, and its runs on
the two joined graphs. ``old`` is the capsule's own and writes the files named above. For ``new``
the per-brain files go to the brain's folder of that version (``<brain>/metric_<commit>/``) and the
tables of all brains to ``summary_<commit>.csv`` and ``.md``; no file of the capsule's own version
is written. Without the option it is ``new`` since 2026-12-16.

Run on a compute node in panda, from the repository root:

    python candidate/compare_with_capsule.py --metric old
    python candidate/compare_with_capsule.py
"""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist

REPO = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
sys.path.insert(0, str(REPO / "evaluation"))
import capsule_version  # noqa: E402
from compare_capsule_runs import load, match_sites, site_positions  # noqa: E402
from export_cache_fragments import read_segments, segment_of  # noqa: E402
from plot_merge_policy_cuts import totals  # noqa: E402

BRAINS = ("754610", "754612", "754613", "802449", "789202", "794491", "794493", "841260")
RADIUS_UM = 20.0                    # two sites at the same place; a site of the reference metric and a candidate
WIDER_UM = (50, 150)                # how far a site without a candidate is from the segment's nearest one
POSITION = ["x_um", "y_um", "z_um"]
SITE_CLASSES = ("labeled 1", "labeled 0", "not judgeable", "none")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brains", nargs="+", default=list(BRAINS))
    parser.add_argument("--results", type=Path, default=RESULTS)
    capsule_version.add_option(parser)
    return parser.parse_args()


def nearest_on_segment(xyz, segments, other_xyz, other_segments):
    """Per point, the distance to the nearest of the other points on the same segment (inf: none)."""
    nearest = np.full(len(xyz), np.inf)
    for segment in np.intersect1d(segments, other_segments):
        mine, theirs = segments == segment, other_segments == segment
        nearest[mine] = cdist(xyz[mine], other_xyz[theirs]).min(axis=1)
    return nearest


def merge_overlap(sites, candidates, cache_sites, reach=None):
    """Merge sites against the merge candidates, and the candidates labeled 1 against the sites;
    returns the two tables and the counts.

    With ``reach`` (the capsule's sites: the rows of ``merge_reach.csv``) a candidate is at a site
    when its node reaches the site. Without it (the sites of the reference metric, which are not
    nodes of the cache graph) a candidate is at a site when it is a node of the site's segment
    within 20 um."""
    site_xyz = site_positions(sites)
    site_segment = sites["Segment_ID"].to_numpy(dtype=np.int64) if len(sites) else np.zeros(0, dtype=np.int64)
    there = candidates[candidates["segment_id"].isin(np.unique(site_segment))]
    xyz, segment = there[POSITION].to_numpy(dtype=float), there["segment_id"].to_numpy(dtype=np.int64)
    label = there["label"].to_numpy(dtype=float)
    groups = {"labeled 1": label == 1, "labeled 0": label == 0, "not judgeable": np.isnan(label)}
    distance = {name: nearest_on_segment(site_xyz, site_segment, xyz[mask], segment[mask]) for name, mask in groups.items()}
    found = np.full(len(site_xyz), "none", dtype=object)
    if reach is None:
        for name in ("not judgeable", "labeled 0", "labeled 1"):        # the later one wins: 1 before 0 before none
            found[distance[name] <= RADIUS_UM] = name
    else:
        label_of = candidates.set_index("node_id")["label"]
        pairs = reach[reach["node_id"].isin(label_of.index)]
        at, said = pairs["site"].to_numpy(dtype=np.int64), label_of.reindex(pairs["node_id"]).to_numpy(dtype=float)
        for name, chosen in (("not judgeable", np.isnan(said)), ("labeled 0", said == 0), ("labeled 1", said == 1)):
            found[at[chosen]] = name
    cache_xyz, cache_segment = cache_sites[POSITION].to_numpy(dtype=float), cache_sites["segment_id"].to_numpy(dtype=np.int64)
    to_cache_site = nearest_on_segment(site_xyz, site_segment, cache_xyz, cache_segment)
    site_table = pd.DataFrame({
        "merge_id": sites.get("Merge_ID"), "gt_neuron": sites.get("GroundTruth_ID"), "segment_id": site_segment,
        "x_um": site_xyz[:, 0], "y_um": site_xyz[:, 1], "z_um": site_xyz[:, 2], "candidate_there": found,
        "nearest_labeled_1_um": distance["labeled 1"], "nearest_labeled_0_um": distance["labeled 0"],
        "nearest_candidate_um": np.minimum.reduce(list(distance.values())), "nearest_cache_site_um": to_cache_site})

    positives = candidates[candidates["label"] == 1].copy()
    positives["nearest_capsule_site_um"] = nearest_on_segment(
        positives[POSITION].to_numpy(dtype=float), positives["segment_id"].to_numpy(dtype=np.int64), site_xyz, site_segment)
    positives["at_a_site"] = (positives["nearest_capsule_site_um"] <= RADIUS_UM if reach is None
                              else positives["node_id"].isin(reach["node_id"])).astype(int)
    cache_to_site = nearest_on_segment(cache_xyz, cache_segment, site_xyz, site_segment)
    counts = {"capsule_sites": len(site_xyz),
              **{f"sites_{name.replace(' ', '_')}": int((found == name).sum()) for name in SITE_CLASSES},
              **{f"sites_with_a_candidate_within_{reach}_um": int((site_table["nearest_candidate_um"] <= reach).sum())
                 for reach in WIDER_UM},
              "sites_on_a_segment_without_candidates": int(np.isinf(site_table["nearest_candidate_um"]).sum()),
              "sites_with_a_cache_site": int((to_cache_site <= RADIUS_UM).sum()),
              "labeled_1": len(positives),
              "labeled_1_at_a_capsule_site": int(positives["at_a_site"].sum()),
              "labeled_1_within_100_um_of_a_site": int((positives["nearest_capsule_site_um"] <= 100).sum()),
              "cache_sites": len(cache_sites), "cache_sites_at_a_capsule_site": int((cache_to_site <= RADIUS_UM).sum())}
    return site_table, positives, counts


def at_capsule_sites(sites, candidates, evaluated, reach):
    """The merge candidates by the capsule: those at one of its merge sites (a node that reaches
    the site, ``merge_reach.csv``), with the label each carries, and how many lie on a segment the
    capsule evaluated at all; returns the candidates at a site and the counts."""
    site_xyz = site_positions(sites)
    site_segment = sites["Segment_ID"].to_numpy(dtype=np.int64) if len(sites) else np.zeros(0, dtype=np.int64)
    there = candidates[candidates["node_id"].isin(reach["node_id"])].copy()
    there["nearest_capsule_site_um"] = nearest_on_segment(
        there[POSITION].to_numpy(dtype=float), there["segment_id"].to_numpy(dtype=np.int64), site_xyz, site_segment)
    there["capsule_sites"] = reach["node_id"].value_counts().reindex(there["node_id"]).to_numpy()
    label = there["label"].to_numpy(dtype=float)
    on_evaluated = candidates["segment_id"].astype(str).isin(evaluated)
    counts = {"candidates_on_evaluated_segments": int(on_evaluated.sum()),
              "judgeable_on_evaluated_segments": int((on_evaluated & candidates["label"].notna()).sum()),
              "candidates_at_a_capsule_site": len(there),
              "at_a_capsule_site_labeled_1": int((label == 1).sum()), "at_a_capsule_site_labeled_0": int((label == 0).sum()),
              "at_a_capsule_site_not_judgeable": int(np.isnan(label).sum()),
              "at_a_capsule_site_by_family": {str(family): int(count)
                                              for family, count in there["candidate_family"].value_counts().items()}}
    return there, counts


def split_overlap(places, candidates, evaluated):
    """The capsule's splits against the split candidates, by the segments at a split's sides.

    A candidate is a pair of segments. A split is reached by the candidates that pair two of the
    segments at its sides; it takes the class of the best of them (labeled 1 before labeled 0 before
    not judgeable), ``none`` without one and ``one segment`` when all its sides are one segment.
    Returns the splits with their class and candidate, the candidates that reach a split, and the counts."""
    a, b = (candidates[name].to_numpy(dtype=np.int64) for name in ("segment_id_a", "segment_id_b"))
    row_of = {pair: row for row, pair in enumerate(zip(np.minimum(a, b).tolist(), np.maximum(a, b).tolist()))}
    label = candidates["label"].to_numpy(dtype=float)
    rank = np.where(label == 1, 0, np.where(label == 0, 1, 2))          # the order of SITE_CLASSES
    middle = sum(candidates[[f"{axis}_{side}_um" for axis in "xyz"]].to_numpy(dtype=float) for side in "ab") / 2
    centre, candidate_id = places[POSITION].to_numpy(dtype=float), candidates["candidate_id"].to_numpy()

    reached = np.zeros(len(candidates), dtype=np.int64)
    found, segments_at, chosen, distance = [], [], [], []
    for index, sides in enumerate(places["sides"].fillna("")):
        segments = sorted({int(segment_of(side)) for side in sides.split(";") if side})
        rows = [row_of[pair] for pair in combinations(segments, 2) if pair in row_of]
        reached[rows] += 1
        best = min(rows, key=lambda row: rank[row]) if rows else None
        found.append("one segment" if len(segments) < 2 else "none" if best is None else SITE_CLASSES[rank[best]])
        segments_at.append(len(segments))
        chosen.append(-1 if best is None else int(candidate_id[best]))
        distance.append(np.nan if best is None else float(np.linalg.norm(centre[index] - middle[best])))
    place_table = places.assign(segments=segments_at, candidate_there=found, candidate_id=chosen, candidate_um=distance)
    at_splits = candidates[reached > 0].assign(capsule_splits=reached[reached > 0])

    found, kind = np.array(found, dtype=object), places["kind"].to_numpy()
    with_one = np.isin(found, SITE_CLASSES[:3])
    listed = candidates["segment_id_a"].astype(str).isin(evaluated) & candidates["segment_id_b"].astype(str).isin(evaluated)
    hit = label[reached > 0]
    counts = {"places": len(places),
              **{f"places_{name}": int((kind == name).sum()) for name in ("stretch", "edge")},
              **{f"places_{name.replace(' ', '_')}": int((found == name).sum()) for name in (*SITE_CLASSES, "one segment")},
              "places_with_a_candidate": int(with_one.sum()),
              **{f"places_{name}_with_a_candidate": int((with_one & (kind == name)).sum()) for name in ("stretch", "edge")},
              "places_three_or_more_segments": int((np.array(segments_at) >= 3).sum()),
              "median_candidate_um": float(np.nanmedian(distance)) if with_one.any() else None,
              "candidates_between_evaluated_segments": int(listed.sum()),
              "candidates_at_a_capsule_split": int((reached > 0).sum()),
              "at_a_capsule_split_labeled_1": int((hit == 1).sum()), "at_a_capsule_split_labeled_0": int((hit == 0).sum()),
              "at_a_capsule_split_not_judgeable": int(np.isnan(hit).sum())}
    return place_table, at_splits, counts


def split_effect(directory, base_results, base_sites, chosen):
    """What the capsule counts after the joins of one folder, against the unedited graph. Nothing when
    the version's run on that graph has not been made: the graph's columns of the summary stay empty
    for the brain, and the summary's notes say so."""
    if not (directory / chosen["capsule"] / "run_info.json").exists():
        print(f"{directory}: no capsule run of {chosen['capsule']}, the columns of this graph are left empty")
        return {}
    record = json.loads((directory / "fragments.json").read_text())
    results, sites = load(capsule_version.capsule_of(directory, chosen))
    if sorted(results.index) != sorted(base_results.index):
        sys.exit(f"{directory}: not the ground-truth neurons of the unedited run")
    after = site_positions(sites)
    shared = len(match_sites(base_sites, after, RADIUS_UM))
    return {"chosen": record["joins"]["chosen"], "joins_made": record["joins"]["made"],
            "skipped_as_loops": record["joins"]["skipped_as_loops"],
            "joins_named_on_pieces": record["joins"]["named_on_pieces"], **totals(results),
            "merge_sites_added": len(after) - shared, "merge_sites_gone": len(base_sites) - shared}


def candidate_counts(record):
    return {kind: {key: record[kind][key] for key in ("candidates", "judgeable", "label_1")} for kind in ("merge", "split")}


def rule_reach(record):
    """What the rules reach of the cache's own ground truth (``candidate_rules.merge_audit`` / ``split_audit``):
    recorded merge sites with a candidate within the label radius and the claim radius of fragment
    cable, and pairs of cache segments that ground truth puts next to each other with a candidate."""
    merge, split = record["merge"]["rule_audit"], record["split"]["rule_audit"]
    return {"merge_sites": merge["n_sites"], "merge_sites_with_a_candidate": merge["n_sites_covered_at_label_radius"],
            "merge_sites_with_a_candidate_150_um": merge["n_sites_covered_at_claim_radius"],
            "split_pairs": split["n_reachable_truth_pairs"], "split_pairs_with_a_candidate": split["n_candidate_truth_pairs"]}


def compare(brain, results, chosen):
    """One brain. ``results`` is its folder, which holds what no version of the metric changes;
    ``capsule`` the chosen version's run on the unedited graph, ``out`` where that version's tables go."""
    record = json.loads((results / "candidates.json").read_text())
    capsule, out = capsule_version.capsule_of(results / "unedited", chosen), capsule_version.tables_of(results, chosen)
    base_results, sites = load(capsule)
    listed, again = (read_segments(folder / "segments_under_gt.txt") for folder in (results / "capsule_segments", capsule))
    in_cache, in_capsule = set(record["graph"]["gt_neuron_names"]), set(map(str, base_results.index))
    lacking = in_cache - in_capsule

    cache_sites = pd.read_csv(results / "gt_merge_sites.csv")
    candidates = pd.read_csv(results / "merge_candidates.csv.gz")
    if not (out / "merge_reach.csv").exists():
        sys.exit(f"{brain}: no merge_reach.csv: python -u candidate/merge_reach.py --brain {brain} --metric {chosen['name']}")
    reach, reach_record = pd.read_csv(out / "merge_reach.csv"), json.loads((out / "merge_reach.json").read_text())
    named = reach.drop_duplicates("site").set_index("site")["merge_id"].reindex(range(len(sites)))
    if reach_record["cache"]["bytes"] != record["cache"]["bytes"] or named.tolist() != sites["Merge_ID"].tolist():
        sys.exit(f"{brain}: merge_reach.csv is not of the present cache and capsule sites; run merge_reach.py again "
                 f"(--metric {chosen['name']})")
    site_table, positives, merge = merge_overlap(sites, candidates, cache_sites, reach)
    at_sites, by_capsule = at_capsule_sites(sites, candidates, listed, reach)
    merge.update({"sites_with_a_candidate": merge["capsule_sites"] - merge["sites_none"], **by_capsule,
                  "sites_at_a_branch": reach_record["sites_at_a_branch"], "sites_on_a_path": reach_record["sites_on_a_path"]})
    merge["cache_sites_found_on_a_neuron_the_capsule_lacks"] = int(cache_sites["gt_neuron"].isin(lacking).sum())
    site_table.to_csv(out / "merge_sites_vs_candidates.csv", index=False)
    at_sites.to_csv(out / "merge_candidates_at_capsule_sites.csv", index=False)
    positives.to_csv(out / "merge_labeled_1_vs_capsule.csv", index=False)

    pairs = pd.read_csv(results / "split_candidates.csv.gz", dtype={"named_by": str})
    named = pairs.loc[pairs["label"] == 1, "named_by"].fillna("")
    by_capsule = {}
    if (capsule / "split_places.csv").exists():
        places = pd.read_csv(capsule / "split_places.csv", dtype={"neuron": str, "sides": str})
        counted = base_results["# Splits"].astype(int)
        counted.index = counted.index.map(str)
        listed_per_neuron = places["neuron"].value_counts().reindex(counted.index, fill_value=0)
        if len(places) != int(counted.sum()) or not (listed_per_neuron.to_numpy() == counted.to_numpy()).all():
            sys.exit(f"{brain}: split_places.csv does not hold the splits of original_results.csv, neuron by neuron")
        place_table, at_splits, by_capsule = split_overlap(places, pairs, listed)
        place_table.to_csv(out / "split_places_vs_candidates.csv", index=False)
        at_splits.to_csv(out / "split_candidates_at_capsule_splits.csv", index=False)
    else:
        print(f"{brain}: no split_places.csv (run_capsule_original.py --split-places), splits by the joins only")
    base_sites = site_positions(sites)
    joined = json.loads((results / "joined/fragments.json").read_text())["candidates"]
    comparison = {
        "brain": brain, **capsule_version.record_of(chosen), "radius_um": RADIUS_UM,
        "merge_reach": {key: reach_record[key] for key in ("on_a_path_um", "at_a_branch_um")},
        "gt_neurons": {"cache": len(in_cache), "capsule": len(in_capsule), "only_in_cache": sorted(lacking),
                       "only_in_capsule": sorted(in_capsule - in_cache)},
        "segments_under_gt": len(listed), "segments_list_same_in_both_runs": listed == again,
        "candidates": candidate_counts(record), "reach": rule_reach(record),
        "unedited": totals(base_results), "merge": merge,
        "split": {**by_capsule, "labeled_1": joined["labeled_1"], "named_on_pieces": joined["named_on_pieces"],
                  "supported": joined["supported"], "min_support_um": joined["min_support_um"],
                  "labeled_1_named_only_by_neurons_the_capsule_lacks":
                      int(sum(set(names.split(";")) <= lacking for names in named)),
                  "joined": split_effect(results / "joined", base_results, base_sites, chosen),
                  "joined_s50": split_effect(results / "joined_s50", base_results, base_sites, chosen)}}
    (out / "comparison.json").write_text(json.dumps(comparison, indent=2))
    return comparison


def flat(comparison):
    """One row of summary.csv."""
    row = {"brain": comparison["brain"], "gt_neurons_cache": comparison["gt_neurons"]["cache"],
           "gt_neurons_capsule": comparison["gt_neurons"].get("capsule"),
           "gt_neurons_only_in_cache": ";".join(comparison["gt_neurons"].get("only_in_cache", [])),
           "gt_neurons_only_in_capsule": ";".join(comparison["gt_neurons"].get("only_in_capsule", []))}
    for kind in ("merge", "split"):
        row.update({f"{kind}_{key}": value for key, value in comparison["candidates"][kind].items()})
    row.update({f"reach_{key}": value for key, value in comparison["reach"].items()})
    row.update({f"unedited_{key}": value for key, value in comparison.get("unedited", {}).items()})
    row.update({f"merge_{key}": value for key, value in comparison.get("merge", {}).items() if not isinstance(value, dict)})
    row.update({f"merge_at_a_capsule_site_{family}": count
                for family, count in comparison.get("merge", {}).get("at_a_capsule_site_by_family", {}).items()})
    row.update({f"split_{key}": value for key, value in comparison.get("split", {}).items() if not isinstance(value, dict)})
    for name in ("joined", "joined_s50"):
        row.update({f"{name}_{key}": value for key, value in comparison.get("split", {}).get(name, {}).items()})
    return row


def markdown(table):
    """The tables of the README, from summary.csv's rows."""
    def cell(value, decimals):
        return "" if pd.isna(value) else f"{value:,.{decimals}f}"

    def rows(frame, columns, total=True):
        lines = ["| " + " | ".join(str(frame.loc[index, name]) if name == "brain" else cell(frame.loc[index, name], decimals)
                                   for name, decimals in columns) + " |" for index in frame.index]
        if total:
            lines.append("| all | " + " | ".join(cell(frame[name].sum(), decimals) for name, decimals in columns[1:]) + " |")
        return lines

    counts = [("brain", 0), ("gt_neurons_cache", 0), ("merge_candidates", 0), ("merge_judgeable", 0), ("merge_label_1", 0),
              ("split_candidates", 0), ("split_judgeable", 0), ("split_label_1", 0)]
    reach = [("brain", 0), ("reach_merge_sites", 0), ("reach_merge_sites_with_a_candidate", 0),
             ("reach_merge_sites_with_a_candidate_150_um", 0), ("reach_split_pairs", 0), ("reach_split_pairs_with_a_candidate", 0)]
    truth = [("brain", 0), ("merge_capsule_sites", 0), ("merge_sites_with_a_candidate", 0), ("merge_sites_none", 0),
             ("merge_sites_with_a_candidate_within_150_um", 0),
             ("merge_candidates", 0), ("merge_candidates_on_evaluated_segments", 0), ("merge_candidates_at_a_capsule_site", 0),
             ("merge_at_a_capsule_site_labeled_1", 0), ("merge_at_a_capsule_site_labeled_0", 0),
             ("merge_at_a_capsule_site_not_judgeable", 0)]
    merge = [("brain", 0), ("merge_capsule_sites", 0), ("merge_sites_labeled_1", 0), ("merge_sites_labeled_0", 0),
             ("merge_sites_not_judgeable", 0), ("merge_sites_none", 0), ("merge_sites_with_a_cache_site", 0),
             ("merge_labeled_1", 0), ("merge_labeled_1_at_a_capsule_site", 0)]
    reached = [("brain", 0), ("split_places", 0), ("split_places_with_a_candidate", 0), ("split_places_labeled_1", 0),
               ("split_places_labeled_0", 0), ("split_places_not_judgeable", 0), ("split_places_none", 0),
               ("split_places_one_segment", 0), ("split_candidates", 0), ("split_candidates_between_evaluated_segments", 0),
               ("split_candidates_at_a_capsule_split", 0), ("split_at_a_capsule_split_labeled_1", 0),
               ("split_at_a_capsule_split_labeled_0", 0), ("split_at_a_capsule_split_not_judgeable", 0)]
    split = [("brain", 0), ("unedited_splits", 0), ("split_labeled_1", 0),
             ("joined_joins_made", 0), ("joined_splits", 0), ("joined_merge_sites_added", 0),
             ("joined_s50_joins_made", 0), ("joined_s50_splits", 0), ("joined_s50_merge_sites_added", 0)]
    edges = [("brain", 0), ("unedited_merges", 0), ("joined_merges", 0), ("joined_s50_merges", 0),
             ("unedited_merged_edges_pct", 2), ("joined_merged_edges_pct", 2), ("joined_s50_merged_edges_pct", 2),
             ("unedited_edge_accuracy", 2), ("joined_edge_accuracy", 2), ("joined_s50_edge_accuracy", 2),
             ("unedited_erl_um", 0), ("joined_erl_um", 0), ("joined_s50_erl_um", 0)]
    judged = table[table["merge_capsule_sites"].notna()] if "merge_capsule_sites" in table else table.iloc[:0]
    placed = judged[judged["split_places"].notna()] if "split_places" in judged else judged.iloc[:0]
    notes = [f"* {row.brain}: the cache's ground truth has {row.gt_neurons_only_in_cache.replace(';', ', ')}, the "
             f"capsule's has not ({row.gt_neurons_capsule:.0f} of {row.gt_neurons_cache} neurons); "
             f"{row.split_labeled_1_named_only_by_neurons_the_capsule_lacks:.0f} of the {row.split_label_1:,} split "
             f"candidates labeled 1 are named by such a neuron alone, and "
             f"{row.merge_cache_sites_found_on_a_neuron_the_capsule_lacks:.0f} of the {row.merge_cache_sites:.0f} recorded "
             "merge sites were found on one."
             for row in judged.itertuples() if row.gt_neurons_only_in_cache]
    notes += [f"* {row.brain}: the capsule's ground truth has {row.gt_neurons_only_in_capsule.replace(';', ', ')}, the cache's has not."
              for row in judged.itertuples() if row.gt_neurons_only_in_capsule]
    notes += [f"* {row.brain}: no capsule results; candidate counts only." for row in table.itertuples()
              if row.brain not in set(judged["brain"])]
    notes += [f"* {row.brain}: no capsule run on the graph `{name}`; its columns of that graph are empty and the rows "
              "`all` leave the brain out there."
              for name in ("joined", "joined_s50") if f"{name}_splits" in judged
              for row in judged.itertuples() if pd.isna(getattr(row, f"{name}_splits"))]
    return "\n".join([
        "Candidates of the declared rules", "",
        "| Brain | GT neurons | Merge candidates | judgeable | labeled 1 | Split candidates | judgeable | labeled 1 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|", *rows(table, counts), "",
        "What the rules reach of the cache's own ground truth", "",
        "| Brain | Recorded merge sites | a candidate within 20 um of cable | within 150 um "
        "| Pairs of cache segments ground truth puts next to each other | with a candidate |",
        "|---|---:|---:|---:|---:|---:|", *rows(table, reach), "",
        "Merge: the candidates by the capsule (a merge is a candidate at a capsule site: a cut there removes the site's "
        "merge, `merge_reach.py`)", "",
        "| Brain | Capsule merge sites | with a candidate | without | a candidate of the segment within 150 um "
        "| Merge candidates | on a segment the capsule evaluated | at a capsule site | of those, labeled 1 | labeled 0 "
        "| not judgeable |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, truth), "",
        "Merge: the capsule's sites on the unedited graph against the labels of the candidates at them", "",
        "| Brain | Capsule merge sites | a candidate labeled 1 there | labeled 0 | not judgeable | no candidate "
        f"| a recorded cache site within {RADIUS_UM:g} um | Candidates labeled 1 | at a capsule site |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, merge), "",
        "Split: the candidates by the capsule (a split is reached when a candidate pairs two of the segments at its sides)", "",
        "| Brain | Capsule splits | with a candidate | of those, labeled 1 | labeled 0 | not judgeable | without "
        "| one segment at the sides | Split candidates | between two segments the capsule evaluated | at a capsule split "
        "| of those, labeled 1 | labeled 0 | not judgeable |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(placed, reached), "",
        "Split: the capsule's split count before and after the candidates labeled 1 are joined", "",
        "| Brain | Capsule splits | Candidates labeled 1 | Joins made | splits after | merge sites added "
        "| Joins made, 50 um | splits after | merge sites added |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, split), "",
        "Split: the capsule's other figures (unedited, joined, joined with 50 um); edge figures are means over neurons", "",
        "| Brain | Merges | joined | 50 um | % merged edges | joined | 50 um | Edge accuracy | joined | 50 um "
        "| ERL, um | joined | 50 um |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|", *rows(judged, edges, total=False), "",
        *notes, ""])


def main():
    options = parse_args()
    chosen = capsule_version.version(options.metric)
    done = []
    for brain in options.brains:
        results = options.results / brain
        if (results / "unedited" / chosen["capsule"] / "original/original_results.csv").exists():
            done.append(flat(compare(brain, results, chosen)))
        elif (results / "candidates.json").exists():
            record = json.loads((results / "candidates.json").read_text())
            done.append(flat({"brain": brain, "gt_neurons": {"cache": record["graph"]["gt_neurons"]},
                              "candidates": candidate_counts(record), "reach": rule_reach(record)}))
            print(f"{brain}: no capsule results, candidate counts only")
        else:
            print(f"{brain}: nothing yet, left out")
    if not done:
        sys.exit("no brain has results")
    table = pd.DataFrame(done)
    table.to_csv(options.results / f"{chosen['summary']}.csv", index=False)
    text = markdown(table)
    if capsule_version.record_of(chosen):
        text = f"By the capsule with {capsule_version.PACKAGE} at {chosen['commit']} (--metric {chosen['name']})\n\n" + text
    (options.results / f"{chosen['summary']}.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
