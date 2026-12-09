"""The rule of ``merge_trial16`` as ``rule_parts.py`` takes it apart (``--run merge_trial16``).

Its ``propose()`` puts a list together from parts in a fixed order: the declared rule, four kinds
of nodes taken out of it, five kinds of nodes added to it, and last a cover along every unbranched
run that replaces the listed path nodes by fewer. Of the five kinds added, the four after the
first are added only where no node listed before them lies near on their segment, so another order
would give other numbers.

What ``rule_parts.py`` reads here: the text the copy was written for (``RULE_SHA256``) and the step
the choice stored the rule's list under (``STEP``); the parts in the rule's order (``PARTS``), the
heads of their groups in the figure of the parts (``HEADS``) and its scales (``SCALES``), the
columns of the figures of places (``PLACES``); the copy of ``propose()`` that returns the nodes of
every part (``STAGED``: the statements of the rule's own ``propose()``, in their order and with
their fallbacks, and beside them what records), and ``stage_lists``, which makes the list after
each part from what the copy returned.
"""
import sys

import numpy as np

RULE_SHA256 = "fb9e823cb405e83b7edca65721aa57b550a4841199591770874e5a5a08664845"
STEP = "step_69"            # runs/merge_trial16/rescored/<STEP>: the rule's list on a search brain, as the choice stored it

# The parts of the rule's propose() in its order: (name, what the part does to the list, what it is, how the rule tells it).
PARTS = (
    ("declared", "start", "The declared rule",
     "branching nodes, and shaft nodes within 20 um of another segment's tip"),
    ("double_spur", "removes", "Branching nodes with two short twigs",
     "two or more arms that end in a tip within 30 um of path"),
    ("pointed_away", "removes", "Shaft nodes the near tips point away from",
     "every tip of another segment within 20 um points over 120 degrees away"),
    ("small_fragment", "removes", "Nodes of small fragments",
     "the fragment's bounding box has a diagonal under 150 um"),
    ("near_tip", "removes", "Path nodes near the tip of their run",
     "within 20 um of path of the tip the unbranched run ends in"),
    ("long_arms", "adds", "Branching nodes with three long arms",
     "left out by the declared rule's thinning; three arms with no tip within 50 um"),
    ("parting", "adds", "Where a run leaves another segment's side",
     "beside a parallel path of another segment (within 10 um) on one side, not on the other"),
    ("elbows", "adds", "Elbows of long runs",
     "of a run of 150 um or more the node farthest from the line through its ends"),
    ("long_edges", "adds", "Ends of long edges",
     "a path node at an edge over 6.5 um long, 50 um or more from a tip"),
    ("turns", "adds", "Turns of a run's course",
     "over 30 degrees between the chords to 100 um of path before and after"),
    ("cover", "replaces", "A cover along every run",
     "a run's listed path nodes give way to the fewest of its nodes that reach as far"),
)

# What the copy returns in one array: the lengths of these arrays and of the two checks, then the arrays.
ARRAYS = ("junctions", "shafts", "double_spur", "pointed_away", "small_fragment", "near_tip",
          "long_arms", "parting", "elbows", "long_edges", "turns", "final")
CHECKS = 2                  # the numbers of distinct nodes listed after the removals and before the cover

STAGED = '''

def propose(graph):
    """rule_parts.py: the propose() above with the nodes of every part kept. Its statements, in
    their order and with their fallbacks; the names cut_*, shafts_all and before are added."""
    empty = np.zeros(0, dtype=np.int64)
    kept_all = junctions(graph).astype(np.int64)
    shafts = shafts_at_tips(graph, kept_all).astype(np.int64)
    shafts_all = shafts
    cut_spur = cut_away = cut_tip = empty
    kept = kept_all
    try:
        adj = adjacency(graph)
    except Exception:
        adj = None
    if adj is not None:
        try:
            mask = double_spur(graph, kept, adj)
            kept, cut_spur = kept[~mask], kept[mask]
        except Exception:
            pass
        try:
            mask = pointed_away(graph, shafts, adj)
            shafts, cut_away = shafts[~mask], shafts[mask]
        except Exception:
            pass
    base = np.concatenate([kept, shafts]).astype(np.int64)
    small = small_fragment_mask(graph)
    base, cut_small = base[~small[base]], base[small[base]]
    try:
        neartip = near_tip_mask(graph)
        base, cut_tip = base[~neartip[base]], base[neartip[base]]
    except Exception:
        pass
    arms = empty
    if adj is not None:
        try:
            arms = long_arm_junctions(graph, adj, kept_all, small).astype(np.int64)
        except Exception:
            arms = empty
    try:
        layout = run_layout(graph)
    except Exception:
        layout = None
    parting = empty
    if adj is not None and layout is not None:
        try:
            parting = parting_nodes(graph, layout, adj, small).astype(np.int64)
        except Exception:
            parting = empty
    try:
        parting = uncovered(graph, parting, np.unique(np.concatenate([base, arms]).astype(np.int64)),
                            PART_COVER_UM)
    except Exception:
        pass
    elbows = run_elbows(graph).astype(np.int64)
    elbows = elbows[~small[elbows]]
    try:
        elbows = uncovered(graph, elbows,
                           np.unique(np.concatenate([base, arms, parting]).astype(np.int64)),
                           ELBOW_COVER_UM)
    except Exception:
        pass
    out = np.concatenate([base, arms, parting, elbows]).astype(np.int64)
    try:
        edges = long_edges(graph, small).astype(np.int64)
        edges = uncovered(graph, edges, np.unique(out), EDGE_COVER_UM)
    except Exception:
        edges = empty
    out = np.concatenate([out, edges]).astype(np.int64)
    try:
        if layout is not None:
            turns = course_turns_from_layout(graph, layout).astype(np.int64)
        else:
            turns = course_turns(graph).astype(np.int64)
        turns = turns[~small[turns]]
        turns = uncovered(graph, turns, np.unique(out), TURN_COVER_UM)
    except Exception:
        turns = empty
    result = np.concatenate([out, turns]).astype(np.int64)
    before = result
    try:
        result = prune_by_point_cover(graph, result, layout, adj).astype(np.int64)
    except Exception:
        try:
            result = prune_by_point_cover(graph, result, layout, adj, free=False).astype(np.int64)
        except Exception:
            try:
                result = prune_along_runs(graph, result, layout, adj).astype(np.int64)
            except Exception:
                try:
                    result = prune_along_runs(graph, result, layout, None).astype(np.int64)
                except Exception:
                    pass
    parts = [kept_all, shafts_all, cut_spur, cut_away, cut_small, cut_tip, arms, parting, elbows, edges, turns, result]
    head = [len(part) for part in parts] + [len(np.unique(base)), len(np.unique(before))]
    return np.concatenate([np.array(head, dtype=np.int64)] + [np.asarray(part, dtype=np.int64) for part in parts])
'''


# The figure of the parts: a head above the part of that number, and per column of bars its limits and its ticks.
HEADS = {1: "Taken out of the declared rule's list",
         5: "Added; all but the first only where no listed node of their segment lies near",
         10: "Last"}
SCALES = {"nodes": ((-0.98, 0.98), (-0.5, 0, 0.5)), "sites": ((0, 31), (0, 10, 20)), "score": ((0, 0.057), (0, 0.02, 0.04))}
# The figures of places: the parts a figure has a column for (by their number in PARTS), and its title.
PLACES = {"removed": ((1, 2, 3, 4), "the kinds of nodes it takes out of the declared rule's list, one place each"),
          "added": ((5, 6, 7, 8, 9, 10), "the kinds of nodes it adds, one place each, and its cover at one of these places")}


def stage_lists(brain, packed, declared):
    """The list after each part, from what the copy returned on a brain (its first list is checked
    against ``declared``, the declared rule's stored list, by ``rule_parts.checked``)."""
    head = len(ARRAYS) + CHECKS
    lengths, after_removals, before_cover = packed[:len(ARRAYS)], int(packed[head - 2]), int(packed[head - 1])
    if len(packed) != head + int(lengths.sum()):
        sys.exit(f"brain {brain}: the copy's array does not hold what its head counts "
                 f"(the evaluator reads no more than a quarter of a brain's nodes)")
    part = dict(zip(ARRAYS, np.split(packed[head:], np.cumsum(lengths)[:-1])))
    lists = [np.concatenate([part["junctions"], part["shafts"]])]
    if len(np.unique(lists[0])) != len(lists[0]):
        sys.exit(f"brain {brain}: a node is twice in the declared part, so a removal is not a difference of sets")
    for name in ARRAYS[2:6]:
        lists.append(lists[-1][~np.isin(lists[-1], part[name])])
    for name in ARRAYS[6:11]:
        lists.append(np.concatenate([lists[-1], part[name]]))
    lists.append(part["final"])
    if len(np.unique(lists[4])) != after_removals or len(np.unique(lists[9])) != before_cover:
        sys.exit(f"brain {brain}: the lists put together here are not those the rule had after its removals "
                 f"and before its cover")
    return lists
