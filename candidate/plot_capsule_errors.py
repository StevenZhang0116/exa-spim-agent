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

A fourth column (2026-12-08) has the capsule's share of omitted edges from the same results: per
neuron the share of its edges that no fragment covers (``% Omit Edges``), and for a brain the mean
of its neurons weighted by their cable (``SWC Run Length``), which is the figure the capsule's own
overview states (``original_results_overview.txt``; the script stops when the two differ). A
group's figure is the same mean over the neurons of its brains. ``results/summary.csv``
(``unedited_omit_edges_pct``) and ``evaluation/README.md`` have the mean of the neurons without
the weights, up to 2.2 points from this one (789202: 25.4 for 23.2). What the capsule counts as
covered is in ``candidate/README.md``, "The capsule's errors per brain": an unlabeled stretch
that borders on one fragment alone is, so that every fragment can leave more edges omitted than
the cache graph does (754612, 754613).

A second, lighter bar (2026-12-08) has the same three figures from the capsule's run on the
brain's raw fragment SWCs: every fragment the bucket holds, where the cache graph keeps those of
at least 100 um. They are that run's own numbers, the sums of ``# Merges`` and ``# Splits`` over
the neurons of its ``original_results.csv`` and its omitted edges. The runs are
``results/<brain>/raw_swcs`` and, for the test brain, beside its other steps in
``discovery/results/test_source/<brain>/raw_swcs`` (RAW); one is made in the capsule's environment by

    python -s -u evaluation/run_capsule_original.py --brain <brain> --out candidate/results/<brain>/raw_swcs

The script stops when the two runs of a brain do not name the same neurons, or when the capsule's
counts on the cache graph are not the rows of the truth tables (so that a dark and a light bar
are one count on two sets of fragments). Nothing of a rule search reads the lighter bars: its
truth tables and its scores are those of the cache graph.

The brains stand in the three groups of ``discovery/rule_evaluator.GROUPS``, the one place the
roles are declared: the search brains (training), the brains that choose among a search's best
rules (validation) and the test brain.

``--metric`` (``capsule_version.py``, 2026-12-16) names the version of the capsule's metric package:
``old``, the capsule's own, or ``new``, which it is without the option. For another version than
the capsule's own the same figure is drawn from the truth tables of that version's packs
(``discovery/results/visible_<commit>/`` and ``hidden_<commit>/``), the capsule's run on the
unedited graph they were made from (``unedited/capsule_<commit>``) and its run on the raw fragment
SWCs, which lies inside the folder of the capsule's own run (``raw_swcs/capsule_<commit>``; the
command above with ``evaluation/run_capsule_latest.py``, that version's python and that ``--out``).
The figure names the version beside its title and its file has the commit after its name; the
figure of the capsule's own version is not written.

Written: ``candidate/figures/capsule_errors.png``, or ``capsule_errors_<commit>.png`` for another
version of the metric package.

Run on a compute node in panda, from the repository root:

    python candidate/plot_capsule_errors.py --metric old
    python candidate/plot_capsule_errors.py
"""
import argparse
import re
import sys
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import to_rgb
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import blended_transform_factory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "discovery"))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402

FIGURE = HERE / "figures" / "capsule_errors.png"         # another version of the metric package: its commit after the name
INK, QUIET, BAND, EDGE = "#191919", "#666666", "#f3f3f3", "#8c8c8c"
# column: its hue (a kind's is that of plot_precision_recall.py), its title, what is counted, and where it stands
PANELS = {"neurons": ("#7f7f7f", "Traced neurons", "the capsule's ground truth", (0.285, 0.075)),
          "merge": ("#257de0", "Merge sites", "sites at which the capsule reports a merge", (0.41, 0.14)),
          "split": ("#f47230", "Splits", "places the capsule's split count is made of", (0.605, 0.125)),
          "omit": ("#2a9d8f", "Omitted edges", "traced edges that no fragment covers", (0.805, 0.10))}
SHARE = "omit"                            # the one column that is a share (percent) and not a count
ONCE = "neurons"                          # the one column that does not depend on the fragments: one bar
# set of fragments the capsule ran on: its words in the legend, how much of a column's hue its bar has, where its
# bar stands in a brain's row (rows count downwards), and the colour and weight of its numbers
SETS = {"cache": ("the cache graph: fragments of at least 100 um", 1.0, -0.19, INK, "bold"),
        "raw": ("every fragment of the segmentation", 0.42, 0.19, QUIET, "normal")}
THICK, THIN = 0.56, 0.34                  # rows: the height of a bar that stands alone, and of one of two
# the capsule's run on a brain's raw fragment SWCs, where it is not results/<brain>/raw_swcs
RAW = {brain: evaluator.RESULTS / "test_source" / brain / "raw_swcs" for brain in evaluator.TEST}
# group of rule_evaluator.GROUPS: the role's name and, in the lines under it, what the role is ({count}: its brains)
ROLES = {"search": ("Training", ("the {count} search brains: a search of rules", "sees them and is scored on them")),
         "choice": ("Validation", ("the {count} brains that choose among", "the best rules of a search")),
         "test": ("Test", ("the chosen rule of a search is run on it once",))}
NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
PAD, GAP = 0.72, 0.28                     # rows: a group's band beyond its first and last row, and between two bands
BAND_LEFT, BAND_WIDTH, ROLE_X = 0.03, 0.945, 0.045
PANEL_BOTTOM, PANEL_HEIGHT = 0.14, 0.67


def capsule_run(folder, brain):
    """One run of the capsule: its results by neuron, the cable of those neurons, and the share of their edges it
    counts as omitted (the mean of the neurons weighted by their cable, which must be its overview's figure)."""
    results = folder / "original" / "original_results.csv"
    if not results.exists():
        sys.exit(f"{brain}: no {results} (the docstring has the command of a run on the raw fragment SWCs)")
    table = pd.read_csv(results, index_col=0)
    cable = float(table["SWC Run Length"].sum())
    share = float((table["% Omit Edges"] * table["SWC Run Length"]).sum() / cable)
    stated = re.search(r"% Omit Edges: ([0-9.]+)", results.with_name("original_results_overview.txt").read_text())
    if stated is None or abs(float(stated.group(1)) - share) > 1e-4:
        sys.exit(f"{brain}: the omitted edges of {results} are not those of the capsule's overview")
    return table, cable, share


def raw_run(brain, chosen):
    """The capsule's run on a brain's raw fragment SWCs: the folder itself for the capsule's own version of the
    metric package, the version's folder inside it for another (read only when it was made with that commit)."""
    folder = RAW.get(brain, HERE / "results" / brain / "raw_swcs")
    return capsule_version.capsule_of(folder, chosen) if chosen["packs"] else folder


def counted(chosen):
    """Per set of fragments (SETS), column and brain: the errors of each kind the capsule counts, the traced neurons
    it judged the fragments against and the share of their edges it counts as omitted; and per set and brain the
    cable of those neurons, the weight of that share. On the cache graph the errors are the rows of the brain's
    truth tables and the run is the one the tables were made from. ``chosen`` is the version of the capsule's
    metric package (``capsule_version.use``, which has named the packs the evaluator reads)."""
    numbers, cable = {name: {} for name in SETS}, {name: {} for name in SETS}
    for brains in evaluator.GROUPS.values():
        for brain in brains:
            named = set()
            for kind in evaluator.KINDS:
                truth = evaluator.load_truth(evaluator.brain_folder(brain), kind)
                recorded = truth.meta["declared"][kind]["errors"]
                if len(truth.errors) != recorded:
                    sys.exit(f"{brain}: the {kind} table has {len(truth.errors)} rows and its meta.json records {recorded}")
                numbers["cache"][kind, brain] = len(truth.errors)
                named |= set(truth.errors["neuron"])
            folders = {"cache": Path(truth.meta["source"]) / "unedited" / chosen["capsule"],
                       "raw": raw_run(brain, chosen)}
            neurons = {}
            for name, folder in folders.items():
                table, cable[name][brain], numbers[name][SHARE, brain] = capsule_run(folder, brain)
                neurons[name] = set(map(str, table.index))
                sums = {"merge": int(table["# Merges"].sum()), "split": int(table["# Splits"].sum())}
                if name == "raw":
                    numbers[name].update({(kind, brain): count for kind, count in sums.items()})
                elif any(numbers[name][kind, brain] != count for kind, count in sums.items()):
                    sys.exit(f"{brain}: the truth tables do not have the merges and splits of {folder}: {sums}")
                numbers[name][ONCE, brain] = len(neurons[name])
            if not named <= neurons["cache"]:
                sys.exit(f"{brain}: the truth tables name neurons that the capsule's results lack: "
                         f"{sorted(named - neurons['cache'])}")
            if neurons["raw"] != neurons["cache"]:
                sys.exit(f"{brain}: the capsule's two runs do not name the same neurons")
    return numbers, cable


def together(numbers, cable, column, brains):
    """A column's figure for several brains, of one set of fragments: the sum of a count; of the share of omitted
    edges the mean weighted by the brains' traced cable, which is the capsule's mean over the neurons of those brains."""
    if column == SHARE:
        return sum(numbers[column, brain] * cable[brain] for brain in brains) / sum(cable[brain] for brain in brains)
    return sum(numbers[column, brain] for brain in brains)


def written(column, value):
    return f"{value:.1f}%" if column == SHARE else f"{value:,}"


def tint(hue, strength):
    """A hue mixed with white: all of it at 1."""
    return tuple(1 - (1 - part) * strength for part in to_rgb(hue))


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


def draw(numbers, cable, chosen):
    groups, everything = layout()
    brains = [brain for group in groups for brain in group.places]
    figure = plt.figure(figsize=(14, 8.0))
    axes = {column: figure.add_axes((left, PANEL_BOTTOM, width, PANEL_HEIGHT))
            for column, (_, _, _, (left, width)) in PANELS.items()}
    across = blended_transform_factory(figure.transFigure, axes["merge"].transData)      # the figure's width, a row's height
    above = blended_transform_factory(figure.transFigure, axes["merge"].transAxes)       # the figure's width, the panels' height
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
    for level, (words, strength, _, colour, _) in zip((1.085, 1.035), SETS.values()):      # the legend, beside the columns' titles
        figure.text(BAND_LEFT, level, "■", transform=above, color=tint("#4d4d4d", strength), fontsize=11)
        figure.text(BAND_LEFT + 0.014, level, words, transform=above, color=colour, fontsize=8.5)

    def total(ax, column, row, of, size):                  # the figure of several brains, for each set of fragments
        for name, (_, _, shift, colour, weight) in SETS.items():
            if column == ONCE and name != "cache":
                continue
            ax.text(0, row + (0 if column == ONCE else shift), written(column, together(numbers[name], cable[name], column, of)),
                    va="center", color=colour, fontsize=size, fontweight=weight)

    for place, (column, (hue, title, words, _)) in enumerate(PANELS.items()):
        ax = axes[column]
        ax.patch.set_alpha(0)
        ticks, names, bold = [], [], []
        for group in groups:
            rows = list(group.places.items())
            for name, (_, strength, shift, colour, _) in SETS.items():
                if column == ONCE and name != "cache":
                    continue
                shift, height = (0, THICK) if column == ONCE else (shift, THIN)
                ax.barh([row + shift for _, row in rows], [numbers[name][column, brain] for brain, _ in rows], height=height,
                        color=tint(hue, strength))
                for brain, row in rows:
                    ax.annotate(written(column, numbers[name][column, brain]), (numbers[name][column, brain], row + shift),
                                xytext=(5, 0), textcoords="offset points", va="center", color=colour,
                                fontsize=9 if column == ONCE else 8.5, annotation_clip=False)
            ticks += [row for _, row in rows]
            names += [brain for brain, _ in rows]
            if group.total is not None:
                total(ax, column, group.total, [brain for brain, _ in rows], 9)
                ticks.append(group.total)
                names.append(f"all {how_many(len(rows))}")
                bold.append(len(ticks) - 1)
        total(ax, column, everything, brains, 9.5)
        ticks.append(everything)
        names.append(f"all {how_many(len(brains))} brains")
        bold.append(len(ticks) - 1)
        most = max(numbers[name][column, brain] for name in SETS for brain in brains)
        marks = MaxNLocator(nbins=2, integer=True).tick_values(0, most)
        ax.set_xlim(0, max(marks[-1], most))
        ax.set_xticks(marks, [f"{int(mark)}%" if column == SHARE else f"{int(mark):,}" for mark in marks])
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
    figure.text(BAND_LEFT, 0.96, "Errors the capsule counts on each brain, by the brain's role in the rule search", color=INK,
                fontsize=13.5, fontweight="bold")
    if chosen["packs"]:                                    # another version than the capsule's own: named beside the title
        figure.text(BAND_LEFT + BAND_WIDTH, 0.96, f"metric package at {chosen['commit'][:7]}", color=INK, fontsize=10, ha="right")
    figure.text(BAND_LEFT, 0.927, "Counted by the CodeOcean capsule against the neurons traced in each brain, on two sets of the "
                "brain's fragments: its unedited cache graph, which a search of rules is scored on, and every fragment.",
                color=INK, fontsize=9)
    notes = ("Cache graph, errors: the rows of a brain's truth tables (truth/merge_sites.csv and truth/split_places.csv under "
             "candidate/discovery/results/), which the rules of a search are scored against.",
             "Neurons: the rows of original_results.csv of the capsule's run on the unedited graph, from which those tables "
             "were made.",
             "Omitted edges: the capsule's % Omit Edges in a run's results; a brain's and a group's figure is the mean of its "
             "neurons weighted by their cable, as the capsule's overview states a brain's.",
             "Every fragment: the capsule's run on the fragment SWCs as the bucket holds them (794491 and 794493: filtered at "
             "about 100 um before upload).",
             "The capsule counts an unlabeled stretch of a neuron that borders on one fragment alone as covered: with every "
             "fragment fewer stretches do, so the omitted edges can be more (754612, 754613).")
    for below, note in enumerate(notes):
        figure.text(BAND_LEFT, 0.098 - 0.021 * below, note, color=QUIET, fontsize=8)
    return figure


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    capsule_version.add_option(parser)
    chosen = capsule_version.use(parser.parse_args().metric)     # the packs the evaluator reads from here on
    numbers, cable = counted(chosen)
    path = FIGURE.with_name(f"{FIGURE.stem}{chosen['packs']}{FIGURE.suffix}")
    path.parent.mkdir(exist_ok=True)
    draw(numbers, cable, chosen).savefig(path, dpi=200, facecolor="white")
    print(f"{path.relative_to(evaluator.REPO)}")
    everyone = [brain for brains in evaluator.GROUPS.values() for brain in brains]
    for name, (words, *_) in SETS.items():
        print(f"{words}")
        for group, brains in list(evaluator.GROUPS.items()) + [("all", everyone)]:
            sums = "   ".join(f"{title.lower()} {written(column, together(numbers[name], cable[name], column, brains)):>7}"
                              for column, (_, title, _, _) in PANELS.items())
            each = "  ".join(f"{brain}: " + " / ".join(written(column, numbers[name][column, brain]) for column in PANELS)
                             for brain in brains) if group != "all" else ""
            print(f"  {ROLES[group][0] if group != 'all' else 'All':<10} {sums}   {each}")


if __name__ == "__main__":
    main()
