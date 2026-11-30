"""The declared split rule (``tip_to_any_node|r=80|k=2``) written as a candidate rule.

From every fragment tip (a node of degree 1), the nearest node of each other segment within
RADIUS_UM is found, and the PARTNERS nearest of those segments are kept (None keeps them all). A
row pairs the tip with that node, so it proposes the tip's segment and the other segment. Rows are
returned in the order ORDER: "gap" (the shortest distance between tip and node first) or "random".

With the constants as they stand this is the rule in force (``candidate_rules.pair_occurrences``);
on every brain it returns exactly the candidates that rule stores. The other reference lines of
the search are this file with other constants (``reference_lines.py``).
"""
import numpy as np
from scipy.spatial import cKDTree

RADIUS_UM = 80.0
PARTNERS = 2
ORDER = "gap"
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


def propose(graph):
    tips = np.flatnonzero((graph.degree == 1) & (graph.segment > 0))
    anchor, node, gap = nearest_segments(graph, tips, RADIUS_UM, PARTNERS)
    order = np.random.default_rng(0).permutation(len(gap)) if ORDER == "random" else np.argsort(gap, kind="stable")
    return np.stack([anchor[order], node[order]], axis=1)
