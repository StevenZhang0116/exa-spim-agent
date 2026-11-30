"""Draw a run of the rule search: its chosen rule beside the declared rule, by the capsule.

No rule is run here. The figures are drawn from what ``choose_and_test.py`` left in the run's
folder (``summary.json``, ``budget_curve.csv``, the chosen rule's stored output) and from
``results/references_<kind>.csv``, for any run of either kind.

``comparison_figure`` (``figures/<run>.png``). Every brain has three bars: the declared rule with
all it generates (N candidates), the chosen rule with the first N of its list, which is what the
search was scored on, and the chosen rule with all it generates, to see what more candidates
reach. The third is counted here from the rule's stored output (``whole_output``). A tick beside
the first two marks the reference line named in TICK (for split, the declared family in order of
the gap, N candidates). In each recall bar stands how many candidates it is reached with; the
numbers count all candidates of the brain, whether the capsule can judge them or not. Beside a
precision stands the number it is taken over, the candidates the capsule could judge.
The brains are grouped by their role: the search saw the first group, the second chose the rule,
the last is the test. Beside a group's name stands the difference of mean recall between the two
rules, with the interval ``choose_and_test.py`` computed by resampling the ground-truth neurons.
The band under the title says how the rule was found and gives the rule in a sentence. The sentence
is not generated: it is read from ``rule_in_words.txt`` in the run's folder, written by whoever
read the chosen rule's code.

``budget_figure`` (``figures/<run>_budget.png``). What the rules reach with another number of
candidates: the mean recall of each group of brains when every brain keeps a share of N, the
number the declared rule produces on it, with every rule's candidates taken in its own order. The
axis names N as the number of candidates of the group's brains together.

Run on a compute node in panda, from the repository root:

    python candidate/discovery/plot_trial.py --run split_trial01

From other code: ``run, summary, table = load_run(name)``, then either function.
"""
import argparse
import json
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import line_folders  # noqa: E402

INK, QUIET, DECLARED = "#191919", "#666666", "#b4b4b4"
# the chosen rule with N candidates kept, the band, the chosen rule with all it generates kept
CHOSEN = {"merge": ("#257de0", "#eaf3fe", "#9cc5f2"), "split": ("#f47230", "#fef0e8", "#f9b795")}
EVERYTHING = "all generated"                             # the line of the chosen rule with its whole output kept
TICK = {"split": "gap order", "merge": None}             # the reference line drawn beside the two rules
GROUP_WORDS = {"search": "Search brains (the search saw these)", "choice": "Choice brains (never seen by the search)",
               "test": "Test brain (used once, after the choice)"}
MEASURES = {"recall": "Recall: capsule errors reached", "precision": "Precision: kept candidates at a capsule error"}
UNIT = 0.64                 # inches per row of the comparison
TICK_WORDS = {"gap order": "the declared family in order of the gap, same number of candidates"}
FAMILY_WORDS = {"gap order": "the declared family without its limit of two partners"}
ORDER_WORDS = {"split": "in order of the gap", "merge": "junctions first, then shaft nodes at a tip"}


def load_run(name):
    """``(run folder, summary, table)`` of a run: the table has one row per line and brain, the
    reference lines of ``reference_lines.py`` and the rows of the run's summary."""
    run = evaluator.RESULTS / "runs" / name
    summary = json.loads((run / "summary.json").read_text())
    references = pd.read_csv(evaluator.RESULTS / f"references_{summary['kind']}.csv", dtype={"brain": str})
    table = pd.concat([references, pd.DataFrame(summary["rows"]).astype({"brain": str})], ignore_index=True)
    return run, summary, table


def short(number):
    """A count in about three digits: 29.7 K, 401 K, 1.12 M."""
    for unit, size in (("M", 1e6), ("K", 1e3)):
        if number >= size:
            value = number / size
            return f"{value:.{0 if value >= 100 else 1 if value >= 10 else 2}f} {unit}"
    return f"{number:.0f}"


LEGEND_ROW = 0.26           # inches between two rows of a legend


def legend_row(figure, entries, left, level, height, right=0.97):
    """Legend entries from ``left`` (figure fraction), the baseline of their words at ``level``; each
    entry follows the one before it, whatever the length of its words, and a new row begins when
    the next entry would pass ``right``. An entry is ``(mark, colour, words)`` with the mark "bar",
    "line", "thin" or "tick"; ``height`` is the figure's height in inches."""
    renderer, start = figure.canvas.get_renderer(), left
    for mark, shade, words in entries:
        indent = 0.022 if mark in ("bar", "tick") else 0.028
        text = figure.text(0, 0, words, color=INK, fontsize=9, va="bottom")
        width = text.get_window_extent(renderer).width / figure.bbox.width
        if left > start and left + indent + width > right:
            left, level = start, level - LEGEND_ROW / height
        text.set_position((left + indent, level))
        if mark == "bar":
            figure.add_artist(Rectangle((left, level - 0.01 / height), 0.016, 0.10 / height, transform=figure.transFigure,
                                        color=shade, lw=0))
        elif mark == "tick":
            figure.add_artist(Line2D([left + 0.008, left + 0.008], [level - 0.03 / height, level + 0.14 / height],
                                     transform=figure.transFigure, color=shade, linewidth=1.3))
        else:
            figure.add_artist(Line2D([left, left + 0.022], [level + 0.05 / height, level + 0.05 / height],
                                     transform=figure.transFigure, color=shade, linewidth=2.4 if mark == "line" else 1.2))
        left += indent + width + 0.04


def whole_output(run, summary):
    """The chosen rule when everything it generates is kept, one row per brain (the line
    EVERYTHING). Counted here from the rule's stored output with the evaluator's own scoring, the
    cut moved to the end of the output; no rule is run."""
    kind, rows = summary["kind"], []
    for group, brains in evaluator.GROUPS.items():
        if group not in summary:
            continue
        work = line_folders(run, summary, group)["chosen"]
        for brain in brains:
            folder = evaluator.brain_folder(brain)
            truth, raw = evaluator.load_truth(folder, kind), np.load(work / brain / "candidates.npy")
            truth.kept = len(raw)                        # every candidate of the output counts
            counts, _, _ = evaluator.score(kind, raw, folder, truth)
            rows.append({"line": EVERYTHING, "brain": brain, **counts})
    return pd.DataFrame(rows)


def saved(figure, name, suffix, out):
    out = Path(out) if out else HERE / "figures" / f"{name}{suffix}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(out, dpi=200, facecolor="white")
    plt.close(figure)
    return out


def comparison_figure(run, summary, table, name, out=None):
    """Recall and precision per brain and role, three bars a brain: the declared rule, the chosen
    rule with as many candidates kept, and the chosen rule with all it generates kept."""
    kind = summary["kind"]
    if not (table["line"] == EVERYTHING).any():
        table = pd.concat([table, whole_output(run, summary)], ignore_index=True)
    sentence = textwrap.wrap((run / "rule_in_words.txt").read_text().strip(), 165)
    groups = [(group, [brain for brain in members if ((table["brain"] == brain) & (table["line"] == "chosen")).any()])
              for group, members in evaluator.GROUPS.items()]
    groups = [(group, members) for group, members in groups if members]

    rows, heads, position = [], [], 0.0                  # a row: (position, group, brain or None for the group's mean)
    for group, members in groups:
        heads.append((position, group))
        position += 0.85
        for brain in [*members, *([None] if len(members) > 1 else [])]:
            rows.append((position, group, brain))
            position += 1
        position += 0.35
    upper, lower = -0.45, rows[-1][0] + 0.60
    colour, band, light = CHOSEN[kind]
    bars = ((-0.29, "declared", DECLARED), (0.0, "chosen", colour), (0.29, EVERYTHING, light))
    legend = [("bar", DECLARED, "declared rule (heuristic): all it generates, N candidates"),
              ("bar", colour, "rule found by the search: the first N of its list"),
              ("bar", light, "rule found by the search: all it generates")]
    if TICK[kind]:
        legend.append(("tick", INK, TICK_WORDS[TICK[kind]]))

    def part(line, group, brain):
        return table[(table["line"] == line) & (table["brain"].isin([brain] if brain else dict(groups)[group]))]

    def value(line, group, brain, measure):
        found = part(line, group, brain)
        return float("nan") if found.empty else 100 * found[measure].mean()

    def counted(line, group, brain):
        """What stands in a recall bar: how many candidates of the brain its recall is reached with."""
        kept, brains = part(line, group, brain)["kept"].sum(), [brain] if brain else dict(groups)[group]
        where = "" if brain else f", {len(brains)} brains"
        budget, rule = summary.get(group, {}).get("budget", {}), "chosen" if line == EVERYTHING else line
        more = "over " if set(brains) & set(budget.get("cut_short", {}).get(rule, [])) else ""
        if line == EVERYTHING:
            return f"all {more}{short(kept)} it generates{where}"
        made = budget.get("generated", {}).get(rule)
        if made is None:                                 # a summary from before the outputs were counted
            return f"{short(kept)} candidates{where}"
        made = sum(made[one] for one in brains)
        return (f"{short(kept)} candidates, all it generates{where}" if made == kept
                else f"the first {short(kept)} of {more}{short(made)}{where}")

    shown = table[table["line"].isin(["declared", "chosen"]) & table["brain"].isin([brain for _, members in groups for brain in members])]
    judged = shown["kept_evaluated"].sum() / shown["kept"].sum()

    # distances from the top of the figure, in inches
    band_top, band_height = 1.38, 0.38 + 0.165 * len(sentence)
    legend_at = band_top + band_height + 0.32
    axes_top = legend_at + 0.62 + (LEGEND_ROW if len(legend) > 3 else 0)        # four entries take two rows
    axes_height = UNIT * (lower - upper)
    height = axes_top + axes_height + 0.62
    figure = plt.figure(figsize=(12, height))
    for column, (measure, words) in enumerate(MEASURES.items()):
        ax = figure.add_axes((0.14 + column * 0.44, 0.62 / height, 0.30, axes_height / height))
        ax.patch.set_visible(False)                      # a group's line of text may run past the panel's edge
        for at, group, brain in rows:
            for offset, line, shade in bars:
                share = value(line, group, brain, measure)
                ax.barh(at + offset, share, height=0.25, color=shade)
                label = ax.text(share + 1.5, at + offset, f"{share:.1f}%", va="center", ha="left", color=INK, fontsize=8,
                                fontweight="bold" if brain is None else "normal")
                beside = dict(xy=(1, 0.5), xycoords=label, xytext=(4, 0), textcoords="offset points", va="center", ha="left",
                              color=QUIET, fontsize=7.5)
                if measure == "precision" and brain is not None:         # what the precision is taken over
                    ax.annotate(f"of {int(part(line, group, brain)['kept_evaluated'].sum()):,}", **beside)
                if measure == "recall":                  # how many candidates this bar stands for, in the bar
                    if share >= 60:
                        ax.text(1.2, at + offset, counted(line, group, brain), va="center", ha="left", color=INK, fontsize=7.5)
                    else:                                # no room in a short bar
                        ax.annotate(counted(line, group, brain), **beside)
            if measure == "recall" and TICK[kind]:       # beside the two bars with N candidates
                mark = value(TICK[kind], group, brain, measure)
                ax.plot([mark, mark], [at - 0.44, at + 0.14], color=INK, linewidth=1.3)
            if column == 0:
                ax.text(-1.6, at, brain or "mean", color=INK, fontsize=9, va="center", ha="right",
                        fontweight="bold" if brain is None else "normal")
        ax.set_xlim(0, 100)
        ax.set_ylim(lower, upper)
        ax.set_xticks([0, 50, 100], ["0", "50", "100%"])
        ax.set_yticks([])
        ax.tick_params(length=0, labelsize=8, labelcolor=QUIET)
        for side in ax.spines.values():
            side.set_visible(False)
        ax.text(0, 1.0 + 0.14 / axes_height, words, transform=ax.transAxes, color=INK, fontsize=11, fontweight="bold")
        if column == 0:
            for at, group in heads:
                head = ax.text(0, at, GROUP_WORDS[group], color=INK, fontsize=9, fontweight="bold", va="center", ha="left")
                difference = summary.get(group)
                if difference and "difference" in difference:
                    figure.canvas.draw()
                    edge = ax.transData.inverted().transform(head.get_window_extent().get_points())[1, 0]
                    ax.text(edge + 2.5, at, f"{100 * difference['difference']:+.1f} points ({100 * difference['low']:+.1f} to "
                            f"{100 * difference['high']:+.1f})", color=INK, fontsize=9, va="center", ha="left")
    figure.text(0.03, 1 - 0.33 / height, f"A {kind} rule found by a search, beside the declared rule", color=INK,
                fontsize=13.5, fontweight="bold")
    figure.text(0.03, 1 - 0.60 / height, "Three bars a brain: the declared rule with all it generates (N candidates), the found rule "
                "with the first N of its list, and the found rule with all it generates.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.79 / height, "Each recall bar says how many candidates that is, counting all candidates of the brain. "
                "Errors are those the capsule counts.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.98 / height, f"Precision is over the candidates the capsule could judge (the number after \"of\"): "
                f"{judged:.1%} of those kept with N; the others lie on neurons without a tracing.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 1.17 / height, "Beside a group's name: mean recall of the found rule with N candidates minus the declared "
                "rule's, with the 2.5 to 97.5 percentiles over resampled ground-truth neurons.", color=QUIET, fontsize=9)
    low = 1 - (band_top + band_height) / height
    figure.add_artist(Rectangle((0.03, low), 0.94, band_height / height, transform=figure.transFigure, color=band, lw=0))
    figure.add_artist(Rectangle((0.03, low), 0.004, band_height / height, transform=figure.transFigure, color=colour, lw=0))
    figure.text(0.042, 1 - (band_top + 0.23) / height, f"The rule (found by AIDE with {summary.get('model') or 'a language model'}, "
                f"solution {summary['chosen_step'] + 1} of {summary['solutions']})", color=INK, fontsize=10.5, fontweight="bold")
    figure.text(0.042, 1 - (band_top + 0.31) / height, "\n".join(sentence), color=INK, fontsize=8.6, va="top", linespacing=1.35)
    legend_row(figure, legend, 0.14, 1 - legend_at / height, height)
    figure.text(0.03, 0.10 / height, f"Numbers of candidate/discovery/results/runs/{name}/summary.json and "
                f"results/references_{kind}.csv; the bars of all it generates are counted from the rule's stored output.",
                color=QUIET, fontsize=8)
    return saved(figure, name, "", out)


def budget_figure(run, summary, name, out=None):
    """Recall by the number of candidates kept, as a share of N: one panel per group of brains."""
    kind = summary["kind"]
    curve = pd.read_csv(run / "budget_curve.csv")
    groups = [group for group in evaluator.GROUPS if "budget" in summary.get(group, {})]
    colour = CHOSEN[kind][0]
    height, axes_top, axes_height = 5.9, 1.85, 3.15
    figure = plt.figure(figsize=(12, height))
    for column, group in enumerate(groups):
        budget, part = summary[group]["budget"], curve[curve["group"] == group]
        ax = figure.add_axes((0.055 + column * 0.318, 1 - (axes_top + axes_height) / height, 0.275, axes_height / height))
        ax.patch.set_visible(False)

        def drawn(line):                                 # a line ends where its output ends on every brain
            table = part[(part["line"] == line) & (part["share"] <= max(1.0, budget["output"][line][1]) + 1e-9)]
            return 100 * table["share"].to_numpy(), 100 * table["recall"].to_numpy()

        def kept(share):                                 # all candidates of the group's brains at a share of N
            return sum(int(np.floor(share * number + 1e-9)) for number in budget["candidates"].values())

        ax.axvline(100, color="#dcdcdc", linewidth=1, zorder=0)
        if TICK[kind]:
            ax.plot(*drawn(TICK[kind]), color=INK, linewidth=1.2)
        declared, found = 100 * budget["recall_at"]["declared"]["1"], 100 * budget["recall_at"]["chosen"]["1"]
        ax.plot(*drawn("declared"), color=DECLARED, linewidth=2.4)
        ax.plot(*drawn("chosen"), color=colour, linewidth=2.4)
        ax.plot(100, declared, "o", color=DECLARED, markersize=7)
        ax.plot(100, found, "o", color=colour, markersize=7)
        needed = budget["needed_for_mean"]
        ring = dict(marker="o", markerfacecolor="white", markeredgecolor=colour, markeredgewidth=1.7, linestyle="none")
        if needed is not None:
            ax.plot([100 * needed, 100], [declared, declared], color=QUIET, linewidth=0.9, linestyle=(0, (2, 2)))
            ax.plot(100 * needed, declared, markersize=7, **ring)
        notes = [(dict(marker="o", color=colour, linestyle="none"), f"found rule, N candidates: {found:.1f}%"),
                 (dict(marker="o", color=DECLARED, linestyle="none"), f"declared rule, N candidates: {declared:.1f}%"),
                 (ring, "the declared rule's recall is not reached" if needed is None
                  else f"same recall: {needed:.0%} of N ({short(kept(needed))})")]
        if "generated" in budget:                        # everything the found rule generates lies beyond the axis
            made = sum(budget["generated"]["chosen"].values())
            notes.append((dict(marker=">", color=colour, linestyle="none"),
                          f"all it generates, {'over ' if budget['cut_short'].get('chosen') else ''}{short(made)}: "
                          f"{100 * budget['recall_of_output']['chosen']:.1f}%"))
        for index, (mark, words) in enumerate(notes):
            at = 0.345 - index * 0.085
            ax.text(0.27, at, "     " + words, transform=ax.transAxes, color=INK, fontsize=9, va="center",
                    bbox=dict(facecolor="white", edgecolor="none", pad=2.0))
            ax.plot(0.29, at, markersize=6, transform=ax.transAxes, clip_on=False, zorder=5, **mark)
        ax.set_xlim(0, 200)
        ax.set_ylim(0, 102)
        ax.set_xticks([0, 50, 100, 150, 200], ["0", "50%", f"N = {short(kept(1.0))}", "150%", "200%"])
        ax.set_yticks([0, 25, 50, 75, 100], ["0", "", "50", "", "100%"] if column == 0 else [""] * 5)
        ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, labelsize=8, labelcolor=QUIET)
        ax.get_xticklabels()[2].set_color(INK)
        for side in ax.spines.values():
            side.set_visible(False)
        ax.text(0, 1.0 + 0.16 / axes_height, GROUP_WORDS[group], transform=ax.transAxes, color=INK, fontsize=10, fontweight="bold")
    figure.text(0.03, 1 - 0.33 / height, f"Recall of the found {kind} rule by the number of candidates kept", color=INK,
                fontsize=13.5, fontweight="bold")
    figure.text(0.03, 1 - 0.60 / height, "Mean recall of a group's brains when every brain keeps a share of N, the number of candidates "
                "the declared rule produces on it. Each rule's candidates are taken in its own order.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.79 / height, "A line ends where the rule's output ends. The search scored the found rule with N candidates "
                "only, so its order before N was never what it was searched for.", color=QUIET, fontsize=9)
    legend = [("line", DECLARED, f"declared rule (heuristic), {ORDER_WORDS[kind]}"), ("line", colour, "rule found by the search")]
    if TICK[kind]:
        legend.append(("thin", INK, FAMILY_WORDS[TICK[kind]]))
    legend_row(figure, legend, 0.055, 1 - 1.22 / height, height)
    figure.text(0.5, 0.30 / height, "Candidates kept on a brain, as a share of N. The number at N: all candidates of the group's "
                "brains together, judged by the capsule or not.", color=QUIET, fontsize=9, ha="center")
    figure.text(0.03, 0.08 / height, f"Numbers of candidate/discovery/results/runs/{name}/budget_curve.csv and summary.json.",
                color=QUIET, fontsize=8)
    return saved(figure, name, "_budget", out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", required=True)
    options = parser.parse_args()
    run, summary, table = load_run(options.run)
    print(comparison_figure(run, summary, table, options.run).relative_to(evaluator.REPO))
    if (run / "budget_curve.csv").exists():
        print(budget_figure(run, summary, options.run).relative_to(evaluator.REPO))


if __name__ == "__main__":
    main()
