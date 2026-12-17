"""Draw the recall and the precision of the candidates by the capsule, per brain and per kind.

Reads the summary of step 5 (``candidate/results/summary.csv``, or that of the version ``--metric``
names) and the rules that each brain's ``candidates.json`` records (step 1); nothing is counted
again here.

The candidates are chosen by a heuristic: one fixed geometric rule per kind, read off the fragment
graph alone (``candidate_rules.py``, declared in ``proofreader_evolve/candidate_pools.json``). No
image, no ground truth and no learned model or policy takes part. The figure says so and states
each rule in a sentence above the kind's bars, written from the parameters the brains recorded;
the script stops when the brains do not share one rule or a rule's mode has no sentence here.

Recall: of the errors the capsule counts, the share that has a candidate.

* merge: capsule merge sites with a merge candidate where a cut removes the merge (``merge_reach.py``);
* split: capsule splits with a split candidate that pairs two of the segments at their sides.

Precision: of the candidates the capsule could judge, the share that is at one of its errors.

* merge: candidates at a capsule merge site, of those on segments the capsule evaluated;
* split: candidates that pair the sides of a capsule split, of those between two segments the
  capsule evaluated.

The labels play no part: a candidate counts in both whether its label is 1, 0 or empty.

``--metric`` (``capsule_version.py``, 2026-12-16) names the version of the capsule's metric package:
``old``, the capsule's own, or ``new``, which it is without the option. For another version than
the capsule's own the figure is drawn from that version's step 5 (``results/summary_<commit>.csv``,
written by ``compare_with_capsule.py --metric``), names the version beside its title and in its
last line, and its file has the commit after its name; the figure of the capsule's own version is
not written.

Written: ``candidate/figures/precision_recall.png``, or ``precision_recall_<commit>.png`` for
another version of the metric package.

Run on a compute node in panda, from the repository root:

    python candidate/plot_precision_recall.py --metric old
    python candidate/plot_precision_recall.py
"""
import argparse
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Rectangle

import capsule_version

REPO = Path(__file__).resolve().parents[1]
RESULTS = REPO / "candidate" / "results"
FIGURE = REPO / "candidate" / "figures" / "precision_recall.png"     # another version of the metric package: its commit after the name

INK, QUIET = "#191919", "#666666"
# kind: the bar, the whole it is a share of, and the band of the kind's rule (one hue, three steps)
COLOURS = {"merge": ("#257de0", "#cce3fd", "#eaf3fe"), "split": ("#f47230", "#fde3d6", "#fef0e8")}
# rule mode: the rule in a sentence, filled from the parameters of the rule
RULE_IN_WORDS = {
    "junction+tip_to_shaft": "A branching node (degree ≥ 3), or a shaft node within {tip_gap_um:g} um of another segment's "
                             "tip; thinned to one per {nms_um:g} um on a segment.",
    "tip_to_any_node": "A pair of segments: a fragment tip and the nearest node of another segment within {radius_um:g} um, "
                       "for the {per_anchor_k} nearest segments of each tip.",
}
# kind: per measure, the column counted, the column it is a share of, and both in words
PANELS = {
    "merge": {"recall": ("merge_sites_with_a_candidate", "merge_capsule_sites",
                         "capsule merge sites with a candidate where a cut removes the merge"),
              "precision": ("merge_candidates_at_a_capsule_site", "merge_candidates_on_evaluated_segments",
                            "candidates at a capsule merge site, of those on evaluated segments")},
    "split": {"recall": ("split_places_with_a_candidate", "split_places",
                         "capsule splits with a candidate between two segments at their sides"),
              "precision": ("split_candidates_at_a_capsule_split", "split_candidates_between_evaluated_segments",
                            "candidates at a capsule split, of those between evaluated segments")},
}
LEFT, WIDTH, BESIDE, HEIGHT = 0.105, 0.29, 0.16, 0.235        # a panel, and the room for the figures beside it
BAND_TOP, BAND = {"merge": 0.875, "split": 0.455}, 0.062       # the band of a kind's rule, above its two panels


def recorded_rules(brains):
    """The rule of each kind as the brains' ``candidates.json`` record it, with its sentence."""
    rules = [json.loads((RESULTS / brain / "candidates.json").read_text())["rules"] for brain in brains]
    chosen = {}
    for kind in PANELS:
        names = sorted({rule[kind]["config_id"] for rule in rules})
        if len(names) != 1:
            sys.exit(f"the brains do not share one {kind} rule: {names}")
        rule = rules[0][kind]
        if rule["mode"] not in RULE_IN_WORDS:
            sys.exit(f"no sentence for the {kind} rule mode {rule['mode']!r}: add one to RULE_IN_WORDS")
        chosen[kind] = (rule["config_id"], RULE_IN_WORDS[rule["mode"]].format(**rule))
    return chosen


def draw(table, rules, chosen):
    names = table["brain"].tolist() + ["all brains"]
    rows = list(range(len(table))) + [len(table) + 0.5]        # the total stands apart, below the brains
    figure = plt.figure(figsize=(12, 8.4))
    for kind, measures in PANELS.items():
        colour, behind, band = COLOURS[kind]
        top, (name, sentence) = BAND_TOP[kind], rules[kind]
        figure.add_artist(Rectangle((LEFT - 0.012, top - BAND), 0.887, BAND, transform=figure.transFigure, color=band, lw=0))
        figure.add_artist(Rectangle((LEFT - 0.012, top - BAND), 0.004, BAND, transform=figure.transFigure, color=colour, lw=0))
        figure.text(LEFT, top - 0.025, f"Heuristic rule for {kind} candidates", color=INK, fontsize=10.5, fontweight="bold")
        figure.text(0.972, top - 0.025, name, color=QUIET, fontsize=8, family="monospace", ha="right")
        figure.text(LEFT, top - 0.050, sentence, color=INK, fontsize=9)
        for column, (measure, (counted, whole, words)) in enumerate(measures.items()):
            ax = figure.add_axes((LEFT + column * (WIDTH + BESIDE), top - BAND - 0.068 - HEIGHT, WIDTH, HEIGHT))
            above = table[counted].tolist() + [table[counted].sum()]
            below = table[whole].tolist() + [table[whole].sum()]
            ax.barh(rows, 100, height=0.56, color=behind)
            ax.barh(rows, [100 * a / b for a, b in zip(above, below)], height=0.56, color=colour)
            for row, a, b in zip(rows, above, below):
                weight = "bold" if row == rows[-1] else "normal"
                ax.text(1.15, row, f"{100 * a / b:.1f}%", transform=ax.get_yaxis_transform(), ha="right", va="center",
                        color=INK, fontsize=9, fontweight=weight)
                ax.text(1.175, row, f"{int(a):,} / {int(b):,}", transform=ax.get_yaxis_transform(), ha="left",
                        va="center", color=QUIET, fontsize=8.5)
            ax.text(0, 1.14, f"{kind.capitalize()} {measure}", transform=ax.transAxes, color=INK, fontsize=11,
                    fontweight="bold")
            ax.text(0, 1.04, words, transform=ax.transAxes, color=QUIET, fontsize=8.5)
            ax.set_xlim(0, 100)
            ax.set_xticks([0, 50, 100], ["0", "50", "100%"])
            ax.set_yticks(rows, names if column == 0 else [""] * len(rows))
            ax.invert_yaxis()
            ax.tick_params(length=0, labelsize=9, labelcolor=INK)
            ax.tick_params(axis="x", labelsize=8, labelcolor=QUIET)
            ax.get_yticklabels()[-1].set_fontweight("bold")
            for side in ax.spines.values():
                side.set_visible(False)
    figure.text(LEFT, 0.962, "Candidates chosen by heuristic rules: recall and precision by the capsule", color=INK,
                fontsize=13.5, fontweight="bold")
    if chosen["packs"]:                                        # another version than the capsule's own: named beside the title
        figure.text(0.972, 0.962, f"metric package at {chosen['commit'][:7]}", color=INK, fontsize=10, ha="right")
    figure.text(LEFT, 0.930, "The candidates come from one fixed geometric rule per kind, read off the fragment graph "
                "alone: no image, no ground truth, no learned model or policy.", color=INK, fontsize=9)
    figure.text(LEFT, 0.905, "Recall: of the errors the capsule counts, the share that has a candidate.    "
                "Precision: of the candidates the capsule could judge, the share at one of its errors.",
                color=QUIET, fontsize=9)
    figure.text(LEFT, 0.02, f"Every number is in candidate/results/{chosen['summary']}.csv (step 5). The rules are those of "
                "candidate_rules.py, declared in proofreader_evolve/candidate_pools.json.", color=QUIET, fontsize=8)
    return figure


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    capsule_version.add_option(parser)
    chosen = capsule_version.version(parser.parse_args().metric)
    table = pd.read_csv(RESULTS / f"{chosen['summary']}.csv", dtype={"brain": str})
    columns = [column for measures in PANELS.values() for counted, whole, _ in measures.values()
               for column in (counted, whole)]
    table = table.dropna(subset=columns)                       # a brain without capsule results has no share
    rules = recorded_rules(table["brain"])
    path = FIGURE.with_name(f"{FIGURE.stem}{chosen['packs']}{FIGURE.suffix}")
    path.parent.mkdir(exist_ok=True)
    draw(table, rules, chosen).savefig(path, dpi=200, facecolor="white")
    print(f"{path.relative_to(REPO)}: {len(table)} brains")
    for kind, (name, sentence) in rules.items():
        print(f"  {kind}: {name}: {sentence}")


if __name__ == "__main__":
    main()
