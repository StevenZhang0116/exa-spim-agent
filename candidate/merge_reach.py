"""The nodes of the cache graph at which a cut removes a capsule merge site: what "a candidate at
a capsule merge site" means in this folder and in ``discovery/``.

The capsule (``MergeCountMetric`` of ``segmentation_skeleton_metrics``) counts a merge where a part
of a fragment runs more than 10 um from the neuron and ends in a tip more than 100 um from it, the
fragment having followed the neuron for at least 50 um of cable. The site is the node where the
two parts meet, moved to a branch point within 40 um. A cut at a candidate
(``evaluation/cut_merge_sites.py``, ``remove``) deletes the nodes within 12 um of path around it.
The nodes that reach a site are therefore:

* the site is a branch point: the nodes within 12 um of path, whose cut deletes the branch point
  and parts its arms;
* the site is on a path: the nodes of the same unbranched path within 50 um on either side, up to
  the first branch point, that node included. Such a cut leaves the part that strays less than
  50 um of the neuron, which the capsule does not count as following it.

This was measured by cutting and running the capsule again (``discovery/replay_cuts.py``, results
in ``discovery/README.md``); a cut 50 to 63 um along the path removed the merge as well and is
not counted here, which leaves a margin. A cut on the straying arm beside a branch point also
removes the merge and is not counted either: telling the arms apart takes ground truth.

Written: ``<results>/merge_reach.csv``, one row per site and node (``site``: the row of the site in
the capsule's ``original_merge_sites.csv`` of the unedited graph, counted from 0; ``merge_id``;
``node_id``; ``path_um``), and ``merge_reach.json``.

``--metric`` (``capsule_version.py``) names the version of the package whose sites are read:
``old``, the capsule's own, whose two files lie in the brain's folder, or ``new``, whose files go
into the brain's folder of that version and whose record says which commit the sites are of.
Without the option it is ``new`` since 2026-12-16. The two distances above were measured with the
capsule's own version only: for another version they are an assumption.

Run on a compute node in panda, from the repository root, after the capsule's run of the version
on the unedited graph (step 4):

    python -u candidate/merge_reach.py --brain 802449 --metric old
    python -u candidate/merge_reach.py --brain 802449
"""
import argparse
import heapq
import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
sys.path.insert(0, str(REPO / "evaluation"))
import capsule_version  # noqa: E402
from compare_capsule_runs import site_positions  # noqa: E402
from cut_merge_sites import ARBORIST_RADIUS_UM, within  # noqa: E402
from export_cache_fragments import load_cache  # noqa: E402

ON_A_PATH_UM = 50.0                     # the capsule's shortest stretch of following a neuron
AT_A_BRANCH_UM = ARBORIST_RADIUS_UM     # what a cut deletes around its node
SITE_NODE_UM = 5.0                      # a site is a node of its fragment; its position is rounded


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", required=True)
    parser.add_argument("--mcl", type=int, default=100)
    parser.add_argument("--results", type=Path, default=None, help="the brain's folder (default candidate/results/<brain>)")
    capsule_version.add_option(parser)
    return parser.parse_args()


def around(graph, xyz, root, radius):
    """``{node: um of path from root}`` for the nodes within ``radius``: the nodes a cut at ``root``
    deletes when it has no other branch point inside (``cut_merge_sites.within``)."""
    best, heap = {root: 0.0}, [(0.0, root)]
    while heap:
        length, node = heapq.heappop(heap)
        if length > best[node]:
            continue
        for other in graph.adj[node]:
            further = length + float(np.linalg.norm(xyz[node] - xyz[other]))
            if further <= radius and further < best.get(other, np.inf):
                best[other] = further
                heapq.heappush(heap, (further, other))
    if set(best) != within(graph, xyz, root, radius):
        sys.exit(f"node {root}: not the nodes cut_merge_sites.within gives")
    return best


def along_path(graph, xyz, start, limit):
    """``{node: um of path from start}`` for the unbranched path through ``start``: up to ``limit``
    on either side and to the first branch point or tip, which is included."""
    found = {start: 0.0}
    for first in graph.adj[start]:
        previous, node, length = start, first, float(np.linalg.norm(xyz[first] - xyz[start]))
        while length <= limit:
            found[node] = min(length, found.get(node, np.inf))
            if len(graph.adj[node]) != 2:
                break
            following = next(other for other in graph.adj[node] if other != previous)
            length += float(np.linalg.norm(xyz[following] - xyz[node]))
            previous, node = node, following
    return found


def reach(graph, sites):
    """One row per site and node that reaches it, and the per-site record (its node, the node's
    degree, how far the node lies from the position the capsule gives)."""
    xyz = np.asarray(graph.node_xyz, dtype=float)
    component_of = np.asarray(graph.node_component_id, dtype=np.int64)
    names = graph.component_id_to_swc_id
    component_named = {str(names[component]): component for component in np.unique(component_of).tolist()}
    order = np.argsort(component_of, kind="stable")
    ordered = component_of[order]
    rows, record = [], []
    for index, (name, merge_id, position) in enumerate(zip(sites["Fragment_Name"], sites["Merge_ID"], site_positions(sites))):
        if name not in component_named:
            sys.exit(f"site {merge_id}: the cache graph has no fragment {name}")
        component = component_named[name]
        nodes = order[np.searchsorted(ordered, component, "left"):np.searchsorted(ordered, component, "right")]
        nodes = nodes[np.fromiter((graph.has_node(int(node)) for node in nodes), dtype=bool, count=len(nodes))]
        gap = np.linalg.norm(xyz[nodes] - position, axis=1)
        node, degree = int(nodes[gap.argmin()]), len(graph.adj[int(nodes[gap.argmin()])])
        if gap.min() > SITE_NODE_UM:
            sys.exit(f"site {merge_id}: the nearest node of fragment {name} is {gap.min():.1f} um away")
        found = around(graph, xyz, node, AT_A_BRANCH_UM) if degree >= 3 else along_path(graph, xyz, node, ON_A_PATH_UM)
        rows += [{"site": index, "merge_id": merge_id, "node_id": int(other), "path_um": round(length, 3)}
                 for other, length in sorted(found.items(), key=lambda item: (item[1], item[0]))]
        record.append({"site": index, "node_id": node, "degree": degree, "um_to_node": float(gap.min()), "nodes": len(found)})
    return pd.DataFrame(rows, columns=["site", "merge_id", "node_id", "path_um"]), pd.DataFrame(record)


def main():
    options = parse_args()
    results = options.results or RESULTS / options.brain
    chosen = capsule_version.version(options.metric)
    capsule, out = capsule_version.capsule_of(results / "unedited", chosen), capsule_version.tables_of(results, chosen)
    sites = pd.read_csv(capsule / "original/original_merge_sites.csv", dtype={"Fragment_Name": str})
    cache, payload = load_cache(options.brain, options.mcl)
    stored = json.loads((results / "candidates.json").read_text())["cache"]
    if stored["bytes"] != cache.stat().st_size:
        sys.exit(f"{results / 'candidates.json'} was not computed from the present cache file")
    table, record = reach(payload["fragments_graph"], sites)
    table.to_csv(out / "merge_reach.csv", index=False)
    branch = record["degree"] >= 3
    summary = {"brain": options.brain, "date": datetime.now().astimezone().isoformat(timespec="seconds"),
               **capsule_version.record_of(chosen),
               "cache": {key: stored[key] for key in ("bytes", "modified", "sha256") if key in stored},
               "on_a_path_um": ON_A_PATH_UM, "at_a_branch_um": AT_A_BRANCH_UM,
               "sites": len(record), "sites_at_a_branch": int(branch.sum()), "sites_on_a_path": int((~branch).sum()),
               "rows": len(table), "nodes_per_site_at_a_branch": float(record.loc[branch, "nodes"].mean()) if branch.any() else None,
               "nodes_per_site_on_a_path": float(record.loc[~branch, "nodes"].mean()) if (~branch).any() else None,
               "farthest_site_from_its_node_um": float(record["um_to_node"].max()) if len(record) else None}
    (out / "merge_reach.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
