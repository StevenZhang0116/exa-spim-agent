"""The declared merge rule (``junction+tip_to_shaft|nms=20|gap=20|k=2|r=150``) written as a candidate rule.

Two families of nodes, as in ``candidate_rules.merge_candidate_nodes``:

* junctions: every node of degree 3 or more, thinned on its segment so that no two kept junctions
  of one segment lie within NMS_UM of each other (the higher degree first, then the lower node index);
* shaft nodes at a tip: every fragment tip is paired with the nearest node of each of its
  TIP_PARTNERS nearest other segments; such a node that is not itself a tip and lies within
  TIP_GAP_UM of the tip is a candidate, unless a kept junction of its segment lies within NMS_UM;
  the rest are thinned the same way, the smallest gap first.

The junctions are returned first, then the shaft nodes. On every brain this returns exactly the
candidates the rule in force stores.
"""
import numpy as np
from scipy.spatial import cKDTree

NMS_UM = 20.0
TIP_GAP_UM = 20.0
TIP_PARTNERS = 2
SLACK_UM = 1e-6            # the search reaches this much past the gap; the gap itself is tested exactly
TIPS_AT_A_TIME = 20000


def nearest_segments(graph, anchors, radius, partners):
    """``(anchor, node, gap)``: for each anchor node, the nearest node of each other segment within
    ``radius``, for its ``partners`` nearest segments. Equal gaps are ordered by segment, then node."""
    valid = np.flatnonzero(graph.segment > 0)
    tree = cKDTree(graph.xyz[valid])
    found = []
    for start in range(0, len(anchors), TIPS_AT_A_TIME):
        some = anchors[start:start + TIPS_AT_A_TIME]
        near = cKDTree(graph.xyz[some]).sparse_distance_matrix(tree, radius, output_type="ndarray")
        anchor, node, gap = some[near["i"]], valid[near["j"]], near["v"]
        other = graph.segment[node] != graph.segment[anchor]
        anchor, node, gap = anchor[other], node[other], gap[other]
        segment = graph.segment[node]
        order = np.lexsort((node, gap, segment, anchor))             # per anchor and segment, the nearest node first
        anchor, node, gap, segment = anchor[order], node[order], gap[order], segment[order]
        first = np.ones(len(anchor), dtype=bool)
        first[1:] = (anchor[1:] != anchor[:-1]) | (segment[1:] != segment[:-1])
        anchor, node, gap, segment = anchor[first], node[first], gap[first], segment[first]
        order = np.lexsort((node, segment, gap, anchor))             # per anchor, the nearest segment first
        anchor, node, gap = anchor[order], node[order], gap[order]
        if partners is not None and len(anchor):
            starts = np.flatnonzero(np.r_[True, anchor[1:] != anchor[:-1]])
            rank = np.arange(len(anchor)) - np.repeat(starts, np.diff(np.r_[starts, len(anchor)]))
            anchor, node, gap = anchor[rank < partners], node[rank < partners], gap[rank < partners]
        found.append((anchor, node, gap))
    if not found:
        return np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64), np.zeros(0)
    return tuple(np.concatenate(column) for column in zip(*found))


def thinned(graph, nodes):
    """The nodes that survive, taken in the given order: a kept node suppresses every later node
    of its own segment within NMS_UM."""
    if not len(nodes):
        return np.zeros(0, dtype=np.int64)
    near = cKDTree(graph.xyz[nodes]).query_ball_point(graph.xyz[nodes], r=NMS_UM)
    segment, suppressed, kept = graph.segment[nodes], np.zeros(len(nodes), dtype=bool), []
    for index in range(len(nodes)):
        if suppressed[index]:
            continue
        kept.append(index)
        for other in near[index]:
            if segment[other] == segment[index]:
                suppressed[other] = True
    return nodes[np.array(kept, dtype=np.int64)]


def junctions(graph):
    nodes = np.flatnonzero((graph.degree >= 3) & (graph.segment > 0))
    return thinned(graph, nodes[np.lexsort((nodes, -graph.degree[nodes]))])


def shafts_at_tips(graph, kept_junctions):
    tips = np.flatnonzero((graph.degree == 1) & (graph.segment > 0))
    _, node, gap = nearest_segments(graph, tips, TIP_GAP_UM + SLACK_UM, TIP_PARTNERS)
    use = (graph.degree[node] != 1) & (gap <= TIP_GAP_UM)
    node, gap = node[use], gap[use]
    order = np.lexsort((gap, node))                                   # each shaft node once, with its smallest gap
    node, gap = node[order], gap[order]
    first = np.ones(len(node), dtype=bool)
    first[1:] = node[1:] != node[:-1]
    node, gap = node[first], gap[first]
    if len(kept_junctions) and len(node):
        near = cKDTree(graph.xyz[kept_junctions]).query_ball_point(graph.xyz[node], r=NMS_UM)
        covered = np.fromiter((any(graph.segment[kept_junctions[j]] == graph.segment[n] for j in hits)
                               for n, hits in zip(node, near)), dtype=bool, count=len(node))
        node, gap = node[~covered], gap[~covered]
    return thinned(graph, node[np.lexsort((node, gap))])


def propose(graph):
    kept = junctions(graph)
    return np.concatenate([kept, shafts_at_tips(graph, kept)])
