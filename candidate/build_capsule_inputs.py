"""Write a brain's cache graph for the capsule: unedited, and with the split candidates labeled 1 joined.

The capsule (``evaluation/run_capsule_original.py``) counts merges and splits of a set of
fragment SWCs against ground truth. To judge the candidates by what it counts, it needs the graph
the candidates live on, the fragment graph of the labeled cache:

* ``unedited/fragments.zip``: the cache's fragments of the segments under ground truth. Its merge
  sites are set against the merge candidates by the nodes at which a cut removes a site
  (``merge_reach.py``, then ``compare_with_capsule.py``).
* ``joined/fragments.zip``: the same graph after every split candidate labeled 1 is joined by an
  edge between the two nodes of its closest occurrence, closest first; a join between two pieces
  that earlier joins already connect is skipped. The splits that disappear after these joins
  measure what joining the candidates does (which of the capsule's splits a candidate reaches is
  counted from the places ``run_capsule_original.py --split-places`` keeps).
* ``joined_s50/fragments.zip``: only the candidates in which each of the two pieces labels at
  least 50 um of the neuron's ground truth, the length the capsule's merge count asks before it
  takes a fragment as on a neuron (``join_split_candidates.py --min-support-um``).

A candidate's label belongs to its pair of segments; a join connects two pieces (connected
components). ``named_on_pieces`` in the joins file says whether ground truth puts those two
pieces next to each other (``candidate_rules.split_truth`` carried to pieces, as
``join_split_candidates.py --truth labels`` does); ``supported`` adds the 50 um condition.

Read: the cache, ``split_candidates.csv.gz`` of ``enumerate_candidates.py`` and the list of
segments under ground truth (``run_capsule_original.py --segments-only``). Each folder also gets
``fragments.json`` (counts), and the joined ones ``fragments_joins.csv`` and
``fragments_connections.txt`` (the joined SWC pairs, which the capsule needs).

Run on a compute node in panda, from the repository root:

    python -u candidate/build_capsule_inputs.py --brain 802449
"""
import argparse
import csv
import json
import sys
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
sys.path.insert(0, str(REPO / "evaluation"))
sys.path.insert(0, str(REPO))
from export_cache_fragments import cache_record, load_cache, read_segments, write_fragments  # noqa: E402
from join_split_candidates import find, ground_truth_pieces, node_state, piece_truth  # noqa: E402
from proofreader_evolve.harness import candidate_pools  # noqa: E402

CAPSULE_ANISOTROPY = (0.748, 0.748, 1.0)        # um per voxel in neuron_proofreading_evaluation.datamodules
SUPPORT_UM = 50.0                               # MergeCountMetric.min_intersection_length


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", required=True)
    parser.add_argument("--mcl", type=int, default=100)
    parser.add_argument("--results", type=Path, default=None, help="default candidate/results/<brain>")
    return parser.parse_args()


def labeled_pairs(table, graph, state, truth, supported):
    """The split candidates labeled 1, closest first, each with its two pieces and whether ground
    truth names that pair of pieces, with and without the support condition. Stops when a row does
    not describe this graph."""
    _, segment, present, _, piece, _ = state
    xyz = np.asarray(graph.node_xyz, dtype=float)
    rows = table[table["label"] == 1].sort_values(["gap_um", "candidate_id"]).reset_index(drop=True)
    a, b = rows["node_id_a"].to_numpy(dtype=np.int64), rows["node_id_b"].to_numpy(dtype=np.int64)
    gap = np.linalg.norm(xyz[a] - xyz[b], axis=1)
    same = ((segment[a] == rows["segment_id_a"].to_numpy()) & (segment[b] == rows["segment_id_b"].to_numpy())
            & present[a] & present[b] & (np.abs(gap - rows["gap_um"].to_numpy()) <= 0.05))
    if not same.all():
        sys.exit(f"{int((~same).sum())} candidates do not match the cache graph (segments or gap): "
                 "split_candidates.csv.gz was written from another cache")
    pairs = [tuple(sorted((int(piece[i]), int(piece[j])))) for i, j in zip(a.tolist(), b.tolist())]
    rows["piece_a"], rows["piece_b"] = [pair[0] for pair in pairs], [pair[1] for pair in pairs]
    rows["named_on_pieces"] = [int(pair in truth) for pair in pairs]
    rows["supported"] = [int(pair in supported) for pair in pairs]
    return rows


def join(graph, rows, state):
    """Join the rows in their order; returns the joins made, the edges added and the loops skipped."""
    component_of, segment, _, _, _, _ = state
    names, xyz = graph.component_id_to_swc_id, np.asarray(graph.node_xyz, dtype=float)
    parent, joins, added, loops = {}, [], [], 0
    for row in rows.itertuples():
        a, b = find(parent, int(row.piece_a)), find(parent, int(row.piece_b))
        if a == b:
            loops += 1
            continue
        parent[a] = b
        node_a, node_b = int(row.node_id_a), int(row.node_id_b)
        nx.Graph.add_edge(graph, node_a, node_b)
        added.append((node_a, node_b))
        joins.append({"candidate_id": int(row.candidate_id), "node_id_a": node_a, "node_id_b": node_b,
                      "gap_um": round(float(row.gap_um), 3), "swc_a": names[int(component_of[node_a])],
                      "swc_b": names[int(component_of[node_b])],
                      "named_on_pieces": int(row.named_on_pieces), "supported": int(row.supported),
                      "x_um": round(float(xyz[node_a, 0]), 1), "y_um": round(float(xyz[node_a, 1]), 1),
                      "z_um": round(float(xyz[node_a, 2]), 1)})
    return joins, added, loops


def main():
    options = parse_args()
    results = options.results or RESULTS / options.brain
    cache, payload = load_cache(options.brain, options.mcl)
    if tuple(payload["anisotropy"]) != CAPSULE_ANISOTROPY:
        sys.exit(f"the cache has {payload['anisotropy']} um per voxel, the capsule reads labels with {CAPSULE_ANISOTROPY}")
    listed = json.loads((results / "candidates.json").read_text())["cache"]
    if listed["bytes"] != cache.stat().st_size:
        sys.exit(f"{cache} is not the file the candidates of {results} were enumerated from")
    graph = payload["fragments_graph"]
    wanted = read_segments(results / "capsule_segments/segments_under_gt.txt")
    record = cache_record(options.brain, cache, payload)

    summary = {**record, **write_fragments(graph, wanted, results / "unedited/fragments.zip")}
    (results / "unedited/fragments.json").write_text(json.dumps(summary, indent=2))
    print(f"unedited: {summary['components_written']} fragments of {summary['segments_in_cache']} segments "
          f"(of {summary['segments_requested']} under ground truth)", flush=True)

    state = node_state(graph, [])
    _, segment, present, _, piece, _ = state
    rules = candidate_pools.rules()
    xyz = np.asarray(graph.node_xyz, dtype=float)
    canonical, gt_piece, gt_counts = ground_truth_pieces(payload, xyz, segment, present, piece, "labels")
    truth, _ = piece_truth(rules, payload, canonical, gt_piece, "labels", 0.0)
    supported, dropped = piece_truth(rules, payload, canonical, gt_piece, "labels", SUPPORT_UM)
    rows = labeled_pairs(pd.read_csv(results / "split_candidates.csv.gz", dtype={"named_by": str}), graph, state, truth,
                         supported)
    print(f"split candidates labeled 1: {len(rows)}; ground truth names their two pieces: "
          f"{int(rows['named_on_pieces'].sum())}; with {SUPPORT_UM:g} um on both pieces: {int(rows['supported'].sum())}",
          flush=True)

    # The supported subset first, then every labeled candidate, each on the unedited graph.
    for name, chosen in (("joined_s50", rows[rows["supported"] == 1]), ("joined", rows)):
        joins, added, loops = join(graph, chosen, state)
        out = results / name / "fragments.zip"
        summary = {**record, "split_rule": candidate_pools.load_pool_policies()["split"]["config_id"],
                   "candidates": {"labeled_1": len(rows), "named_on_pieces": int(rows["named_on_pieces"].sum()),
                                  "supported": int(rows["supported"].sum()), "min_support_um": SUPPORT_UM,
                                  "neuron_pairs_dropped_for_support": dropped, **gt_counts},
                   "joins": {"selection": "label 1" + (f", {SUPPORT_UM:g} um on both pieces" if name == "joined_s50" else ""),
                             "chosen": len(chosen), "made": len(joins), "skipped_as_loops": loops,
                             "named_on_pieces": sum(item["named_on_pieces"] for item in joins)},
                   **write_fragments(graph, wanted, out)}
        with out.with_name("fragments_joins.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(joins[0]) if joins else ["candidate_id"])
            writer.writeheader()
            writer.writerows(joins)
        out.with_name("fragments_connections.txt").write_text("".join(f"{item['swc_a']}, {item['swc_b']}\n" for item in joins))
        out.with_suffix(".json").write_text(json.dumps(summary, indent=2))
        print(f"{name}: {len(joins)} joins made, {loops} skipped as loops, {summary['components_written']} fragments written",
              flush=True)
        nx.Graph.remove_edges_from(graph, added)


if __name__ == "__main__":
    main()
