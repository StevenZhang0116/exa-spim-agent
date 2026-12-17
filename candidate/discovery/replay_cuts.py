"""Cut the cache graph at the declared merge candidate nearest to a capsule merge site, and write
the graphs for the capsule: does the capsule still find the merge?

Until 2026-12-01 the score of a merge rule counted a site as reached when a kept node of the
site's segment lay within 20 um of it. The capsule itself counts a merge where a part of a fragment
runs more than 10 um from the neuron and ends in a tip more than 100 um from it, the fragment
having followed the neuron for 50 um (``MergeCountMetric`` of ``segmentation_skeleton_metrics``),
so a cut beside the site may remove the merge as well. Two graphs per search brain measure it, each
cut as ``evaluation/cut_merge_sites.py`` cuts (``remove``, 12 um):

* ``at_site``: every site with a declared candidate of its segment within 20 um, cut at the nearest;
* ``near``: every other site that has a declared candidate of its segment within 150 um, cut at
  the nearest one.

``replay_cuts_brain.sh`` then runs the capsule on both, and ``--summarize`` writes
``results/replay_cuts/summary.csv`` and ``summary.md``: by the distance of the cut from the site,
how many merges the capsule no longer finds, and the same cuts by what the score says of them now
(``candidate/merge_reach.py``, the criterion that was made from this measurement). No rule is run
and no label is read. Search brains only.

With ``--run <run>`` the cuts are made at nodes of that run's chosen merge rule instead, taken
from its stored list on the brain (``results/runs/<run>/rescored/``): every site the list reaches
by the score is cut once, at the node of the list that reaches it from farthest along the path,
on one of two graphs:

* ``won``: the sites the declared rule's candidates do not reach by the score;
* ``kept``: the sites they reach too.

This asks of a found rule what the measurement above asked of the declared rule: is a merge gone
after a cut at a node that the score counts as reaching it. Everything of such a replay is
written under ``results/replay_cuts/<run>/``.

``--metric`` (``candidate/capsule_version.py``) names the version of the capsule's metric package:
``old``, the capsule's own, with the files named above, or ``new``, which it is without the option
since 2026-12-16. For ``new`` its merge sites of the unedited graph and its pack of the brain are
read, the shell script judges the cut graphs with that version, and everything is written under
``results/replay_cuts_<commit>/``. With ``--run`` the version must be the one the run was searched
with.

Run on a compute node in panda, from the repository root (normally through the shell script):

    python -u candidate/discovery/replay_cuts.py --brain 754613 --metric old
    python candidate/discovery/replay_cuts.py --summarize --metric old
    python -u candidate/discovery/replay_cuts.py --brain 754613 --run <merge run> --metric old
    python candidate/discovery/replay_cuts.py --summarize --run <merge run> --metric old
    python -u candidate/discovery/replay_cuts.py --brain 754613
"""
import argparse
import heapq
import json
import sys
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for folder in (REPO, REPO / "evaluation", HERE.parent, HERE):
    sys.path.insert(0, str(folder))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from compare_capsule_runs import load, match_sites, site_positions  # noqa: E402
from cut_merge_sites import ARBORIST_RADIUS_UM, apply_cuts, removal  # noqa: E402
from export_cache_fragments import cache_record, load_cache, read_segments, write_fragments  # noqa: E402
from plot_merge_policy_cuts import totals  # noqa: E402

OUT = evaluator.RESULTS / "replay_cuts"
CHOSEN = capsule_version.version(capsule_version.OWN)          # the version of the metric package; main() sets it and OUT
GRAPHS = {"at_site": "the sites with a declared candidate within 20 um, cut at the nearest",
          "near": "the other sites, cut at the nearest declared candidate of their segment"}
RUN_GRAPHS = {"won": "the sites the declared rule does not reach by the score, cut at a node of the run's rule",
              "kept": "the sites the declared rule reaches too, cut at a node of the run's rule"}      # with --run
EUCLIDEAN_UM = 20.0         # the radius of the score until 2026-12-01; it divides the sites between at_site and near
NEAR_UM = 150.0             # how far from a site a declared candidate is still cut
PATH_LIMIT_UM = 1000.0      # the path from a site to its cut is followed this far along the fragment
ON_NEURON_UM = 10.0         # the capsule's distance within which a fragment node is on the neuron
SAME_PLACE_UM = 20.0        # a site of the cut graph within this distance, one to one: the merge is still found
MOVED_UM = 60.0             # another site of the segment within this distance: still found, at another node
BINS = ((0.0, 20.0), (20.0, 50.0), (50.0, 100.0), (100.0, NEAR_UM))
PATH_BINS = ((0.0, 12.0), (12.0, 25.0), (25.0, 50.0))      # with --run: um of path from a site on a path to its cut
STATES = ("gone", "found at another node", "still found")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", choices=evaluator.SEARCH)
    parser.add_argument("--summarize", action="store_true", help="write summary.csv and summary.md from the capsule runs")
    parser.add_argument("--run", help="cut at nodes of this run's chosen merge rule (its stored list on the search brains) in "
                                      "place of the declared candidates; written under <run>/ in the version's folder "
                                      "(results/replay_cuts/ for old)")
    capsule_version.add_option(parser)
    options = parser.parse_args()
    if options.summarize == bool(options.brain):
        parser.error("either --summarize or --brain")
    if options.run and not (evaluator.RESULTS / "runs" / options.run / "summary.json").exists():
        parser.error(f"no summary.json of a run {options.run}")
    return options


def path_um(graph, xyz, start, goal, limit):
    """Length of the shortest path between two nodes along the graph; inf on another fragment or beyond ``limit``."""
    best, heap = {start: 0.0}, [(0.0, start)]
    while heap:
        length, node = heapq.heappop(heap)
        if node == goal:
            return length
        if length > best[node]:
            continue
        for other in graph.adj[node]:
            further = length + float(np.linalg.norm(xyz[node] - xyz[other]))
            if further <= limit and further < best.get(other, np.inf):
                best[other] = further
                heapq.heappush(heap, (further, other))
    return np.inf


def rule_cuts(run, brain, folder, truth, segment):
    """The cuts of ``--run`` on a brain: ``(cuts, own, declared)``. ``cuts``: ``{site: (node, um of
    path)}``, for every site the stored list of the run's chosen rule reaches by the score the node
    of the list that reaches it from farthest along the path, the hardest cut the score counts.
    ``own``: the node of each site in the table of reach. ``declared``: whether the declared rule's
    candidates reach each site by the score."""
    summary = json.loads((evaluator.RESULTS / "runs" / run / "summary.json").read_text())
    if summary["kind"] != "merge":
        sys.exit(f"{run} is not a merge run")
    raw = evaluator.stored_list(brain, evaluator.RESULTS / "runs" / run / "rescored" / f"step_{summary['chosen_step']}" / brain / "candidates.npy")
    arrays = {"segment": segment}
    reached, listed = evaluator.score("merge", raw, folder, truth, arrays, whole=True)[1:]
    reach = pd.read_csv(folder / "truth" / "merge_reach.csv", usecols=["site", "node_id", "path_um"])
    at_site = reach[reach["path_um"] == 0.0]
    own = dict(zip(at_site["site"].tolist(), at_site["node_id"].tolist()))
    if len(at_site) != len(truth.errors) or len(own) != len(truth.errors):
        sys.exit(f"{brain}: the table of reach does not hold one node of each site")
    reach = reach[np.isin(reach["node_id"].to_numpy(), listed)]
    farthest = reach.loc[reach.groupby("site")["path_um"].idxmax()]
    cuts = {int(site): (int(node), float(length)) for site, node, length in farthest.itertuples(index=False)}
    if sorted(cuts) != np.flatnonzero(reached).tolist():
        sys.exit(f"{brain}: the sites with a node of {run} in reach are not the sites the score counts for it")
    declared = evaluator.score("merge", np.load(folder / "truth" / "declared_merge.npy"), folder, truth, arrays)[1]
    return cuts, own, declared


def build(options):
    brain, folder = options.brain, evaluator.brain_folder(options.brain)
    truth = evaluator.load_truth(folder, "merge")
    source = Path(truth.meta["source"])
    cache, payload = load_cache(brain, 100)
    if truth.meta["cache"]["bytes"] != cache.stat().st_size:
        sys.exit(f"{cache} is not the file the arrays of {folder} were written from")
    graph = payload["fragments_graph"]
    component_of = np.asarray(graph.node_component_id, dtype=np.int64)
    if not np.array_equal(np.load(folder / "graph" / "fragment.npy"), component_of):
        sys.exit(f"the nodes of {folder} are not those of the cache graph")
    xyz = np.asarray(graph.node_xyz, dtype=float)
    segment, degree = np.load(folder / "graph" / "segment.npy"), np.load(folder / "graph" / "degree.npy")
    kept = evaluator.kept_candidates("merge", np.load(folder / "truth" / "declared_merge.npy"), segment, truth.kept)
    stored = pd.read_csv(capsule_version.capsule_of(source / "unedited", CHOSEN) / "original/original_merge_sites.csv")
    position = truth.errors[["x_um", "y_um", "z_um"]].to_numpy(dtype=float)
    if len(stored) != len(position) or not np.allclose(site_positions(stored), position, atol=1e-6):
        sys.exit(f"{brain}: the capsule's sites of the unedited graph are not the sites of {folder}")
    added = stored[next(name for name in stored.columns if name.startswith("Added Cable Length"))].to_numpy(dtype=float)
    families = pd.read_csv(source / "merge_candidates.csv.gz", usecols=["node_id", "candidate_family"])
    family = dict(zip(families["node_id"].tolist(), families["candidate_family"].tolist()))
    rule = None                                                 # with --run: the cuts are at nodes of the run's rule
    if options.run:
        rule, own, declared = rule_cuts(options.run, brain, folder, truth, segment)

    # The site's neuron in the cache's ground truth: how far the cut's node lies from it. (The capsule
    # measures to the neuron's nodes that carry the fragment's label; this is every node of the neuron.)
    gt = payload["gt_graph"]
    gt_xyz, gt_component = np.asarray(gt.node_xyz, dtype=float), np.asarray(gt.node_component_id)
    present = np.zeros(len(gt_xyz), dtype=bool)
    present[list(gt.nodes)] = True
    named, trees = {}, {}
    for component in np.unique(gt_component[present]).tolist():
        named.setdefault(str(gt.component_id_to_swc_id[component]).removesuffix(".swc"), []).append(component)

    def to_neuron(name, point):
        if name not in named:
            return np.nan
        if name not in trees:
            trees[name] = cKDTree(gt_xyz[present & np.isin(gt_component, named[name])])
        return float(trees[name].query(point)[0])

    order = np.argsort(segment, kind="stable")
    ordered, kept_segment = segment[order], segment[kept]
    rows = []
    for index, site in enumerate(truth.errors.itertuples()):
        low, high = np.searchsorted(ordered, [site.segment_id, site.segment_id + 1])
        nodes = order[low:high]
        at = int(nodes[np.linalg.norm(xyz[nodes] - position[index], axis=1).argmin()])
        row = {"brain": brain, "site": index, "neuron": site.neuron, "segment_id": int(site.segment_id),
               "x_um": site.x_um, "y_um": site.y_um, "z_um": site.z_um, "added_um": float(added[index]),
               "site_node": at, "site_degree": int(degree[at]), "fragment": int(component_of[at]),
               "reached": False, "graph": "", "cut_node": -1}      # reached: a declared candidate within 20 um
        mine = kept[kept_segment == site.segment_id]
        cut = along = None
        if len(mine):
            distance = np.linalg.norm(xyz[mine] - position[index], axis=1)
            row["reached"] = float(distance.min()) <= EUCLIDEAN_UM
            if rule is None and distance.min() <= NEAR_UM:
                cut, gap, name = int(mine[distance.argmin()]), float(distance.min()), "at_site" if row["reached"] else "near"
        if rule is not None:
            if own[index] != at:
                sys.exit(f"{brain}, site {index}: its node here is not its node in the table of reach")
            if index in rule:
                (cut, along), name = rule[index], "kept" if declared[index] else "won"
                gap = float(np.linalg.norm(xyz[cut] - position[index]))
        if cut is not None:
            row.update({"graph": name, "cut_node": cut, "cut_family": family.get(cut, ""),
                        "cut_degree": int(degree[cut]), "cut_um": gap,
                        "cut_path_um": path_um(graph, xyz, at, cut, PATH_LIMIT_UM) if along is None else along,
                        "cut_to_neuron_um": to_neuron(site.neuron, xyz[cut]),
                        "site_to_neuron_um": to_neuron(site.neuron, xyz[at])})
        rows.append(row)
    table = pd.DataFrame(rows)
    if rule is None:
        print(f"{brain}: {len(table)} capsule merge sites, {int(table['reached'].sum())} with a declared candidate within "
              f"{EUCLIDEAN_UM:g} um; cut at the nearest declared "
              f"candidate: {int((table['graph'] == 'at_site').sum())} of those, {int((table['graph'] == 'near').sum())} other "
              f"sites with one within {NEAR_UM:g} um; {int((table['graph'] == '').sum())} sites not cut; "
              f"{int(table['neuron'].map(lambda name: name not in named).sum())} sites of a neuron the cache does not name", flush=True)
    else:
        print(f"{brain}: {len(table)} capsule merge sites; cut at a node of the rule of {options.run}: "
              f"{int((table['graph'] == 'won').sum())} sites the declared rule does not reach by the score, "
              f"{int((table['graph'] == 'kept').sum())} it reaches too; {int((table['graph'] == '').sum())} sites not cut; "
              f"{int(table['neuron'].map(lambda name: name not in named).sum())} sites of a neuron the cache does not name", flush=True)

    wanted = read_segments(source / "capsule_segments/segments_under_gt.txt")
    whole = (graph.number_of_nodes(), graph.number_of_edges())
    table["cuts_on_fragment"] = 0
    for name in GRAPHS:
        chosen = table["graph"] == name
        nodes = sorted(set(table.loc[chosen, "cut_node"].tolist()))
        on_fragment = pd.Series(component_of[nodes]).value_counts()
        table.loc[chosen, "cuts_on_fragment"] = table.loc[chosen, "fragment"].map(on_fragment).fillna(0).astype(int)
        doomed = set()
        for node in nodes:
            doomed |= removal(graph, xyz, node, ARBORIST_RADIUS_UM)
        taken = [(a, b, dict(graph.adj[a][b])) for a in doomed for b in graph.adj[a]]
        _, edit = apply_cuts(graph, [{"node_id": node, "degree": int(degree[node])} for node in nodes], "remove", ARBORIST_RADIUS_UM)
        target = OUT / brain / name / "fragments.zip"
        record = {**cache_record(brain, cache, payload), "graph": name, "sites_cut": int(chosen.sum()), "cuts": len(nodes),
                  "edit": edit, **write_fragments(graph, wanted, target)}
        target.with_suffix(".json").write_text(json.dumps(record, indent=2))
        nx.Graph.add_edges_from(graph, taken)                   # the graph as it was, for the next one
        if (graph.number_of_nodes(), graph.number_of_edges()) != whole:
            sys.exit(f"{brain}, {name}: the graph was not restored after the cuts")
        print(f"{brain}, {name}: {int(chosen.sum())} sites, {len(nodes)} cuts, {edit['nodes_removed']} nodes removed, "
              f"{record['components_written']:,} fragments written", flush=True)
    table.to_csv(OUT / brain / "sites.csv", index=False)


def judged(brain):
    """One row per site and cut graph of a brain: what the capsule says of the site on that graph,
    with what the score says: whether the cut's node reaches the site (``counted``) and whether the
    declared rule's candidates reach it (``reached_by_the_score``)."""
    folder = evaluator.brain_folder(brain)
    truth = evaluator.load_truth(folder, "merge")
    source = Path(truth.meta["source"])
    reach = set(zip(truth.reach[0].tolist(), truth.reach[1].tolist()))
    by_the_score = evaluator.score("merge", np.load(folder / "truth" / "declared_merge.npy"), folder, truth)[1]
    sites = pd.read_csv(OUT / brain / "sites.csv", dtype={"brain": str}, keep_default_na=False, na_values=[""])
    sites["graph"] = sites["graph"].fillna("")
    sites["counted"] = [(site, int(node)) in reach for site, node in zip(sites["site"], sites["cut_node"])]
    sites["reached_by_the_score"] = by_the_score
    base_results, base_sites = load(capsule_version.capsule_of(source / "unedited", CHOSEN))
    before = site_positions(base_sites)
    if len(before) != len(sites) or not np.allclose(before, sites[["x_um", "y_um", "z_um"]].to_numpy(dtype=float), atol=1e-6):
        sys.exit(f"{brain}: sites.csv does not hold the capsule's sites of the unedited graph")
    rows, effects = [], []
    for name in GRAPHS:
        directory = OUT / brain / name
        if not (directory / "capsule/original/original_results.csv").exists():
            continue
        results, after_sites = load(directory / "capsule")
        if sorted(results.index) != sorted(base_results.index):
            sys.exit(f"{brain}, {name}: the capsule did not evaluate the neurons of the unedited graph")
        after = site_positions(after_sites)
        same = dict(match_sites(before, after, SAME_PLACE_UM))
        free = sorted(set(range(len(after))) - set(same.values()))
        free_segment = after_sites["Segment_ID"].to_numpy(dtype=np.int64)[free] if free else np.zeros(0, dtype=np.int64)
        moved_to = set()
        for index, site in enumerate(sites.itertuples()):
            state = "still found"
            if index not in same:
                near = [free[k] for k in np.flatnonzero(free_segment == site.segment_id)
                        if np.linalg.norm(after[free[k]] - before[index]) <= MOVED_UM]
                moved_to.update(near)
                state = "found at another node" if near else "gone"
            rows.append({**site._asdict(), "judged_on": name, "cut_here": site.graph == name, "state": state})
        effects.append({"brain": brain, "judged_on": name, **{f"{key}_before": value for key, value in totals(base_results).items()},
                        **totals(results), "sites_before": len(before), "sites_after": len(after),
                        "sites_new": len(set(free) - moved_to), **json.loads((directory / "fragments.json").read_text())["edit"],
                        "cuts": json.loads((directory / "fragments.json").read_text())["cuts"]})
    return rows, effects


def summarize(run=None):
    rows, effects = [], []
    for brain in evaluator.SEARCH:
        if (OUT / brain / "sites.csv").exists():
            one, effect = judged(brain)
            rows += one
            effects += effect
    if not rows:
        sys.exit(f"no capsule run under {OUT}")
    table, effects = pd.DataFrame(rows).drop(columns="Index"), pd.DataFrame(effects)
    table.to_csv(OUT / "summary.csv", index=False)
    text = markdown_run(table, effects, run) if run else markdown(table, effects)
    (OUT / "summary.md").write_text(text)
    print(text)


def counted(part):
    return " | ".join(f"{int((part['state'] == state).sum())}" for state in STATES)


def version_words():
    """A sentence for the summary of a replay judged by another version of the metric package than the capsule's own."""
    if CHOSEN["name"] == capsule_version.OWN:
        return ""
    return (f" The merge sites are those of {capsule_version.PACKAGE} at {CHOSEN['commit'][:7]} and the cut graphs were "
            "judged by the capsule with that version.")


def graph_tables(table, effects):
    """The lines of two tables that every replay has: the sites a graph was not cut for, and what
    the cuts of each graph did to a brain."""
    text = ["", "## The sites that were not cut on a graph", "",
            "| Graph | Sites not cut there | " + " | ".join(STATES) + " |", "|---|---:|---:|---:|---:|"]
    for name in GRAPHS:
        part = table[(table["judged_on"] == name) & ~table["cut_here"]]
        if len(part):
            text.append(f"| {name} | {len(part)} | {counted(part)} |")
    text += ["", "## Per brain", "",
             "| Graph | Brain | Cuts | Merges before | after | Sites of the cut graph at no earlier site | Splits before | after "
             "| % merged edges before | after | Edge accuracy before | after |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for row in effects.sort_values(["judged_on", "brain"]).itertuples():
        text.append(f"| {row.judged_on} | {row.brain} | {row.cuts} | {row.merges_before} | {row.merges} | {row.sites_new} "
                    f"| {row.splits_before:,} | {row.splits:,} | {row.merged_edges_pct_before:.2f} | {row.merged_edges_pct:.2f} "
                    f"| {row.edge_accuracy_before:.2f} | {row.edge_accuracy:.2f} |")
    return text


def markdown_run(table, effects, run):
    """The summary of a replay at the nodes of a run's rule (``--run``)."""
    cut = table[table["cut_here"]]
    if not cut["counted"].all() or (cut["reached_by_the_score"] != (cut["judged_on"] == "kept")).any():
        sys.exit(f"{run}: a cut is not at a node that reaches its site by the score, or it stands on the wrong graph")
    brains = ", ".join(dict.fromkeys(table["brain"]))
    sites = table[table["judged_on"] == next(iter(GRAPHS))]
    path, neuron, on_a_path = cut["cut_path_um"].astype(float), cut["cut_to_neuron_um"].astype(float), cut["site_degree"] < 3
    text = [f"# Capsule merge sites after a cut at a node of the rule of {run}", "",
            f"Brains: {brains}. Every site that the stored list of the run's chosen rule reaches by the score "
            "(`candidate/merge_reach.py`) is cut once, at the node of the list that reaches it from farthest along the path: on "
            "`won` the sites the declared rule's candidates do not reach by the score, on `kept` those they reach too. A cut "
            f"removes the nodes within {ARBORIST_RADIUS_UM:g} um of path around its node (`remove`). A site is `still found` when "
            f"the capsule finds a site within {SAME_PLACE_UM:g} um on the cut graph (one to one), `found at another node` when it "
            f"finds another site of the segment within {MOVED_UM:g} um, and `gone` otherwise. `on the neuron`: the cut's node lies "
            f"within {ON_NEURON_UM:g} um of the site's neuron in the cache's ground truth." + version_words(), "",
            f"Of the {len(sites)} sites the rule's list reaches {len(cut)} by the score and the declared rule's candidates "
            f"{int(sites['reached_by_the_score'].sum())}.", "",
            "| Graph | Sites | Sites cut | " + " | ".join(STATES) + " |", "|---|---|---:|---:|---:|---:|"]
    for name in GRAPHS:
        mine = cut["judged_on"] == name
        groups = [("all", mine), ("at a branch point", mine & ~on_a_path)]
        groups += [(f"on a path, cut {low:g} to {high:g} um along it", mine & on_a_path & (path <= high) & ((path > low) if low else True))
                   for low, high in PATH_BINS]
        groups += [("on a path, cut on the neuron", mine & on_a_path & (neuron <= ON_NEURON_UM)),
                   ("on a path, cut off the neuron", mine & on_a_path & (neuron > ON_NEURON_UM))]
        text += [f"| {name} | {words} | {int(chosen.sum())} | {counted(cut[chosen])} |" for words, chosen in groups if chosen.any()]
    text += graph_tables(table, effects)
    left = cut[cut["state"] != "gone"].sort_values(["judged_on", "brain", "site"])
    if len(left):
        text += ["", "## The cut sites whose merge is not gone", "",
                 "| Graph | Brain | Site | Site's node | Cut along the path, um | Cut's node from the neuron, um | Cut at "
                 "| Cuts on the fragment | Merge |", "|---|---|---:|---|---:|---:|---|---:|---|"]
        for row in left.itertuples():
            family = row.cut_family if isinstance(row.cut_family, str) else "no declared candidate"
            text.append(f"| {row.judged_on} | {row.brain} | {row.site} | degree {int(row.site_degree)} | {float(row.cut_path_um):.0f} "
                        f"| {float(row.cut_to_neuron_um):.0f} | {family} (degree {int(row.cut_degree)}) "
                        f"| {int(row.cuts_on_fragment)} | {row.state} |")
    return "\n".join(text) + "\n"


def markdown(table, effects):
    brains = ", ".join(dict.fromkeys(table["brain"]))
    text = ["# Capsule merge sites after a cut at the nearest declared candidate", "",
            f"Brains: {brains}. A cut removes the nodes within {ARBORIST_RADIUS_UM:g} um of path around a declared candidate "
            f"(`remove`). A site is `still found` when the capsule finds a site within {SAME_PLACE_UM:g} um on the cut graph (one to "
            f"one), `found at another node` when it finds another site of the segment within {MOVED_UM:g} um, and `gone` otherwise."
            + version_words(),
            "", "## By the distance of the cut from the site", "",
            "| Graph | Cut from the site, um | Sites cut | " + " | ".join(STATES) + " |", "|---|---|---:|---:|---:|---:|"]
    cut = table[table["cut_here"]]
    for name in GRAPHS:
        part = cut[cut["judged_on"] == name]
        for low, high in BINS:
            inside = part[(part["cut_um"] > low) & (part["cut_um"] <= high)] if low else part[part["cut_um"] <= high]
            if len(inside):
                text.append(f"| {name} | {low:g} to {high:g} | {len(inside)} | {counted(inside)} |")
    sites = table[table["judged_on"] == next(iter(GRAPHS))]
    text += ["", "## The same cuts by what the score says of them", "",
             "The score counts a site as reached by a node that is one of those `candidate/merge_reach.py` lists for it: within "
             "12 um of path of a site that is a branch point, within 50 um along the unbranched path of any other site. Until "
             f"2026-12-01 it counted a node of the site's segment within {EUCLIDEAN_UM:g} um (the first table's first row "
             "against its other rows).", "",
             "| The cut's node | Sites cut | " + " | ".join(STATES) + " |", "|---|---:|---:|---:|---:|"]
    for words, chosen in (("reaches the site by the score", cut["counted"]), ("does not", ~cut["counted"])):
        text.append(f"| {words} | {int(chosen.sum())} | {counted(cut[chosen])} |")
    text += ["", f"Of the {len(sites)} sites the declared rule's candidates reach {int(sites['reached_by_the_score'].sum())} by the "
             f"score; {int(sites['reached'].sum())} have a declared candidate within {EUCLIDEAN_UM:g} um."]
    near = cut[cut["judged_on"] == "near"]
    if len(near):
        text += ["", "## The sites cut on `near`: by the path along the fragment and by where the cut lies", "",
                 f"`on the neuron`: the cut's node lies within {ON_NEURON_UM:g} um of the site's neuron in the cache's ground truth.",
                 "", "| Cut | Sites cut | " + " | ".join(STATES) + " |", "|---|---:|---:|---:|---:|"]
        path = near["cut_path_um"].astype(float)
        for words, chosen in (("path up to 50 um", path <= 50), ("path 50 to 100 um", (path > 50) & (path <= 100)),
                              ("path 100 to 200 um", (path > 100) & (path <= 200)),
                              ("path longer, or on another fragment of the segment", path > 200),
                              ("on the neuron", near["cut_to_neuron_um"] <= ON_NEURON_UM),
                              ("off the neuron", near["cut_to_neuron_um"] > ON_NEURON_UM),
                              ("at a branching node", near["cut_degree"] >= 3), ("at a shaft node", near["cut_degree"] == 2)):
            if chosen.any():
                text.append(f"| {words} | {int(chosen.sum())} | {counted(near[chosen])} |")
    text += graph_tables(table, effects)
    if len(near):
        text += ["", "## The sites cut on `near`, one by one", "",
                 "| Brain | Site | Cable the merge adds, um | Cut from the site, um | along the fragment, um | Cut's node from the neuron, um "
                 "| Cut at | Cuts on the fragment | Merge |", "|---|---:|---:|---:|---:|---:|---|---:|---|"]
        for row in near.sort_values(["cut_um"]).itertuples():
            along = f"{row.cut_path_um:.0f}" if np.isfinite(float(row.cut_path_um)) else "other fragment or far"
            text.append(f"| {row.brain} | {row.site} | {row.added_um:,.0f} | {row.cut_um:.0f} | {along} | {row.cut_to_neuron_um:.0f} "
                        f"| {row.cut_family} (degree {int(row.cut_degree)}) | {int(row.cuts_on_fragment)} | {row.state} |")
    return "\n".join(text) + "\n"


def main():
    global OUT, GRAPHS, CHOSEN
    options = parse_args()
    CHOSEN = capsule_version.use(options.metric)    # the version's packs, its sites of the unedited graph, a folder of its own
    OUT = evaluator.RESULTS / ("replay_cuts" + CHOSEN["packs"])
    if options.run:                                 # the same steps at a rule's nodes, in a folder of the run
        if capsule_version.use_of_runs([evaluator.RESULTS / "runs" / options.run])["commit"] != CHOSEN["commit"]:
            sys.exit(f"{options.run} was not searched on packs of --metric {CHOSEN['name']}: give the run's version")
        OUT, GRAPHS = OUT / options.run, RUN_GRAPHS
    if options.summarize:
        summarize(options.run)
    else:
        build(options)


if __name__ == "__main__":
    main()
