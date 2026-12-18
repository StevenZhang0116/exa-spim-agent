"""Draw a run of the rule search: its chosen rule beside the declared rule, by the capsule.

No rule is run here. The figures are drawn from what ``choose_and_test.py`` left in the run's
folder (``summary.json``, ``budget_curve.csv``, the chosen rule's stored output) and from
``results/references_<kind>.csv``, for any run of either kind. A merge search since 2026-12-03
is scored by all a rule returns at a price (``rule_evaluator.PRICE``; for every N candidates
until 2026-12-06, for every 1% of a brain's nodes since), and the summary of such a
run counts its rule's whole list: its figures are those of any other run, with the first N of
the list counted here from the stored output and the words changed where they would not hold
(``price_of``, ``price_for``). A split search has such a price since 2026-12-08, for every pair
per 100 nodes of a brain; the first runs with it are ``split_trial06`` to ``split_trial09``.

``comparison_figure`` (``figures/<run>.png``). Every brain has three bars: the declared rule with
all it generates (N candidates), the chosen rule with the first N of its list (what a split
search was scored on until 2026-12-08), and
the chosen rule with all it generates, to see what more candidates reach. The third is counted
here from the rule's stored output (``whole_output``); for a run scored by all its rule returns
the third is what the search scored and stands in the summary, and the second is counted here.
A tick beside the first two marks the reference line named in TICK (for split, the declared
family in order of the gap, N candidates).
In each recall bar stands how many candidates it is reached with; the numbers count all
candidates of the brain, whether the capsule can judge them or not.
Beside a precision stands the number it is taken over, the candidates the capsule could judge.
The brains are grouped by their role: the search saw the first group, the second chose the rule,
the last is the test (where the run's rule is not its set's, the group's name says that it was
tested beside the set's test, ``choose_and_test.py --test-member``). Beside a group's name stands
the difference of mean recall between the two rules, with the interval ``choose_and_test.py``
computed by resampling the ground-truth neurons (for a run scored by all its rule returns: of the
whole list, and then the same by the score).
The band under the title says how the rule was found and gives the rule in a sentence. The sentence
is not generated: it is read from ``rule_in_words.txt`` in the run's folder, written by whoever
read the chosen rule's code.

``budget_figure`` (``figures/<run>_budget.png``). What the rules reach with another number of
candidates: the mean recall of each group of brains when every brain keeps a share of N, the
number the declared rule produces on it, with every rule's candidates taken in its own order (a
list that ends before N is drawn level from its end to N, and the figure says so). The
axis names N as the number of candidates of the group's brains together. The second line under the
title says what the search scored the rule with: N candidates kept, the mean of its recalls at
the shares of N in the run's ``engine.json``, or all it returns at a price
(``choose_and_test.searched_with``). The test brain is named as in the first figure.

``progress_figure`` (``figures/<kind>_search_progress.png``). How the searches of several runs of
one kind went, step by step, set the way a paper's figures are (panels a to e, one legend above
them, no title or paragraph of explanation in the figure, the face of the other figures). Panel a:
every solution a search wrote at the score the search was given for it (the mean recall of the
search brains with N candidates kept; for a merge run since 2026-12-03 the recall of all a
solution returns less the price of their number: for every 1% of a brain's nodes, the score
since 2026-12-06, in ``figures/merge_search_progress_nodes.png``, the eight such runs of 80
programs in ``figures/merge_search_progress_nodes_80.png``, the three of 200 in
``figures/merge_search_progress_nodes_200.png`` and the seven searched by the newer metric version in
``figures/merge_search_progress_nodes_4d3b20a.png``, by ``--out``; the merge runs searched
before that day, with N kept, at four lengths of the list or at a price for every N, were
deleted on 2026-12-08 with the figure of the last, ``merge_search_progress_priced.png``; for a
split run since 2026-12-08 the same less a price for every pair per 100 nodes of a brain, in
``figures/split_search_progress_nodes.png``),
in the order written, the best so far as a line, dashed or solid by the engine, and a star at
the solution that was chosen. The four other panels, in two rows beside panel a: the brains
outside the search, where a run stands with one solution, the chosen one: a star a run on an
axis of runs, with the first N of its list kept and with all it generates (the length of that
list under the star), the two panels of a row on a scale of their own. Panels b and c: the
brains that choose, by the mean of their recalls (under a star the mean length of the list on
them); of the solutions a choice measures there the chosen one alone is drawn. Panels d and e:
the test brain, which is used once per run or set of runs (no star when the run found no rule,
or when its set has another run's rule and the run was not tested beside the set's test; where
it was, its star is that of any other run). ``--tested`` names more runs of the kind for panels
b to e alone, whatever score they were searched with; the runs stand there in the order of
their numbers, and a band lies behind those searched with another score than the figure's (their
stars are grey where their colours are of the other order of ``RUN_COLOURS``); with
more than five runs there the four panels grow wider, and the figure with them, so that a run
keeps its room. Each panel names the value of N on its brains, from the brains' packs, on two
lines where the panel is too narrow for one. A search is read from its engine's own record
(``search_record``), so a run needs no choice or test to be drawn, and an engine needs no code
here. A run whose choice or test is dated before the truth of a brain of that group was made again
is not drawn (``of_present_truth``): its stars would stand beside the declared rule by another
truth. A run whose task text held the findings of an exploration (``run_search.py --findings``) is
named so in the legend. The scores in panel a are the search's own and only rise along a line.
The numbers behind the figure are printed as a table, with the counts of new bests and of
solutions that scored as an earlier one.

``cost_figure`` (``figures_summary/search_cost.png``, ``--cost``). What the searches cost by their
length: a panel for split and one for merge, a dot for every run kept whose records hold a cost,
at the rounds of its search (the programs it wrote) and at what its requests cost in USD by the
engine's accounting (``cost_of``: the last total of ShinkaEvolve's log; an AIDE run records no
cost and is left out). With runs named after ``--cost`` those alone are drawn and named under the
title, a panel for each kind that has one. Runs of one length share a place on the axis; dots that lie on each other darken.
Two lengths too near on the axis for both labels under their marks (180 and 200 programs) have them to
either side. The figures of ``figures_summary/`` are set as a run's own two figures are (the user,
2026-12-10; ``summary_page``, ``summary_panel``): a title with grey lines under it, panels of the width
of a budget figure's without a frame, the legend in a row, and where the numbers are from at the foot.

``shares_figure`` (``figures_summary/<kind>_recall_by_share.png``, ``--shares``). The chosen rules of
several runs of one kind with 0.1 N, 0.2 N, ... of their lists kept, each list in its own order and
each line to where its list has ended (its dot, the longest list of the panel's brains): a
panel for the brains that choose (the mean of their recalls) and one for the test brain, a line a run
in its colour of the figure of the searches, the declared rule grey as in a run's budget figure, drawn
over them, to N, and a dashed line at the highest recall of the panel, of any run at any length. Read
from the runs' ``budget_curve.csv``, which ends at 2 N: of a longer list (merge runs have them) the end
alone is drawn beyond, with the recall of all the rule returns, joined to the point at 2 N by a dotted
line. Where the runs are more than the colours, the last take the colours again with a broken line.
A panel's axis ends with its own longest list. Runs searched by another version of the metric package
than the capsule's own take their colours among the runs of their version, and a line under the title
names the version. The numbers are printed.

Run on a compute node in panda, from the repository root:

    python candidate/discovery/plot_trial.py --run split_trial01
    python candidate/discovery/plot_trial.py --progress split_trial01 split_trial02 split_trial03 split_trial04 split_trial05
    python candidate/discovery/plot_trial.py --progress split_trial06 split_trial07 split_trial08 split_trial09
    python candidate/discovery/plot_trial.py --progress merge_trial13 merge_trial14 merge_trial15 merge_trial16 merge_trial17 merge_trial18 merge_trial19
    python candidate/discovery/plot_trial.py --progress merge_trial15 merge_trial16 merge_trial20 merge_trial21 merge_trial22 merge_trial23 merge_trial24 merge_trial25 --out candidate/discovery/figures/merge_search_progress_nodes_80.png
    python candidate/discovery/plot_trial.py --progress merge_trial26 merge_trial27 merge_trial28 --out candidate/discovery/figures/merge_search_progress_nodes_200.png
    python candidate/discovery/plot_trial.py --progress merge_trial29 merge_trial30 merge_trial31 merge_trial32 merge_trial33 merge_trial34 merge_trial35 --out candidate/discovery/figures/merge_search_progress_nodes_4d3b20a.png
    python candidate/discovery/plot_trial.py --cost merge_trial29 merge_trial30 merge_trial31 merge_trial32 merge_trial33 merge_trial34 merge_trial35
    python candidate/discovery/plot_trial.py --shares merge_trial29 merge_trial30 merge_trial31 merge_trial32 merge_trial33 merge_trial34 merge_trial35

The runs named in these lines, but for ``merge_trial29`` to ``merge_trial35`` (2026-12-16 to 12-18, by
the newer metric version), were chosen and tested before 2026-12-15, when the truth of 841260 and
794495 was made again: ``--run`` and ``--progress`` stop for them (``rule_evaluator.stored_list``,
``of_present_truth``), and their figures in ``figures/`` are the record. The two figures of
``figures_summary/`` are those of the runs by the newer version alone since 2026-12-17 (the user's
word): until then ``--cost`` without a run and ``--shares`` with the sixteen merge runs before them had
drawn the two, and ``--shares`` with the eight split runs of the present score a third, deleted that day.

From other code: ``run, summary, table = load_run(name)``, then either of the first two functions;
``progress_figure(names, tested)`` takes the runs' names.
"""
import argparse
import json
import math
import re
import sys
import textwrap
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
from matplotlib.ticker import MultipleLocator

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import reference_lines  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import SAME, WHOLE, engine_of, line_folders, paid_by, score_of, searched_with, solutions  # noqa: E402

INK, QUIET, DECLARED = "#191919", "#666666", "#b4b4b4"
# The colour of a run among the runs of its kind, taken in the order of their names, so that a run keeps
# its colour whichever runs are drawn beside it. The merge runs searched by the price for a share of a
# brain's nodes (2026-12-06 on) take theirs in an order of their own, from the first colour again: the kind
# has more runs than there are colours. A figure's colours are those of one order, that of the runs of its
# panel a; a run of the other order, which --tested can put into the other panels, has a grey star there
# and is told by its number on the axis of runs (2026-12-07: its colour could be that of a run of the figure).
# A fixed order of hues, not cycled: the six of the
# Okabe-Ito palette that are neither too light nor without hue, then three of Tol's muted scheme, then
# that scheme's indigo and, last, black: of the colours those schemes have left, the two that stay apart
# from the nine before them and from each other (distance in OKLab x 100 of 20 or more for a normal eye
# and 10 or more under simulated protan and deutan vision; measured 2026-12-05).
# Neighbours in the order stay apart under the common colour-vision deficiencies; orange and sky blue are
# faint on white, and green and pink lie close for a deutan eye, which is why a run is also told by its
# engine's line and by its place on the axis of runs.
RUN_COLOURS = ("#0072B2", "#D55E00", "#009E73", "#E69F00", "#CC79A7", "#56B4E9", "#882255", "#44AA99", "#999933",
               "#332288", "#000000")
ENGINE_DASHES = {"AIDE": (0, (3.6, 1.4))}                # the line of an engine's runs; solid for an engine not named here
COST = re.compile(r"Total Combined Cost\W*\$([\d,]*\d(?:\.\d+)?)")       # a total in ShinkaEvolve's log (cost_of)
BAND = 0.07                 # how dark the band is behind the runs searched with another score than a figure's
# How the figure of the searches is set, the way a paper's figures are: small type and thin axes with
# their ticks outside. The face is DejaVu Sans, that of the repository's other figures (the user, 2026-12-01).
PAPER = {"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
         "font.size": 7.5, "axes.labelsize": 8, "xtick.labelsize": 7.2, "ytick.labelsize": 7.2,
         "legend.fontsize": 7, "axes.linewidth": 0.6, "axes.edgecolor": INK, "text.color": INK, "axes.labelcolor": INK,
         "xtick.color": INK, "ytick.color": INK, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "ytick.minor.width": 0.4,
         "xtick.major.size": 2.6, "ytick.major.size": 2.6, "ytick.minor.size": 1.5, "xtick.direction": "out",
         "ytick.direction": "out", "axes.spines.top": False, "axes.spines.right": False}
# the chosen rule with N candidates kept, the band, the chosen rule with all it generates kept
CHOSEN = {"merge": ("#257de0", "#eaf3fe", "#9cc5f2"), "split": ("#f47230", "#fef0e8", "#f9b795")}
EVERYTHING = "all generated"                             # the line of the chosen rule with its whole output kept
TICK = {"split": "gap order", "merge": None}             # the reference line drawn beside the two rules
GROUP_WORDS = {"search": "Search brains (the search saw these)", "choice": "Choice brains (never seen by the search)",
               "test": "Test brain (used once, after the choice)"}
BESIDE_WORDS = "Test brain (once, beside the set's test)"        # where a run's rule is not its set's (choose_and_test.py --test-member)
GROUP_SHORT = {"choice": "Choice brains", "test": "Test brain"}  # the brains outside the search, in the titles of the figure of the searches
GROUP_PLACES = {"choice": "the choice brains", "test": "the test brain"}         # and in the table printed with it
MEASURES = {"recall": "Recall: capsule errors reached", "precision": "Precision: kept candidates at a capsule error"}
UNIT = 0.64                 # inches per row of the comparison
TICK_WORDS = {"gap order": "the declared family in order of the gap, same number of candidates"}
FAMILY_WORDS = {"gap order": "the declared family without its limit of two partners"}
ORDER_WORDS = {"split": "in order of the gap", "merge": "junctions first, then shaft nodes at a tip"}


class UpTo100(MultipleLocator):
    """Ticks at a fixed step for a share in percent, none above 100: a scale may end above it, where
    the number over a star needs the room."""

    def tick_values(self, vmin, vmax):
        ticks = super().tick_values(vmin, vmax)
        return ticks[ticks <= 100 + 1e-9]


def price_of(record):
    """The price in the score a record names (a run's summary, or what ``searched_with`` gives for
    its search), when that score is the recall of all a rule returns less a price (merge since
    2026-12-03; ``price_for`` says what the price is for); None for a score read at shares of N."""
    how, value = record if isinstance(record, tuple) else score_of(record)
    return value if how in WHOLE else None


def price_for(record, kind=None):
    """What the price of a record's score is for: every N candidates (the merge runs searched from
    2026-12-03 to 2026-12-05), or a share of a brain's nodes (since 2026-12-06): every 1% of them
    for merge, whose candidates are nodes, and every pair per 100 nodes for split (``kind``; a
    summary names its own)."""
    how, _ = record if isinstance(record, tuple) else score_of(record)
    kind = kind or (None if isinstance(record, tuple) else record.get("kind"))
    return "N candidates" if how == "price" else "pair per 100 nodes of a brain" if kind == "split" else "1% of a brain's nodes"


def load_run(name):
    """``(run folder, summary, table)`` of a run: the table has one row per line and brain, the
    reference lines of ``reference_lines.py`` and the rows of the run's summary. Where a rule was
    chosen by all it returns, the summary's rows of it are of its whole list: they are the line
    EVERYTHING here, and the line "chosen", the first N of its list as in every other run, is
    counted from its stored output (``whole_output``)."""
    run = evaluator.RESULTS / "runs" / name
    summary = json.loads((run / "summary.json").read_text())
    references = pd.read_csv(reference_lines.table(summary["kind"]), dtype={"brain": str})
    table = pd.concat([references, pd.DataFrame(summary["rows"]).astype({"brain": str})], ignore_index=True)
    if price_of(summary) is not None:
        table.loc[table["line"] == "chosen", "line"] = EVERYTHING
        table = pd.concat([table, whole_output(run, summary, whole=False)], ignore_index=True)
    return run, summary, table


def group_words(summary, group):
    """A group of brains as a run's two figures name it. A run whose rule is not its set's was
    tested beside the set's test, and its test brain says so."""
    beside = group == "test" and summary.get("test", {}).get("beside_the_set")
    return BESIDE_WORDS if beside else GROUP_WORDS[group]


def short(number):
    """A count in about three digits: 29.7 K, 401 K, 1.12 M."""
    for unit, size in (("M", 1e6), ("K", 1e3)):
        if number >= size:
            value = number / size
            return f"{value:.{0 if value >= 100 else 1 if value >= 10 else 2}f} {unit}"
    return f"{number:.0f}"


LEGEND_ROW = 0.26           # inches between two rows of a legend


def legend_row(figure, entries, left, level, height, right=0.97, gap=0.04):
    """Legend entries from ``left`` (figure fraction), the baseline of their words at ``level``; each
    entry follows the one before it, whatever the length of its words, and a new row begins when
    the next entry would pass ``right``. An entry is ``(mark, colour, words)`` with the mark "bar",
    "line", "thin" or "tick", or the properties of a line of its own (a dict: a run's line in a figure
    of several runs); ``height`` is the figure's height in inches. The marks and ``gap``, the room
    between two entries, are sized for a figure 12 in wide and keep that size in a narrower one.
    Returns the number of rows."""
    renderer, start, rows = figure.canvas.get_renderer(), left, 1
    unit = 12 / figure.get_figwidth()
    for mark, shade, words in entries:
        indent = (0.028 if mark in ("line", "thin") or isinstance(mark, dict) else 0.022) * unit
        text = figure.text(0, 0, words, color=INK, fontsize=9, va="bottom")
        width = text.get_window_extent(renderer).width / figure.bbox.width
        if left > start and left + indent + width > right:
            left, level, rows = start, level - LEGEND_ROW / height, rows + 1
        text.set_position((left + indent, level))
        if mark == "bar":
            figure.add_artist(Rectangle((left, level - 0.01 / height), 0.016 * unit, 0.10 / height, transform=figure.transFigure,
                                        color=shade, lw=0))
        elif mark == "tick":
            figure.add_artist(Line2D([left + 0.008 * unit, left + 0.008 * unit], [level - 0.03 / height, level + 0.14 / height],
                                     transform=figure.transFigure, color=shade, linewidth=1.3))
        else:
            drawn = mark if isinstance(mark, dict) else dict(linewidth=2.4 if mark == "line" else 1.2)
            figure.add_artist(Line2D([left, left + 0.022 * unit], [level + 0.05 / height, level + 0.05 / height],
                                     transform=figure.transFigure, color=shade, **drawn))
        left += indent + width + gap * unit
    return rows


def whole_output(run, summary, whole=True):
    """The chosen rule when everything it generates is kept, one row per brain (the line
    EVERYTHING). Counted here from the rule's stored output with the evaluator's own scoring, the
    cut moved to the end of the output; no rule is run. Without ``whole`` the cut stays at N: the
    first N of the rule's list (the line "chosen"), for a run whose summary counts the whole list."""
    kind, rows = summary["kind"], []
    for group, brains in evaluator.GROUPS.items():
        if group not in summary:
            continue
        work = line_folders(run, summary, group)["chosen"]
        for brain in brains:
            folder = evaluator.brain_folder(brain)
            truth, raw = evaluator.load_truth(folder, kind), evaluator.stored_list(brain, work / brain / "candidates.npy")
            if whole:
                truth.kept = len(raw)                    # every candidate of the output counts
            counts, _, _ = evaluator.score(kind, raw, folder, truth)
            rows.append({"line": EVERYTHING if whole else "chosen", "brain": brain, **counts})
    return pd.DataFrame(rows)


def saved(figure, name, suffix, out, dpi=200):
    out = Path(out) if out else HERE / "figures" / f"{name}{suffix}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(out, dpi=dpi, facecolor="white")
    plt.close(figure)
    return out


def comparison_figure(run, summary, table, name, out=None):
    """Recall and precision per brain and role, three bars a brain: the declared rule, the chosen
    rule with as many candidates kept, and the chosen rule with all it generates kept."""
    kind, price = summary["kind"], price_of(summary)     # a price: the rule was chosen by all it returns (``load_run``)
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
    band_top, band_height = 1.38 + (0.19 if price is not None else 0), 0.38 + 0.165 * len(sentence)    # a line more on the score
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
                head = ax.text(0, at, group_words(summary, group), color=INK, fontsize=9, fontweight="bold", va="center", ha="left")
                difference = summary.get(group)
                if difference and "difference" in difference:
                    figure.canvas.draw()
                    edge = ax.transData.inverted().transform(head.get_window_extent().get_points())[1, 0]
                    gain = (f"{100 * difference['difference']:+.1f} points ({100 * difference['low']:+.1f} to "
                            f"{100 * difference['high']:+.1f})")
                    if price is not None:                # chosen by all it returns: then the same by the score, less the price
                        paid = difference["score_difference"]
                        gain += f"; by the score {100 * paid['difference']:+.1f} ({100 * paid['low']:+.1f} to {100 * paid['high']:+.1f})"
                    ax.text(edge + 2.5, at, gain, color=INK, fontsize=9, va="center", ha="left")
    figure.text(0.03, 1 - 0.33 / height, f"A {kind} rule found by a search, beside the declared rule", color=INK,
                fontsize=13.5, fontweight="bold")
    figure.text(0.03, 1 - 0.60 / height, "Three bars a brain: the declared rule with all it generates (N candidates), the found rule "
                "with the first N of its list, and the found rule with all it generates.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.79 / height, "Each recall bar says how many candidates that is, counting all candidates of the brain. "
                "Errors are those the capsule counts.", color=QUIET, fontsize=9)
    figure.text(0.03, 1 - 0.98 / height, f"Precision is over the candidates the capsule could judge (the number after \"of\"): "
                f"{judged:.1%} of those kept with N; the others lie on neurons without a tracing.", color=QUIET, fontsize=9)
    compared = "the found rule with N candidates" if price is None else "all the found rule returns"
    figure.text(0.03, 1 - 1.17 / height, f"Beside a group's name: mean recall of {compared} minus the declared "
                "rule's, with the 2.5 to 97.5 percentiles over resampled ground-truth neurons.", color=QUIET, fontsize=9)
    if price is not None:                                # what the second number beside a group's name is
        figure.text(0.03, 1 - 1.36 / height, f"The search scored the recall of all a rule returns less {price:g} for every "
                    f"{price_for(summary)}: the second number beside a group's name is by that score.", color=QUIET, fontsize=9)
    low = 1 - (band_top + band_height) / height
    figure.add_artist(Rectangle((0.03, low), 0.94, band_height / height, transform=figure.transFigure, color=band, lw=0))
    figure.add_artist(Rectangle((0.03, low), 0.004, band_height / height, transform=figure.transFigure, color=colour, lw=0))
    figure.text(0.042, 1 - (band_top + 0.23) / height, f"The rule (found by {summary['engine_words']} with "
                f"{summary.get('model') or 'a language model'}, {summary['chosen_place']})", color=INK, fontsize=10.5, fontweight="bold")
    figure.text(0.042, 1 - (band_top + 0.31) / height, "\n".join(sentence), color=INK, fontsize=8.6, va="top", linespacing=1.35)
    legend_row(figure, legend, 0.14, 1 - legend_at / height, height)
    figure.text(0.03, 0.10 / height, f"Numbers of candidate/discovery/results/runs/{name}/summary.json and "
                f"results/references_{kind}.csv; the bars of {'all it generates' if price is None else 'the first N of its list'} "
                "are counted from the rule's stored output.", color=QUIET, fontsize=8)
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
        ax.text(0, 1.0 + 0.16 / axes_height, group_words(summary, group), transform=ax.transAxes, color=INK, fontsize=10,
                fontweight="bold")
    figure.text(0.03, 1 - 0.33 / height, f"Recall of the found {kind} rule by the number of candidates kept", color=INK,
                fontsize=13.5, fontweight="bold")
    figure.text(0.03, 1 - 0.60 / height, "Mean recall of a group's brains when every brain keeps a share of N, the number of candidates "
                "the declared rule produces on it. Each rule's candidates are taken in its own order.", color=QUIET, fontsize=9)
    how, value = searched_with(run)                      # what the run's search was scored by: a price, or shares of N
    cuts = [] if how in WHOLE else ["N" if share == 1 else f"{share:g} N" for share in value]
    scored = (f"by the recall of all it returns less {value:g} for every {price_for((how, value), kind)}, not by its order." if how in WHOLE else
              "with N candidates only, so its order before N was never what it was searched for." if cuts == ["N"] else
              f"by the mean of its recalls with {', '.join(cuts[:-1])} and {cuts[-1]} candidates kept.")
    # a list that ends before N on every brain of a group is drawn level from its end to N, where its mark stands
    ends = ", and no sooner than N" if any(summary[group]["budget"]["output"]["chosen"][1] < 1 for group in groups) else ""
    line = f"A line ends where the rule's output ends{ends}. The search scored the found rule {scored}"
    if len(line) > 190:                                  # wider than the figure at this size: "it" for the found rule
        line = line.replace("scored the found rule", "scored it")
    figure.text(0.03, 1 - 0.79 / height, line, color=QUIET, fontsize=9)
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
    for a program the search started from), ``score`` (the score on the search brains that the
    search was given for it; NaN when it failed), ``best`` (the best score so far), ``new`` (it
    set a new best) and ``again`` (it scored exactly as an earlier solution). With them the run's
    kind, engine and minutes, the score of its search (``score``: what ``searched_with`` gives, the
    shares of N it is made at or its price with what the price is for) and, once a rule has
    been chosen from the run, the chosen solution's number, its recall with N kept on the brains
    outside the search (``outside``) and what everything it generates reaches there (``whole``: the
    recall, and the length of its list in N). ``beside``: the run's rule is not its set's, and it was
    tested beside the set's test (``choose_and_test.py --test-member``). ``findings``: the task text of
    the search held the findings of an exploration (``run_search.py --findings``)."""
    run = evaluator.RESULTS / "runs" / name
    table, kind = solutions(run)
    engine = engine_of(run)
    told = json.loads((run / "engine.json").read_text()) if (run / "engine.json").exists() else {}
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
    if price_of(summary) is not None:                    # the summary's recall is of all the rule returns: its first N, from its list
        outside = {group: budget["recall_at"]["chosen"]["1"] for group, budget in budgets.items()}
    else:                                                # a summary from before the score could be another number has the recall with N kept as its score
        outside = {group: summary[group].get("recall", summary[group]["score"]) for group in ("choice", "test") if group in summary}
    return SimpleNamespace(name=name, kind=kind, engine=engine.WORDS, rows=rows, minutes=done.get("minutes"), score=searched_with(run),
                           chosen=number(summary["chosen_step"]) if "chosen_step" in summary else None,
                           beside=bool(summary.get("test", {}).get("beside_the_set")), findings="findings" in told, outside=outside,
                           whole={group: (budget["recall_of_output"]["chosen"], budget["output"]["chosen"][0])
                                  for group, budget in budgets.items()})


LEGEND_SET = dict(frameon=False, handlelength=2.1, handletextpad=0.6, columnspacing=1.3, labelspacing=0.4, borderaxespad=0)


def along_rows(handles, columns):
    """The entries of a legend in the order in which one of that many columns reads along its rows
    (matplotlib fills a legend by columns)."""
    rows = math.ceil(len(handles) / columns)
    return [handles[row * columns + column] for column in range(columns) for row in range(rows) if row * columns + column < len(handles)]


def legend_columns(handles, width, most=4):
    """The most columns, up to four, in which the legend over the panels of the figure of the
    searches is no wider than the figure (``width``, inches): four runs named with their findings
    need three. Measured on a figure of that width that is not kept, in the type set where it is
    called."""
    for columns in range(min(most, len(handles)), 1, -1):
        trial = plt.figure(figsize=(width, 1))
        legend = trial.legend(handles=along_rows(handles, columns), loc="upper center", ncol=columns, **LEGEND_SET)
        trial.canvas.draw()
        fits = legend.get_window_extent().width <= trial.bbox.width
        plt.close(trial)
        if fits:
            return columns
    return 1


def of_present_truth(name):
    """Stops unless a run's choice and its test were counted against the truth its brains' packs hold
    now. The figure of the searches takes a run's stars from its summary and the declared rule beside
    them from the packs, and a pack whose truth was made again since (841260 and 794495 on 2026-12-15,
    with other ground truth) is not the truth of that summary: the two would stand in one panel as if
    they were of one. So a run whose choice or test is dated before the truth of a brain of that group
    (a pack's ``date``; for merge also the date its ``merge_reach`` was copied) is not drawn. A run
    without a choice has no star outside the search brains and passes."""
    file = evaluator.RESULTS / "runs" / name / "summary.json"
    summary = json.loads(file.read_text()) if file.exists() else {}
    counted = {"choice": summary.get("date"), "test": summary.get("test", {}).get("date")}
    for group, when in counted.items():
        if group not in summary:
            continue
        for brain in evaluator.GROUPS[group]:
            pack = evaluator.brain_folder(brain) / "truth" / "meta.json"
            if not pack.exists():
                continue                                 # a brain that is not prepared has no declared rule in the figure
            meta = json.loads(pack.read_text())
            made = max([meta["date"]] + ([meta["merge_reach"]["copied"]] if summary["kind"] == "merge" and "merge_reach" in meta else []),
                       key=datetime.fromisoformat)
            if when is None or datetime.fromisoformat(when) < datetime.fromisoformat(made):
                sys.exit(f"{name}: its {group} is dated {when}, before the truth of brain {brain} was made again ({made}). The figure "
                         "would set the declared rule by the brain's present truth beside this run's rule by the earlier one, so the "
                         "run is not drawn: its rule has to be chosen and tested against the present truth first")


def progress_figure(names, tested=(), out=None):
    """The searches of runs of one kind step by step, set the way a paper's figures are
    (``figures/<kind>_search_progress.png``). Panel a: every solution a search wrote at its score on
    the search brains, in the order written, the best so far as a line (dashed or solid by the engine)
    and a star at the solution chosen afterwards. The four other panels, in two rows beside it: the
    brains outside the search, where a run stands with its chosen solution alone, a star a run: with
    the first N of its list kept, and with all of it (the length of that list under the star). Panels b
    and c are the brains that choose, by the mean of their recalls and, under a star, of the lengths of
    the list on them; panels d and e the test brain. The two panels of a row share a scale of their
    own. Every panel names the value of N on its brains. Prints the numbers behind the figure as a table.

    The runs of a figure are searched with one score: the recall with N kept, or the recall of all a
    rule returns less a price. For the second, panel a is the score, the other panels stay recall, and
    the figure has a name of its own by what the price is for: ``figures/<kind>_search_progress_priced.png``
    (every N candidates) or ``figures/<kind>_search_progress_nodes.png`` (a share of a brain's nodes: every 1% of them
    for merge, every pair per 100 nodes for split). The searches of runs
    scored at several shares of N are not drawn (their figure was removed on 2026-12-06): such runs
    can be named in ``tested``.

    ``tested``: more runs of the kind for the panels of the brains outside the search alone, whatever
    score they were searched with: their chosen rules there beside those of ``names``, all in the order
    of their numbers. A band lies behind the runs searched
    with another score than the figure's, and such a run has a grey star where its colour is of the
    other order of colours (``RUN_COLOURS``). A run whose rule is not its set's, tested beside the set's
    test, has a star like any other run; the table that is printed says which runs those are.

    ``out``: the figure's file, where the runs of a score have more than one figure. A run has the
    colour of its place among all runs of its score; where those are more than the colours, the
    runs of the figure take the colours in their own order."""
    for name in dict.fromkeys([*names, *tested]):        # before anything is read: a run of an earlier truth of its brains is not drawn
        of_present_truth(name)
    records = [search_record(name) for name in names]
    shown = sorted(records + [search_record(name) for name in tested if name not in names],
                   key=lambda record: record.name)                                         # those of the panels after a
    kind = records[0].kind
    if any(record.kind != kind for record in shown):
        sys.exit("the runs are not of one kind")
    score = records[0].score
    if any(record.score != score for record in records):
        sys.exit("the runs were not searched with one score: draw those of each score in a figure of their own")
    at_n, price = score == ("shares", (1.0,)), price_of(score)
    if not at_n and price is None:
        sys.exit("the searches of runs scored at several shares of N have no figure: name such runs with --tested")
    known = sorted(path.name for path in (evaluator.RESULTS / "runs").iterdir() if path.is_dir() and path.name.startswith(f"{kind}_"))
    known += [record.name for record in shown if record.name not in known]
    by_nodes = [name for name in known if searched_with(evaluator.RESULTS / "runs" / name)[0] == "nodes"]
    others = [name for name in known if name not in by_nodes]    # the order of colours starts again with the runs of that score (RUN_COLOURS)
    order = by_nodes if records[0].name in by_nodes else others  # the order the runs of panel a take their colours from
    slots = {record.name: order.index(record.name) for record in shown if record.name in order}
    if max(slots.values()) >= len(RUN_COLOURS):          # more runs of the score than colours: the figure's own runs take them in order
        slots = {name: place for place, name in enumerate(sorted(slots, key=order.index))}
    if max(slots.values()) >= len(RUN_COLOURS):
        sys.exit(f"{len(slots)} runs of this figure in its order of colours and {len(RUN_COLOURS)} colours: a run would have "
                 "none; draw fewer runs per figure")

    def declared_on(brains):
        """The declared rule on brains, from their packs: its mean recall in percent, and N, the number of
        candidates it produces on each of them (None and None when a brain is not prepared)."""
        packs = [evaluator.brain_folder(brain) / "truth" / "meta.json" for brain in brains]
        if not all(pack.exists() for pack in packs):
            return None, None
        metas = [json.loads(pack.read_text()) for pack in packs]
        return (100 * float(np.mean([meta["declared_recall"][kind] for meta in metas])),
                [int(meta["declared_candidates"][kind]) for meta in metas])

    def n_words(numbers):                                # N of a group of brains: one number, or the smallest and the largest
        if len(numbers) == 1:
            return f"$N$ = {short(numbers[0])} candidates"
        return f"$N$ = {short(min(numbers))} to {short(max(numbers))} candidates a brain"

    def written(record):                                 # the solutions the search wrote itself
        return record.rows[record.rows["number"] > 0]

    def hours(minutes):
        return f"{int(minutes // 60)} h {int(round(minutes % 60))} min" if minutes >= 60 else f"{minutes:.0f} min"

    def words(record):
        """A run in two parts for the table: its search, and its chosen rule on the brains outside the search (None before the choice)."""
        mine = written(record)
        new, again = int(mine["new"].sum()), int(mine["again"].sum())
        search = (f"{named(record)}: {len(mine)} solutions"
                  + (f" in {hours(record.minutes)}" if record.minutes is not None else " so far")
                  + f"; {new} new best{'' if new == 1 else 's'}, {again} repeat{'' if again == 1 else 's'}")
        failed = int(mine["score"].isna().sum())
        if failed:
            search += f", {failed} failed"
        if not record.outside:
            return search, None
        return search, f"chosen: solution {record.chosen}, " + ", ".join(
            f"{100 * score:.2f}% on {GROUP_PLACES[group]}" for group, score in record.outside.items())

    def named(record):                                   # a run in the legend and in the table: its engine, and what its task text held
        return f"{record.name}, {record.engine}" + (", with findings" if record.findings else "")

    def colour(record):                                  # grey for a run of the other order: its colour there may be a run's here
        return RUN_COLOURS[slots[record.name]] if record.name in slots else DECLARED

    def tick(record):                                    # a run on an axis of runs: the digits its name ends in
        found = re.search(r"\d+$", record.name)
        return found.group() if found else record.name

    def declared_pays(brains):                           # what the declared rule's N candidates cost by the figure's score, mean of the brains
        metas = [json.loads((evaluator.brain_folder(brain) / "truth" / "meta.json").read_text()) for brain in brains]
        return float(np.mean([paid_by(score, meta["declared_candidates"][kind], meta["declared_candidates"][kind], meta["graph"]["nodes"])
                              for meta in metas]))

    declared, kept = declared_on(evaluator.SEARCH)
    if price is not None:                                # panel a is the score: the declared rule returns N on every brain, and pays for them
        declared -= 100 * (price if score[0] == "price" else declared_pays(evaluator.SEARCH))
    # what the price of the figure's score is for, as short as panel a has room for
    per = "$N$" if score[0] == "price" else "pair per 100 nodes" if kind == "split" else "1% of nodes"
    longest = max(int(record.rows["number"].max()) for record in records)
    top = max(100 * record.rows["best"].max() for record in records)
    lowest = min(100 * record.rows["score"].min() for record in records)
    # the brains outside the search: a search never sees them, and a run stands there with one solution, the chosen one;
    # with the first N of that solution's list kept, as a search is scored, and with all the solution generates. A row of
    # two panels a group: the brains that choose, by the mean of their recalls, and under them the test brain
    outer = ("choice", "test")
    beside = {group: declared_on(evaluator.GROUPS[group]) for group in outer}    # the declared rule there, and N
    first = {group: {record.name: (100 * record.outside[group], None) for record in shown if group in record.outside}
             for group in outer}
    everything = {group: {record.name: (100 * record.whole[group][0], record.whole[group][1]) for record in shown
                          if group in record.whole} for group in outer}
    star = dict(marker="*", markeredgecolor=INK, markeredgewidth=0.4, linestyle="none")

    bands = []                                           # the places, on the axis of runs, of those searched with another score
    for place, record in enumerate(shown):
        if record.score != score:
            if bands and bands[-1][1] == place - 1:
                bands[-1][1] = place
            else:
                bands.append([place, place])

    with plt.rc_context(PAPER):
        handles = [Line2D([], [], color=colour(record), linewidth=1.25, linestyle=ENGINE_DASHES.get(record.engine, "-"),
                          label=named(record)) for record in records]
        handles += [Line2D([], [], color=DECLARED, markersize=7.5, label="solution chosen afterwards", **star),
                    Line2D([], [], color=QUIET, alpha=0.6, marker="o", markersize=2.6, markeredgewidth=0, linestyle="none",
                           label="a solution of a search"),
                    Line2D([], [], color=QUIET, linewidth=0.8, linestyle=(0, (1, 1.6)), label="declared rule")]
        if bands:                                        # which score, the figure's caption says: the legend has no room for it
            handles.append(Patch(facecolor=INK, alpha=BAND, linewidth=0, label="searched by another score"))
        tall, below, above, between = 2.35, 0.47, 0.30, 0.50     # inches: a panel, the room under the panels, their titles, between two rows
        stack = len(outer) * tall + (len(outer) - 1) * between   # the rows of the brains outside the search; panel a stands beside them all
        # a page's width, 7 inches, holds five runs in a panel of the brains outside the search; with more runs those
        # panels grow, and the figure with them, so that a run keeps its room, a quarter of an inch, in which the
        # numbers at neighbouring stars stay apart whatever their heights
        page, panel = 7.0, 0.19 * 7.0
        grow = max(0.0, 0.25 * (len(shown) + 0.2) - panel)
        width = page + 2 * grow
        columns = legend_columns(handles, width)                 # four, or fewer where the runs' names are long for the figure's width
        legend_rows = math.ceil(len(handles) / columns)
        height = 0.165 * legend_rows + 0.12 + above + stack + below
        figure = plt.figure(figsize=(width, height))
        search = figure.add_axes((0.068 * page / width, below / height, 0.43 * page / width, stack / height))
        pairs = {}                                               # the two panels of a group, the test brain's row the lowest
        for level, group in enumerate(reversed(outer)):
            bottom = (below + level * (tall + between)) / height
            left = figure.add_axes((0.563 * page / width, bottom, (panel + grow) / width, tall / height))
            pairs[group] = (left, figure.add_axes(((0.778 * page + grow) / width, bottom, (panel + grow) / width, tall / height),
                                                  sharey=left))

        for record in records:
            rows = record.rows
            x, y = rows["number"].to_numpy(), 100 * rows["score"].to_numpy()
            search.plot(x[x > 0], y[x > 0], "o", color=colour(record), alpha=0.45, markersize=2.4, markeredgewidth=0, zorder=2)
            search.step(x, 100 * rows["best"].to_numpy(), where="post", color=colour(record), linewidth=1.25,
                        linestyle=ENGINE_DASHES.get(record.engine, "-"), zorder=3)
            if record.chosen is not None:
                at = rows[rows["number"] == record.chosen]
                search.plot(at["number"], 100 * at["score"], color=colour(record), markersize=8.5, zorder=5, **star)
        search.axhline(declared, color=QUIET, linewidth=0.8, linestyle=(0, (1, 1.6)), zorder=1)
        # the value of N stands over the declared rule's line: N is the number of candidates that rule produces on a brain
        # and, where the score is not the recall with N kept, what it is: the figure has no other words for it
        search.annotate(n_words(kept) if at_n else
                        f"score: recall of all returned, less {100 * price:g} points per {per}\n{n_words(kept)}", (1, declared),
                        xytext=(-3, 3.5), xycoords=("axes fraction", "data"), textcoords="offset points", ha="right", va="bottom",
                        fontsize=6.2, color=QUIET, style="italic", linespacing=1.35)
        search.set_xlim(-0.02 * longest, 1.02 * longest)
        search.set_ylim(max(math.floor(min(declared, lowest)), math.floor(declared) - 5) - 0.5, math.ceil(top) + 0.5)
        search.xaxis.set_major_locator(MultipleLocator(10 if longest <= 60 else 20))
        search.set_xlabel("Solution number")
        search.set_ylabel("Recall (%)" if at_n else "Score (%)")
        # the panels of the brains outside the search are recall, a row on a scale of its own: of the brains that choose the mean
        pairs["choice"][0].set_ylabel(f"Mean recall of the {len(evaluator.CHOICE)} brains (%)")
        pairs["test"][0].set_ylabel("Recall (%)")

        # the two panels of a group have a scale of their own; the declared rule is drawn when it lies within four
        # points of the stars, and named in a note under them when it does not. The notes under the stars:
        # that rule, the value of N on the group's brains, and in the second panel what the number under a star is
        letters = iter("bcde")
        for group in outer:
            (ahead, back), (declared_here, kept_here) = pairs[group], beside[group]
            values = [value for value, _ in (*first[group].values(), *everything[group].values())]
            near = bool(values) and declared_here is not None and min(values) - declared_here <= 4
            notes = {ax: [] for ax in (ahead, back)}
            for ax in (ahead, back):
                if declared_here is not None and not near:
                    notes[ax].append(f"declared rule: {declared_here:.1f}% $\\downarrow$")
                if kept_here is not None:                # the value of N, on two lines where the panel is too narrow for one
                    probe = ax.text(0.04, 0.03, n_words(kept_here), transform=ax.transAxes, fontsize=6.2, style="italic")
                    fits = probe.get_window_extent().x1 <= ax.get_window_extent().x1
                    notes[ax].append(probe.get_text() if fits else probe.get_text().replace(" candidates", "\ncandidates"))
                    probe.remove()
            if everything[group]:
                notes[back].append("under a star: list length" if group == "test" else "under a star: mean list length")
            if values:                                   # the scale begins far enough under the stars for the notes
                deep = max(sum(note.count("\n") + 1 for note in lines) for lines in notes.values())   # the lines of the longer note
                over = 13 / (72 * tall)                  # of the panel's height, what the number over the highest star takes
                high = math.ceil(max(values)) + 0.9
                for _ in range(2):                       # the second time with the height the first one found
                    low = math.floor(min(values)) - 0.5 - 0.4 * deep
                    if near:                             # and, where the declared rule's line is drawn, the notes stand under it,
                        share = (0.03 * 72 * tall + 8.4 * deep + 6) / (72 * tall)   # of the panel's height, what the notes take
                        under = min(declared_here, min(values))                     # or under a star that lies lower than the line
                        low = min(math.floor(under) - 0.5, (under - share * high) / (1 - share))
                    high = max(high, (max(values) - over * low) / (1 - over))
                ahead.set_ylim(low, high)
            for ax, title, marks in ((ahead, "first $N$", first[group]), (back, "all kept", everything[group])):
                for start, end in bands:
                    ax.axvspan(start - 0.5, end + 0.5, color=INK, alpha=BAND, linewidth=0, zorder=0)
                for place, record in enumerate(shown):
                    if record.name not in marks:
                        continue
                    value, length = marks[record.name]
                    ax.plot(place, value, color=colour(record), markersize=9, zorder=5, **star)
                    ax.annotate(f"{value:.1f}", (place, value), xytext=(0, 6), textcoords="offset points", ha="center", va="bottom",
                                fontsize=6.8, color=INK,         # white under the number, where the declared rule's line would cross it
                                bbox=None if bands else dict(facecolor="white", edgecolor="none", pad=0.4))
                    if length is not None:               # how long the list is that reaches this
                        ax.annotate(f"{length:.1f}$N$", (place, value), xytext=(0, -6.5), textcoords="offset points", ha="center",
                                    va="top", fontsize=6.4, color=QUIET)
                if declared_here is not None and near:
                    ax.axhline(declared_here, color=QUIET, linewidth=0.8, linestyle=(0, (1, 1.6)), zorder=1)
                if notes[ax]:
                    ax.text(0.04, 0.03, "\n".join(reversed(notes[ax])), transform=ax.transAxes, fontsize=6.2, color=QUIET,
                            style="italic", va="bottom", linespacing=1.35,       # a white ground would cut a band behind the note
                            bbox=None if bands else dict(facecolor="white", edgecolor="none", pad=1.2))
                ax.set_xlim(-0.6, len(shown) - 0.4)
                ax.set_xticks(range(len(shown)), [tick(record) for record in shown])
                if group == outer[-1]:                   # the axis of runs is named once, under the lowest row
                    ax.set_xlabel("Trial")
                ax.set_title(f"$\\mathbf{{{next(letters)}}}$  {GROUP_SHORT[group]}, {title}", loc="left", fontsize=8, pad=5)
            back.tick_params(labelleft=False)
        search.set_title(f"$\\mathbf{{a}}$  Search brains (mean of {len(evaluator.SEARCH)}), " + ("first $N$" if at_n else "score"),
                         loc="left", fontsize=8, pad=5)
        for ax in (search, *(ax for group in outer for ax in pairs[group])):
            ax.yaxis.set_major_locator(UpTo100(2))
            ax.yaxis.set_minor_locator(UpTo100(1))
            ax.grid(axis="y", which="major", color=INK, alpha=0.10, linewidth=0.4)
            ax.set_axisbelow(True)
        figure.legend(handles=along_rows(handles, columns), loc="upper center", bbox_to_anchor=(0.5, 1 - 0.05 / height), ncol=columns,
                      **LEGEND_SET)

        print(f"declared rule: {declared:.2f}% on the search brains" + ("" if at_n else " (the score)")
              + "".join(f", {recall:.2f}% on {GROUP_PLACES[group]}" for group, (recall, _) in beside.items() if recall is not None))
        for record in shown:
            mine = written(record)
            marks = [f"{100 * mine['best'].iloc[min(len(mine), count) - 1]:.2f}% after {min(len(mine), count)}"
                     for count in sorted({max(1, len(mine) // 4), max(1, len(mine) // 2), max(1, 3 * len(mine) // 4), len(mine)})]
            other = (f"the recall of all a rule returns less {price_of(record.score):g} for every "
                     f"{'N' if record.score[0] == 'price' else 'pair per 100 nodes' if kind == 'split' else '1% of the nodes'}"
                     if price_of(record.score) is not None
                     else f"the mean recall at {record.score[1]} of N")
            print("; ".join(part for part in words(record) if part)
                  + ("" if record in records else f" (not in panel a; searched by {other})")
                  + ("; tested beside its set's test" if record.beside else "") + "\n    best so far: " + ", ".join(marks))
            for group in outer:
                if group in record.whole:
                    print(f"    all it generates on {GROUP_PLACES[group]}: {100 * record.whole[group][0]:.2f}% "
                          f"with {record.whole[group][1]:.2f} N")
        return saved(figure, kind, "_search_progress" + ("" if at_n else "_priced" if score[0] == "price" else "_nodes"), out, dpi=300)


def cost_of(run):
    """What a search's requests cost in USD by its engine's accounting; None where the run's records hold no cost.
    ShinkaEvolve prints a total after every program, and the last one is the run's (``evolution_run.log``)."""
    log = run / "shinka" / "results" / "evolution_run.log"
    found = COST.findall(log.read_text(errors="replace")) if log.exists() else []
    return float(found[-1].replace(",", "")) if found else None


def metric_of(run):
    """The commit of the capsule's metric package a run was searched by: that of its ``engine.json``, the
    capsule's own where the record names none (``capsule_version.of_record``)."""
    path = run / "engine.json"
    return capsule_version.of_record(json.loads(path.read_text()) if path.exists() else {})


OWN_METRIC = capsule_version.VERSIONS[capsule_version.OWN]["commit"]
SUMMARY = SimpleNamespace(width=8.2, left=0.66, panel=3.3, step=3.816)      # inches: a panel and its place as in a run's budget figure


def summary_page(height, title, lines, below, source, centre=0.5):
    """A figure of ``figures_summary/``, set as a run's own two figures are (the user, 2026-12-10): the title, the
    grey lines under it, the words under the panels (at ``centre`` of the figure's width) and, last, where the
    numbers are from. ``height`` in inches."""
    figure, edge = plt.figure(figsize=(SUMMARY.width, height)), 0.36 / SUMMARY.width
    figure.text(edge, 1 - 0.33 / height, title, color=INK, fontsize=13.5, fontweight="bold")
    for index, words in enumerate(lines):
        figure.text(edge, 1 - (0.60 + 0.19 * index) / height, words, color=QUIET, fontsize=9)
    figure.text(centre, 0.30 / height, below, color=QUIET, fontsize=9, ha="center")
    figure.text(edge, 0.08 / height, source, color=QUIET, fontsize=8)
    return figure


def summary_panel(figure, column, top, tall, height, words):
    """A panel of such a figure, of the width of a panel of a run's budget figure and set as one: no frame, faint
    lines across, small grey numbers, its name in bold over it. ``top``, ``tall`` and ``height`` in inches."""
    ax = figure.add_axes(((SUMMARY.left + column * SUMMARY.step) / SUMMARY.width, 1 - (top + tall) / height,
                          SUMMARY.panel / SUMMARY.width, tall / height))
    ax.patch.set_visible(False)
    ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=8, labelcolor=QUIET)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.text(0, 1.0 + 0.16 / tall, words, transform=ax.transAxes, color=INK, fontsize=10, fontweight="bold")
    return ax


def cost_figure(names=(), out=None):
    """What the searches cost by their length (``figures_summary/search_cost.png``): a panel for each kind, a dot
    for every run kept under ``results/runs`` whose records hold a cost, at the rounds of its search (the programs
    it wrote, ``done.json``) and at ``cost_of`` it. A run without a recorded cost is left out and named under the
    title and in the printed table. ``names``: these runs alone, named under the title with the version of the
    metric package they were searched by where that is not the capsule's own (``main`` stops at runs of several
    versions); a kind without a run has no panel."""
    runs = ([evaluator.RESULTS / "runs" / name for name in names] if names else
            sorted(folder for folder in (evaluator.RESULTS / "runs").glob("*_trial[0-9][0-9]") if (folder / "done.json").exists()))
    rows, left_out = [], []
    for run in runs:
        done, cost = json.loads((run / "done.json").read_text()), cost_of(run)
        if cost is None:
            left_out.append(run.name)
            continue
        rows.append({"run": run.name, "kind": done["kind"], "rounds": int(done["steps"]), "cost": cost})
    table = pd.DataFrame(rows)
    kinds = [kind for kind in ("split", "merge") if (table["kind"] == kind).any()]
    lines = ["A dot is a search: its rounds (the programs it wrote) and what its requests to the model cost, by the engine's accounting.",
             "Searches of one length share a place on the axis; dots that lie on each other darken."]
    if left_out:
        lines.append("Not drawn, no cost in their records: " + ", ".join(left_out) + ".")
    if names:
        metric, ends = metric_of(runs[0]), [name[-2:] for name in names]
        row = (len(names) > 2 and len({name[:-2] for name in names}) == 1 and all(end.isdigit() for end in ends)
               and [int(end) for end in ends] == list(range(int(ends[0]), int(ends[0]) + len(names))))
        lines.append("Only " + (f"{names[0]} to {names[-1]}" if row else ", ".join(names))      # a row of trials: its ends, to fit the line
                     + ("" if metric == OWN_METRIC else f", searched by the metric package at {metric[:7]}") + ".")
    top, tall = 1.02 + 0.19 * len(lines), 2.3            # inches: from the figure's top to the panels, and their height
    height = top + tall + 0.90
    figure = summary_page(height, "Cost of the searches by their length", lines, "Rounds of a search (the programs it wrote)",
                          "Numbers of done.json and the last total of the engine's log in each run's folder under "
                          "candidate/discovery/results/runs.",              # one panel: its words under it, not under the page
                          centre=0.5 if len(kinds) > 1 else (SUMMARY.left + SUMMARY.panel / 2) / SUMMARY.width)
    ceiling = 50 * math.ceil((table["cost"].max() + 2) / 50)
    marks = list(range(0, ceiling + 1, 50))
    for column, kind in enumerate(kinds):
        ax = summary_panel(figure, column, top, tall, height, f"{kind.capitalize()} searches")
        mine = table[table["kind"] == kind]                  # dots of one length and cost lie on each other: they darken
        ax.plot(mine["rounds"], mine["cost"], "o", color=CHOSEN[kind][0], alpha=0.6, markersize=7, markeredgewidth=0, zorder=3)
        lengths = sorted(mine["rounds"].unique())            # a panel's axis has the lengths of its own kind
        ax.set_xticks(lengths)
        ax.set_xlim(lengths[0] - 15, lengths[-1] + 15)
        for low, high, left, right in zip(lengths, lengths[1:], ax.get_xticklabels(), ax.get_xticklabels()[1:]):
            if high - low < 0.12 * (lengths[-1] - lengths[0] + 30):       # two lengths too near for both labels under
                left.set_ha("right")                                      # their marks: each label to its outer side
                right.set_ha("left")
        ax.grid(axis="x", color="#eeeeee", linewidth=0.8)    # no ticks in this setting: a faint line at every length
        ax.set_ylim(0, 1.02 * ceiling)
        ax.set_yticks(marks, [f"{mark} USD" if mark == ceiling else str(mark) for mark in marks] if column == 0 else [""] * len(marks))
    print(table.to_string(index=False))
    if left_out:
        print("left out, no cost in the run's records: " + ", ".join(left_out))
    return saved(figure, "", "", out or HERE / "figures_summary" / "search_cost.png")


def shares_figure(names, out=None):
    """The chosen rules of runs of one kind by the candidates kept (``figures_summary/<kind>_recall_by_share.png``):
    the recall of each rule with 0.1 N, 0.2 N, ... of its list kept, in the list's own order, a panel for the
    brains that choose (the mean of their recalls) and one for the test brain; a line a run and the declared rule
    over them, grey as in a run's own figures. A run's last point, its dot, is where its list has ended on every
    brain of the panel (the longest of their lists, in N), with all it returns; the declared rule's is N. A dashed
    line marks the highest recall of a panel.
    Read from each run's ``budget_curve.csv`` (``choose_and_test.py``), which ends at 2 N: of a longer list the end
    alone is known beyond (the summary's recall of all the rule returns), and a dotted line joins it to the point
    at 2 N. Where a brain's list has ended, the brain stays at what the list reaches. A run has its colour of the
    figure of the searches where the colours suffice: the runs past the last colour take the colours again with a
    broken line. Set as a run's budget figure (``summary_page``, ``summary_panel``). Prints the numbers."""
    folders = {name: evaluator.RESULTS / "runs" / name for name in names}
    summaries = {name: json.loads((folder / "summary.json").read_text()) for name, folder in folders.items()}
    kinds = {summary["kind"] for summary in summaries.values()}
    if len(kinds) != 1:
        sys.exit("the runs are not of one kind")
    kind = kinds.pop()
    grid = np.round(np.arange(1, 21) / 10, 2)            # the stored curves end at 2 N
    curves = {}
    for name, folder in folders.items():
        curve = pd.read_csv(folder / "budget_curve.csv")
        curve["share"] = curve["share"].round(2)
        curves[name] = curve[curve["share"].isin(grid)]
    # a run's colour: its place among the runs of the kind searched with its score and by its version of the metric
    # package, as in the figure of the searches (where the runs of a figure of their own take the colours in order)
    how, metric = searched_with(folders[names[0]])[0], metric_of(folders[names[0]])
    known = sorted(path.name for path in (evaluator.RESULTS / "runs").iterdir() if path.is_dir() and path.name.startswith(f"{kind}_"))
    order = [name for name in known if searched_with(evaluator.RESULTS / "runs" / name)[0] == how
             and metric_of(evaluator.RESULTS / "runs" / name) == metric]
    if not all(name in order for name in names) or len(order) > 2 * len(RUN_COLOURS):
        order = sorted(names)                            # runs of several scores, or too many of one: the figure's own order
    if len(order) > 2 * len(RUN_COLOURS):
        sys.exit(f"{len(names)} runs and {2 * len(RUN_COLOURS)} kinds of line: draw fewer runs per figure")
    groups = [group for group in ("choice", "test") if any((curve["group"] == group).any() for curve in curves.values())]

    def look(name):                                      # a run's line: its colour, broken where the colours are taken a second time
        slot = order.index(name)
        return dict(color=RUN_COLOURS[slot % len(RUN_COLOURS)], linestyle="-" if slot < len(RUN_COLOURS) else (0, (4, 1.2, 1, 1.2)))

    def line(curve, group, which, end, whole=None):
        """A line's shares of N and its recalls in percent: the grid before the list's end, then that end with all
        the list reaches (``whole``; None: read from the curve, which is level from where every list has ended)."""
        part = curve[(curve["group"] == group) & (curve["line"] == which)].sort_values("share")
        if whole is None:
            whole = part[part["share"] >= end - 1e-9].iloc[0]["recall"]
        part = part[part["share"] < end - 1e-9]
        return np.append(part["share"].to_numpy(), end), 100 * np.append(part["recall"].to_numpy(), whole)

    budgets = {group: {name: summaries[name][group]["budget"] for name in sorted(names) if "budget" in summaries[name].get(group, {})}
               for group in groups}                      # a run that was not tested has no line on the test brain
    lines = ["Mean recall of a group's brains when every brain keeps a share of N, the candidates the declared rule produces on it,",
             "at every tenth of N, each rule's list in its own order. A line ends at its dot, where the list ends, with all it returns."]
    if any(budget["output"]["chosen"][1] > grid[-1] + 1e-9 for group in groups for budget in budgets[group].values()):
        lines.append(f"Of a list longer than {grid[-1]:g} N the end alone is stored beyond: the dotted part of its line.")
    scored = [searched_with(folder) for folder in folders.values()]
    if scored[0][0] in WHOLE and all(one == scored[0] for one in scored):
        lines.append(f"A search scored a rule by the recall of all it returns less {scored[0][1]:g} for every {price_for(scored[0], kind)}, "
                     "not by its order.")
    if metric != OWN_METRIC:                             # main() has stopped at runs of several versions
        lines.append(f"The capsule's errors are counted by the metric package at {metric[:7]}.")
    entries = [("line", DECLARED, "declared rule (heuristic)")]
    entries += [(dict(linewidth=1.6, linestyle=look(name)["linestyle"]), look(name)["color"], f"trial {re.search(r'[0-9]+$', name).group()}")
                for name in sorted(names)]
    legend = dict(left=SUMMARY.left / SUMMARY.width, gap=0.02)
    probe = plt.figure(figsize=(SUMMARY.width, 1))       # the rows the legend takes, counted on a figure that is not kept
    rows = legend_row(probe, entries, level=0.5, height=1, **legend)
    plt.close(probe)
    legend_at = 0.84 + 0.19 * len(lines)                 # inches from the figure's top, as in a run's budget figure
    top, tall = legend_at + 0.63 + LEGEND_ROW * (rows - 1), 3.15
    height = top + tall + 0.90
    figure = summary_page(height, f"Recall of the found {kind} rules by the number of candidates kept", lines,
                          "Candidates kept on a brain, as a share of N. The number at N: all candidates of the group's brains together.",
                          "Numbers of budget_curve.csv and summary.json in each run's folder under candidate/discovery/results/runs.")
    legend_row(figure, entries, level=1 - legend_at / height, height=height, **legend)
    for column, group in enumerate(groups):
        ax = summary_panel(figure, column, top, tall, height, GROUP_WORDS[group])
        to_n, declared = line(curves[names[0]], group, "declared", 1.0)
        furthest, best = 1.0, float(declared.max())      # where the longest list ends; the highest recall of the panel, of any line
        print(f"{GROUP_PLACES[group]}, recall in percent with 0.1, 0.2, ... of N kept, to the end of each list")
        print(f"  {'declared rule':<16}" + " ".join(f"{value:5.1f}" for value in declared))
        for name, budget in budgets[group].items():
            shares, values = line(curves[name], group, "chosen", budget["output"]["chosen"][1], budget["recall_of_output"]["chosen"])
            stored = shares <= grid[-1] + 1e-9
            ax.plot(100 * shares[stored], values[stored], linewidth=1.6, zorder=3, **look(name))
            if not stored.all():                         # a list longer than the stored curves: its end alone, joined by a dotted line
                ax.plot(100 * shares[-2:], values[-2:], color=look(name)["color"], linewidth=1.0, linestyle=(0, (1, 1.4)), zorder=3)
            ax.plot(100 * shares[-1:], values[-1:], "o", color=look(name)["color"], markersize=4.5, zorder=4)     # where its list ends
            print(f"  {name:<16}" + " ".join(f"{value:5.1f}" for value in values) + f"  (the last with all its {shares[-1]:.2f} N"
                  + (")" if stored.all() else f"; nothing is stored between {grid[-1]:g} N and it)"))
            furthest, best = max(furthest, float(shares[-1])), max(best, float(values.max()))
        ax.axvline(100, color="#dcdcdc", linewidth=1, zorder=0)
        ax.plot(100 * to_n, declared, color=DECLARED, linewidth=2.4, zorder=6)    # drawn last, over the runs: several follow it for most of N
        ax.plot(100, declared[-1], "o", color=DECLARED, markersize=7, zorder=6)
        ax.axhline(best, color=QUIET, linewidth=0.9, linestyle=(0, (2, 2)), zorder=1)
        ax.annotate(f"highest: {best:.1f}%", (0.03, best), xycoords=("axes fraction", "data"), xytext=(0, 2.5),
                    textcoords="offset points", ha="left", va="bottom", fontsize=9, color=QUIET,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
        print(f"  highest: {best:.1f}")
        number = sum(next(iter(budgets[group].values()))["candidates"].values())       # N of the group's brains together
        marks = list(range(0, int(103 * furthest) + 1, 50 if furthest <= 2.5 else 100))
        ax.set_xticks(marks, ["0" if mark == 0 else f"N = {short(number)}" if mark == 100 else f"{mark}%" for mark in marks])
        ax.get_xticklabels()[marks.index(100)].set_color(INK)
        ax.set_xlim(0, 103 * furthest)                   # a panel's axis ends with its own longest list
        ax.set_ylim(0, 102)
        ax.set_yticks([0, 25, 50, 75, 100], ["0", "", "50", "", "100%"] if column == 0 else [""] * 5)
    return saved(figure, "", "", out or HERE / "figures_summary" / f"{kind}_recall_by_share.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", help="a run's folder under results/runs: its two figures")
    parser.add_argument("--progress", nargs="+", metavar="RUN", help="runs of one kind: their searches step by step, in one figure")
    parser.add_argument("--tested", nargs="+", metavar="RUN", default=[], help="with --progress: more runs of the kind for the panels "
                        "of the brains outside the search alone (their chosen rules there), whatever score they were searched with")
    parser.add_argument("--out", help="with --progress: the figure's file, where the runs of a score have more than one figure")
    parser.add_argument("--cost", nargs="*", metavar="RUN", help="figures_summary/search_cost.png: what the searches of each kind cost "
                        "by their rounds: the runs named, or with no name every run kept whose records hold a cost")
    parser.add_argument("--shares", nargs="+", metavar="RUN", help="runs of one kind: figures_summary/<kind>_recall_by_share.png, the "
                        "recall of their chosen rules with 0.1 N, 0.2 N, ... of the list kept, to the list's end, on the brains that choose "
                        "and on the test brain")
    options = parser.parse_args()
    if not options.run and not options.progress and options.cost is None and not options.shares:
        parser.error("give --run, --progress, --cost or --shares")
    if (options.tested or options.out) and not options.progress:
        parser.error("--tested and --out go with --progress")
    # The packs and reference lines of the version of the metric package the runs were searched with; runs of two
    # versions are not drawn together (use_of_runs stops). The figure of the searches has its name from the kind and
    # the score alone, which runs of another version than the capsule's own would take from the runs kept: --out.
    # The figures of figures_summary/ have one name each and say under their titles which version their runs are of.
    named = [*([options.run] if options.run else []), *(options.progress or []), *options.tested, *(options.shares or []),
             *(options.cost or [])]
    chosen = capsule_version.use_of_runs([evaluator.RESULTS / "runs" / name for name in named])
    if chosen["name"] != capsule_version.OWN and options.progress and not options.out:
        parser.error(f"the runs are of the metric package at {chosen['commit'][:7]}: give --progress a file of its own with --out")
    if options.cost is not None:
        print(cost_figure(options.cost).relative_to(evaluator.REPO))
    if options.shares:
        print(shares_figure(options.shares).relative_to(evaluator.REPO))
    if options.progress:
        drawn = progress_figure(options.progress, options.tested, options.out)
        print(drawn.relative_to(evaluator.REPO) if drawn.is_relative_to(evaluator.REPO) else drawn)
    if not options.run:
        return
    run, summary, table = load_run(options.run)
    if summary.get("found") is False:                    # both figures name the solution "the rule found by the search"
        sys.exit(f"{options.run} found no rule (its summary.md): the run's two figures are of a found rule and are not drawn")
    print(comparison_figure(run, summary, table, options.run).relative_to(evaluator.REPO))
    if (run / "budget_curve.csv").exists():
        print(budget_figure(run, summary, options.run).relative_to(evaluator.REPO))


if __name__ == "__main__":
    main()
