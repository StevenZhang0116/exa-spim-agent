"""The rule of ``merge_trial23`` as ``rule_parts.py`` takes it apart (``--run merge_trial23``).

Its ``propose()`` puts a list together from parts in a fixed order: the declared rule's two
families as the rule computes them, which differ from the declared rule's by one condition on the
shaft nodes; three kinds of nodes taken out of them; eight kinds of nodes added, the seven kinds of
path nodes only where no node listed before them lies within 10 um on their segment (20 um for the
nodes a tip points at; so another order would give other numbers) and the branching nodes where
not listed, two of the kinds capped at a share of a brain's nodes; then branching nodes dropped
where listed path nodes stand in for them; and last a cover along every unbranched run that
replaces the listed path nodes by fewer.

Two things differ from the rule of ``merge_trial16`` in how the parts are counted. The rule does
not compute the declared rule's list: the first list here is the declared rule's stored list
(``references/merge/declared``), and the second is the rule's own two families, so the first part
is what the rule's condition on the shaft nodes changes, with the thinning after it. And the rule
takes branching nodes with two short twigs and path nodes near a tip out by one mask
(``drop_mask``); the two kinds are told apart here by the node's degree, three or more for the
first and two for the second, which is how the mask is made.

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

RULE_SHA256 = "f0c602f4a8df6baea6b26c4f4372fe325c8f2c117bd4eac377114a6d22a60c5c"
STEP = "step_73"            # runs/merge_trial23/rescored/<STEP>: the rule's list on a search brain, as the choice stored it

# The parts of the rule's propose() in its order: (name, what the part does to the list, what it is, how the rule tells it).
PARTS = (
    ("declared", "start", "The declared rule",
     "branching nodes, and shaft nodes within 20 um of another segment's tip"),
    ("pointed_away", "removes", "Shaft nodes the near tips point away from",
     "every tip of another segment within 20 um points over 120 degrees away; thinned after it"),
    ("small_fragment", "removes", "Nodes of small fragments",
     "the fragment's bounding box has a diagonal under 150 um"),
    ("double_spur", "removes", "Branching nodes with two short twigs",
     "two or more arms that end in a tip within 30 um of path"),
    ("near_tip", "removes", "Path nodes near the tip of their run",
     "within 20 um of path of the tip the unbranched run ends in"),
    ("turns", "adds", "Turns of a run's course",
     "over 30 degrees between the chords to 100 um of path before and after; one per 40 um"),
    ("parting", "adds", "Where a run leaves another segment's side",
     "beside a parallel path of another segment (within 10 um) on one side, not on the other"),
    ("long_arms", "adds", "Branching nodes with three long arms",
     "left out by the declared rule's thinning; three arms of 50 um or more"),
    ("elbows", "adds", "Elbows of long runs",
     "of a run of 300 um or more the node farthest from the line through its ends"),
    ("long_edges", "adds", "Ends of long edges",
     "a path node at an edge over 6.5 um long, 50 um or more from a tip"),
    ("straightness", "adds", "Where a run's straightness changes",
     "the straightness over 60 um of path before and after differs by more than 0.1"),
    ("ahead_of_tip", "adds", "Path nodes a tip points at from afar",
     "20 to 35 um ahead of another segment's tip, within 26 degrees of its direction"),
    ("seam", "adds", "Bends at the planes where tips pile up",
     "a bend of 10 degrees or more within 4 um of one of these evenly spaced planes"),
    ("subsumed", "removes", "Branching nodes that path nodes stand in for",
     "a listed path node within 11.5 um of path, and on every arm one that reaches as far"),
    ("cover", "replaces", "A cover along every run",
     "a run's listed path nodes give way to the fewest of its nodes that reach as far"),
)

# What the copy returns in one array: the lengths of these arrays and of the two checks, then the arrays.
ARRAYS = ("junctions", "shafts", "small_fragment", "double_spur", "near_tip", "turns", "parting", "long_arms", "elbows",
          "long_edges", "straightness", "ahead_of_tip", "seam", "after_subsumed", "final")
CHECKS = 2                  # the numbers of nodes listed after the removals and before the last two parts

STAGED = '''

def propose(graph):
    """rule_parts.py: the propose() above with the nodes of every part kept. Its statements, in
    their order and with their fallbacks; the names shafts, base0, base1, cut_*, added, taken, count,
    before and subsumed are added."""
    sk = Skeleton(graph)
    drop = drop_mask(sk)

    kept = junctions(sk)
    shafts = shafts_at_tips(sk, kept)
    base0 = np.concatenate([kept, shafts]).astype(np.int64)
    base1 = base0[~sk.small[base0]]
    base = base1[~drop[base1]]
    cut_small = base0[sk.small[base0]]
    cut_drop = base1[drop[base1]]
    cut_spur = cut_drop[sk.deg[cut_drop] >= 3]
    cut_tip = cut_drop[sk.deg[cut_drop] < 3]

    ang100 = None
    if sk.has_runs:
        try:
            ang100 = turn_angles(sk, TURN_WALK_UM)
        except Exception:
            ang100 = None

    out = CandidateList(sk)
    out.add(base, mode="none")
    added = []

    def taken(count):
        added.append(out.parts[-1] if len(out.parts) > count else EMPTY)

    count = len(out.parts)
    if ang100 is not None:
        out.add(safe(turn_nodes, sk, ang100))
    taken(count)
    count = len(out.parts)
    out.add(safe(leaving_nodes, sk))
    taken(count)
    count = len(out.parts)
    out.add(safe(long_arm_branches, sk, drop), mode="exact")
    taken(count)
    count = len(out.parts)
    out.add(safe(elbow_nodes, sk))
    taken(count)
    count = len(out.parts)
    out.add(safe(long_edge_nodes, sk))
    taken(count)
    count = len(out.parts)
    out.add(safe(straight_change_nodes, sk))
    taken(count)
    count = len(out.parts)
    try:
        out.add(safe(far_tip_nodes, sk), radius=NMS_UM, cap=FAR_CAP * sk.n)
    except Exception:
        pass
    taken(count)
    count = len(out.parts)
    try:
        out.add(safe(seam_kink_nodes, sk, drop, out.nodes), radius=DEDUP_UM,
                cap=SEAM_CAP * sk.n)
    except Exception:
        pass
    taken(count)
    lst = out.nodes
    before = lst
    try:
        lst = subsume_junctions(sk, lst)
    except Exception:
        lst = out.nodes
    subsumed = np.asarray(lst, dtype=np.int64)
    try:
        lst = trim_by_run_cover(sk, lst)
    except Exception:
        pass
    result = np.asarray(lst, dtype=np.int64)
    parts = [kept, shafts, cut_small, cut_spur, cut_tip] + added + [subsumed, result]
    head = [len(part) for part in parts] + [len(base), len(before)]
    return np.concatenate([np.array(head, dtype=np.int64)] + [np.asarray(part, dtype=np.int64) for part in parts])
'''


# The figure of the parts: a head above the part of that number, and per column of bars its limits and its ticks.
HEADS = {1: "Taken out of the declared rule's list",
         5: "Added, in this order; path nodes only where no listed node of their segment lies near",
         13: "Last"}
SCALES = {"nodes": ((-1.7, 1.7), (-1, 0, 1)), "sites": ((0, 31), (0, 10, 20)), "score": ((-0.012, 0.09), (0, 0.03, 0.06))}
# The figures of places: the parts a figure has a column for (by their number in PARTS), and its title.
PLACES = {"removed": ((1, 2, 3, 4, 13), "the kinds of nodes it takes off the list, one place each"),
          "added": ((5, 6, 7, 8, 9, 10, 11, 12, 14), "the kinds of nodes it adds, one place each, and its cover at one of these places")}


def stage_lists(brain, packed, declared):
    """The list after each part, from what the copy returned on a brain; the first is ``declared``,
    the declared rule's stored list, and the second the rule's own two families."""
    head = len(ARRAYS) + CHECKS
    lengths, after_removals, before_last = packed[:len(ARRAYS)], int(packed[head - 2]), int(packed[head - 1])
    if len(packed) != head + int(lengths.sum()):
        sys.exit(f"brain {brain}: the copy's array does not hold what its head counts "
                 f"(the evaluator reads no more than a quarter of a brain's nodes)")
    part = dict(zip(ARRAYS, np.split(packed[head:], np.cumsum(lengths)[:-1])))
    lists = [declared, np.concatenate([part["junctions"], part["shafts"]])]
    if len(np.unique(lists[1])) != len(lists[1]):
        sys.exit(f"brain {brain}: a node is twice in the rule's two families, so a removal is not a difference of sets")
    print(f"brain {brain}: the rule's own two families: {len(part['junctions'])} branching nodes "
          f"({int((~np.isin(part['junctions'], declared)).sum())} of them not in the declared rule's list) and "
          f"{len(part['shafts'])} shaft nodes ({int((~np.isin(part['shafts'], declared)).sum())} not in it); "
          f"the declared rule's list has {len(declared)}", flush=True)
    for name in ARRAYS[2:5]:
        lists.append(lists[-1][~np.isin(lists[-1], part[name])])
    if len(lists[-1]) != after_removals:
        sys.exit(f"brain {brain}: the list put together here is not the one the rule had after its removals")
    for name in ARRAYS[5:13]:
        lists.append(np.concatenate([lists[-1], part[name]]))
    if len(lists[-1]) != before_last:
        sys.exit(f"brain {brain}: the list put together here is not the one the rule had before its last two parts")
    return lists + [part["after_subsumed"], part["final"]]
