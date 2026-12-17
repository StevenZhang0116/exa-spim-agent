"""Write a brain's fragment graph as plain arrays, with what its candidates are scored against.

A candidate rule reads a graph of 2 to 31 million nodes. The cache holds it as a pickled graph
object that takes one to several minutes to load, so every brain is written once as arrays that
load in seconds:

* ``<brain>/graph/``: ``xyz.npy``, ``segment.npy``, ``degree.npy`` (the three arrays the declared
  rules read, ``candidate_rules.node_arrays``), ``edges.npy`` and ``fragment.npy``;
* ``<brain>/truth/``: ``merge_sites.csv`` and ``split_places.csv`` (what the capsule counts on the
  unedited cache graph), ``merge_reach.csv`` (per merge site the nodes at which a cut removes it,
  ``candidate/merge_reach.py``), ``evaluated_segments.txt`` (the segments the capsule evaluated),
  ``declared_merge.npy`` and ``declared_split.npy`` (the candidates of the declared rules, as
  ``enumerate_candidates.py`` stored them) and ``meta.json`` (how many candidates the declared
  rule produces, N: the number a split rule's candidates are cut at and the unit the length of a
  merge rule's list is reported in; the nodes of the graph, by whose share a merge rule's list
  is priced; what the declared rule reaches, and what the folder was made from).

Everything is read from the brain's cache and from its folder of ``candidate/results/`` (steps 1,
2 and 4 of ``candidate/README.md``); nothing is enumerated or evaluated again. The search brains
go to ``results/visible/``, every other brain to ``results/hidden/`` (``rule_evaluator.py``).

The stored candidates are scored here with the evaluator's own functions and, for a brain of
``candidate/results/summary.csv``, the numbers must be those of that table: this is the check
that the evaluator counts as ``candidate/`` does.

``--merge-truth`` brings only the merge truth of an existing pack up to date (the table of the
nodes that reach each site, and what the declared rule reaches by it): the graph arrays, the
split truth and the pack's date stay as they are, so what was measured for split keeps its packs.
The cache is not loaded for it.

``--metric`` (``candidate/capsule_version.py``) names the version of the capsule's metric package
whose runs the truth is read from: ``old``, the capsule's own, or ``new``, which it is without the
option since 2026-12-16. ``meta.json`` records its commit
(``metric``; a pack made before 2026-12-15 has no such entry and is of the capsule's own version).
A pack of another version is written beside the evaluator's packs, to ``results/visible_<commit>/``
or ``results/hidden_<commit>/``, and replaces none of them; its counts must be those of that
version's ``candidate/results/summary_<commit>.csv``.

Run on a compute node in panda, from the repository root:

    python -u candidate/discovery/build_packs.py --brain 802449 --metric old
    python -u candidate/discovery/build_packs.py --brain 802449 --metric old --merge-truth
    python -u candidate/discovery/build_packs.py --brain 802449
"""
import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "evaluation"))
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import candidate_rules as rules  # noqa: E402
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from compare_capsule_runs import load, site_positions  # noqa: E402
from export_cache_fragments import load_cache, read_segments, segment_of  # noqa: E402

# the evaluator's count, and the column of candidate/results/summary.csv (of the version: summary_<commit>.csv) it must equal
SAME_AS = {"merge": {"errors": "merge_capsule_sites", "reached": "merge_sites_with_a_candidate",
                     "kept": "merge_candidates", "kept_evaluated": "merge_candidates_on_evaluated_segments",
                     "at_error": "merge_candidates_at_a_capsule_site"},
           "split": {"errors": "split_places", "reached": "split_places_with_a_candidate",
                     "kept": "split_candidates", "kept_evaluated": "split_candidates_between_evaluated_segments",
                     "at_error": "split_candidates_at_a_capsule_split"}}


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", required=True)
    parser.add_argument("--mcl", type=int, default=100)
    parser.add_argument("--source", type=Path, default=None, help="default candidate/results/<brain>")
    parser.add_argument("--merge-truth", action="store_true",
                        help="bring only the merge truth of an existing pack up to date (no cache is loaded)")
    capsule_version.add_option(parser)
    return parser.parse_args()


def pack_folder(brain, chosen):
    """Where a brain's pack of a version is: the evaluator's folder for the capsule's own version, a
    folder beside it for another (``visible_<commit>``, ``hidden_<commit>``)."""
    return evaluator.RESULTS / (("visible" if brain in evaluator.SEARCH else "hidden") + chosen["packs"]) / brain


def write_graph(payload, out):
    graph = payload["fragments_graph"]
    xyz, segment, degree = rules.node_arrays(graph)
    edges = np.array(list(graph.edges()), dtype=np.int64).reshape(-1, 2)
    if not (np.bincount(edges.ravel(), minlength=len(xyz)) == degree).all():
        sys.exit("the degrees of the graph are not those of its edge list")
    stored = np.asarray(graph.node_xyz)
    if not (stored.astype(np.float64) == xyz).all():
        sys.exit("node_xyz does not convert to the array the declared rules read")
    out.mkdir(parents=True, exist_ok=True)
    np.save(out / "xyz.npy", stored)                             # in its own precision; read back as float64
    np.save(out / "segment.npy", segment)
    np.save(out / "degree.npy", degree.astype(np.int16))
    np.save(out / "edges.npy", edges.astype(np.int32))
    np.save(out / "fragment.npy", np.asarray(graph.node_component_id, dtype=np.int64))
    return {"nodes": int(len(xyz)), "edges": int(len(edges)), "xyz_dtype": str(stored.dtype),
            "fragments": int(len(graph.component_id_to_swc_id))}


def write_merge_reach(source, out, chosen):
    """Copy the table of the nodes that reach each merge site, checked to be of the capsule's sites
    in their order and of the version's commit; returns the record it was written with."""
    tables = source / chosen["tables"]                   # the brain's folder, or the version's folder inside it
    if not (tables / "merge_reach.csv").exists():
        sys.exit(f"{tables / 'merge_reach.csv'} is missing: python -u candidate/merge_reach.py --brain <brain> "
                 f"--metric {chosen['name']}")
    written = json.loads((tables / "merge_reach.json").read_text())
    if capsule_version.of_record(written) != chosen["commit"]:
        sys.exit(f"{tables / 'merge_reach.csv'} is not of the sites of --metric {chosen['name']}")
    _, sites = load(capsule_version.capsule_of(source / "unedited", chosen))
    reach = pd.read_csv(tables / "merge_reach.csv")
    named = reach.drop_duplicates("site").set_index("site")["merge_id"].reindex(range(len(sites)))
    if named.tolist() != sites["Merge_ID"].tolist():
        sys.exit(f"{tables / 'merge_reach.csv'} is not of the capsule's sites of the unedited graph")
    reach[["site", "node_id", "path_um"]].to_csv(out / "merge_reach.csv", index=False)
    return written


def write_truth(source, out, chosen):
    out.mkdir(parents=True, exist_ok=True)
    capsule = capsule_version.capsule_of(source / "unedited", chosen)
    _, sites = load(capsule)
    position = site_positions(sites)
    pd.DataFrame({"neuron": sites["GroundTruth_ID"].astype(str), "segment_id": sites["Segment_ID"].astype(np.int64),
                  "x_um": position[:, 0], "y_um": position[:, 1], "z_um": position[:, 2]}).to_csv(out / "merge_sites.csv", index=False)
    places = pd.read_csv(capsule / "split_places.csv", dtype={"neuron": str, "sides": str})
    places["segments"] = [";".join(sorted({segment_of(side) for side in sides.split(";") if side}, key=int))
                          for sides in places["sides"].fillna("")]
    places.drop(columns="sides").to_csv(out / "split_places.csv", index=False)
    # The segments the capsule evaluated: those of this version's run on the unedited graph. The segments-only run
    # (step 2 of candidate/) is of the capsule's own version, whose two runs must name the same segments. A run of
    # another version is made later, and the bucket's ground truth may have changed since: a list that lost
    # segments is said and kept (794495 on 2026-12-15: a tracing had lost nodes, 2 of 22,424 segments gone); one
    # that names further segments was made with other neurons than the graph was (841260 that day: 100 neurons
    # in the bucket, 13 when its graph was written; run the capsule with --gt-names) and stops.
    evaluated, first = read_segments(capsule / "segments_under_gt.txt"), read_segments(source / "capsule_segments/segments_under_gt.txt")
    if evaluated != first:
        if chosen["name"] == capsule_version.OWN or not evaluated <= first:
            sys.exit("the capsule did not evaluate the same segments in its two runs")
        print(f"--metric {chosen['name']}: {len(evaluated):,} of the {len(first):,} segments of the segments-only run are "
              "evaluated; the pack holds those", flush=True)
    (out / "evaluated_segments.txt").write_text("\n".join(sorted(evaluated, key=int)) + "\n")
    merge = pd.read_csv(source / "merge_candidates.csv.gz", usecols=["node_id"])["node_id"].to_numpy(dtype=np.int64)
    split = pd.read_csv(source / "split_candidates.csv.gz", usecols=["node_id_a", "node_id_b"]).to_numpy(dtype=np.int64)
    np.save(out / "declared_merge.npy", merge)
    np.save(out / "declared_split.npy", split)
    return {"merge": merge, "split": split}


def scored(kind, declared, folder, record, brain, meta, chosen):
    """Score the stored candidates of a kind with the evaluator, stop unless the counts are those of
    ``candidate/`` for the brain by the version's capsule runs, and put them into ``meta``."""
    table = REPO / "candidate" / "results" / f"{chosen['summary']}.csv"
    summary = pd.read_csv(table, dtype={"brain": str}).set_index("brain") if table.exists() else pd.DataFrame()
    counts, _, _ = evaluator.score(kind, declared, folder)
    if record[kind]["candidates"] != counts["kept"]:
        sys.exit(f"{kind}: {counts['kept']} stored candidates count, candidates.json has {record[kind]['candidates']}")
    if brain in summary.index:
        for name, column in SAME_AS[kind].items():
            if int(summary.loc[brain, column]) != counts[name]:
                sys.exit(f"{kind} {name}: the evaluator counts {counts[name]}, candidate/results/{table.name} has "
                         f"{int(summary.loc[brain, column])} ({column})")
    meta["declared_recall"][kind], meta["declared"][kind] = counts["recall"], counts
    print(f"{kind}: {counts['kept']:,} declared candidates, {counts['reached']:,} of {counts['errors']:,} errors reached "
          f"({counts['recall']:.4f}), precision {counts['precision']:.4f}"
          + (f"; equal to candidate/results/{table.name}" if brain in summary.index else ""), flush=True)


def reach_record(written):
    return {**{key: written[key] for key in ("on_a_path_um", "at_a_branch_um", "sites_at_a_branch", "sites_on_a_path", "date")},
            "copied": datetime.now().astimezone().isoformat(timespec="seconds")}


def merge_truth(options, source, folder, chosen):
    """The merge truth of an existing pack, made again: the nodes that reach each site, and what the
    declared rule reaches by them. Nothing else of the pack is written."""
    meta_path = folder / "truth" / "meta.json"
    meta, record = json.loads(meta_path.read_text()), json.loads((source / "candidates.json").read_text())
    if meta["cache"]["bytes"] != record["cache"]["bytes"] or Path(meta["source"]).resolve() != source.resolve():
        sys.exit(f"{folder} was not written from {source} and its cache")
    if capsule_version.of_record(meta) != chosen["commit"]:
        sys.exit(f"{folder} holds the truth of another version of the metric package than --metric {chosen['name']}")
    written = write_merge_reach(source, folder / "truth", chosen)
    if written["cache"]["bytes"] != meta["cache"]["bytes"]:
        sys.exit(f"{source / chosen['tables'] / 'merge_reach.csv'} is not of the pack's cache")
    scored("merge", np.load(folder / "truth" / "declared_merge.npy"), folder, record, options.brain, meta, chosen)
    meta["merge_reach"], meta["metric"] = reach_record(written), chosen["commit"]
    meta_path.write_text(json.dumps(meta, indent=2))
    print(f"the merge truth of {folder} is up to date", flush=True)


def main():
    options = parse_args()
    chosen = capsule_version.version(options.metric)
    source = options.source or REPO / "candidate" / "results" / options.brain
    folder = pack_folder(options.brain, chosen)
    if options.merge_truth:
        return merge_truth(options, source, folder, chosen)
    started = time.time()
    cache, payload = load_cache(options.brain, options.mcl)
    record = json.loads((source / "candidates.json").read_text())
    if record["cache"]["bytes"] != cache.stat().st_size:
        sys.exit(f"{source / 'candidates.json'} was not computed from the present cache file")
    graph = write_graph(payload, folder / "graph")
    declared = write_truth(source, folder / "truth", chosen)
    written = write_merge_reach(source, folder / "truth", chosen)
    meta = {"brain": options.brain, "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "source": str(source), "metric": chosen["commit"],       # the version of the capsule's metric package the truth is of
            "cache": record["cache"], "graph": graph,
            "rules": {kind: record["rules"][kind]["config_id"] for kind in evaluator.KINDS},
            "declared_candidates": {kind: int(len(declared[kind])) for kind in evaluator.KINDS},
            "declared_recall": {}, "declared": {}, "merge_reach": reach_record(written)}
    (folder / "truth" / "meta.json").write_text(json.dumps(meta, indent=2))       # the scoring below reads the number kept
    for kind in evaluator.KINDS:
        scored(kind, declared[kind], folder, record, options.brain, meta, chosen)
    meta["seconds"] = round(time.time() - started)
    (folder / "truth" / "meta.json").write_text(json.dumps(meta, indent=2))
    print(f"written to {folder} in {meta['seconds']} s", flush=True)


if __name__ == "__main__":
    main()
