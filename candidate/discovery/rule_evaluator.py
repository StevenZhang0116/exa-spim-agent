"""Run a candidate rule on brains and score it by what the capsule counts.

A candidate rule is one Python file that defines ``propose(graph)``. It reads the fragment graph of
one brain and returns its candidates in order of priority, the most important first:

* ``split``: an integer array ``(M, 2)`` of node indices; a row proposes the pair of segments its
  two nodes lie on. The first row of a pair of segments counts, later rows of the same pair do not.
* ``merge``: an integer array ``(M,)`` of node indices; a node proposes a merge at its position.

``graph`` holds plain arrays: ``xyz`` (N x 3, um), ``segment`` (N, the segment id of a node, -1 for
a node that takes no part), ``degree`` (N), ``edges`` (E x 2, node indices) and ``fragment`` (N,
the fragment a node belongs to; a segment has one or more fragments).

N is the number of candidates the declared rule produces on a brain. By the capsule (the standard
of ``candidate/``):

* a split is reached when a kept candidate pairs two of the segments at its sides;
* a merge site is reached when a kept candidate is one of the nodes at which a cut removes the
  site's merge (``truth/merge_reach.csv``: within 12 um of path of a site that is a branch point,
  within 50 um along the unbranched path of any other site; ``candidate/merge_reach.py``).

Recall is the share of the capsule's errors that are reached, and the score of a rule is the mean
of the brains' scores. Both kinds are scored by all a rule returns at a price (``PRICE``): every
candidate a rule returns is kept, and a brain's score is the recall of them all less the price for
every 1% of the brain's nodes among them (``paid``; a split candidate is a pair, so for every pair
per 100 nodes). A rule chooses how many candidates it returns and their order is not scored. The
price is one value for all brains: the nodes lie as far apart on every brain, so a share of a
graph's nodes is the same share of its skeleton everywhere, whereas N is another share of each
brain's nodes.

* merge (the user, 2026-12-03 and 2026-12-06): 0.04; N is 0.42% to 1.74% of a graph's nodes.
  Merge was scored by the recall with N kept until 2026-12-02, by the mean of the recalls with
  0.25 N, 0.5 N, N and 2 N kept from then to 2026-12-03, and by all a rule returns less 0.05 for
  every N of them from then to 2026-12-06;
* split (the user's plan of 2026-12-07, made 2026-12-08): 0.02; N is 1.44 to 4.31 pairs for every
  100 nodes of a graph. Until then the evaluator kept the first N candidates of a brain and a
  brain's score was its recall with N kept (``split_trial01`` to ``split_trial05``).

A run's ``engine.json`` names the score its search had.

Precision is the share of the kept candidates the capsule could judge (merge: on segments it
evaluated; split: between two such segments) that are at one of its errors.

Beside the score a report says what recall and what score the list would have if it ended earlier,
which shows whether its tail is worth its price. A list read with N kept, as a reference line is,
has a report that says where the errors without a candidate stand in it: reached by a candidate
after the first N, or by none of the list. Both are read from the rows the evaluator has in any
case (``first_reach``, ``along_list``).

The report also says what each class of errors costs of the mean recall of the kept
candidates. The errors of a class are summed over the brains, but that recall
is the mean of the brains' recalls, so an error of a brain with few errors weighs more than an
error of a brain with many; a class's cost is the mean over the brains of its misses on a brain
divided by the brain's errors, and the costs of the classes add up to one minus that recall.
Inside a search a report sets a rule beside the rule it was made from, brain by brain: the errors
it newly reaches and those it no longer reaches, counted over the kept candidates, which a change
of the score does not show. For that the errors each rule reached are kept in a folder of the run
(``CANDIDATE_REACHED``, set by ``run_search.py``) under the hash of the rule's source; an
evaluation outside a search has no such folder and no such line.

The packs read are those of the capsule's own metric package (``results/visible``, ``results/hidden``)
unless the environment names another version's (``CANDIDATE_METRIC``, set by
``candidate/capsule_version.use``; ``of_metric``): the packs, and the reference lines scored against
them, then have that version's commit at the end of their names (2026-12-15).

A rule never sees what it is scored against. Each brain is run in a process of its own that loads
the graph, then closes itself in with the repository's sandbox (no other file readable, no
network, no child process; ``proofreader_evolve/harness/model_sandbox.py``) and only then executes
the rule's source. The truth tables are read by the calling process after the rules have finished.

Used in three ways: ``run(propose, kind)`` at the end of a solution of the search engine (the
four search brains, prints the score); the command line below (any brains); and as a library by
the other scripts of this folder. Run on a compute node, from the repository root:

    python candidate/discovery/rule_evaluator.py --kind split --rule candidate/discovery/rules/declared_split.py --brains search
"""
import argparse
import ctypes
import hashlib
import importlib.util
import json
import os
import resource
import shutil
import signal
import sys
import time
import traceback
from datetime import datetime
from itertools import combinations
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RESULTS = HERE / "results"
SANDBOX = REPO / "proofreader_evolve" / "harness" / "model_sandbox.py"

KINDS = ("merge", "split")
# The roles of the brains (the user, 2026-11-29): the search sees the first four, the next four
# choose among its rules, and the last one is the test, used once per run or set of runs.
SEARCH = ("754610", "754612", "754613", "802449")
CHOICE = ("789202", "794491", "794493", "841260")
TEST = ("794495",)
GROUPS = {"search": SEARCH, "choice": CHOICE, "test": TEST}

ROWS_PER_KEPT = 20          # rows of a rule that are read: this many times N (a kind of PRICE: read_limit)
TIMEOUT_S = 10800           # per brain (3600 until 2026-12-09: rules of split_trial12 passed it on 794491, five at a time)
SEARCH_TIMEOUT_S = 900      # per brain inside the search, where the brains are the four smaller ones
MEMORY_GB = 48              # per brain
LENGTH_BINS_UM = (0, 50, 100, 200, float("inf"))
SHARES = (0.25, 0.5, 1.0, 2.0, 4.0)    # of N: the numbers of candidates kept at which a report gives the recall, beside the whole list
# The kinds that are scored by all a rule returns, with the price of 1% of a brain's nodes: a brain's score is the
# recall of the whole list less this much for every 1% of the graph's nodes in it (merge: a rule chooses how many it
# returns, and their order is not scored). One value for all brains (the user, 2026-12-06). From 2026-12-03 to that
# day the price was 0.05 for every N candidates (merge_trial07 to 12), and N is another share of each brain's nodes,
# 0.42% to 1.74%; 0.04 is that price at the mean share of the four search brains (0.0408 for 1.2265%), rounded. Split
# has a price since 2026-12-08 (the user's plan of 2026-12-07), by the same derivation: N is 2.87 pairs for every 100
# nodes at the mean of the search brains, 0.05 / 2.87 = 0.017, rounded to 0.02 (one pair for every 100 nodes costs
# 0.02). A kind not named here is scored by the recall with N kept: split until that day (split_trial01 to 05), merge
# until 2026-12-02 (merge_trial02 and 03), and merge by the mean of its recalls with 0.25 N, 0.5 N, N and 2 N kept
# after that (merge_trial04 to 06); a run's engine.json names the score its search had (score_entry)
PRICE = {"merge": 0.04, "split": 0.02}
PER = "percent of nodes"    # what the price is for, as a record names it; a record with a price and no such entry is of the price for every N


def paid(kind, count, nodes):
    """What ``count`` candidates cost on a brain whose graph has ``nodes`` nodes (a kind of PRICE)."""
    return PRICE[kind] * 100.0 * count / nodes


def of_nodes(kind, count, nodes):
    """``count`` candidates beside the ``nodes`` of a brain's graph, as a report and a task text say it:
    a share of the nodes for merge, whose candidates are nodes, and a number for every 100 nodes for
    split, whose candidates are pairs."""
    share = 100.0 * count / nodes
    return f"{share:.2f} for every 100 nodes" if kind == "split" else f"{share:.2f}% of the nodes"


def read_limit(kind, meta):
    """The rows of a rule's output that are read on a brain (``meta``: its pack's ``truth/meta.json``).
    A kind of PRICE: as many as cost 1.0, which is what reaching every error earns, a quarter of the
    brain's nodes at 0.04 and half of them at 0.02. Any other kind: ROWS_PER_KEPT times N."""
    if kind in PRICE:
        return int(meta["graph"]["nodes"] / (100.0 * PRICE[kind]) + 1e-9)
    return ROWS_PER_KEPT * int(meta["declared_candidates"][kind])


def score_entry(kind):
    """How a record (a run's ``engine.json``, a summary) names the present score of a kind: the price
    and what it is for, or the shares of N at which the recall is read, which is N alone."""
    return {"score": {"price": PRICE[kind], "per": PER}} if kind in PRICE else {"score_shares": [1.0]}


def of_metric(name):
    """A name under ``results/`` that holds the truth of one version of the capsule's metric package
    (``visible``, ``hidden``, ``references``): the name itself for the capsule's own version, with
    ``_<commit>`` after it for another. The environment says which (``CANDIDATE_METRIC``, set by
    ``candidate/capsule_version.use`` from a script's ``--metric`` or from a run's record), so the
    processes a search starts read the same packs."""
    return name + os.environ.get("CANDIDATE_METRIC", "")


def brain_folder(brain, visible=None):
    """Where a brain's arrays and truth tables are. The search brains are in the folder the search
    engine may read; every other brain is outside it."""
    if brain in SEARCH:
        return Path(visible or os.environ.get("CANDIDATE_VISIBLE") or RESULTS / of_metric("visible")) / brain
    return RESULTS / of_metric("hidden") / brain


def load_graph(folder):
    arrays = {name: np.load(Path(folder) / "graph" / f"{name}.npy") for name in ("xyz", "segment", "degree", "edges", "fragment")}
    return SimpleNamespace(xyz=arrays["xyz"].astype(np.float64), segment=arrays["segment"].astype(np.int64),
                           degree=arrays["degree"].astype(np.int64), edges=arrays["edges"].astype(np.int64),
                           fragment=arrays["fragment"].astype(np.int64))


def load_truth(folder, kind):
    """What a brain's candidates are scored against: the capsule's errors of the kind, the segments
    the capsule evaluated, and the number of candidates that is kept; for merge also ``reach``, the
    pairs ``(site, node)`` of the nodes that reach each site (``site``: a row of ``errors``)."""
    truth = Path(folder) / "truth"
    meta = json.loads((truth / "meta.json").read_text())
    evaluated = np.array(sorted(int(line) for line in (truth / "evaluated_segments.txt").read_text().split()), dtype=np.int64)
    reach = None
    if kind == "merge":
        errors = pd.read_csv(truth / "merge_sites.csv", dtype={"neuron": str})
        if not (truth / "merge_reach.csv").exists():
            version = meta["metric"][:7] if "metric" in meta else "old"    # as --metric takes it; a pack without the entry is the capsule's own
            raise FileNotFoundError(f"{truth / 'merge_reach.csv'} is missing: candidate/merge_reach.py for the brain, then "
                                    f"candidate/discovery/build_packs.py --brain {Path(folder).name} --merge-truth, "
                                    f"both with --metric {version}")
        pairs = pd.read_csv(truth / "merge_reach.csv", usecols=["site", "node_id"])
        reach = (pairs["site"].to_numpy(dtype=np.int64), pairs["node_id"].to_numpy(dtype=np.int64))
    else:
        errors = pd.read_csv(truth / "split_places.csv", dtype={"neuron": str, "segments": str})
    return SimpleNamespace(errors=errors, evaluated=evaluated, kept=int(meta["declared_candidates"][kind]), meta=meta, reach=reach)


# ----------------------------------------------------------------------------- one brain, one process
def _sandbox():
    spec = importlib.util.spec_from_file_location("model_sandbox", SANDBOX)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _checked(found, kind, nodes, limit):
    array = np.asarray(found)
    if array.dtype.kind not in "iu":
        raise TypeError(f"propose() must return an integer array of node indices, not {array.dtype}")
    shape = (array.shape[0], 2) if kind == "split" else (array.shape[0],)
    if array.ndim != len(shape) or array.shape != shape:
        raise ValueError(f"propose() must return an array of shape {'(M, 2)' if kind == 'split' else '(M,)'}, not {array.shape}")
    if array.size and (array.min() < 0 or array.max() >= nodes):
        raise ValueError("propose() returned a node index outside the graph")
    return array[:limit].astype(np.int64)


def _child(source, folder, kind, out, limit, timeout_s, memory_gb, sandbox):
    """In the forked process: load the graph, close the process in, run the rule, save its candidates."""
    log = open(out / "log.txt", "w", buffering=1)
    os.dup2(log.fileno(), 1)
    os.dup2(log.fileno(), 2)
    sys.stdout = sys.stderr = log
    code = 1
    try:
        ctypes.CDLL(None).prctl(1, signal.SIGKILL)       # PR_SET_PDEATHSIG: do not outlive the evaluating process
        signal.signal(signal.SIGINT, signal.SIG_DFL)
        signal.alarm(int(timeout_s) + 30)                # and not the time limit, whatever happens to the parent
        graph = load_graph(folder)
        resource.setrlimit(resource.RLIMIT_AS, (int(memory_gb * 2 ** 30),) * 2)
        sandbox.isolate([], [str(out)])
        namespace = {"__name__": "candidate_rule"}
        exec(compile(source, "rule.py", "exec"), namespace)
        if not callable(namespace.get("propose")):
            raise NameError("the rule defines no function propose(graph)")
        started = time.time()
        found = namespace["propose"](graph)
        np.save(out / "candidates.npy", _checked(found, kind, len(graph.xyz), limit))
        (out / "seconds.txt").write_text(f"{time.time() - started:.1f}")
        code = 0
    except BaseException:
        (out / "error.txt").write_text(traceback.format_exc())
    finally:
        log.flush()
        os._exit(code)


def run_rule(source, kind, folders, work, timeout_s=TIMEOUT_S, memory_gb=MEMORY_GB):
    """Run a rule's source on every brain of ``folders`` side by side, each in its own closed
    process. Returns ``{brain: folder with candidates.npy, or with error.txt}``."""
    sandbox = _sandbox()
    limits = {brain: read_limit(kind, json.loads((Path(folder) / "truth" / "meta.json").read_text())) for brain, folder in folders.items()}
    running = {}
    for brain, folder in folders.items():
        out = Path(work) / brain
        out.mkdir(parents=True, exist_ok=True)
        for name in ("candidates.npy", "error.txt", "seconds.txt"):
            (out / name).unlink(missing_ok=True)
        sys.stdout.flush()
        sys.stderr.flush()
        pid = os.fork()
        if pid == 0:
            _child(source, folder, kind, out, limits[brain], timeout_s, memory_gb, sandbox)
        running[pid] = (brain, out)
    deadline, done = time.time() + timeout_s, {}
    try:
        while running:
            for pid in list(running):
                finished, status = os.waitpid(pid, os.WNOHANG)
                if not finished:
                    continue
                brain, out = running.pop(pid)
                if not (out / "candidates.npy").exists() and not (out / "error.txt").exists():
                    reason = f"signal {os.WTERMSIG(status)}" if os.WIFSIGNALED(status) else f"exit code {os.WEXITSTATUS(status)}"
                    (out / "error.txt").write_text(f"the rule's process ended with {reason} and left no result "
                                                   f"(a memory limit of {memory_gb} GB applies)\n")
                done[brain] = out
            if running and time.time() > deadline:
                for pid, (brain, out) in list(running.items()):
                    os.kill(pid, signal.SIGKILL)
                    os.waitpid(pid, 0)
                    (out / "error.txt").write_text(f"TimeoutError: the rule did not finish on brain {brain} within {timeout_s} s\n")
                    done[brain] = out
                running = {}
            elif running:
                time.sleep(0.5)
    finally:                                             # interrupted from outside: leave no rule running
        for pid in running:
            os.kill(pid, signal.SIGKILL)
            os.waitpid(pid, 0)
    return done


# ----------------------------------------------------------------------------- scoring
def kept_candidates(kind, raw, segment, kept):
    """The candidates that count: in the rule's order, each node (merge) or pair of segments (split)
    once, cut at ``kept``. Merge: node indices. Split: pairs ``(lower segment, higher segment)``."""
    raw = np.asarray(raw, dtype=np.int64)
    if kind == "merge":
        nodes = raw[segment[raw] > 0]
        _, first = np.unique(nodes, return_index=True)
        return nodes[np.sort(first)][:kept]
    a, b = segment[raw[:, 0]], segment[raw[:, 1]]
    valid = (a > 0) & (b > 0) & (a != b)
    pairs = np.stack([np.minimum(a, b)[valid], np.maximum(a, b)[valid]], axis=1)
    _, first = np.unique(pairs, axis=0, return_index=True)
    return pairs[np.sort(first)][:kept]


def score_split(pairs, truth):
    """``(counts, reached)``: a split is reached when a kept pair pairs two of the segments at its sides."""
    kept = set(map(tuple, pairs.tolist()))
    reached, used = np.zeros(len(truth.errors), dtype=bool), set()
    for index, segments in enumerate(truth.errors["segments"].fillna("")):
        for pair in combinations(sorted(int(segment) for segment in segments.split(";") if segment), 2):
            if pair in kept:
                reached[index] = True
                used.add(pair)
    between = np.isin(pairs[:, 0], truth.evaluated) & np.isin(pairs[:, 1], truth.evaluated) if len(pairs) else np.zeros(0, dtype=bool)
    return {"errors": len(reached), "reached": int(reached.sum()), "kept": len(pairs),
            "kept_evaluated": int(between.sum()), "at_error": len(used)}, reached


def score_merge(nodes, truth, segment):
    """``(counts, reached)``: a site is reached when a kept node is one of the nodes that reach it."""
    site, node = truth.reach
    reached = np.zeros(len(truth.errors), dtype=bool)
    reached[site[np.isin(node, nodes)]] = True
    return {"errors": len(reached), "reached": int(reached.sum()), "kept": len(nodes),
            "kept_evaluated": int(np.isin(segment[nodes], truth.evaluated).sum()),
            "at_error": int(np.isin(nodes, node).sum())}, reached


def score(kind, raw, folder, truth=None, arrays=None, whole=False):
    """Score a brain's raw candidates: the first N of them, or all of them (``whole``). ``arrays`` may
    hold the brain's ``segment``."""
    truth = truth or load_truth(folder, kind)
    arrays = arrays or {}
    segment = arrays["segment"] if "segment" in arrays else np.load(Path(folder) / "graph" / "segment.npy")
    kept = kept_candidates(kind, raw, segment, None if whole else truth.kept)
    if kind == "split":
        counts, reached = score_split(kept, truth)
    else:
        counts, reached = score_merge(kept, truth, segment)
    counts["recall"] = counts["reached"] / counts["errors"] if counts["errors"] else float("nan")
    counts["precision"] = counts["at_error"] / counts["kept_evaluated"] if counts["kept_evaluated"] else float("nan")
    counts["returned"] = int(len(raw))
    return counts, reached, kept


def first_reach(kind, raw, folder, truth=None, arrays=None):
    """How many candidates of a rule's output must be kept before each error is reached.

    ``(rank, size)``: ``rank[i]`` is the place, counted from 1, of the first candidate that reaches
    error ``i`` (``inf`` when none of the output does), and ``size`` is the number of candidates the
    output holds. Candidates are counted as ``kept_candidates`` counts them, without the cut, so the
    errors with a rank of at most N are those ``score`` calls reached."""
    truth = truth or load_truth(folder, kind)
    arrays = arrays or {}
    segment = arrays["segment"] if "segment" in arrays else np.load(Path(folder) / "graph" / "segment.npy")
    kept = kept_candidates(kind, raw, segment, None)
    rank = np.full(len(truth.errors), np.inf)
    if not len(kept) or not len(rank):
        return rank, len(kept)
    if kind == "split":
        sides = [(index, *pair) for index, names in enumerate(truth.errors["segments"].fillna(""))
                 for pair in combinations(sorted(int(name) for name in names.split(";") if name), 2)]
        if sides:
            sides = pd.DataFrame(sides, columns=["error", "low", "high"])
            places = pd.DataFrame({"low": kept[:, 0], "high": kept[:, 1], "rank": np.arange(1, len(kept) + 1)})
            first = sides.merge(places, on=["low", "high"]).groupby("error")["rank"].min()
            rank[first.index.to_numpy()] = first.to_numpy()
        return rank, len(kept)
    site, node = truth.reach
    order = np.argsort(kept, kind="stable")                  # the kept nodes are distinct
    ordered = kept[order]
    where = np.minimum(np.searchsorted(ordered, node), len(kept) - 1)
    found = ordered[where] == node
    np.minimum.at(rank, site[found], order[where[found]] + 1.0)
    return rank, len(kept)


def along_list(kind, raw, folder, truth, reached, arrays=None, whole=False):
    """Where a brain's errors stand in a rule's list, for the report. ``(numbers, listed)``:
    ``numbers`` holds ``limit``, the number N, ``listed``, the candidates the list holds, ``nodes``,
    the nodes of the brain's graph, which a price is counted in, and
    ``recall_at``, the recall with SHARES of N kept and with the whole list (``"all"``);
    ``listed[i]`` says whether any candidate of the list reaches error ``i``. ``reached`` is what
    ``score`` reached with N kept or, ``whole``, with all of the list; the places of ``first_reach``
    must give the same errors."""
    rank, size = first_reach(kind, raw, folder, truth, arrays)
    if not np.array_equal(np.isfinite(rank) if whole else rank <= truth.kept, reached):
        raise RuntimeError(f"brain {Path(folder).name}: first_reach and score do not reach the same errors with "
                           f"{'all' if whole else 'N'} candidates kept")

    def share_reached(hit):
        return float(hit.mean()) if len(hit) else float("nan")
    recall = {f"{share:g}": share_reached(rank <= np.floor(share * truth.kept + 1e-9)) for share in SHARES}
    recall["all"] = share_reached(np.isfinite(rank))
    return {"limit": int(truth.kept), "listed": int(size), "nodes": int(truth.meta["graph"]["nodes"]), "recall_at": recall}, np.isfinite(rank)


def brain_score(kind, places, at_n=False):
    """A brain's score from where its errors stand in a rule's list (``places``: the numbers of
    ``along_list``). A kind of PRICE: the recall of the whole list less the price of its candidates
    (``paid``); with ``at_n``, of its first N, as a reference line is read. Any other kind: the
    recall with N kept."""
    if kind not in PRICE:
        return float(places["recall_at"]["1"])
    if at_n:
        return float(places["recall_at"]["1"] - paid(kind, min(places["listed"], places["limit"]), places["nodes"]))
    return float(places["recall_at"]["all"] - paid(kind, places["listed"], places["nodes"]))


def ended_at(kind, places):
    """For a kind of PRICE: a brain's score if its list had ended after each of SHARES of N, and as it
    is (``"all"``), keyed as ``recall_at``. A list shorter than a share counts with all of it."""
    listed, limit = places["listed"], places["limit"]
    return {key: float(recall - paid(kind, listed if key == "all" else min(float(key) * limit, listed), places["nodes"]))
            for key, recall in places["recall_at"].items()}


def by_brain(rows):
    """A rule that is scored by all it returns, brain by brain and then the mean of the brains: the
    recall and the score. ``rows`` is ``{brain: {"recall", "score"}}`` (``stored_rows``). The declared
    rule's line in the task text."""
    brains = "; ".join(f"brain {brain} recall {row['recall']:.4f}, score {row['score']:.4f}" for brain, row in rows.items())
    return (f"{brains}; mean of the brains recall {np.mean([row['recall'] for row in rows.values()]):.4f}, "
            f"score {np.mean([row['score'] for row in rows.values()]):.4f}")


def of_present_graph(brain, path):
    """Stops unless the candidates stored at ``path`` are of the graph the brain's pack holds now. A
    stored list names nodes by their numbers in the graph, a cache that is built again numbers them
    anew (841260 on 2026-12-15), and a list does not say which graph it is of: so one written before
    the cache file the pack was built from (``cache`` of its ``truth/meta.json``) is refused. Such a
    list cannot be read any more; its rule has to be run on the brain again."""
    cache = json.loads((brain_folder(brain) / "truth" / "meta.json").read_text())["cache"]
    written = datetime.fromtimestamp(Path(path).stat().st_mtime).astimezone()
    if written < datetime.fromisoformat(cache["modified"]):
        sys.exit(f"brain {brain}: {path} was written on {written.isoformat(timespec='seconds')}, before the cache file the "
                 f"brain's pack is built from ({cache['modified']}). Its nodes are numbered in an earlier graph of the brain, so "
                 "it cannot be read against the present pack: the rule has to be run on the brain again")


def stored_list(brain, path):
    """The candidates stored at ``path`` for a brain, once they are known to be of its present graph
    (``of_present_graph``). Every script that reads a stored list reads it through this."""
    of_present_graph(brain, path)
    return np.load(path)


def stored_rows(kind, brains, candidates, at_n=False):
    """``{brain: {"score", "recall"}}`` of candidates that are stored: no rule is run.
    ``candidates(brain)`` is the file of a brain's candidates. They are scored as ``evaluate`` scores
    a rule: all of them for a kind of PRICE, and their first N for any other kind or with ``at_n``.
    The first N of a list depend on its order, so a reference line is read from the list its file
    returned (``reference_lines.line_score``)."""
    whole = kind in PRICE and not at_n
    rows = {}
    for brain in brains:
        folder = brain_folder(brain)
        truth, arrays = load_truth(folder, kind), {"segment": np.load(folder / "graph" / "segment.npy")}
        raw = stored_list(brain, candidates(brain))
        counts, reached, _ = score(kind, raw, folder, truth, arrays, whole)
        places = along_list(kind, raw, folder, truth, reached, arrays, whole)[0]
        rows[brain] = {"score": brain_score(kind, places, at_n), "recall": counts["recall"]}
    return rows


def stored_score(kind, brains, candidates, at_n=False):
    """``(score, mean recall of the kept candidates)`` on brains of candidates that are stored (``stored_rows``)."""
    rows = list(stored_rows(kind, brains, candidates, at_n).values())
    return float(np.mean([row["score"] for row in rows])), float(np.mean([row["recall"] for row in rows]))


def missed_by_class(kind, truth, reached):
    """The errors that stay without a candidate, counted by what they are (``{class: (missed, all)}``)."""
    errors = truth.errors
    if kind == "merge":
        return {"merge sites": (int((~reached).sum()), len(errors))}
    classes = {"edges between two fragments": (errors["kind"] == "edge").to_numpy()}
    stretch, length = (errors["kind"] == "stretch").to_numpy(), errors["length_um"].to_numpy(dtype=float)
    for low, high in zip(LENGTH_BINS_UM[:-1], LENGTH_BINS_UM[1:]):
        name = f"unlabeled stretches {low:g}-{high:g} um" if np.isfinite(high) else f"unlabeled stretches over {low:g} um"
        above = length >= low if low == 0 else length > low          # a stretch of one unlabeled node has length 0
        classes[name] = stretch & above & (length <= high)
    return {name: (int((mask & ~reached).sum()), int(mask.sum())) for name, mask in classes.items()}


def _key(source):
    """A rule's name in a store of reached errors: the hash of its source without the white space at
    its ends (ShinkaEvolve hands a program on to its child without the last newline)."""
    return hashlib.sha256(source.strip().encode()).hexdigest()


def _reference(store, made_from):
    """What a rule is set beside: the rule it was made from when its source is given, otherwise the
    best-scoring rule of the store. ``(words, score, {brain: reached})``, or None when the store
    does not hold it."""
    if made_from is not None:
        path, words = store / f"{_key(made_from)}.npz", "the program this one was made from"
    elif (store / "best.json").exists():
        path, words = store / f"{json.loads((store / 'best.json').read_text())['key']}.npz", "the best solution so far"
    else:
        return None
    if not path.exists():
        return None
    with np.load(path) as kept:
        return words, float(kept["score"]), {name[len("brain_"):]: kept[name] for name in kept.files if name.startswith("brain_")}


def _remember(store, source, score, masks):
    """Keep the errors a rule reached on each brain, and note the rule as the best of the store when
    no rule before it scored as high."""
    key = _key(source)
    np.savez_compressed(store / f"{key}.part.npz", score=np.float64(score), **{f"brain_{brain}": mask for brain, mask in masks.items()})
    os.replace(store / f"{key}.part.npz", store / f"{key}.npz")
    best = json.loads((store / "best.json").read_text()) if (store / "best.json").exists() else None
    if best is None or score > best["score"]:
        (store / "best.json.part").write_text(json.dumps({"key": key, "score": score}))
        os.replace(store / "best.json.part", store / "best.json")


def compared(store, source, made_from, score, masks):
    """Set a rule beside the rule it comes from and keep what it reached for the rules after it.
    ``{"words", "score", "brains": {brain: [newly reached, no longer reached]}}``, or None when the
    store holds nothing to set it beside. The store serves the report alone: whatever goes wrong with
    it is said on the error stream and the evaluation goes on without the comparison."""
    try:
        store = Path(store)
        store.mkdir(parents=True, exist_ok=True)
        found, against = _reference(store, made_from), None
        if found and set(found[2]) == set(masks) and all(len(found[2][brain]) == len(masks[brain]) for brain in masks):
            words, other_score, other = found
            against = {"words": words, "score": other_score,
                       "brains": {brain: [int((masks[brain] & ~other[brain]).sum()), int((other[brain] & ~masks[brain]).sum())]
                                  for brain in masks}}
        _remember(store, source, score, masks)
        return against
    except Exception:
        print(f"the store of reached errors could not be used:\n{traceback.format_exc()[-600:]}", file=sys.stderr, flush=True)
        return None


def evaluate(source, kind, brains, work, visible=None, timeout_s=TIMEOUT_S, memory_gb=MEMORY_GB, store=None, made_from=None,
             at_n=False):
    """Run a rule's source on brains and score it. Returns ``{"score", "whole": every candidate the
    rule returns is kept, "recall": the mean recall of the brains with the kept candidates, "brains":
    {brain: counts or {"error"}}, "missed": {class: [missed, all]}, "unlisted": {class: missed by
    the whole list}, "along": {share of N or "all": mean recall of the brains}, "ended": {the same
    keys: the mean score of the brains if the list ended there; None unless ``whole``}, "cost":
    {class: what its misses cost of ``recall``}, "cost_unlisted": {class: the part of that cost the
    whole list misses}, "against"}``. The score is the mean of the brains' scores
    (``brain_score``). It is None when the rule failed on a brain, and so are ``recall``,
    ``along``, ``ended`` and the costs; ``missed`` and ``unlisted`` then count the brains it ran on.

    A kind of PRICE is scored by all a rule returns: its counts, its recall and what it misses are
    those of the whole list. ``at_n`` keeps the first N of such a list instead and prices no more
    than them: a reference line is N candidates by its definition.

    ``store`` is a folder that keeps what the rules of a search reached. With it the rule is set
    beside the rule of ``made_from`` (a source; without one, beside the best-scoring rule of the
    store) and is kept there itself: ``against`` is what ``compared`` returns. Without a store, or
    when the rule failed on a brain, ``against`` is None and nothing is kept."""
    whole = kind in PRICE and not at_n
    folders = {brain: brain_folder(brain, visible) for brain in brains}
    done = run_rule(source, kind, folders, work, timeout_s, memory_gb)
    report, missed, unlisted, masks, cost, cost_unlisted = {}, {}, {}, {}, {}, {}
    for brain, out in done.items():
        if not (out / "candidates.npy").exists():
            log = (out / "log.txt").read_text()[-600:] if (out / "log.txt").exists() else ""
            report[brain] = {"error": (out / "error.txt").read_text()[-1500:], "log": log}
            continue
        truth = load_truth(folders[brain], kind)
        raw = np.load(out / "candidates.npy")
        arrays = {"segment": np.load(folders[brain] / "graph" / "segment.npy")}
        counts, reached, _ = score(kind, raw, folders[brain], truth, arrays, whole)
        places, listed = along_list(kind, raw, folders[brain], truth, reached, arrays, whole)
        counts.update(places)
        counts["score"] = brain_score(kind, places, at_n)
        if whole:
            counts["score_at"] = ended_at(kind, places)
        counts["seconds"] = float((out / "seconds.txt").read_text())
        counts["declared_recall"] = truth.meta["declared_recall"][kind]
        report[brain] = counts
        masks[brain] = reached
        weight = 1.0 / (len(reached) * len(brains)) if len(reached) else 0.0     # what one error of this brain is worth of the score
        for name, (lost, total) in missed_by_class(kind, truth, reached).items():
            before = missed.get(name, (0, 0))
            missed[name] = (before[0] + lost, before[1] + total)
            cost[name] = cost.get(name, 0.0) + lost * weight
        for name, (lost, _) in missed_by_class(kind, truth, listed).items():
            unlisted[name] = unlisted.get(name, 0) + lost
            cost_unlisted[name] = cost_unlisted.get(name, 0.0) + lost * weight
    failed = [brain for brain in brains if "error" in report[brain]]
    recall = None if failed else float(np.mean([report[brain]["recall"] for brain in brains]))
    mean = None if failed else float(np.mean([report[brain]["score"] for brain in brains]))
    keys = (*(f"{share:g}" for share in SHARES), "all")
    along = None if failed else {key: float(np.mean([report[brain]["recall_at"][key] for brain in brains])) for key in keys}
    ended = None if failed or not whole else {key: float(np.mean([report[brain]["score_at"][key] for brain in brains]))
                                              for key in keys}
    if failed:
        cost = cost_unlisted = None
    elif abs(sum(cost.values()) - (1.0 - recall)) > 1e-9:
        raise RuntimeError("the costs of the classes do not add up to one minus the recall of the kept candidates: "
                           "an error is in no class or in two")
    masks = {brain: masks[brain] for brain in brains if brain in masks}      # in the order asked for, not the order the brains ended in
    against = compared(store, source, made_from, mean, masks) if store and not failed else None
    return {"kind": kind, "score": mean, "whole": whole, "recall": recall, "brains": {brain: report[brain] for brain in brains},
            "missed": missed, "unlisted": unlisted, "along": along, "ended": ended, "cost": cost, "cost_unlisted": cost_unlisted,
            "against": against}


def report_text(result):
    """The report of an evaluation in a few lines; the search engine reads the end of a solution's output."""
    kind, lines = result["kind"], []
    whole = bool(result.get("whole"))                    # scored by all the rule returns: nothing is cut, and the length is priced
    at_n = kind not in PRICE                             # the score is the recall with N kept
    with_n = "" if at_n or whole else " with N kept"     # said where a kind scored by all a rule returns is read at N (a reference line)
    name = "capsule splits" if kind == "split" else "capsule merge sites"
    for brain, row in result["brains"].items():
        if "error" in row:
            lines.append(f"brain {brain}: FAILED\n{row['error'].strip()}")
        elif whole:
            lines.append(f"brain {brain}: {row['kept']:,} candidates returned, {row['kept'] / row['limit']:.2f} N, "
                         f"{of_nodes(kind, row['kept'], row['nodes'])}; "
                         f"{row['reached']:,} of {row['errors']:,} {name} reached, recall {row['recall']:.4f} "
                         f"(declared rule {row['declared_recall']:.4f}); score {row['score']:.4f} "
                         f"(declared rule {row['declared_recall'] - paid(kind, row['limit'], row['nodes']):.4f}); "
                         f"precision {row['precision']:.4f}; {row['seconds']:.0f} s")
        else:
            lines.append(f"brain {brain}{',' if with_n else ''}{with_n}: {row['reached']:,} of {row['errors']:,} {name} reached, "
                         f"recall {row['recall']:.4f} (declared rule {row['declared_recall']:.4f}); {row['kept']:,} candidates kept "
                         f"of {row['returned']:,} returned; precision {row['precision']:.4f}; {row['seconds']:.0f} s")
    against = result.get("against")
    if against:
        lines.append(f"against {against['words']} (score {against['score']:.6f}), errors newly reached / no longer reached{with_n}: "
                     + "; ".join(f"brain {brain} {won:,} / {lost:,}" for brain, (won, lost) in against["brains"].items()))
    if result["missed"] and whole:                       # all of the list is kept: an error without a candidate is in none of it
        cost = result.get("cost")
        lines.append("still without a candidate, all brains" + (", with what each class costs of the mean recall" if cost else "") + ": "
                     + "; ".join(f"{name} {lost:,} of {total:,}" + (f", {cost[name]:.4f}" if cost else "")
                                 for name, (lost, total) in result["missed"].items()))
    elif result["missed"]:
        unlisted, cost = result["unlisted"], result.get("cost")
        parts = [f"{name} {lost:,} of {total:,} ({lost - unlisted[name]:,} / {unlisted[name]:,})" + (f", {cost[name]:.4f}" if cost else "")
                 for name, (lost, total) in result["missed"].items()]
        if cost:                                         # the costs add up to one minus the recall with N kept
            beyond = sum(result["cost_unlisted"].values())
            parts.append(f"all classes {sum(cost.values()):.4f} ({sum(cost.values()) - beyond:.4f} / {beyond:.4f})")
        of = "the score" if at_n else "the mean recall with N kept"
        lines.append("still without a candidate, all brains" + (f", with what each class costs of {of}" if cost else "")
                     + " (of these: in the list after the first N / not in the list): " + "; ".join(parts))
    if result["along"]:
        along = result["along"]
        sizes = [row["listed"] / row["limit"] for row in result["brains"].values()]
        length = f"{min(sizes):.2f} N" if max(sizes) - min(sizes) < 0.005 else f"{min(sizes):.2f} to {max(sizes):.2f} N"
        if whole:                                        # what the list would reach and score if it ended earlier, then what it does
            ended = result["ended"]
            cuts = "; ".join(("N" if share == 1 else f"{share:g} N") + f" {along[format(share, 'g')]:.4f} / "
                             f"{ended[format(share, 'g')]:.4f}" for share in SHARES)
            lines.append(f"if the list ended earlier, mean of the brains, recall / score: {cuts}; "
                         f"the whole list {along['all']:.4f} / {ended['all']:.4f} ({length})")
            share = float(np.mean([100 * row["listed"] / row["nodes"] for row in result["brains"].values()]))
            returned = f"{share:.2f} pairs returned for every 100 nodes" if kind == "split" else f"{share:.2f}% of the nodes returned"
            lines.append(f"score: mean recall {result['recall']:.4f} less {PRICE[kind]:g} x {returned} "
                         f"(mean of the brains) = {result['score']:.4f}")
        else:
            cuts = "; ".join(("N" if share == 1 else f"{share:g} N") + f" {along[format(share, 'g')]:.4f}" for share in SHARES)
            lines.append(f"recall with another number of candidates kept, mean of the brains: {cuts}; "
                         f"the whole list {along['all']:.4f} ({length})")
    return "\n".join(lines)


def run(propose, kind="split"):
    """The last call of a solution of the search engine: evaluate the file that defines ``propose``
    on the search brains and print the report and the score. The file is read again and run in
    closed processes, so nothing the solution computed outside ``propose`` and its helpers reaches
    the rule. Inside a search (``CANDIDATE_REACHED``) the report sets the solution beside the
    best-scoring solution before it."""
    source = Path(propose.__code__.co_filename).read_text()
    work = Path("working") / f"evaluation_{os.getpid()}"
    # this engine does not say which solution one was made from; it improves its best solution, so that is the reference
    result = evaluate(source, kind, SEARCH, work, timeout_s=SEARCH_TIMEOUT_S, store=os.environ.get("CANDIDATE_REACHED"))
    shutil.rmtree(work, ignore_errors=True)          # the candidates of every solution would fill the workspace
    print(report_text(result), flush=True)
    if result["score"] is None:
        raise RuntimeError("the rule failed on at least one brain; see the report above")
    print(f"SEARCH_SCORE: {result['score']:.6f}", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--kind", required=True, choices=KINDS)
    parser.add_argument("--rule", required=True, type=Path)
    parser.add_argument("--brains", nargs="+", default=["search"], help="search, choice, test, or brain ids")
    parser.add_argument("--work", type=Path, default=None, help="default results/work/<rule name>")
    parser.add_argument("--json", type=Path, default=None, help="write the result here")
    options = parser.parse_args()
    brains = [brain for name in options.brains for brain in GROUPS.get(name, (name,))]
    work = options.work or RESULTS / "work" / f"{options.rule.stem}_{options.kind}"
    result = evaluate(options.rule.read_text(), options.kind, brains, work)
    print(report_text(result))
    print("SCORE: " + ("failed" if result["score"] is None else f"{result['score']:.6f}"))
    if options.json:
        options.json.write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
