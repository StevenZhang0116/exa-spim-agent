"""The rule of ``merge_trial16`` taken apart: what each part of it adds to the list or takes from it.

The rule a search chose is one long file, and its ``propose()`` puts a list together from parts
in a fixed order: the declared rule, four kinds of nodes taken out of it, five kinds of nodes
added to it, and last a cover along every unbranched run that replaces the listed path nodes by
fewer. This script says what each part does on the four search brains, in numbers and in
pictures. It is written for this one rule (``RULE_SHA256``) and reads nothing of the brains that
choose or of the test brain.

``--measure`` runs the rule once more with its ``propose()`` replaced by a copy that returns the
nodes of every part (``STAGED``: the statements of the rule's own ``propose()``, in their order
and with their fallbacks, and beside them what records), the way any rule is run: by
``rule_evaluator.run_rule``, each brain in a process closed in by the sandbox. The list after each
part is scored as the evaluator scores a rule's list (all of it, less the price of its nodes).
Two things are checked before anything is written: the last list is, node for node and in the same
order, the list the choice stored for the rule (``runs/merge_trial16/rescored/step_69``), and the
first is the declared rule's (``references/merge/declared``). It writes, under
``results/rule_parts/merge_trial16/`` (not tracked):

* ``parts.csv``: per brain and for the four together (``brain`` ``all``), after each part: the
  nodes listed and their share of the brain's nodes, the sites reached, the recall and the score,
  and what the part changed (nodes added and removed, as counts and as shares of the brain's
  nodes, sites newly reached and no longer reached). For the four together the counts are summed
  and the shares, the recall and the score are the mean of the brains, as a rule's score is;
* ``<brain>.npz``: the list after each part (``list_00`` to ``list_10``) and the sites it reaches
  (``reached_00`` to ``reached_10``, rows of the brain's ``truth/merge_sites.csv``).

A part's numbers are counted in the rule's order: of the five kinds added, the four after the
first are added only where no node listed before them lies near on their segment, so another order
would give other numbers. The four brains are those the search scored its programs on: the numbers
describe the rule, they do not test it.

``--plot`` draws three figures into ``figures/`` from what ``--measure`` wrote (and stops when a
brain's pack no longer has the numbers of nodes and sites recorded then, or when the cache's nodes
are not the pack's):

* ``merge_trial16_parts.png``: one row per part, what it takes off the list and puts on it, the
  sites it newly reaches and what that does to the score, beside the list after the part;
* ``merge_trial16_parts_removed.png`` and ``merge_trial16_parts_added.png``: one place per part,
  a column each (the second figure ends with the cover, at the place of one of its columns), in
  three panels of ``proofreader_evolve/plotting/plot_error_contexts.py``: the image around the
  node (XY maximum projection) with the skeleton, the skeleton further around it with what the
  part does to the list there, and the ground truth in the image's box.

The places are taken by a fixed order, not by eye (``shown_at``, ``cover_place``): a kind of node
the rule adds is shown at the first site it newly reaches, the brains taken in ``ORDER`` and a
brain's sites in the order of its table, at the added node nearest to the site along the path; a
kind it removes loses no site, and is shown at the first node it removes on a segment the capsule
evaluated, where a tracing lies near; the cover at the one of the added kinds' places around which
it takes most nodes off the list. ``--pick PART=K`` takes the K-th such place for a part instead
of the first. ``examples.csv`` beside ``parts.csv`` names the places drawn. One place shows what a
kind of node looks like; it does not stand for all nodes of the kind.

Run on a compute node, from the repository root (the rule is a model's text: ``-I``; ``--plot``
in panda, where it loads the labelled cache of each brain it draws, over 20 GB, and reads the
image from S3):

    python -I -B candidate/discovery/rule_parts.py --measure
    AWS_EC2_METADATA_DISABLED=true python -I -B candidate/discovery/rule_parts.py --plot
"""
import argparse
import hashlib
import sys
import textwrap
import time
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402
from plot_trial import INK, PAPER, QUIET, saved  # noqa: E402

KIND = "merge"
RUN = "merge_trial16"
RULE = evaluator.RESULTS / "runs" / RUN / "chosen_rule.py"
RULE_SHA256 = "fb9e823cb405e83b7edca65721aa57b550a4841199591770874e5a5a08664845"
STORED = evaluator.RESULTS / "runs" / RUN / "rescored" / "step_69"     # the rule's list on a search brain, as the choice stored it
DECLARED = evaluator.RESULTS / "references" / KIND / "declared"        # the declared rule's
OUT = evaluator.RESULTS / "rule_parts" / RUN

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


# ----------------------------------------------------------------------------- measure
def staged_source():
    """The rule's text with the copy of ``propose()`` after it. The copy follows one text only."""
    text = RULE.read_bytes()
    if hashlib.sha256(text).hexdigest() != RULE_SHA256:
        sys.exit(f"{RULE} is not the text STAGED was written for (SHA-256 {RULE_SHA256[:12]}...)")
    return text.decode() + "\n\n" + STAGED


def stage_lists(brain, packed):
    """The list after each part, from what the copy returned on a brain."""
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


def checked(brain, lists):
    """The last list is the rule's stored list and the first the declared rule's, or nothing is written."""
    stored = np.load(STORED / brain / "candidates.npy")
    if not np.array_equal(lists[-1], stored):
        sys.exit(f"brain {brain}: the copy's last list ({len(lists[-1])} nodes) is not the list stored for the rule "
                 f"({len(stored)} nodes; {STORED / brain})")
    declared = np.load(DECLARED / brain / "candidates.npy")
    if not np.array_equal(np.unique(lists[0]), np.unique(declared)):
        sys.exit(f"brain {brain}: the copy's first list is not the declared rule's ({DECLARED / brain})")


def scored(brain, lists):
    """``(rows, kept lists, reached sites)`` of a brain: each list scored as a rule's whole list is."""
    folder = evaluator.brain_folder(brain)
    truth, arrays = evaluator.load_truth(folder, KIND), {"segment": np.load(folder / "graph" / "segment.npy")}
    nodes = int(truth.meta["graph"]["nodes"])
    rows, kept, masks = [], [], []
    for index, ((name, does, _, _), raw) in enumerate(zip(PARTS, lists)):
        counts, reached, listed = evaluator.score(KIND, raw, folder, truth, arrays, whole=True)
        places = evaluator.along_list(KIND, raw, folder, truth, reached, arrays, whole=True)[0]
        before, was = (kept[-1], masks[-1]) if index else (listed, reached)
        added, removed = int((~np.isin(listed, before)).sum()), int((~np.isin(before, listed)).sum())
        rows.append({"brain": brain, "stage": index, "part": name, "does": does, "graph_nodes": nodes,
                     "nodes_listed": len(listed), "share_percent": 100.0 * len(listed) / nodes,
                     "sites": len(reached), "sites_reached": int(reached.sum()), "recall": counts["recall"],
                     "score": evaluator.brain_score(KIND, places),
                     "nodes_added": added, "nodes_removed": removed,
                     "share_added_percent": 100.0 * added / nodes, "share_removed_percent": 100.0 * removed / nodes,
                     "sites_won": int((reached & ~was).sum()), "sites_lost": int((was & ~reached).sum())})
        kept.append(listed)
        masks.append(reached)
    return rows, kept, masks


def together(table):
    """The rows of the four brains together: counts summed, and the shares, the recall and the score
    as the mean of the brains, which is how a rule's score is put together."""
    by_part = table.groupby(["stage", "part", "does"], sort=False)
    summed = by_part[["graph_nodes", "nodes_listed", "sites", "sites_reached", "nodes_added", "nodes_removed",
                      "sites_won", "sites_lost"]].sum()
    means = by_part[["share_percent", "recall", "score", "share_added_percent", "share_removed_percent"]].mean()
    rows = summed.join(means).reset_index()
    rows.insert(0, "brain", "all")
    return rows[table.columns]


def measure():
    source = staged_source()
    folders = {brain: evaluator.brain_folder(brain) for brain in evaluator.SEARCH}
    done = evaluator.run_rule(source, KIND, folders, OUT / "work")
    rows, kept = [], {}
    for brain in evaluator.SEARCH:
        out = done[brain]
        if not (out / "candidates.npy").exists():
            sys.exit(f"brain {brain}: the copy failed:\n{(out / 'error.txt').read_text()[-1500:]}")
        lists = stage_lists(brain, np.load(out / "candidates.npy"))
        checked(brain, lists)
        brain_rows, brain_kept, masks = scored(brain, lists)
        rows += brain_rows
        kept[brain] = (brain_kept, masks)
        print(f"brain {brain}: {float((out / 'seconds.txt').read_text()):.0f} s; the last list is the stored one "
              f"({len(lists[-1])} nodes), the first the declared rule's ({len(lists[0])} nodes)", flush=True)
    table = pd.DataFrame(rows)
    table = pd.concat([table, together(table)], ignore_index=True)
    for brain, (brain_kept, masks) in kept.items():
        np.savez_compressed(OUT / f"{brain}.npz", **{f"list_{index:02d}": nodes for index, nodes in enumerate(brain_kept)},
                            **{f"reached_{index:02d}": mask for index, mask in enumerate(masks)})
    table.to_csv(OUT / "parts.csv", index=False)
    shown = table[table["brain"] == "all"].drop(columns=["brain", "graph_nodes", "sites"])
    print(shown.to_string(index=False, float_format=lambda value: f"{value:.4f}"), flush=True)
    print(f"written: {OUT / 'parts.csv'} and one .npz per brain", flush=True)


# ----------------------------------------------------------------------------- the figure of the parts
PUT_ON, TAKEN_OFF, CHANGE = "#0072B2", "#D55E00", "#5f5f5f"     # nodes put on the list and sites newly reached; nodes taken off and sites lost; the score
HEADS = {1: "Taken out of the declared rule's list",
         5: "Added; all but the first only where no listed node of their segment lies near",
         10: "Last"}


def parts_figure(table, out=None):
    """One row per part, for the four search brains together: the nodes it takes off the list and
    puts on it, the sites it newly reaches and loses, the change of the score, and the list after it."""
    rows = table[table["brain"] == "all"].set_index("stage")
    gain = rows["score"].diff()
    level, at, heads = 0.0, {}, {}
    for stage in rows.index:                                 # rows from the top, in units: a head above a group of parts
        if stage in HEADS:
            heads[stage] = level + 0.42
            level += 0.72
        at[stage] = level + 0.5
        level += 1.0
    unit, width, edge = 0.36, 10.1, 0.26                     # inches per row; the figure's width; where the names begin
    top, bottom = 1.42, 1.02                                 # inches above the rows (title, heads of the columns) and under them
    height = top + unit * level + bottom
    minus = "\N{MINUS SIGN}"
    # the three columns of bars: where a column begins, how wide it is, its scale, its ticks and their words
    bars = {"nodes": (4.08, 1.86, (-0.98, 0.98), (-0.5, 0, 0.5), (f"{minus}0.5", "0", "+0.5")),
            "sites": (6.18, 0.86, (0, 31), (0, 10, 20), ("0", "10", "20")),
            "score": (7.28, 0.95, (0, 0.057), (0, 0.02, 0.04), ("0", "0.02", "0.04"))}
    after = {"share": 8.98, "sites": 9.34, "score": 9.84}    # the right edges of the columns of the list after the part

    def y(value):
        return 1 - (top + unit * value) / height

    with plt.rc_context(PAPER):
        figure = plt.figure(figsize=(width, height))
        panels = {}
        for name, (left, span, limits, ticks, words) in bars.items():
            ax = figure.add_axes([left / width, y(level), span / width, unit * level / height])
            ax.set_xlim(*limits)
            ax.set_ylim(level, 0)
            ax.set_xticks(ticks, words)
            ax.set_yticks([])
            ax.spines["left"].set_visible(False)
            ax.axvline(0, color=INK, linewidth=0.6, zorder=3)
            ax.tick_params(axis="x", labelsize=6.8, pad=1.5)
            panels[name] = ax
        for stage, row in rows.iterrows():
            _, _, words, told = PARTS[stage]
            figure.text(edge / width, y(at[stage] - 0.2), words, fontsize=8.2, fontweight="bold", va="center")
            figure.text(edge / width, y(at[stage] + 0.25), told, fontsize=6.5, color=QUIET, va="center")
            for column, text in (("share", f"{row['share_percent']:.2f}%"), ("sites", f"{int(row['sites_reached'])}"),
                                 ("score", f"{row['score']:.4f}")):
                figure.text(after[column] / width, y(at[stage]), text, fontsize=7.6, ha="right", va="center")
            if not stage:
                continue
            for value, colour, sign in ((-row["share_removed_percent"], TAKEN_OFF, minus), (row["share_added_percent"], PUT_ON, "+")):
                if value:
                    panels["nodes"].barh(at[stage], value, height=0.46, color=colour, zorder=2)
                    panels["nodes"].text(value + (0.03 if value > 0 else -0.03), at[stage], f"{sign}{abs(value):.2f}",
                                         fontsize=6.8, va="center", ha="left" if value > 0 else "right")
            for value, colour, sign in ((-row["sites_lost"], TAKEN_OFF, minus), (row["sites_won"], PUT_ON, "+")):
                if value:
                    panels["sites"].barh(at[stage], value, height=0.46, color=colour, zorder=2)
                    panels["sites"].text(value + 0.9, at[stage], f"{sign}{abs(int(value))}", fontsize=6.8, va="center", ha="left")
            if not row["sites_won"] and not row["sites_lost"]:
                panels["sites"].text(0.9, at[stage], "0", fontsize=6.8, va="center", ha="left", color=QUIET)
            panels["score"].barh(at[stage], gain[stage], height=0.46, color=CHANGE, zorder=2)
            panels["score"].text(gain[stage] + 0.0016, at[stage], f"{gain[stage]:+.4f}".replace("-", minus), fontsize=6.8,
                                 va="center", ha="left")
        for stage, where in heads.items():
            figure.text(edge / width, y(where), HEADS[stage], fontsize=7.4, color=INK, style="italic", va="center")
            figure.add_artist(Line2D([edge / width, after["score"] / width], [y(where - 0.36)] * 2, color="#d2d2d2", linewidth=0.5))
        for name, words in (("nodes", "Nodes taken off the list and put on it\n% of a brain's nodes"),
                            ("sites", "Merge sites\nnewly reached"), ("score", "Change of\nthe score")):
            figure.text((bars[name][0] + bars[name][1] / 2) / width, y(-0.25), words, fontsize=7.4, ha="center", va="bottom",
                        linespacing=1.25)
        figure.text(after["score"] / width, y(-0.82), "The list after the part", fontsize=7.4, ha="right", va="bottom")
        for column, words in (("share", "% of nodes"), ("sites", "sites"), ("score", "score")):
            figure.text(after[column] / width, y(-0.25), words, fontsize=6.8, color=QUIET, ha="right", va="bottom")
        figure.legend(handles=[Patch(color=TAKEN_OFF, label="taken off the list"), Patch(color=PUT_ON, label="put on the list")],
                      loc="lower center", bbox_to_anchor=((bars["nodes"][0] + bars["nodes"][1] / 2) / width, y(-1.62)), ncol=2,
                      frameon=False, fontsize=6.8, handlelength=1.0, handleheight=0.8, columnspacing=1.2, handletextpad=0.5,
                      borderaxespad=0)
        figure.text(edge / width, 1 - 0.36 / height, f"The rule of {RUN}, part by part", fontsize=12.5, fontweight="bold", va="center")
        figure.text(edge / width, 1 - 0.62 / height, "The parts of its propose() in their order, on the four search brains",
                    fontsize=8.6, color=QUIET, va="center")
        sites = int(rows["sites"].iloc[0])
        notes = (f"The four search brains have {sites} merge sites of the capsule; a site is reached when a listed node is one at which a "
                 f"cut removes its merge. A brain's score is the share of its sites reached less {evaluator.PRICE[KIND]:.2f} for every 1% of "
                 f"its nodes on the list; the shares and the score are the mean of the four brains. A part is counted in the rule's order, "
                 f"after the parts above it. The search scored its programs on these brains: the figure describes the rule and does not test it.")
        figure.text(edge / width, 0.62 / height, "\n".join(textwrap.wrap(notes, 190)), fontsize=6.8, color=QUIET, va="top", linespacing=1.4)
    return saved(figure, RUN, "_parts", out)


# ----------------------------------------------------------------------------- the figures of places
ORDER = ("802449", "754610", "754612", "754613")     # the brains in the order places are looked for: the one with most sites first
IMAGE_UM, AROUND_UM = 50.0, 150.0                    # the radius of the image patch, and of the skeleton drawn around the node
# The skeleton of the node's segment and of every other segment: two blues, which stay apart from each other, from
# both grounds (the image and the light panel) and from the first two colours of the ground truth's palette, for a
# normal eye and under simulated protan and deutan vision (distance in OKLab x 100 of 16 or more; measured 2026-12-07).
# A node that enters the list has the blue of the figure of the parts, and is told from the skeleton by its shape.
OWN, OTHER = "#0072B2", "#56B4E9"
MARKS = {"reach": dict(s=46, color="#F0E442", alpha=0.5, linewidths=0, zorder=1.5),
         "listed": dict(s=9, color="#1c1c1c", edgecolors="white", linewidths=0.35, zorder=4.2),
         "enters": dict(s=58, marker="P", color=PUT_ON, edgecolors="white", linewidths=0.6, zorder=4.4),
         "leaves": dict(s=58, marker="X", color=TAKEN_OFF, edgecolors="white", linewidths=0.6, zorder=4.4),
         "site": dict(s=150, marker="*", color="#F0E442", edgecolors="black", linewidths=0.6, zorder=4.1),
         "shown": dict(s=250, facecolors="none", edgecolors="black", linewidths=1.0, zorder=4.8)}
HALO = dict(s=250, facecolors="none", edgecolors="white", linewidths=2.6, zorder=4.7)       # under the ring of the node shown


def stored(brain):
    """What ``--measure`` kept of a brain, beside the tables its sites are in. The lists are node
    numbers of the pack as it was then: a pack with other numbers of nodes or sites is refused."""
    folder, path = evaluator.brain_folder(brain), OUT / f"{brain}.npz"
    if not path.exists():
        sys.exit(f"{path} is missing: --measure first")
    with np.load(path) as kept:
        lists = [kept[f"list_{index:02d}"] for index in range(len(PARTS))]
        reached = [kept[f"reached_{index:02d}"] for index in range(len(PARTS))]
    truth = evaluator.load_truth(folder, KIND)
    table = pd.read_csv(OUT / "parts.csv", dtype={"brain": str})
    then = table[(table["brain"] == brain) & (table["stage"] == 0)].iloc[0]
    now = (int(truth.meta["graph"]["nodes"]), len(truth.errors))
    if now != (int(then["graph_nodes"]), int(then["sites"])):
        sys.exit(f"brain {brain}: its pack has {now[0]} nodes and {now[1]} sites, and had {int(then['graph_nodes'])} "
                 f"and {int(then['sites'])} when --measure read it: the lists kept are not of this pack")
    return SimpleNamespace(brain=brain, folder=folder, lists=lists, reached=reached, sites=truth.errors,
                           evaluated=truth.evaluated, reach=pd.read_csv(folder / "truth" / "merge_reach.csv"),
                           segment=np.load(folder / "graph" / "segment.npy"))


def shown_at(index, brains, pick=1):
    """The ``pick``-th place that shows part ``index``, ``(brain, node, site)``, the brains taken in
    ORDER. A part that changes which sites are reached: its sites in the order of their table, each
    at the node the part adds or removes that is nearest to it along the path. A part that changes
    none: the nodes it adds or removes on segments the capsule evaluated, in the list's order
    (``site`` -1)."""
    adds = PARTS[index][1] == "adds"
    at_sites, elsewhere = [], []
    for brain in ORDER:
        data = brains[brain]
        before, after = data.lists[index - 1], data.lists[index]
        moved = after[~np.isin(after, before)] if adds else before[~np.isin(before, after)]
        for site in np.flatnonzero(data.reached[index] ^ data.reached[index - 1]):
            nodes = data.reach[(data.reach["site"] == site) & data.reach["node_id"].isin(moved)]
            at_sites.append((brain, int(nodes.sort_values(["path_um", "node_id"])["node_id"].iloc[0]), int(site)))
        elsewhere.append((brain, moved[np.isin(data.segment[moved], data.evaluated)]))
    if at_sites:
        if pick > len(at_sites):
            sys.exit(f"--pick {PARTS[index][0]}={pick}: the part changes {len(at_sites)} sites")
        return at_sites[pick - 1]
    for brain, nodes in elsewhere:
        if pick <= len(nodes):
            return brain, int(nodes[pick - 1]), -1
        pick -= len(nodes)
    sys.exit(f"--pick {PARTS[index][0]}: the part has no such place")


def cover_place(places, brains, graphs, pick=1):
    """Of the places of the kinds of nodes the rule adds, the one around which the cover takes most
    nodes off the list (the ``pick``-th of them in that order)."""
    counts = []
    for brain, node, site in places:
        data, xyz = brains[brain], graphs[brain].xyz
        dropped = data.lists[-2][~np.isin(data.lists[-2], data.lists[-1])]
        counts.append(int(np.all(np.abs(xyz[dropped] - xyz[node]) <= AROUND_UM, axis=1).sum()))
    order = np.argsort(-np.array(counts), kind="stable")
    if pick > len(order):
        sys.exit(f"--pick cover={pick}: there are {len(order)} places")
    return places[order[pick - 1]]


def fragment(graph, nodes, centre, zyx=None):
    """The record the showcase's panels draw, for some nodes of a pack's graph (in rising order)."""
    inside = np.zeros(len(graph.segment), dtype=bool)
    inside[nodes] = True
    edges = graph.edges[inside[graph.edges[:, 0]] & inside[graph.edges[:, 1]]]
    record = {"xyz_um": graph.xyz[nodes] - centre, "segment": graph.segment[nodes],
              "edges": np.searchsorted(nodes, edges).tolist(), "outside_radius": np.zeros(len(nodes), dtype=bool),
              "anchor_nodes": []}
    if zyx is not None:
        record["nodes_zyx"] = zyx
    return record


def draw_column(axes, index, place, data, graph, context):
    """Three panels for one place of part ``index``: the image with the skeleton, the skeleton
    around the node with what the part does to the list there, and the ground truth in the
    image's box. Returns what was drawn, for the record of the places."""
    showcase, gt, spacing0, source = context
    brain, node, site = place
    _, does, words, _ = PARTS[index]
    centre = graph.xyz[node].astype(float)
    geometry = source.level(0)
    if not np.allclose(geometry.scale_xyz_um[::-1], spacing0):
        sys.exit(f"brain {brain}: the image's voxels are not the cache's ({geometry.scale_xyz_um[::-1]}, {spacing0} um)")
    origin, shape, _ = geometry.crop(centre[None], IMAGE_UM)
    near = np.flatnonzero(np.all(np.abs(graph.xyz - centre) <= AROUND_UM, axis=1) & (graph.segment > 0))
    own = int(graph.segment[node])
    colours = {int(segment): OWN if segment == own else OTHER for segment in np.unique(graph.segment[near])}
    before, after = np.isin(near, data.lists[index - 1]), np.isin(near, data.lists[index])
    sites = data.sites[["x_um", "y_um", "z_um"]].to_numpy(dtype=float)
    seen = np.flatnonzero(np.all(np.abs(sites - centre) <= AROUND_UM, axis=1))
    marks = {"reach": graph.xyz[near[np.isin(near, data.reach.loc[data.reach["site"].isin(seen), "node_id"])]],
             "listed": graph.xyz[near[before & after]], "enters": graph.xyz[near[after & ~before]],
             "leaves": graph.xyz[near[before & ~after]], "site": sites[seen], "shown": centre[None]}
    nowhere = np.zeros((0, 3))                               # the showcase's own mark of a candidate is not drawn: it hides the node

    def in_patch(points):
        """Where points of the graph lie in the image panel, without those outside the patch."""
        zyx = geometry.graph_to_voxel(np.asarray(points, dtype=float).reshape(-1, 3)) - origin
        zyx = zyx[np.all((zyx >= -1) & (zyx <= shape), axis=1)]
        return (zyx[:, 2] + 0.5) * spacing0[2], (zyx[:, 1] + 0.5) * spacing0[1]

    if does == "replaces":
        told = "the list before the cover and after it"
    elif site >= 0:
        told = f"{'newly reaches' if does == 'adds' else 'no longer reaches'} a site on {data.sites['neuron'].iloc[site]}"
    else:
        told = "leaves the list; no site is lost" if does == "removes" else "enters the list"
    header = f"brain {brain}, node {node}\n{told}"
    try:
        patch, _ = source.read(centre[None], radius_um=IMAGE_UM, level=0)
    except Exception as error:                                # a stalled or missing read leaves the other panels
        print(f"{PARTS[index][0]}: image not read: {type(error).__name__}: {error}", flush=True)
        patch = None
        axes[0].text(0.5, 0.5, "no image", ha="center", va="center")
        axes[0].set_title(header, fontsize=9)
        axes[0].axis("off")
    else:
        zyx = geometry.graph_to_voxel(graph.xyz[near].astype(float)) - origin
        boxed = np.all((zyx >= -1) & (zyx <= shape), axis=1)
        showcase.draw_image_panel(axes[0], {**patch, "anchors_zyx": nowhere}, fragment(graph, near[boxed], centre, zyx[boxed]),
                                  colours, header)
        for name in ("listed", "enters", "leaves", "site", "shown"):
            axes[0].scatter(*in_patch(marks[name]), **MARKS[name])
        axes[0].scatter(*in_patch(marks["shown"]), **HALO)
    axes[0].annotate(words, xy=(0.5, 1), xycoords="axes fraction", xytext=(0, 32), textcoords="offset points", ha="center",
                     va="bottom", fontsize=9.2, fontweight="bold")
    showcase.draw_fragment_panel(axes[1], fragment(graph, near, centre), colours, IMAGE_UM, AROUND_UM,
                                 f"the skeleton within {AROUND_UM:.0f} um")
    for name, points in marks.items():
        axes[1].scatter(points[:, 0] - centre[0], points[:, 1] - centre[1], **MARKS[name])
    axes[1].scatter([0], [0], **HALO)
    showcase.draw_ground_truth_panel(axes[2], gt, origin, shape, spacing0, patch, nowhere, "ground truth")
    for name in ("site", "shown"):
        axes[2].scatter(*in_patch(marks[name]), **MARKS[name])
    axes[2].scatter(*in_patch(marks["shown"]), **HALO)
    return {"part": PARTS[index][0], "brain": brain, "node_id": node, "site": site,
            "neuron": data.sites["neuron"].iloc[site] if site >= 0 else "", "x_um": centre[0], "y_um": centre[1], "z_um": centre[2],
            "nodes_drawn": len(near), "enter": int((after & ~before).sum()), "leave": int((before & ~after).sum()),
            "sites_in_view": len(seen)}


def legend_handles(showcase):
    def marker(name, label, **more):
        style = MARKS[name]
        return Line2D([0], [0], linestyle="", marker=style.get("marker", "o"), markersize=more.pop("size", 6),
                      markerfacecolor=style.get("color", "none"), markeredgecolor=style.get("edgecolors", style.get("color")),
                      markeredgewidth=style.get("linewidths", 0.5), label=label, **more)
    return [marker("shown", "the node the column is about", size=11),
            marker("enters", "enters the list at this part", size=7.5), marker("leaves", "leaves the list at this part", size=7.5),
            marker("listed", "listed before the part and after it", size=4),
            marker("site", "merge site of the capsule", size=10),
            marker("reach", "nodes at which a cut removes that merge", size=7, alpha=0.6),
            Line2D([0], [0], color=OWN, linewidth=2, label="skeleton of the node's segment"),
            Line2D([0], [0], color=OTHER, linewidth=2, label="skeleton of other segments"),
            Line2D([0], [0], color="black", linestyle="--", linewidth=0.8, label="the image patch"),
            Line2D([0], [0], color=showcase.GT_PALETTE(0), linewidth=2, label="ground truth, one colour per neuron")]


def place_figures(picks, out=None):
    """The two figures of places, one column per part. Returns the record of the places drawn."""
    sys.path.insert(0, str(evaluator.REPO))
    from proofreader_evolve.harness.image_context import ImageSource
    from proofreader_evolve.plotting import plot_error_contexts as showcase
    from scripts.dataset_config import get_reviewed_img_path

    brains = {brain: stored(brain) for brain in ORDER}
    columns = {index: shown_at(index, brains, picks.get(PARTS[index][0], 1)) for index in range(1, 10)}
    graphs = {}
    for brain in {place[0] for place in columns.values()}:
        folder = brains[brain].folder / "graph"
        graphs[brain] = SimpleNamespace(xyz=np.load(folder / "xyz.npy"), edges=np.load(folder / "edges.npy"), segment=brains[brain].segment)
    columns[10] = cover_place([columns[index] for index in range(5, 10)], brains, graphs, picks.get("cover", 1))
    layout = {"removed": [1, 2, 3, 4], "added": [5, 6, 7, 8, 9, 10]}
    titles = {"removed": "the kinds of nodes it takes out of the declared rule's list, one place each",
              "added": "the kinds of nodes it adds, one place each, and its cover at one of these places"}
    drawn, written = [], []
    with plt.rc_context(PAPER):
        figures = {name: plt.subplots(3, len(parts), figsize=(3.3 * len(parts), 9.9), layout="constrained", squeeze=False)
                   for name, parts in layout.items()}
        for brain in ORDER:
            here = [(name, column, index) for name, parts in layout.items() for column, index in enumerate(parts)
                    if columns[index][0] == brain]
            if not here:
                continue
            started = time.time()
            (fragments, gt, anisotropy), metadata = showcase.load_graphs(brain)
            if not np.array_equal(np.asarray(fragments.node_xyz), graphs[brain].xyz):
                sys.exit(f"brain {brain}: the nodes of the cache are not those of the pack {brains[brain].folder}")
            del fragments
            source = ImageSource(get_reviewed_img_path(brain, fallback=metadata["img_path"]))
            print(f"brain {brain}: cache loaded in {time.time() - started:.0f} s, image {source.root}", flush=True)
            context = (showcase, gt, anisotropy[::-1], source)
            for name, column, index in here:
                drawn.append({"figure": name, **draw_column(figures[name][1][:, column], index, columns[index], brains[brain],
                                                            graphs[brain], context)})
                print(f"  {drawn[-1]}", flush=True)
            del gt, context
        for name, (figure, axes) in figures.items():
            for ax in axes[:, 1:].ravel():
                ax.set_ylabel("")
            figure.legend(handles=legend_handles(showcase), loc="outside lower center", ncol=5, frameon=False, fontsize=8)
            figure.suptitle(f"The rule of {RUN}: {titles[name]}\nRows: the image (XY maximum projection) with the skeleton, "
                            f"the skeleton further around the node, the ground truth", fontsize=10)
            written.append(saved(figure, RUN, f"_parts_{name}", out / f"{RUN}_parts_{name}.png" if out else None, dpi=150))
    record = pd.DataFrame(drawn)
    record["pick"] = [picks.get(part, 1) for part in record["part"]]
    record.to_csv(OUT / "examples.csv", index=False)
    return written


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    step = parser.add_mutually_exclusive_group(required=True)
    step.add_argument("--measure", action="store_true", help="run the copy on the four search brains and count the parts")
    step.add_argument("--plot", action="store_true", help="draw the figures from what --measure wrote")
    parser.add_argument("--pick", nargs="*", default=[], metavar="PART=K",
                        help="with --plot: the K-th place of a part instead of the first (a name of PARTS, from 1)")
    parser.add_argument("--only-parts", action="store_true", help="with --plot: the figure of the parts alone (no cache, no image)")
    parser.add_argument("--figures", type=Path, help="with --plot: another folder for the figures than figures/")
    return parser.parse_args()


def main():
    options = parse_args()
    if options.measure:
        return measure()
    picks = {}
    for entry in options.pick:
        part, _, place = entry.partition("=")
        if part not in [name for name, *_ in PARTS[1:]] or not place.isdigit() or int(place) < 1:
            sys.exit(f"--pick {entry}: PART=K with a part of {', '.join(name for name, *_ in PARTS[1:])} and K from 1")
        picks[part] = int(place)
    if not (OUT / "parts.csv").exists():
        sys.exit(f"{OUT / 'parts.csv'} is missing: --measure first")
    out = options.figures
    written = [parts_figure(pd.read_csv(OUT / "parts.csv"), out / f"{RUN}_parts.png" if out else None)]
    if not options.only_parts:
        written += place_figures(picks, out)
    for path in written:
        print(f"written: {path}", flush=True)


if __name__ == "__main__":
    main()
