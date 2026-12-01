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

``progress_figure`` (``figures/<kind>_search_progress.png``). How the searches of several runs of one
kind went, step by step: every solution a search wrote at the score the search was given for it
(the mean recall of the search brains with N candidates kept), in the order written, and the best
so far as a line; beside it the test brain on the same scale, where a run has one solution, the
chosen one, because the test brain is used once per run, drawn twice: with the first N of its
list kept, and with all it generates (the length of that list beside it). It is read from each
engine's own record of the search (``search_record``), so a run needs no choice or test to be
drawn, and an engine needs no code here. The scores at left are the search's own and only rise
along a line. A solid dot set a new best, a ring scored exactly as an earlier solution, a star is
the solution that was chosen. The numbers behind the figure are printed as a table.

Run on a compute node in panda, from the repository root:

    python candidate/discovery/plot_trial.py --run split_trial01
    python candidate/discovery/plot_trial.py --progress split_trial01 split_trial02

From other code: ``run, summary, table = load_run(name)``, then either of the first two functions;
``progress_figure(names)`` takes the runs' names.
"""
import argparse
import json
import math
import re
import sys
import textwrap
from pathlib import Path
from types import SimpleNamespace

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
from choose_and_test import SAME, engine_of, line_folders, solutions  # noqa: E402

INK, QUIET, DECLARED = "#191919", "#666666", "#b4b4b4"
GRID, AXIS = "#e7e7e7", "#c2c2c2"
# The colour of a run among the runs of its kind, taken in the order of their names, so that a run keeps
# its colour whichever runs are drawn beside it. A fixed order of hues, not cycled: neighbours in it stay
# apart under the common colour-vision deficiencies. Orange, aqua, yellow and magenta are faint on white,
# which is why a line also carries its run's name at its end.
RUN_COLOURS = ("#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647")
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
    "line", "thin" or "tick", or the properties of a marker as a dict; ``height`` is the figure's
    height in inches."""
    renderer, start = figure.canvas.get_renderer(), left
    for mark, shade, words in entries:
        indent = 0.028 if mark in ("line", "thin") else 0.022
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
        elif isinstance(mark, dict):
            figure.add_artist(Line2D([left + 0.008], [level + 0.05 / height], transform=figure.transFigure, linestyle="none",
                                     **{"color": shade, **mark}))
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
    figure.text(0.042, 1 - (band_top + 0.23) / height, f"The rule (found by {summary['engine_words']} with "
                f"{summary.get('model') or 'a language model'}, {summary['chosen_place']})", color=INK, fontsize=10.5, fontweight="bold")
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


def search_record(name):
    """A run's search as its engine recorded it, whichever engine. ``rows`` has one row per solution
    in the order written: ``number`` (the solution's number as the engine counts it for people; 0
    for a program the search started from), ``score`` (the mean recall of the search brains that
    the search was given for it; NaN when it failed), ``best`` (the best score so far), ``new`` (it
    set a new best) and ``again`` (it scored exactly as an earlier solution). With them the run's
    kind, engine and minutes and, once a rule has been chosen from the run, the chosen solution's
    number, its recall on the brains outside the search (``outside``) and what everything it
    generates reaches there (``whole``: the recall, and the length of its list in N)."""
    run = evaluator.RESULTS / "runs" / name
    table, kind = solutions(run)
    engine = engine_of(run)
    table = table.sort_values("step").reset_index(drop=True)

    def number(step):
        found = re.search(r"\d+", engine.place(step, table))
        return int(found.group()) if found else 0

    rows = pd.DataFrame({"number": [number(step) for step in table["step"]],
                         "score": pd.to_numeric(table["recorded"], errors="coerce").where(~table["failed"].astype(bool))})
    rows["best"] = rows["score"].cummax().ffill()
    before = rows["best"].shift()
    rows["new"] = rows["score"].notna() & (before.isna() | (rows["score"] > before))
    seen, again = [], []
    for value in rows["score"]:
        again.append(bool(np.isfinite(value) and any(abs(value - one) < SAME for one in seen)))
        if np.isfinite(value):
            seen.append(value)
    rows["again"] = again
    summary = json.loads((run / "summary.json").read_text()) if (run / "summary.json").exists() else {}
    done = json.loads((run / "done.json").read_text()) if (run / "done.json").exists() else {}
    budgets = {group: summary[group]["budget"] for group in ("choice", "test") if "budget" in summary.get(group, {})}
    return SimpleNamespace(name=name, kind=kind, engine=engine.WORDS, rows=rows, minutes=done.get("minutes"),
                           chosen=number(summary["chosen_step"]) if "chosen_step" in summary else None,
                           outside={group: summary[group]["score"] for group in ("choice", "test") if group in summary},
                           whole={group: (budget["recall_of_output"]["chosen"], budget["output"]["chosen"][0])
                                  for group, budget in budgets.items()})


def progress_figure(names, out=None):
    """The searches of runs of one kind step by step (``figures/<kind>_search_progress.png``): the score
    of every solution on the search brains in the order written with the best so far as a line, and
    beside it the test brain, on which a run has its chosen solution alone, twice: with the first N
    of its list kept and with all of it. Prints the numbers behind it as a table."""
    records = [search_record(name) for name in names]
    kind = records[0].kind
    if any(record.kind != kind for record in records):
        sys.exit("the runs are not of one kind")
    known = sorted(path.name for path in (evaluator.RESULTS / "runs").iterdir() if path.is_dir() and path.name.startswith(f"{kind}_"))
    known += [name for name in names if name not in known]
    slots = {name: known.index(name) for name in names}
    if max(slots.values()) >= len(RUN_COLOURS):
        sys.exit(f"{len(known)} runs of the kind and {len(RUN_COLOURS)} colours: draw fewer runs per figure")

    def declared_on(brains):
        """The declared rule's mean recall on brains in percent, from their packs (None when one is not prepared)."""
        packs = [evaluator.brain_folder(brain) / "truth" / "meta.json" for brain in brains]
        if not all(pack.exists() for pack in packs):
            return None
        return 100 * float(np.mean([json.loads(pack.read_text())["declared_recall"][kind] for pack in packs]))

    def written(record):                                 # the solutions the search wrote itself
        return record.rows[record.rows["number"] > 0]

    def set_apart(values, gap):
        """Levels for labels at ascending ``values``, no two of them closer than ``gap``."""
        levels, level = [], -math.inf
        for value in values:
            level = max(value, level + gap)
            levels.append(level)
        return levels

    declared, declared_test = declared_on(evaluator.SEARCH), declared_on(evaluator.TEST)
    tested = sorted(((100 * record.outside["test"], record) for record in records if "test" in record.outside),
                    key=lambda mark: mark[0])
    tested_whole = sorted(((100 * record.whole["test"][0], record) for record in records if "test" in record.whole),
                          key=lambda mark: mark[0])
    longest = max(int(record.rows["number"].max()) for record in records)
    top = max(100 * record.rows["best"].max() for record in records)
    lowest = min(100 * record.rows["score"].min() for record in records)
    # one scale for all panels, so that a recall on the search brains can be set beside one on the test brain
    limits = (max(math.floor(min(declared, lowest)), math.floor(declared) - 5) - 0.5,
              math.ceil(max([top, *(value for value, _ in tested), *(value for value, _ in tested_whole)])) + 0.5)
    span = limits[1] - limits[0]

    def hours(minutes):
        return f"{int(minutes // 60)} h {int(round(minutes % 60))} min" if minutes >= 60 else f"{minutes:.0f} min"

    def words(record):
        """A run in two parts: its search, and its chosen rule on the brains outside the search (None before the choice)."""
        mine = written(record)
        new, again = int(mine["new"].sum()), int(mine["again"].sum())
        search = (f"{record.name}, {record.engine}: {len(mine)} solutions"
                  + (f" in {hours(record.minutes)}" if record.minutes is not None else " so far")
                  + f"; {new} new best{'' if new == 1 else 's'}, {again} repeat{'' if again == 1 else 's'}")
        failed = int(mine["score"].isna().sum())
        if failed:
            search += f", {failed} failed"
        if not record.outside:
            return search, None
        places = {"choice": "the choice brains", "test": "the test brain"}
        return search, f"chosen: solution {record.chosen}, " + ", ".join(
            f"{100 * score:.2f}% on {places[group]}" for group, score in record.outside.items())

    rows_of_legend = len(records) + 1
    legend_at = 1.16                                     # inches from the top of the figure
    axes_top = legend_at + LEGEND_ROW * rows_of_legend + 0.42
    axes_height = 3.7
    height = axes_top + axes_height + 0.86
    figure = plt.figure(figsize=(12, height))
    bottom = 1 - (axes_top + axes_height) / height
    search = figure.add_axes((0.05, bottom, 0.315, axes_height / height))
    test = figure.add_axes((0.545, bottom, 0.20, axes_height / height))
    whole = figure.add_axes((0.775, bottom, 0.20, axes_height / height))
    for ax in (search, test, whole):
        ax.set_xlim(-1.2, longest + 1.2)
        ax.set_ylim(*limits)
        ax.set_xticks(np.arange(0, longest + 1, 10 if longest <= 80 else 20))
        ticks = np.arange(math.ceil(limits[0] / 2) * 2, limits[1] + 1e-9, 2)
        ax.set_yticks(ticks, [f"{tick:.0f}%" for tick in ticks])
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, labelsize=8, labelcolor=QUIET, labelleft=ax is not whole)   # the third reads the second's scale
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(AXIS)
        ax.set_xlabel("solution of the search, in the order written" if ax is search else "solution of the search", color=QUIET,
                      fontsize=9, labelpad=6)

    for record in records:
        colour, rows = RUN_COLOURS[slots[record.name]], record.rows
        x, y = rows["number"].to_numpy(), 100 * rows["score"].to_numpy()
        new, again = rows["new"].to_numpy() & (x > 0), rows["again"].to_numpy()
        other = np.isfinite(y) & ~new & ~again & (x > 0)
        search.step(x, 100 * rows["best"].to_numpy(), where="post", color=colour, linewidth=2.0, solid_capstyle="round",
                    solid_joinstyle="round", zorder=3)
        search.plot(x[other], y[other], "o", color=colour, alpha=0.38, markersize=4.6, markeredgewidth=0, zorder=2)
        search.plot(x[again], y[again], "o", markerfacecolor="white", markeredgecolor=colour, markeredgewidth=1.3, markersize=5.2,
                    zorder=4)
        search.plot(x[new], y[new], "o", color=colour, markeredgecolor="white", markeredgewidth=1.2, markersize=6.6, zorder=5)
        if record.chosen is not None:
            at = rows[rows["number"] == record.chosen]
            search.plot(at["number"], 100 * at["score"], "*", color=colour, markeredgecolor="white", markeredgewidth=0.9,
                        markersize=15, zorder=6)
    search.axhline(declared, color=DECLARED, linewidth=1.2, zorder=1)
    search.text(longest + 0.9, declared + 0.012 * span, f"declared rule, {declared:.2f}%", color=QUIET, fontsize=8.5, ha="right",
                va="bottom")
    search.text(0, 1.0 + 0.14 / axes_height, f"Mean recall of the {len(evaluator.SEARCH)} search brains with N candidates kept",
                transform=search.transAxes, color=INK, fontsize=10.5, fontweight="bold")
    # a line's end carries its run's name and best score; ends that lie close are set apart and tied to their lines
    ends = sorted(((100 * record.rows["best"].iloc[-1], int(record.rows["number"].iloc[-1]), record) for record in records),
                  key=lambda end: end[0])
    for (value, last, record), level in zip(ends, set_apart([end[0] for end in ends], 0.06 * span)):
        search.annotate("", xy=(last, value), xytext=(1.03, level), textcoords=("axes fraction", "data"), annotation_clip=False,
                        arrowprops=dict(arrowstyle="-", color=AXIS, linewidth=0.8, shrinkA=4, shrinkB=3))
        search.plot(1.04, level, "o", color=RUN_COLOURS[slots[record.name]], markersize=5.5, transform=search.get_yaxis_transform(),
                    clip_on=False, zorder=6)
        search.text(1.058, level, f"{record.name}  {value:.2f}%", transform=search.get_yaxis_transform(), color=INK, fontsize=8.5,
                    va="center", ha="left")

    # the test brain: a search never sees it, and a run has one solution on it, the chosen one; with the first
    # N of that solution's list kept, as a search is scored, and with all the solution generates
    panels = ((test, tested, lambda value, record: f"{record.name}  {value:.2f}%",
               f"Test brain {', '.join(evaluator.TEST)}, first N kept",
               "No search sees this brain. Only a\nrun's chosen solution is run on it,\nonce: one star a run, its recall\n"
               "with the first N of its list kept."),
              (whole, tested_whole, lambda value, record: f"{record.name}  {value:.2f}%, {record.whole['test'][1]:.1f} N",
               "Test brain, all candidates kept",
               "The same solutions with all that\nthey generate kept, and the length\nof that list in N. A longer list\n"
               "always reaches more; a search is\nscored on the first N."))
    for ax, marks, label, title, note in panels:
        if declared_test is not None:
            ax.axhline(declared_test, color=DECLARED, linewidth=1.2, zorder=1)
            ax.text(longest + 0.9, declared_test + 0.012 * span, f"declared rule, {declared_test:.2f}%", color=QUIET, fontsize=8.5,
                    ha="right", va="bottom")
        for (value, record), level in zip(marks, set_apart([value for value, _ in marks], 0.06 * span)):
            ax.plot(record.chosen, value, "*", color=RUN_COLOURS[slots[record.name]], markeredgecolor="white", markeredgewidth=0.9,
                    markersize=15, zorder=6)
            ax.annotate(label(value, record), xy=(record.chosen, value), xytext=(record.chosen - 0.07 * longest, level),
                        color=INK, fontsize=8.5, va="center", ha="right", bbox=dict(facecolor="white", edgecolor="none", pad=1.5),
                        arrowprops=dict(arrowstyle="-", color=AXIS, linewidth=0.8, shrinkA=3, shrinkB=8))
        ax.text(0.04, 0.42, note, transform=ax.transAxes, color=QUIET, fontsize=8.5, va="center", linespacing=1.45,
                bbox=dict(facecolor="white", edgecolor="none", pad=3.0))
        ax.text(0, 1.0 + 0.14 / axes_height, title, transform=ax.transAxes, color=INK, fontsize=10.5, fontweight="bold")

    figure.text(0.03, 1 - 0.33 / height, f"The {kind} searches step by step", color=INK, fontsize=13.5, fontweight="bold")
    figure.text(0.03, 1 - 0.60 / height, "Left: a dot is a solution a search wrote, at the score the search was given for it, the mean "
                "recall of the search brains with N candidates kept; a line is the best so far.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.79 / height, "Middle and right: the test brain, which no search sees. A run has one solution there, the one "
                "chosen afterwards: with the first N of its list kept, and with all of it.", color=QUIET, fontsize=9)
    star = dict(marker="*", markersize=11, markeredgecolor="white", markeredgewidth=0.6)
    for row, record in enumerate(records):
        colour, (facts, chosen) = RUN_COLOURS[slots[record.name]], words(record)
        legend_row(figure, [("line", colour, facts), *([(star, colour, chosen)] if chosen else [])], 0.03,
                   1 - (legend_at + LEGEND_ROW * row) / height, height)
    legend_row(figure, [(dict(marker="o", markersize=6.6, markeredgecolor="white", markeredgewidth=1.2), QUIET, "a new best"),
                        (dict(marker="o", markersize=5.2, markerfacecolor="white", markeredgecolor=QUIET, markeredgewidth=1.3), QUIET,
                         "a repeat: scored exactly as an earlier solution"),
                        (dict(marker="o", markersize=4.6, markeredgewidth=0, alpha=0.5), QUIET, "another solution"),
                        (star, QUIET, "the solution chosen afterwards on the choice brains")],
               0.03, 1 - (legend_at + LEGEND_ROW * len(records)) / height, height)
    figure.text(0.03, 0.10 / height, "Scores on the search brains as each run's engine recorded them, the test brain's from the run's "
                "summary.json (candidate/discovery/results/runs/<run>/); the declared rule's from the brains' packs.",
                color=QUIET, fontsize=8)

    print(f"declared rule: {declared:.2f}% on the search brains"
          + ("" if declared_test is None else f", {declared_test:.2f}% on the test brain"))
    for record in records:
        mine = written(record)
        marks = [f"{100 * mine['best'].iloc[min(len(mine), count) - 1]:.2f}% after {min(len(mine), count)}"
                 for count in sorted({max(1, len(mine) // 4), max(1, len(mine) // 2), max(1, 3 * len(mine) // 4), len(mine)})]
        print("; ".join(part for part in words(record) if part) + "\n    best so far: " + ", ".join(marks))
        if "test" in record.whole:
            print(f"    all it generates on the test brain: {100 * record.whole['test'][0]:.2f}% with {record.whole['test'][1]:.2f} N")
    return saved(figure, kind, "_search_progress", out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", help="a run's folder under results/runs: its two figures")
    parser.add_argument("--progress", nargs="+", metavar="RUN", help="runs of one kind: their searches step by step, in one figure")
    options = parser.parse_args()
    if not options.run and not options.progress:
        parser.error("give --run or --progress")
    if options.progress:
        print(progress_figure(options.progress).relative_to(evaluator.REPO))
    if not options.run:
        return
    run, summary, table = load_run(options.run)
    print(comparison_figure(run, summary, table, options.run).relative_to(evaluator.REPO))
    if (run / "budget_curve.csv").exists():
        print(budget_figure(run, summary, options.run).relative_to(evaluator.REPO))


if __name__ == "__main__":
    main()
