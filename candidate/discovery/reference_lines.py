"""The lines a discovered rule is set against, run through the same evaluator.

Per kind, on the search brains and the brains that choose (the test brain is not touched here):

* ``declared``: the declared rule written as a rule file (``rules/declared_<kind>.py``). On every
  brain its candidates must be exactly those that ``enumerate_candidates.py`` stored; the script
  stops otherwise. This is the check that a rule file run by the evaluator, in its closed process,
  gives what the rule in force gives.
* split, ``gap order``: the same family without its limit of two partner segments: every segment
  within 80 um of a tip, the shortest gap first, cut at the declared rule's number of candidates.
  A discovered rule that does not beat this has found nothing a sort by distance does not give.
* split, ``random order``: the same pairs in random order, cut at the same number.
* merge, ``random nodes``: nodes of the graph at random, as many as the declared rule produces.

A line is N candidates, N being the declared rule's number on a brain: the evaluator reads the
first N of a line's list (``at_n``) and prices those, where a rule of a search is scored by all
it returns (merge since 2026-12-03, split since 2026-12-08).

The two other split lines are the declared rule's file with other constants, so there is one
implementation of the family. Written: ``results/references_<kind>.csv``, one row per line and
brain, and every line's candidates in the order its file returns them,
``results/references/<kind>/<line>/<brain>/candidates.npy``. ``choose_and_test.py`` reads those
for the recall at other numbers of candidates than the declared rule's, so they are kept.

``--metric`` (``candidate/capsule_version.py``) names the version of the capsule's metric package
whose packs the lines are scored against: ``old``, the capsule's own, or ``new``, which it is
without the option since 2026-12-16. The table and the lists of another version lie beside those
of the capsule's own, as ``results/references_<commit>_<kind>.csv`` and
``results/references_<commit>/`` (``table`` and ``line_folder`` name them for the version in use).
The lines of ``new`` are made for merge alone: those of split would be a count on the brains that
choose that has not been made, so name ``--metric old`` for split.

Run on a compute node, from the repository root (the environment of the search engine, or panda):

    python -u candidate/discovery/reference_lines.py --kind split --metric old
    python -u candidate/discovery/reference_lines.py --kind merge
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402

RULES = HERE / "rules"
# line: (rule file, constants of the file that are changed)
LINES = {"split": {"declared": ("declared_split.py", {}),
                   "gap order": ("declared_split.py", {"PARTNERS": None}),
                   "random order": ("declared_split.py", {"PARTNERS": None, "ORDER": "random"})},
         "merge": {"declared": ("declared_merge.py", {}),
                   "random nodes": ("random_merge.py", {})}}


def table(kind):
    """The table of a kind's reference lines, of the version of the metric package in use."""
    return evaluator.RESULTS / f"{evaluator.of_metric('references')}_{kind}.csv"


def line_folder(kind, line):
    """Where a reference line's candidates on the search brains and the brains that choose are kept."""
    return evaluator.RESULTS / evaluator.of_metric("references") / kind / line.replace(" ", "_")


def line_score(kind, line, brains):
    """``(score, mean recall with N kept)`` of a line on brains, from its stored candidates, which are
    in the order the line's file returned them; no rule is run. A line is N candidates, so the first
    N of its list are read for either kind (``at_n``). For the line ``declared`` this is the declared
    rule's score."""
    folder = line_folder(kind, line)
    return evaluator.stored_score(kind, brains, lambda brain: folder / brain / "candidates.npy", at_n=True)


def with_constants(source, constants):
    for name, value in constants.items():
        lines = [line for line in source.splitlines() if line.startswith(f"{name} = ")]
        if len(lines) != 1:
            sys.exit(f"the rule file does not set {name} exactly once")
        source = source.replace(lines[0], f"{name} = {value!r}")
    return source


def same_as_stored(kind, brain, work):
    """Whether the candidates a rule left in ``work`` are the stored candidates of the declared rule."""
    folder = evaluator.brain_folder(brain)
    truth, segment = evaluator.load_truth(folder, kind), np.load(folder / "graph" / "segment.npy")
    sets = []
    for raw in (np.load(folder / "truth" / f"declared_{kind}.npy"), np.load(work / brain / "candidates.npy")):
        kept = evaluator.kept_candidates(kind, raw, segment, truth.kept)
        sets.append(set(map(tuple, kept.tolist())) if kind == "split" else set(kept.tolist()))
    return sets[0] == sets[1], len(sets[0] ^ sets[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=evaluator.KINDS)
    parser.add_argument("--brains", nargs="+", default=["search", "choice"])
    parser.add_argument("--out", default=None, help="the table's name under results/ (default references_<kind>.csv)")
    capsule_version.add_option(parser)
    options = parser.parse_args()
    capsule_version.use(options.metric)
    brains = [brain for name in options.brains for brain in evaluator.GROUPS.get(name, (name,))]
    rows = []
    for line, (name, constants) in LINES[options.kind].items():
        work = line_folder(options.kind, line)
        result = evaluator.evaluate(with_constants((RULES / name).read_text(), constants), options.kind, brains, work, at_n=True)
        if result["score"] is None:
            sys.exit(f"{line}: the rule failed\n{evaluator.report_text(result)}")
        for brain, counts in result["brains"].items():
            if line == "declared":
                same, different = same_as_stored(options.kind, brain, work)
                if not same:
                    sys.exit(f"{brain}: the declared rule's file and the stored candidates differ in {different} candidates")
            group = next(group for group, members in evaluator.GROUPS.items() if brain in members)
            rows.append({"line": line, "brain": brain, "group": group, **{key: counts[key] for key in (
                "errors", "reached", "recall", "kept", "kept_evaluated", "at_error", "precision", "returned", "seconds")}})
        print(f"{line}: done" + (", candidates identical to the stored ones on every brain" if line == "declared" else ""), flush=True)
    written = pd.DataFrame(rows)
    written.to_csv(evaluator.RESULTS / options.out if options.out else table(options.kind), index=False)
    print(written.pivot(index="brain", columns="line", values="recall").loc[brains].round(4).to_string())
    print(written.groupby(["group", "line"])["recall"].mean().unstack().round(4).to_string())


if __name__ == "__main__":
    main()
