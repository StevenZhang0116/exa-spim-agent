"""Draw how many errors the capsule counts on each brain, by the brain's role in the rule search.

No rule is run and nothing is counted again. A brain's errors are the rows of its truth tables in
``candidate/discovery/results/`` (``truth/merge_sites.csv`` and ``truth/split_places.csv`` in the
brain's folder, written by ``discovery/build_packs.py`` from the capsule's run on the brain's
unedited cache graph): the errors that the rules of a search are scored against. Beside them
stands the number of traced neurons the capsule judged the graph against, the rows of
``original_results.csv`` of that run (the folder a pack's ``meta.json`` names as its source). For
the folder's eight brains these are the numbers of ``results/summary.csv``; the ninth, 794495, is
the search's test brain. The script stops when a table does not have the number of rows its
``meta.json`` records, or names a neuron the capsule's results lack.

The brains stand in the three groups of ``discovery/rule_evaluator.GROUPS``, the one place the
roles are declared: the search brains (training), the brains that choose among a search's best
rules (validation) and the test brain.

Written: ``candidate/figures/capsule_errors.png``.

Run on a compute node in panda, from the repository root:

    python candidate/plot_capsule_errors.py
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import blended_transform_factory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "discovery"))
import rule_evaluator as evaluator  # noqa: E402

FIGURE = HERE / "figures" / "capsule_errors.png"
INK, QUIET, BAND, EDGE = "#191919", "#666666", "#f3f3f3", "#8c8c8c"
# column: its hue (a kind's is that of plot_precision_recall.py), its title, what is counted, and where it stands
PANELS = {"neurons": ("#7f7f7f", "Traced neurons", "the capsule's ground truth", (0.335, 0.10)),
          "merge": ("#257de0", "Merge sites", "sites at which the capsule reports a merge", (0.50, 0.19)),
          "split": ("#f47230", "Splits", "places the capsule's split count is made of", (0.755, 0.17))}
# group of rule_evaluator.GROUPS: the role's name and, in the lines under it, what the role is ({count}: its brains)
ROLES = {"search": ("Training", ("the {count} search brains: a search of rules", "sees them and is scored on them")),
         "choice": ("Validation", ("the {count} brains that choose among", "the best rules of a search")),
         "test": ("Test", ("the chosen rule of a search is run on it once",))}
NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
PAD, GAP = 0.72, 0.28                     # rows: a group's band beyond its first and last row, and between two bands
BAND_LEFT, BAND_WIDTH, ROLE_X = 0.03, 0.945, 0.045
PANEL_BOTTOM, PANEL_HEIGHT = 0.125, 0.685


def counted():
    """Per column and brain: the errors of each kind the capsule counts (the rows of the brain's truth table) and the
    traced neurons it judged the graph against (the rows of its results in the run the tables were made from)."""
    numbers = {}
    for brains in evaluator.GROUPS.values():
        for brain in brains:
            named = set()
            for kind in evaluator.KINDS:
                truth = evaluator.load_truth(evaluator.brain_folder(brain), kind)
                recorded = truth.meta["declared"][kind]["errors"]
                if len(truth.errors) != recorded:
                    sys.exit(f"{brain}: the {kind} table has {len(truth.errors)} rows and its meta.json records {recorded}")
                numbers[kind, brain] = len(truth.errors)
                named |= set(truth.errors["neuron"])
            results = Path(truth.meta["source"]) / "unedited" / "capsule" / "original" / "original_results.csv"
            neurons = set(map(str, pd.read_csv(results, index_col=0).index))
            if not named <= neurons:
                sys.exit(f"{brain}: the truth tables name neurons that {results} lacks: {sorted(named - neurons)}")
            numbers["neurons", brain] = len(neurons)
    return numbers


def layout():
    """Where every row stands, from the top: per group its brains and, under several, their sum; then all brains."""
    groups, first = [], 0.0
    for group, brains in evaluator.GROUPS.items():
        places = {brain: first + place for place, brain in enumerate(brains)}
        last = first + len(brains) - 1
        total = None
        if len(brains) > 1:
            total = last = last + 1
        groups.append(SimpleNamespace(group=group, places=places, total=total, top=first - PAD, bottom=last + PAD))
        first = last + 2 * PAD + GAP
    return groups, first - PAD + 0.55


def how_many(count):
    return NUMBER_WORDS.get(count, str(count))


def draw(numbers):
    groups, everything = layout()
    brains = [brain for group in groups for brain in group.places]
    figure = plt.figure(figsize=(12, 6.9))
    axes = {column: figure.add_axes((left, PANEL_BOTTOM, width, PANEL_HEIGHT))
            for column, (_, _, _, (left, width)) in PANELS.items()}
    across = blended_transform_factory(figure.transFigure, axes["merge"].transData)      # the figure's width, a row's height
    for group in groups:
        name, lines = ROLES[group.group]
        first = min(group.places.values())
        figure.add_artist(Rectangle((BAND_LEFT, group.top), BAND_WIDTH, group.bottom - group.top, transform=across,
                                    color=BAND, lw=0, zorder=-2))
        figure.add_artist(Rectangle((BAND_LEFT, group.top), 0.004, group.bottom - group.top, transform=across,
                                    color=EDGE, lw=0, zorder=-1))
        figure.text(ROLE_X, first - 0.22, name, transform=across, color=INK, fontsize=10.5, fontweight="bold", va="center")
        for below, line in enumerate(lines):
            figure.text(ROLE_X, first + 0.32 + 0.5 * below, line.format(count=how_many(len(group.places))), transform=across,
                        color=QUIET, fontsize=8.5, va="center")
    for place, (column, (hue, title, words, _)) in enumerate(PANELS.items()):
        ax = axes[column]
        ax.patch.set_alpha(0)
        ticks, names, bold = [], [], []
        for group in groups:
            rows = list(group.places.items())
            ax.barh([row for _, row in rows], [numbers[column, brain] for brain, _ in rows], height=0.56, color=hue)
            for brain, row in rows:
                ax.annotate(f"{numbers[column, brain]:,}", (numbers[column, brain], row), xytext=(5, 0),
                            textcoords="offset points", va="center", color=INK, fontsize=9, annotation_clip=False)
            ticks += [row for _, row in rows]
            names += [brain for brain, _ in rows]
            if group.total is not None:
                total = sum(numbers[column, brain] for brain, _ in rows)
                ax.text(0, group.total, f"{total:,}", va="center", color=INK, fontsize=9, fontweight="bold")
                ticks.append(group.total)
                names.append(f"all {how_many(len(rows))}")
                bold.append(len(ticks) - 1)
        ax.text(0, everything, f"{sum(numbers[column, brain] for brain in brains):,}", va="center", color=INK, fontsize=9.5,
                fontweight="bold")
        ticks.append(everything)
        names.append(f"all {how_many(len(brains))} brains")
        bold.append(len(ticks) - 1)
        marks = MaxNLocator(nbins=2, integer=True).tick_values(0, max(numbers[column, brain] for brain in brains))
        ax.set_xlim(0, marks[-1])
        ax.set_xticks(marks, [f"{int(mark):,}" for mark in marks])
        ax.set_ylim(everything + 0.6, groups[0].top - 0.05)        # the first row at the top
        ax.set_yticks(ticks, names if place == 0 else [""] * len(ticks))
        ax.tick_params(length=0, labelsize=9, labelcolor=INK)
        ax.tick_params(axis="x", labelsize=8, labelcolor=QUIET)
        for row in bold:
            ax.get_yticklabels()[row].set_fontweight("bold")
        for side in ax.spines.values():
            side.set_visible(False)
        ax.text(0, 1.085, title, transform=ax.transAxes, color=INK, fontsize=11, fontweight="bold")
        ax.text(0, 1.035, words, transform=ax.transAxes, color=QUIET, fontsize=8.5)
    figure.text(BAND_LEFT, 0.955, "Errors the capsule counts on each brain, by the brain's role in the rule search", color=INK,
                fontsize=13.5, fontweight="bold")
    figure.text(BAND_LEFT, 0.917, "Counted by the CodeOcean capsule on a brain's unedited cache graph (fragments of at least "
                "100 um), against the neurons traced in that brain.", color=INK, fontsize=9)
    figure.text(BAND_LEFT, 0.046, "Errors: the rows of a brain's truth tables (truth/merge_sites.csv and truth/split_places.csv "
                "under candidate/discovery/results/), which the rules of a search are scored against.", color=QUIET, fontsize=8)
    figure.text(BAND_LEFT, 0.020, "Neurons: the rows of original_results.csv of the capsule's run on the unedited graph, from "
                "which those tables were made.", color=QUIET, fontsize=8)
    return figure


def main():
    numbers = counted()
    FIGURE.parent.mkdir(exist_ok=True)
    draw(numbers).savefig(FIGURE, dpi=200, facecolor="white")
    print(f"{FIGURE.relative_to(evaluator.REPO)}")
    for group, brains in evaluator.GROUPS.items():
        sums = "   ".join(f"{title.lower()} {sum(numbers[column, brain] for brain in brains):>6,}"
                          for column, (_, title, _, _) in PANELS.items())
        each = "  ".join(f"{brain}: " + " / ".join(f"{numbers[column, brain]:,}" for column in PANELS) for brain in brains)
        print(f"  {ROLES[group][0]:<10} {sums}   {each}")


if __name__ == "__main__":
    main()
