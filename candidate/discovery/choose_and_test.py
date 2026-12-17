"""Choose a rule of a finished search on the brains kept for the choice, and test it once.

The search (``run_search.py``) saw four brains, and the score its engine recorded for a solution
guided the search (AIDE's is read by a model from the solution's output). Nothing of that is
reported. Here, from the code of the solutions, whichever engine wrote them:

1. **Scored again.** The solutions that go to the choice are those at which the search set a new
   best: the working solutions whose recorded score is above that of every solution before them,
   the last ``--top`` of them. (Until 2026-12-02 the five with the highest scores went: near copies
   of one another, among which the choice decided little.) They are run again on the search brains
   by the evaluator. A solution whose new score is not its recorded score is listed as such; the
   new score is the one used.
2. **Chosen.** They are run on the four brains that choose, which the search never saw. The
   declared rule takes part, from its stored candidates: the run's rule is the solution with the
   highest score there among those that reach no less than the declared rule with the candidates
   that are kept (all a rule returns, so that a shorter list that reaches less does not win by its
   price; the first N for a run searched with N kept), and the run has found a rule when that
   solution also scores above the declared rule.
   When it has not, the summary says so first, the best-scoring solution is kept for the record
   and nothing is tested. The chosen solution's recall is set beside the reference lines of
   ``reference_lines.py``, with an interval of the difference to the declared rule (the
   ground-truth neurons of each brain resampled 2,000 times).
3. **Tested** (``--test``, once per run or per set). The chosen rule and the reference lines on
   the test brain.

**A set.** Several runs named together (``--run A B C``) are one set: each makes its choice as
above, the set's rule is the found rule with the highest score on the brains that choose, and
``--test`` tests that rule alone, once for the set. Every member's summary names the set and the
run whose rule it is; a run is in one set at most, and ``--test`` tests no other run of a set.
The more solutions a choice sees, the more its best score flatters; the test is the number that
nothing was chosen on.

``--test-member`` (one run) tests the found rule of a member whose set has another run's rule,
once and after the set's own test: for a comparison run by run with runs that were each tested
by themselves. The set's rule and result stay those of the run named; the member's summary
(``test.beside_the_set``) and the log of hidden use say that its test stands beside the set's.

The score is the evaluator's: the recall of all a rule returns less the price of their number
(``rule_evaluator.PRICE``; merge since 2026-12-06 for every 1% of a brain's nodes and from
2026-12-03 to that day for every N; split since 2026-12-08 for every pair per 100 nodes of a
brain, and the recall with N kept before: the first split runs chosen by the price are
``split_trial06`` to ``split_trial09``). The tables of recall and
the interval are of the candidates that are kept, the first N or all of them; where the score is
another number the summary gives it as well, with an interval of its own. A run is chosen with
the score it was searched with (``searched_with``: the entry of its ``engine.json``), and one
searched with another score than the evaluator's present one is refused. ``markdown`` still
writes the summaries of the runs chosen with the earlier merge scores as they were written
(``paid_by``). Refused as well is a run whose packs held the truth of another version of the
capsule's metric package than the packs it would be chosen or tested on (``same_metric``: the
entry ``metric`` of the run's ``engine.json`` and of a pack's ``truth/meta.json``,
``candidate/capsule_version.py``; a record from before the entry, 2026-12-15, is of the capsule's
own version). The packs and the reference lines read are those of the version the runs were
searched with (``capsule_version.use_of_runs``); runs of several versions are not a set.

For each group of brains the summary also says what the chosen rule and the declared rule leave
without a candidate by class of error, how many kept candidates the two share and, for split, how
far apart the two nodes of a kept candidate are.

It also says what the rules reach with another number of candidates than the declared rule's. The
stored output of every line is in the line's own order of priority, so its recall at any cut is
read from it and no rule is run: the recall of each line at shares of the declared rule's number
(``budget_curve.csv``), and the share at which the chosen rule reaches the declared rule's recall.
A split rule of ``split_trial01`` to ``split_trial05`` was searched for the cut at the declared
rule's number only, so its order before that cut was never what the search was scored on; the
order of a list scored by all a rule returns is not scored at all, and what is read along it
describes the list.

Written to the run's folder: ``chosen_rule.py``, ``summary.json``, ``summary.md`` and
``budget_curve.csv``. Every run of a search's rules on the brains that choose and on the test
brain is added to ``results/hidden_use.log``. Steps are
those of the engine's record of the search, which counts from 0; ``summary.md`` gives the chosen
solution by its place in the search as well (step + 1, the number in the search's step log).

The solutions of a stage (scored again; the choice) are evaluated ``--jobs`` at a time, each in a
process of its own that makes the evaluation this process makes when they run one after another
(``--jobs 1``). The default of 5 is, with four brains a solution, one process per core of a 20-core
allocation. The evaluator's limits are per brain and by the clock, so a solution can fail beside
others for want of the machine alone: one that fails beside others is evaluated again by itself
once the others have ended, and that result is its result. The number at a time therefore changes
how long a stage takes and the seconds a rule is measured to take on a brain, never a score. The
test makes one evaluation at a time.

Run on a compute node in the environment of the search engine, from the repository root:

    python -u candidate/discovery/choose_and_test.py --run split_trial01
    python -u candidate/discovery/choose_and_test.py --run split_trial01 --test
    python -u candidate/discovery/choose_and_test.py --run <run A> <run B> <run C> --test
    python -u candidate/discovery/choose_and_test.py --run <run A> --test-member
"""
import argparse
import ctypes
import importlib
import json
import os
import pickle
import shutil
import signal
import sys
import traceback
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from reference_lines import LINES, RULES, line_folder, line_score, same_as_stored, with_constants  # noqa: E402
from reference_lines import table as references_table  # noqa: E402

DRAWS = 2000
SAME = 5e-7                 # a recorded score is printed with six decimals
MEMORY_GB = 120             # per brain outside the search: the largest brain has 2.3 times the nodes of a search brain
JOBS = 5                    # solutions evaluated at a time: with four brains each, one process per core of a 20-core allocation
# where the chosen rule's candidates of a group of brains are kept in the run's folder
WORK = {"search": "rescored/step_{step}", "choice": "choice/step_{step}", "test": "test/chosen"}
GROUP_WORDS = {"search": "search brains", "choice": "brains that choose", "test": "test brain"}
# shares of N, the number of candidates the declared rule produces on a brain, at which recall is read
BUDGETS = np.arange(0, 201) / 100
SHOWN = (0.25, 0.5, 0.75, 1.0, 1.5, 2.0)        # those printed in summary.md


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", required=True, nargs="+", help="the run's folder under results/runs; several runs of one "
                        "kind are a set, with one rule and one test")
    parser.add_argument("--top", type=int, default=5, help="the solutions of a search that go to the choice: those at which "
                        "it set a new best, the last so many")
    parser.add_argument("--jobs", type=int, default=JOBS, help="solutions evaluated at a time when they are scored again and "
                        "in the choice; 1 for one after another")
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--test-member", action="store_true", help="one run of a set whose rule is another run's: test its own "
                        "found rule, once, beside the set's test and after it")
    return parser.parse_args()


def engine_of(run):
    """The module of the engine that made a run (``engine.json`` of the run's folder; a run from
    before engines could be chosen is AIDE's)."""
    path = run / "engine.json"
    name = json.loads(path.read_text())["engine"] if path.exists() else "aide"
    return importlib.import_module(f"engine_{name}")


def solutions(run):
    """The solutions of a run as its engine recorded them (step, failed, recorded, parent, seconds,
    plan, code), with the run's kind. Steps count from 0."""
    return engine_of(run).solutions(run)


def note_use(run, what, brains, steps):
    with (evaluator.RESULTS / "hidden_use.log").open("a") as log:
        log.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')}\t{run.name}\t{what}\t"
                  f"brains {','.join(brains)}\tsolutions of steps {','.join(map(str, steps))}\n")


WHOLE = ("price", "nodes")  # the scores that read all a rule returns (score_of)


def score_of(record):
    """The score a record names (a run's ``engine.json``, or a summary): ``("nodes", p)``, the recall
    of all a rule returns less p for every 1% of a brain's nodes among them (merge since 2026-12-06;
    split since 2026-12-08, whose candidates are pairs: p for every pair per 100 nodes);
    ``("price", p)``, the same less p for every N candidates (merge from 2026-12-03 to that day); or
    ``("shares", shares)``, the mean of the recalls with those shares of N kept. A record from before
    the entry was scored with N kept."""
    if "score" in record:
        return ("nodes" if record["score"].get("per") == evaluator.PER else "price"), float(record["score"]["price"])
    return "shares", tuple(record.get("score_shares", (1.0,)))


def paid_by(score, count, limit, nodes):
    """What ``count`` candidates of a brain cost by a score that reads all a rule returns (``score``:
    what ``score_of`` gives): its price for every N of them (``limit``), or for every 1% of the
    ``nodes`` of the brain's graph."""
    how, value = score
    return value * (count / limit if how == "price" else 100.0 * count / nodes)


def searched_with(run):
    """The score a run's search had (``score_of`` its ``engine.json``; a run from before engines could
    be chosen has no such file and was scored with N kept)."""
    path = run / "engine.json"
    return score_of(json.loads(path.read_text()) if path.exists() else {})


def same_metric(run, brains):
    """Stop unless the packs of ``brains`` hold the truth of the version of the capsule's metric
    package that the run's search had (the entry ``metric`` of its ``engine.json`` and of each pack's
    ``truth/meta.json``; a record without the entry is of the capsule's own version): a rule searched
    against one version's errors is not chosen or tested against another's."""
    path = run / "engine.json"
    searched = capsule_version.of_record(json.loads(path.read_text()) if path.exists() else {})
    packs = capsule_version.of_packs([evaluator.brain_folder(brain) for brain in brains])
    if packs != searched:
        sys.exit(f"{run.name} was searched on packs of {capsule_version.PACKAGE} at {searched[:7]}; the packs of "
                 f"{', '.join(brains)} are of {packs[:7]}: its rules are not chosen or tested on another version's truth")


def credit(kind, brain, raw, whole=False):
    """``(credit, truth, length)``: per error of a brain, 1 where the candidates reach it and 0 where
    they do not, with the first N of them kept or, ``whole``, with all of them; and their number in N."""
    folder = evaluator.brain_folder(brain)
    truth = evaluator.load_truth(folder, kind)
    rank, size = evaluator.first_reach(kind, raw, folder, truth)
    return (np.isfinite(rank) if whole else rank <= truth.kept).astype(float), truth, size / truth.kept


def difference(kind, brains, work, whole=False):
    """Mean recall of the rule in ``work`` minus that of the declared rule over ``brains``, with the
    2.5 and 97.5 percentiles of the difference when each brain's ground-truth neurons are resampled.
    The rule's recall is that of its first N candidates or, ``whole``, of all it returns; ``length``
    is then the mean number of its candidates, in N, and ``paid`` the mean of what the brains'
    lists cost more than the declared rule's. The declared rule returns N on every brain."""
    rng, per_brain, lengths, paid = np.random.default_rng(0), [], [], []
    for brain in brains:
        folder = evaluator.brain_folder(brain)
        mine, truth, length = credit(kind, brain, evaluator.stored_list(brain, work / brain / "candidates.npy"), whole)
        declared, _, _ = credit(kind, brain, np.load(folder / "truth" / f"declared_{kind}.npy"))
        lengths.append(length)
        if whole:                                        # the candidates beyond N, or short of it, at the price of the brain's nodes
            paid.append(evaluator.paid(kind, (length - 1.0) * truth.kept, truth.meta["graph"]["nodes"]))
        neurons, index = np.unique(truth.errors["neuron"].to_numpy(), return_inverse=True)
        per_brain.append(np.stack([np.bincount(index, minlength=len(neurons)),
                                   np.bincount(index, weights=mine, minlength=len(neurons)),
                                   np.bincount(index, weights=declared, minlength=len(neurons))]))
    def mean_difference(pick):
        return float(np.mean([(table[1, rows].sum() - table[2, rows].sum()) / table[0, rows].sum()
                              for table, rows in zip(per_brain, pick)]))
    observed = mean_difference([np.arange(table.shape[1]) for table in per_brain])
    draws = [mean_difference([rng.integers(0, table.shape[1], table.shape[1]) for table in per_brain]) for _ in range(DRAWS)]
    return {"difference": observed, "low": float(np.percentile(draws, 2.5)), "high": float(np.percentile(draws, 97.5)),
            "neurons": int(sum(table.shape[1] for table in per_brain)),
            **({"length": float(np.mean(lengths)), "paid": float(np.mean(paid))} if whole else {})}


def against_declared(kind, brains, work):
    """The rule in ``work`` against the declared rule on ``brains``. A kind scored with N kept:
    ``difference``. A kind scored by all a rule returns: ``difference`` of the whole list and, as
    ``score_difference``, the same less the price of what the rule returns beyond the declared rule's
    N. A list's length does not change when neurons are resampled, so the interval moves with it."""
    if kind not in evaluator.PRICE:
        return difference(kind, brains, work)
    out = difference(kind, brains, work, whole=True)
    paid = out.pop("paid")
    out["score_difference"] = {**{key: out[key] - paid for key in ("difference", "low", "high")}, "neurons": out["neurons"]}
    return out


def node_distance(raw, arrays, kept):
    """The distance in um between the two nodes of each kept split candidate: of the rows that count,
    the first of each pair of segments, cut at ``kept`` or, with None, all of them (as
    ``rule_evaluator.kept_candidates``)."""
    a, b = arrays["segment"][raw[:, 0]], arrays["segment"][raw[:, 1]]
    valid = np.flatnonzero((a > 0) & (b > 0) & (a != b))
    _, first = np.unique(np.stack([np.minimum(a, b)[valid], np.maximum(a, b)[valid]], axis=1), axis=0, return_index=True)
    rows = raw[valid[np.sort(first)][:kept]]
    return np.linalg.norm(arrays["xyz"][rows[:, 0]].astype(float) - arrays["xyz"][rows[:, 1]].astype(float), axis=1)


def described(kind, brains, work, whole=False):
    """How the rule in ``work`` and the declared rule differ on ``brains`` beyond recall: the errors
    each leaves without a candidate by class, how many kept candidates the two share and, for split,
    the distance between the two nodes of a kept candidate (median, 90th and 99th percentile, um).
    The rule's kept candidates are its first N or, ``whole``, all it returns."""
    missed, distance, kept, shared, errors = {"chosen": {}, "declared": {}}, {"chosen": [], "declared": []}, 0, 0, 0
    for brain in brains:
        folder = evaluator.brain_folder(brain)
        truth = evaluator.load_truth(folder, kind)
        errors += len(truth.errors)
        arrays = {name: np.load(folder / "graph" / f"{name}.npy") for name in ("segment", "xyz")}
        sets = {}
        for name, path in (("chosen", work / brain / "candidates.npy"), ("declared", folder / "truth" / f"declared_{kind}.npy")):
            raw = evaluator.stored_list(brain, path)
            all_kept = whole and name == "chosen"            # the rule's list is not cut; the declared rule's is its N
            _, reached, mine = evaluator.score(kind, raw, folder, truth, arrays, all_kept)
            for label, (lost, total) in evaluator.missed_by_class(kind, truth, reached).items():
                before = missed[name].get(label, (0, 0))
                missed[name][label] = (before[0] + lost, before[1] + total)
            sets[name] = set(map(tuple, mine.reshape(len(mine), -1).tolist()))
            if kind == "split":
                distance[name].append(node_distance(raw, arrays, None if all_kept else truth.kept))
                if len(distance[name][-1]) != len(mine):
                    sys.exit(f"{brain}: the rows kept here are not those the evaluator keeps")
        kept += len(sets["chosen"])
        shared += len(sets["chosen"] & sets["declared"])
    if sum(total for _, total in missed["chosen"].values()) != errors:
        sys.exit("the classes of rule_evaluator.missed_by_class do not hold every error once")
    out = {"missed": missed, "kept": kept, "also_declared": shared}
    if kind == "split":
        out["node_distance_um"] = {name: [float(value) for value in np.percentile(np.concatenate(parts), (50, 90, 99))]
                                   for name, parts in distance.items()}
    return out


def test_folder(run, line):
    return run / "test" / line.replace(" ", "_")


def line_folders(run, summary, group):
    """``{line: folder}``: where the candidates of the reference lines and of the chosen rule are
    kept for a group of brains (``<brain>/candidates.npy``, in the line's order)."""
    kind = summary["kind"]
    folders = {line: test_folder(run, line) if group == "test" else line_folder(kind, line) for line in LINES[kind]}
    folders["chosen"] = run / WORK[group].format(step=summary["chosen_step"])
    return folders


def by_budget(kind, brains, folders, by_nodes=False):
    """Recall when another number of candidates is kept than N, the number the declared rule produces
    on a brain, read from the stored output of every line of ``folders``, which is in the line's own
    order of priority. ``by_nodes``: the run was scored at the price of the brains' nodes
    (``score_of``); a run of any other score is described as it was before that price, so that its
    summary can be made again as it is. Returns a summary and a table:

    * ``needed``: per brain, the share of N at which the chosen rule has reached as many errors as
      the declared rule reaches there (None when its whole output reaches fewer), and
      ``needed_for_mean``: the share, the same on every brain, at which its mean recall reaches the
      declared rule's (None when it does not within the largest share of BUDGETS);
    * ``recall_at``: per line, the mean recall of the brains at the shares SHOWN;
    * ``output``: per line, the candidates it returns in all as a multiple of N (mean and largest of
      the brains), and ``recall_of_output``, the mean recall when all of them are kept;
    * ``candidates``: N per brain, all candidates of the brain whether the capsule can judge them or not,
      and, ``by_nodes``, ``nodes``: the nodes of each brain's graph, which that price is counted in;
    * ``generated``: per line and brain, the candidates the line's output holds in all, which is what
      the rule generates before the evaluator's cut at N; ``cut_short`` names, per line, the brains
      on which the evaluator read only the first rows of the output (``rule_evaluator.read_limit``
      of a run scored ``by_nodes``; ``ROWS_PER_KEPT`` x N of any other, which the evaluator read of
      both kinds until 2026-12-06, and of a reference line the fewer of the two, its list on the
      brains outside the test being the one ``reference_lines.py`` kept when it was last run), so
      that the rule generates more than is counted there;
    * the table: per line, the mean recall of the brains at every share of BUDGETS.
    """
    recall, size, whole, cut = ({line: [] for line in folders} for _ in range(4))
    needed, candidates, nodes, generated = {}, {}, {}, {line: {} for line in folders}
    for brain in brains:
        folder = evaluator.brain_folder(brain)
        truth = evaluator.load_truth(folder, kind)
        candidates[brain], nodes[brain] = int(truth.kept), int(truth.meta["graph"]["nodes"])
        before = evaluator.ROWS_PER_KEPT * truth.kept    # the rows read of a list until 2026-12-06, and of split until 2026-12-08
        limit = evaluator.read_limit(kind, truth.meta) if by_nodes else before
        arrays = {"segment": np.load(folder / "graph" / "segment.npy")}
        ranks = {}
        for line, where in folders.items():
            path = where / brain / "candidates.npy"
            if not path.exists():                        # the lines of the version in use, which the option does not default to
                version = next(name for name in capsule_version.VERSIONS
                               if capsule_version.version(name)["packs"] == evaluator.of_metric(""))
                sys.exit(f"{path} is missing: python -u candidate/discovery/reference_lines.py --kind {kind} --metric {version}")
            raw = evaluator.stored_list(brain, path)
            rank, count = evaluator.first_reach(kind, raw, folder, truth, arrays)
            generated[line][brain] = int(count)
            if len(raw) >= (limit if line == "chosen" else min(limit, before)):
                cut[line].append(brain)
            ranks[line] = np.sort(rank)
            recall[line].append(np.searchsorted(ranks[line], np.floor(BUDGETS * truth.kept + 1e-9), side="right") / len(rank))
            size[line].append(count / truth.kept)
            whole[line].append(float(np.isfinite(rank).mean()))
        reached = int(np.searchsorted(ranks["declared"], truth.kept, side="right"))
        if reached != truth.meta["declared"][kind]["reached"]:
            sys.exit(f"{brain}: the candidates kept for the declared line do not reach what the declared rule reaches")
        enough = ranks["chosen"][reached - 1] if reached else 0.0
        needed[brain] = float(enough / truth.kept) if np.isfinite(enough) else None
    mean = {line: np.mean(parts, axis=0) for line, parts in recall.items()}
    first = np.flatnonzero(mean["chosen"] >= mean["declared"][int(np.flatnonzero(BUDGETS == 1.0)[0])] - 1e-12)
    out = {"candidates": candidates, **({"nodes": nodes} if by_nodes else {}), "generated": generated,
           "cut_short": {line: brains for line, brains in cut.items() if brains},
           "needed": needed, "needed_for_mean": float(BUDGETS[first[0]]) if len(first) else None,
           "recall_at": {line: {f"{share:g}": float(values[int(round(share * 100))]) for share in SHOWN} for line, values in mean.items()},
           "output": {line: [float(np.mean(parts)), float(np.max(parts))] for line, parts in size.items()},
           "recall_of_output": {line: float(np.mean(parts)) for line, parts in whole.items()}}
    table = pd.DataFrame([{"line": line, "share": float(share), "recall": float(value)}
                          for line, values in mean.items() for share, value in zip(BUDGETS, values)])
    return out, table


def kept_at(budget, share):
    """The candidates of a group's brains together when every brain keeps ``share`` of its N."""
    return sum(int(np.floor(share * number + 1e-9)) for number in budget["candidates"].values())


def describe_groups(run, summary):
    """Give every group of the summary its ``described`` and its ``by_budget``, computed each time from
    the stored candidates, and write the recall by the share of N kept as ``budget_curve.csv``."""
    curves, how = [], score_of(summary)[0]
    whole = how in WHOLE                                 # a rule chosen by all it returns is described by all of it
    for name in WORK:
        if name in summary:
            folders = line_folders(run, summary, name)
            summary[name].update(described(summary["kind"], evaluator.GROUPS[name], folders["chosen"], whole))
            summary[name]["budget"], table = by_budget(summary["kind"], evaluator.GROUPS[name], folders, how == "nodes")
            curves.append(table.assign(group=name))
    (run / "summary.json").write_text(json.dumps(summary, indent=2))
    pd.concat(curves, ignore_index=True)[["group", "line", "share", "recall"]].to_csv(run / "budget_curve.csv", index=False)
    return summary


def group_rows(name, result, brains):
    return [{"line": name, "brain": brain, **{key: result["brains"][brain][key] for key in (
        "errors", "reached", "recall", "kept", "kept_evaluated", "at_error", "precision", "seconds")}} for brain in brains]


def _evaluate_and_leave(job, out):
    """In a forked process: one evaluation as the choosing process makes it, its result left in ``out``."""
    code = 1
    try:
        ctypes.CDLL(None).prctl(1, signal.SIGKILL)       # PR_SET_PDEATHSIG, as a rule's own process: do not outlive the choosing process
        partial = out.with_name(out.name + ".partial")
        partial.write_bytes(pickle.dumps(evaluator.evaluate(**job)))
        os.replace(partial, out)
        code = 0
    except BaseException:
        traceback.print_exc()
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(code)


def why_failed(result):
    """In a few words why an evaluation failed: per brain the last line of its error."""
    if result is None:
        return "its process left no result"
    return "; ".join(f"{brain}: {(row['error'].strip().splitlines() or ['no message'])[-1][:160]}"
                     for brain, row in result["brains"].items() if "error" in row)


def evaluate_each(jobs, at_once, said, again):
    """Evaluate solutions, ``at_once`` of them at a time. ``jobs`` is ``{step: the arguments of
    rule_evaluator.evaluate}``; returns ``{step: its result}`` in the order of ``jobs``, and calls
    ``said(step, result)`` when a solution has its result.

    Each solution is evaluated in a process of its own, forked here, which calls the evaluator as this
    process does when they run one after another: a process per brain, the same limits. The limits
    are per brain and by the clock and the processes share one machine, so a solution can fail beside
    others where it would not by itself. One that fails on a brain beside others, or whose process
    leaves no result, is evaluated again by this process once the others have ended, after
    ``again(step, the failed result or None)``, and that result is its result."""
    results, beside = {}, at_once > 1 and len(jobs) > 1
    if beside:
        waiting, running = list(jobs), {}
        try:
            while waiting or running:
                while waiting and len(running) < at_once:
                    step = waiting.pop(0)
                    out = Path(jobs[step]["work"]) / "result.pkl"
                    out.unlink(missing_ok=True)
                    sys.stdout.flush()
                    sys.stderr.flush()
                    pid = os.fork()
                    if pid == 0:
                        _evaluate_and_leave(jobs[step], out)
                    running[pid] = (step, out)
                pid, _ = os.wait()
                if pid not in running:
                    continue
                step, out = running.pop(pid)
                result = pickle.loads(out.read_bytes()) if out.exists() else None
                out.unlink(missing_ok=True)
                if result is not None and result["score"] is not None:
                    results[step] = result
                    said(step, result)
                else:
                    results[step] = None
                    again(step, result)
        finally:                                         # interrupted from outside: leave no evaluation running
            for pid in running:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
    for step, job in jobs.items():                       # one after another: all of them, or those that failed beside others
        if results.get(step) is None:
            results[step] = evaluator.evaluate(**job)
            said(step, results[step])
    return {step: results[step] for step in jobs}


def new_bests(table, most):
    """The steps at which a search set a new best: the working solutions whose recorded score is above
    that of every solution before them, in the order written; the last ``most`` of them."""
    steps, best = [], None
    for row in table[~table["failed"].astype(bool) & table["recorded"].notna()].sort_values("step").itertuples():
        if best is None or row.recorded > best + SAME:
            steps.append(int(row.step))
            best = float(row.recorded)
    return steps[-most:]


def chosen_of(entries, declared):
    """``(the entry chosen, whether a rule is found)`` among the solutions that ran on the brains that
    choose. An entry holds ``step``, ``choice`` (its score there) and ``choice_recall`` (its mean recall
    there with the candidates that are kept: the first N, or for a kind scored by all a rule returns
    all of them); ``declared`` is the declared rule's ``(score, recall)`` there. The rule is the
    highest-scoring solution among those that reach no less than the declared rule, the earlier of
    two that score alike, and it is found when it also scores above the declared rule. When no
    solution reaches as much as the declared rule, the highest-scoring one is the entry."""
    level = [entry for entry in entries if entry["choice_recall"] >= declared[1] - SAME]
    chosen = max(level or entries, key=lambda entry: (entry["choice"], -entry["step"]))
    return chosen, bool(level) and chosen["choice"] > declared[0] + SAME


def rule_of_set(names, summaries):
    """The run whose rule is the rule of a set: among the runs that found a rule, the one whose rule
    scores highest on the brains that choose, the first named of two that score alike; None when no
    run of the set found a rule."""
    found = [name for name in names if summaries[name].get("found")]
    return max(found, key=lambda name: (summaries[name]["choice"]["score"], -names.index(name))) if found else None


def may_be_a_set(names, summaries):
    """Stop unless the runs named may be one set: a run that has its summary is of no other set and was
    not tested by itself. ``summaries`` holds the runs that have one."""
    for name in names:
        before = summaries.get(name, {}).get("set")
        if before and sorted(before["runs"]) != sorted(names):
            sys.exit(f"{name} is of the set {', '.join(before['runs'])} already; a run is in one set")
        if "test" in summaries.get(name, {}) and not before:
            sys.exit(f"{name} was tested by itself on {summaries[name]['test']['date']}; it cannot join a set")


def as_a_set(runs, summaries):
    """Take several runs as one set and return the run whose rule is the set's (``rule_of_set``). Every
    member's summary is given the set (``{"runs", "rule_of"}``) and written at once, so that a run
    cannot be put into another set, or tested by itself, afterwards."""
    names = [run.name for run in runs]
    may_be_a_set(names, summaries)
    rule_of = rule_of_set(names, summaries)
    for run in runs:
        summaries[run.name]["set"] = {"runs": names, "rule_of": rule_of}
        (run / "summary.json").write_text(json.dumps(summaries[run.name], indent=2))
    return rule_of


def choose(options, run, table, kind):
    if searched_with(run) != score_of(evaluator.score_entry(kind)):
        sys.exit(f"{run.name} was searched with another score than the evaluator's present {kind} score "
                 f"({searched_with(run)}, now {score_of(evaluator.score_entry(kind))}): its recorded scores are not this score's")
    same_metric(run, [*evaluator.SEARCH, *evaluator.CHOICE])
    steps = new_bests(table, options.top)
    if not steps:
        sys.exit("the run has no working solution")
    good = table.set_index("step").loc[steps]
    recorded = {step: float(good.loc[step, "recorded"]) for step in steps}
    code = {step: good.loc[step, "code"] for step in steps}
    alone = {"search": [], "choice": []}

    def by_itself(group, step, result):
        alone[group].append({"step": step, "why": why_failed(result)})
        print(f"step {step}: failed beside others on the {GROUP_WORDS[group]} ({alone[group][-1]['why']}); "
              "to be evaluated again by itself", flush=True)
        if group == "choice":
            note_use(run, "choice, again by itself", evaluator.CHOICE, [step])

    def scored_again(step, result):
        print(f"step {step}: recorded {recorded[step]:.6f}, scored again "
              + ("failed" if result["score"] is None else f"{result['score']:.6f}"), flush=True)

    results = evaluate_each({step: dict(source=code[step], kind=kind, brains=evaluator.SEARCH, work=run / "rescored" / f"step_{step}",
                                        timeout_s=evaluator.SEARCH_TIMEOUT_S) for step in recorded},
                            options.jobs, scored_again, lambda step, result: by_itself("search", step, result))
    rescored = [{"step": step, "recorded": recorded[step], "search": results[step]["score"],
                 "same": results[step]["score"] is not None and abs(results[step]["score"] - recorded[step]) < SAME,
                 "result": results[step]} for step in recorded]
    finalists = [entry for entry in rescored if entry["search"] is not None]
    if not finalists:
        sys.exit("no solution ran again on the search brains")
    note_use(run, "choice", evaluator.CHOICE, [entry["step"] for entry in finalists])
    search = {entry["step"]: entry["search"] for entry in finalists}

    def on_the_choice(step, result):
        print(f"step {step}: search {search[step]:.6f}, on the brains that choose "
              + ("failed" if result["score"] is None else f"{result['score']:.6f}"), flush=True)

    results = evaluate_each({step: dict(source=code[step], kind=kind, brains=evaluator.CHOICE, work=run / "choice" / f"step_{step}",
                                        memory_gb=MEMORY_GB) for step in search},
                            options.jobs, on_the_choice, lambda step, result: by_itself("choice", step, result))
    for entry in finalists:
        entry["choice_result"] = results[entry["step"]]
        entry["choice"], entry["choice_recall"] = entry["choice_result"]["score"], entry["choice_result"]["recall"]
    working = [entry for entry in finalists if entry["choice"] is not None]
    if not working:
        sys.exit("no finalist ran on the brains that choose")
    declared = line_score(kind, "declared", evaluator.CHOICE)        # the declared rule takes part, from its stored list
    chosen, found = chosen_of(working, declared)
    (run / "chosen_rule.py").write_text(table.loc[table["step"] == chosen["step"], "code"].iloc[0])
    rows = (group_rows("chosen", chosen["result"], evaluator.SEARCH) + group_rows("chosen", chosen["choice_result"], evaluator.CHOICE))
    done = {name: json.loads((run / name).read_text()) if (run / name).exists() else {} for name in ("engine.json", "done.json")}
    summary = {
        "run": run.name, "kind": kind, "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "model": done["done.json"].get("model") or done["engine.json"].get("model"),
        "search_minutes": done["done.json"].get("minutes"),
        "solutions": int(len(table)), "failed": int(table["failed"].sum()),
        "jobs": options.jobs, "again_by_itself": alone,
        **evaluator.score_entry(kind),
        "found": found, "declared_on_choice": {"score": declared[0], "recall": declared[1]},
        "rescored": [{key: entry[key] for key in ("step", "recorded", "search", "same")} for entry in rescored],
        "finalists": [{key: entry[key] for key in ("step", "search", "choice", "choice_recall")} for entry in finalists],
        "chosen_step": chosen["step"],
        "chosen_plan": table.loc[table["step"] == chosen["step"], "plan"].iloc[0],
        "search": {"score": chosen["search"], "recall": chosen["result"]["recall"], **against_declared(
            kind, evaluator.SEARCH, run / WORK["search"].format(step=chosen["step"]))},
        "choice": {"score": chosen["choice"], "recall": chosen["choice_recall"], **against_declared(
            kind, evaluator.CHOICE, run / WORK["choice"].format(step=chosen["step"]))},
        "rows": rows}
    (run / "summary.json").write_text(json.dumps(summary, indent=2))
    for folder in [*(run / "rescored").iterdir(), *(run / "choice").iterdir()]:      # keep the chosen rule's candidates only
        if folder.name != f"step_{chosen['step']}":
            shutil.rmtree(folder, ignore_errors=True)
    return summary


def test(run, summary, member=False):
    """The chosen rule of a run and the reference lines on the test brain, once. ``member``: the run is
    of a set whose rule is another run's, and its own rule is tested beside the set's test, after it."""
    kind = summary["kind"]
    if "test" in summary:
        sys.exit(f"the rule of {run.name} was tested on {summary['test']['date']}; the test brain is used once per run")
    if summary.get("found") is False:
        sys.exit(f"{run.name} found no rule: on the brains that choose its best solution is not above the declared rule; "
                 "nothing is tested")
    group = summary.get("set")
    if member:
        if not group or group["rule_of"] in (None, run.name):
            sys.exit(f"{run.name} is not of a set with another run's rule: --test is its test")
        if "test" not in json.loads((run.parent / group["rule_of"] / "summary.json").read_text()):
            sys.exit(f"the set's rule, that of {group['rule_of']}, is not tested yet: a member is tested after it")
    elif group and group["rule_of"] != run.name:
        sys.exit(f"{run.name} is of the set {', '.join(group['runs'])}, which is tested once, by the rule of {group['rule_of']}")
    if score_of(summary) != score_of(evaluator.score_entry(kind)):
        sys.exit(f"{run.name} was chosen with another score than the evaluator's present {kind} score")
    for brain in evaluator.TEST:
        if not (evaluator.brain_folder(brain) / "truth" / "meta.json").exists():
            sys.exit(f"the test brain {brain} is not prepared for the run's version of the metric package: "
                     f"bash candidate/discovery/prepare_test_brain.sh {brain} [{'|'.join(capsule_version.VERSIONS)}]")
    same_metric(run, evaluator.TEST)
    note_use(run, "test of a member, beside the set's test" if member else "test", evaluator.TEST, [summary["chosen_step"]])
    rows = []
    for line, (name, constants) in LINES[kind].items():
        work = test_folder(run, line)
        result = evaluator.evaluate(with_constants((RULES / name).read_text(), constants), kind, evaluator.TEST, work,
                                    memory_gb=MEMORY_GB, at_n=True)      # a reference line is N candidates
        if result["score"] is None:
            sys.exit(f"{line} failed on the test brain\n{evaluator.report_text(result)}")
        if line == "declared" and not all(same_as_stored(kind, brain, work)[0] for brain in evaluator.TEST):
            sys.exit("the declared rule's file does not give the stored candidates on the test brain")
        rows += group_rows(line, result, evaluator.TEST)
    work = run / WORK["test"]
    result = evaluator.evaluate((run / "chosen_rule.py").read_text(), kind, evaluator.TEST, work, memory_gb=MEMORY_GB)
    if result["score"] is None:
        sys.exit(f"the chosen rule failed on the test brain\n{evaluator.report_text(result)}")
    rows += group_rows("chosen", result, evaluator.TEST)
    summary["test"] = {"date": datetime.now().astimezone().isoformat(timespec="seconds"), "score": result["score"],
                       "recall": result["recall"], **({"beside_the_set": True} if member else {}),
                       **against_declared(kind, evaluator.TEST, work)}
    summary["rows"] += rows
    (run / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary


def markdown(summary):
    kind, rows = summary["kind"], pd.DataFrame(summary["rows"])
    references = pd.read_csv(references_table(kind), dtype={"brain": str})
    rows = pd.concat([references[rows.columns.intersection(references.columns)], rows], ignore_index=True)
    rows["brain"] = rows["brain"].astype(str)
    group = {brain: name for name, members in evaluator.GROUPS.items() for brain in members}
    rows["group"] = rows["brain"].map(group)
    lines_in_order = list(dict.fromkeys(rows["line"]))
    how, value = score_of(summary)                       # the score the run was chosen with
    priced = how in WHOLE                                # the recall of all a rule returns less ``price`` for what it returns
    shares, price = (() if priced else value), (value if priced else None)
    # what the price is for: a merge candidate is a node, a split candidate a pair, counted against the brain's nodes
    price_for = "N candidates" if how == "price" else "pair per 100 nodes of a brain" if kind == "split" else "1% of a brain's nodes"
    at_n = shares == (1.0,)                              # the run's score is the recall with N kept
    cuts = ["N" if share == 1 else f"{share:g} N" for share in shares]
    kept_words = "with all they return" if priced else "with N kept"
    text = [f"# {summary['run']}: the chosen {kind} rule against the reference lines", ""]
    if "found" in summary:                               # a summary from before the declared rule took part has no verdict
        theirs, ours = summary["declared_on_choice"], summary["choice"]
        text += [("**A rule is found.**" if summary["found"] else "**No rule is found.**")
                 + f" On the brains that choose the chosen solution scores {ours['score']:.4f} and the declared rule "
                 f"{theirs['score']:.4f}" + ("" if at_n else f"; {kept_words} they reach {ours['recall']:.4f} and "
                                             f"{theirs['recall']:.4f}")
                 + ". A rule is found when it scores above the declared rule"
                 + ("" if at_n else " and reaches no less" if priced else " and reaches no less with N kept")
                 + f"; {len(summary['finalists'])} solutions of the search went to the choice.", ""]
    if summary.get("set"):
        members = summary["set"]
        text += [f"One of the set {', '.join(members['runs'])}, which has one rule and one test: "
                 + (f"the rule of {members['rule_of']}." if members["rule_of"] else "no run of it found a rule.")
                 + (f" This run's own rule was tested beside it on {summary['test']['date'][:10]}, for a comparison run by run; "
                    "the set's result is that of its rule alone." if summary.get("test", {}).get("beside_the_set") else ""), ""]
    text += [("Recall by the capsule of all a rule returns; a reference line is N candidates, as many as the declared rule produces. "
              if priced else "Recall by the capsule with as many candidates kept as the declared rule produces. ")
             + f"Search engine: {summary['engine_words']} with {summary.get('model') or 'a language model'}. "
             f"Chosen: {summary['chosen_place']} "
             f"(step {summary['chosen_step']} of the search's record, which counts from 0; "
             f"{summary['failed']} solutions failed).", "",
             "| Line | search brains (mean) | brains that choose (mean) | test brain |", "|---|---|---|---|"]
    means = rows.groupby(["line", "group"])["recall"].mean().unstack()
    for line in lines_in_order:
        cells = [f"{means.loc[line, name]:.4f}" if name in means.columns and pd.notna(means.loc[line, name]) else ""
                 for name in ("search", "choice", "test")]
        text.append(f"| {line} | " + " | ".join(cells) + " |")
    if priced or not at_n:                               # the score, from what by_budget read of the stored candidates
        text += ["", (f"The score, by which the search went and the rule was chosen: the recall of all a rule returns less {price:g} "
                      f"for every {price_for} it returns. A reference line returns N." if priced else
                      f"The score, by which the search went and the rule was chosen: the mean of the recalls with "
                      f"{', '.join(cuts[:-1])} and {cuts[-1]} kept."), "",
                 "| Line | search brains (mean) | brains that choose (mean) | test brain |", "|---|---|---|---|"]
        for line in lines_in_order:
            cells = []
            for name in ("search", "choice", "test"):
                budget = summary.get(name, {}).get("budget", {})
                curve = budget.get("recall_at", {}).get(line)
                if curve is None:
                    value = None
                elif how == "price":                     # the chosen rule with all it returns, a reference line with its first N
                    most = float("inf") if line == "chosen" else 1.0
                    length = np.mean([min(budget["generated"][line][brain] / number, most) for brain, number in budget["candidates"].items()])
                    value = float((budget["recall_of_output"][line] if line == "chosen" else curve["1"]) - price * length)
                elif priced:                             # the same, at the price of the brains' nodes
                    cost = np.mean([paid_by((how, price), generated if line == "chosen" else min(generated, budget["candidates"][brain]),
                                            budget["candidates"][brain], budget["nodes"][brain])
                                    for brain, generated in budget["generated"][line].items()])
                    value = float((budget["recall_of_output"][line] if line == "chosen" else curve["1"]) - cost)
                else:
                    value = float(np.mean([curve[f"{share:g}"] for share in shares]))
                if value is not None and line == "chosen" and abs(value - summary[name]["score"]) > 1e-9:
                    sys.exit(f"{name}: the chosen rule's score by its stored candidates is not the score of its evaluation")
                cells.append("" if value is None else f"{value:.4f}")
            text.append(f"| {line} | " + " | ".join(cells) + " |")
    text += ["", "| Brain | group | " + " | ".join(lines_in_order) + " | candidates kept" + (", declared / chosen" if priced else "")
             + " | of them judged, declared | of them judged, chosen "
             "| precision, declared | precision, chosen |", "|---|---|" + "---|" * (len(lines_in_order) + 5)]
    for brain in dict.fromkeys(rows["brain"]):
        mine = rows[rows["brain"] == brain].set_index("line")
        cells = [f"{mine.loc[line, 'recall']:.4f}" if line in mine.index else "" for line in lines_in_order]
        kept = (" / ".join(f"{int(mine.loc[line, 'kept']):,}" for line in ("declared", "chosen") if line in mine.index) if priced
                else f"{int(mine['kept'].max()):,}")
        text.append(f"| {brain} | {group[brain]} | " + " | ".join(cells) + f" | {kept} | "
                    + " | ".join(f"{int(mine.loc[line, 'kept_evaluated']):,}" if line in mine.index else "" for line in ("declared", "chosen"))
                    + " | "
                    + " | ".join(f"{mine.loc[line, 'precision']:.4f}" if line in mine.index else "" for line in ("declared", "chosen"))
                    + " |")
    both = rows[rows["line"].isin(["declared", "chosen"])]
    text += ["", f"Candidates kept are all candidates of a brain. Those the capsule could judge (merge: on a segment it "
             f"evaluated; split: between two such segments) are {both['kept_evaluated'].sum() / both['kept'].sum():.1%} of them; "
             f"precision is over these, and nothing is known about the others.", ""]
    parts = {name: summary[name] for name in GROUP_WORDS if name in summary}
    for name, part in parts.items():
        by_score = part.get("score_difference")
        text.append(f"* {GROUP_WORDS[name]}: chosen minus declared {part['difference']:+.4f} "
                    f"({part['low']:+.4f} to {part['high']:+.4f}, {part['neurons']} ground-truth neurons resampled)"
                    + (f"; by the score {by_score['difference']:+.4f} ({by_score['low']:+.4f} to {by_score['high']:+.4f})"
                       if by_score else ""))
    parts = {name: part for name, part in parts.items() if "also_declared" in part}
    if parts:
        text += ["", "Errors left without a candidate, declared rule → chosen rule (of all errors of the class):", "",
                 "| Class | " + " | ".join(GROUP_WORDS[name] for name in parts) + " |", "|---|" + "---|" * len(parts)]
        for label in next(iter(parts.values()))["missed"]["chosen"]:
            cells = [f"{part['missed']['declared'][label][0]:,} → {part['missed']['chosen'][label][0]:,} "
                     f"of {part['missed']['chosen'][label][1]:,}" for part in parts.values()]
            text.append(f"| {label} | " + " | ".join(cells) + " |")
        text.append("")
        for name, part in parts.items():
            line = (f"* {GROUP_WORDS[name]}: {part['also_declared']:,} of the chosen rule's {part['kept']:,} kept candidates "
                    f"({part['also_declared'] / part['kept']:.1%}) are also kept by the declared rule")
            if "node_distance_um" in part:
                line += "; distance between the two nodes of a kept candidate, median / 90th / 99th percentile: " + ", ".join(
                    f"{rule} {' / '.join(f'{value:.0f}' for value in part['node_distance_um'][rule])} um" for rule in ("declared", "chosen"))
            text.append(line)
    parts = {name: part for name, part in parts.items() if "budget" in part}
    if parts:
        text += ["", "Mean recall of a group's brains when every brain keeps a share of N, the number of candidates the declared "
                 "rule produces on it. A line's candidates are taken in the line's own order; a cell is empty past the end of "
                 "the line's output on every brain.", "",
                 "| Group | Line | " + " | ".join(f"{share:.0%} of N" for share in SHOWN) + " | whole output | its size, times N |",
                 "|---|---|" + "---|" * (len(SHOWN) + 2)]
        for name, part in parts.items():
            budget = part["budget"]
            for line, values in budget["recall_at"].items():
                cells = ["" if share > 1.0 and share > budget["output"][line][1] + 1e-9 else f"{values[f'{share:g}']:.4f}"
                         for share in SHOWN]
                text.append(f"| {GROUP_WORDS[name]} | {line} | " + " | ".join(cells)
                            + f" | {budget['recall_of_output'][line]:.4f} | {budget['output'][line][0]:.2f} |")
        text.append("")
        for name, part in parts.items():
            budget = part["budget"]
            text.append(f"* {GROUP_WORDS[name]} (N: {kept_at(budget, 1.0):,} candidates in all): the chosen rule's mean recall "
                        "reaches the declared rule's with "
                        + ("more candidates than the shares cover" if budget["needed_for_mean"] is None
                           else f"{budget['needed_for_mean']:.0%} of N on every brain ({kept_at(budget, budget['needed_for_mean']):,} candidates)")
                        + "; the share of N at which it has reached as many errors as the declared rule, per brain: "
                        + ", ".join(f"{brain} " + ("never" if share is None else f"{share:.0%}")
                                    for brain, share in budget["needed"].items()))
        text += ["", ("What the chosen rule returns, all of which is kept (N is what the declared rule generates; \"over\" where the "
                      "evaluator read only the first rows of the output):" if priced else
                      "What the chosen rule generates in all, before the evaluator keeps the first N of it (N is what the declared "
                      "rule generates; \"over\" where the evaluator read only the first rows of the output):"), "",
                 "| Brain | group | N | the chosen rule generates | times N |" + (" of the brain's nodes |" if how == "nodes" else ""),
                 "|---|---|---|---|---|" + ("---|" if how == "nodes" else "")]
        for name, part in parts.items():
            budget = part["budget"]
            for brain, number in budget["candidates"].items():
                made = budget["generated"]["chosen"][brain]
                text.append(f"| {brain} | {name} | {number:,} | {'over ' if brain in budget['cut_short'].get('chosen', []) else ''}"
                            f"{made:,} | {made / number:.2f} |"
                            + (f" {made / budget['nodes'][brain]:.2%} |" if how == "nodes" else ""))    # what the price is counted in
        text.append("")
        for name, part in parts.items():
            budget = part["budget"]
            made = sum(budget["generated"]["chosen"].values())
            text.append(f"* {GROUP_WORDS[name]}: the chosen rule generates {made:,} candidates in all, {made / kept_at(budget, 1.0):.2f} "
                        + (f"times the declared rule's {kept_at(budget, 1.0):,}" if priced else f"times the {kept_at(budget, 1.0):,} that are kept")
                        + f"; all of them reach {budget['recall_of_output']['chosen']:.4f} "
                        f"(mean recall of the brains), the first N of them {budget['recall_at']['chosen']['1']:.4f}")
    return "\n".join(text) + "\n"


def main():
    options = parse_args()
    if len(set(options.run)) != len(options.run):
        sys.exit("a run is named twice")
    runs = [evaluator.RESULTS / "runs" / name for name in options.run]
    capsule_version.use_of_runs(runs)                    # the packs and the reference lines of the version the runs were searched with
    tables, kinds, summaries = {}, {}, {}
    for run in runs:
        tables[run.name], kinds[run.name] = solutions(run)
        if (run / "summary.json").exists():
            summaries[run.name] = json.loads((run / "summary.json").read_text())
    if options.test_member and (options.test or len(runs) != 1 or runs[0].name not in summaries):
        sys.exit("--test-member takes one run that has its choice, without --test")
    if len(runs) > 1:                                    # a set that cannot be one is refused before anything is evaluated
        if len(set(kinds.values())) != 1:
            sys.exit("the runs of a set are of one kind")
        may_be_a_set(options.run, summaries)
    for run in runs:
        if run.name not in summaries:
            summaries[run.name] = choose(options, run, tables[run.name], kinds[run.name])
    tested = runs[0]
    if len(runs) > 1:                                    # a set: one rule and one test
        rule_of = as_a_set(runs, summaries)
        tested = evaluator.RESULTS / "runs" / rule_of if rule_of else None
    if options.test_member:
        summaries[tested.name] = test(tested, summaries[tested.name], member=True)
    elif options.test:
        if tested is None:
            sys.exit("no run of the set found a rule: nothing is tested")
        summaries[tested.name] = test(tested, summaries[tested.name])
    for run in runs:
        summary, engine = summaries[run.name], engine_of(run)
        summary["engine"], summary["engine_words"] = engine.NAME, engine.WORDS
        summary["chosen_place"] = engine.place(summary["chosen_step"], tables[run.name])
        summary = describe_groups(run, summary)
        (run / "summary.md").write_text(markdown(summary))
        print((run / "summary.md").read_text())
    if len(runs) > 1:
        print(f"the set {', '.join(options.run)}: " + (f"its rule is that of {tested.name}" if tested else "no run found a rule"))


if __name__ == "__main__":
    main()
