"""What a fragment does at a merge site of the capsule, measured against its neuron's whole tracing.

The capsule (``MergeCountMetric``) measures a fragment against the nodes of a neuron's tracing that
carry the fragment's label: a part of the fragment over 10 um from them, runs of under 50 um of
cable along them counted as away, that holds a tip over 100 um from them is a merge. Here the same
rule is applied with the neuron's whole tracing in place of those nodes (the distance to the
tracing's polyline), which tells the sites at which the fragment leaves the neuron from those at
which only the labels along the tracing change. A site's kind:

  stays         the fragment has no such part, and at most 50 um of its cable lies over 10 um from
                the tracing
  strays_other  no such part, more of its cable than that over 10 um away, and at least half of
                that cable within 10 um of another neuron's tracing
  strays_none   the same, with less than half of that cable beside another tracing
  leaves_other  such a part begins within 50 um of path of the site, and at least half of its
                nodes lie within 10 um of another neuron's tracing
  leaves_none   the same, with fewer of its nodes beside another tracing
  elsewhere     the fragment has such a part, farther from the site than that

``--metric`` names the version of the capsule's metric package (``candidate/capsule_version.py``;
``new``, ``4d3b20a``, when it is absent, as for the folder's other scripts since 2026-12-16): the
packs, the capsule's record of the sites and the rule are that version's. The sentences above are
the rule at ``478aede``, the capsule's own version (``--metric old``), which the figure of
2026-12-10 was of. At ``4d3b20a`` (``_partition_nodes`` and ``find_merge_junctions`` of
``MergeCountMetric``) a node within 5 um of the tracing is along it, a gap under 5 um of cable
between two such nodes is bridged, a run along the tracing whose longest path is under 50 um counts
as away, and a part away from the tracing is a merge's when it begins at a run along the tracing
and holds a node over 50 um from it (no tip is asked for); the kinds are the same with 5 um in
place of 10. The tables and the figure of another version than the capsule's own carry its commit
(``merge_site_kinds_<brain>_4d3b20a.csv``, ``merge_site_kinds_4d3b20a.png``) and never replace the
others, and a kind by one version's rule is not the kind by the other's.

``--brains`` measures every merge site of the brains named from the brain's pack, the tracings of
its labelled cache and the capsule's record of the sites (no candidates of a search's rule are
read, no rule is run) and writes ``results/combined/merge_site_kinds_<brain>.csv``, a row a site.
A table that is there is kept: nothing is measured again. On a brain that chooses and on the test
brain the measurement is a look at the brain, made at the user's word only (``--note``): a use of
it, one line of ``results/hidden_use.log``, written before anything of the brain is read.
``--plot`` draws the figure of the version in ``figures_combined/`` from the tables, the brains of
a group together (a group takes part when each of its brains has a table), and prints each group's
table.

Run on a compute node from the repository root, in panda, one brain a process (a brain's cache
takes up to 12 GB):

    python -I -B candidate/discovery/site_kinds.py --brains 802449
    python -I -B candidate/discovery/site_kinds.py --plot

With ``--metric old`` these were the commands of the figure of 2026-12-10, which was deleted on
2026-12-17 with that version's tables (the Git history up to ``176a1e2`` holds the figure). By
that version a brain would now be measured again, against the truth its pack has today, and for a
brain outside the search that is a new look at it.
"""
import argparse
import ast
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Patch
from matplotlib.textpath import TextPath
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import note_use  # noqa: E402
from combine_runs import COMBINED, FIGURES, in_use  # noqa: E402
from plot_trial import INK, PAPER, QUIET, saved  # noqa: E402

NEAR_UM, FAR_UM, MIN_RUN_UM = 10.0, 100.0, 50.0  # the capsule's thresholds (MergeCountMetric) at 478aede, its own version
# The thresholds by the version of the metric package (--metric): how near the tracing a node is along it, how far a
# merge's part gets from it (at 478aede a tip of the part, at 4d3b20a any node of it), the gap that is bridged at
# 4d3b20a, and the words of the figure for a fragment without such a part. A run along the tracing is 50 um in both.
RULES = {"old": {"near": NEAR_UM, "far": FAR_UM, "limit": "no tip past 100 um"},
         "new": {"near": 5.0, "far": 50.0, "gap": 5.0, "limit": "not past 50 um"}}
HERE_UM = 50.0                                   # a part that begins within this path of a site is the site's
STAYS_UM = 50.0                                  # with at most this much cable beyond the version's near distance a fragment stays
STEP_UM = 2.0                                    # the tracing's polyline is sampled this finely
XYZ = ["x_um", "y_um", "z_um"]


def kinds(near=NEAR_UM, limit=RULES["old"]["limit"]):
    """The kinds and their words in the figure, with a version's thresholds."""
    return (("stays", f"stays within {near:.0f} um of its neuron's tracing\n(at most 50 um of its cable beyond)"),
            ("strays_other", f"strays beyond {near:.0f} um, {limit}:\nalong another neuron's tracing"),
            ("strays_none", f"strays beyond {near:.0f} um, {limit}:\nalong no other tracing"),
            ("leaves_other", "leaves at the site,\nonto another neuron's tracing"),
            ("leaves_none", "leaves at the site,\nonto no tracing"),
            ("elsewhere", "leaves elsewhere on the fragment"))


KINDS = kinds()                                  # the kinds in order; their words by a version's thresholds: kinds(near, limit)
GROUP_WORDS = {"search": "Search brains", "choice": "Brains that choose", "test": "Test brain"}
# A colour a group: 18 or more apart in OKLab x 100 for a normal eye and 14 or more under simulated protan and deutan
# vision (measured 2026-12-10); the search brains, which every earlier table is of, in grey.
GROUP_COLOURS = {"search": "#9a9a9a", "choice": "#257de0", "test": "#d55e00"}
PANELS = (("share", "Merge errors\n(% of the group's)"), ("missed_share", "Missed by the present\nrule (% of the kind's)"),
          ("added", "Added cable\n(% of the group's)"))
SMALL = 6.2                                      # the numbers at the bars, points


def table_path(brain):
    return COMBINED / f"{evaluator.of_metric(f'merge_site_kinds_{brain}')}.csv"


def polyline_points(xyz, a, b):
    """Points along the edges at most STEP_UM apart, the ends left out, and each point's edge."""
    length = np.linalg.norm(xyz[a] - xyz[b], axis=1)
    pieces = np.maximum(np.ceil(length / STEP_UM).astype(np.int64), 1)
    extra = pieces - 1
    edge = np.repeat(np.arange(len(a)), extra)
    rank = np.arange(len(edge)) - np.repeat(np.cumsum(extra) - extra, extra) + 1
    share = (rank / np.repeat(pieces, extra))[:, None]
    return xyz[a][edge] * (1 - share) + xyz[b][edge] * share, edge


def groups(count, a, b, mask):
    """The connected groups of the nodes when only the edges of the mask are kept."""
    kept = coo_matrix((np.ones(int(mask.sum())), (a[mask], b[mask])), shape=(count, count))
    return connected_components(kept, directed=False)[1]


def away_parts(count, a, b, length, degree, dist):
    """The capsule's far components (``find_far_components``) for any distances: per node the number
    of its part, -1 outside a part."""
    far = dist > NEAR_UM
    both = ~far[a] & ~far[b]
    run = groups(count, a, b, both)
    cable = np.bincount(run[a[both]], weights=length[both], minlength=count)
    far = far | (cable[run] < MIN_RUN_UM)                # a run under 50 um along the tracing counts as away
    part = groups(count, a, b, far[a] & far[b])
    anchored = np.zeros(count, dtype=bool)
    anchored[part[far & (degree == 1) & (dist > FAR_UM)]] = True
    return np.where(far & anchored[part], part, -1)


def away_parts_new(count, a, b, length, dist, near, far_um, gap_um):
    """The same for the merge search at 4d3b20a (``_partition_nodes``, ``find_merge_junctions``): a
    gap of nodes away from the tracing with under ``gap_um`` of cable, between two nodes along it, is
    bridged; a run along the tracing whose longest path is under 50 um counts as away; and a part
    is a merge's when it begins at a run along the tracing and holds a node over ``far_um`` away."""
    off = dist > near
    gap = groups(count, a, b, off[a] & off[b])
    inner, leaves = off[a] & off[b], off[a] != off[b]
    out, back = np.where(off[a], a, b)[leaves], np.where(off[a], b, a)[leaves]   # an edge off the tracing: its node away, its node along
    cable = (np.bincount(gap[a[inner]], weights=length[inner], minlength=count)
             + np.bincount(gap[out], weights=length[leaves], minlength=count))
    doors = np.bincount(np.unique(np.stack([gap[out], back], axis=1), axis=0)[:, 0], minlength=count)
    off = off & ~((doors[gap] >= 2) & (cable[gap] < gap_um))
    both = ~off[a] & ~off[b]
    run = groups(count, a, b, both)
    short = np.bincount(run[a[both]], weights=length[both], minlength=count) < MIN_RUN_UM
    along = csr_matrix((length[both], (a[both], b[both])), shape=(count, count))
    forks = np.bincount(np.concatenate([a[both], b[both]]), minlength=count) > 2
    for label in np.unique(run[~off & forks & ~short[run]]):     # a run that branches: its longest path, not its cable
        nodes = np.flatnonzero(run == label)
        end = nodes[np.argmax(dijkstra(along, directed=False, indices=nodes[0])[nodes])]
        short[label] = dijkstra(along, directed=False, indices=end)[nodes].max() < MIN_RUN_UM
    off = off | short[run]
    part = groups(count, a, b, off[a] & off[b])
    leaves = off[a] != off[b]
    begins, reaches = np.zeros(count, dtype=bool), np.zeros(count, dtype=bool)
    begins[part[np.where(off[a], a, b)[leaves]]] = True
    reaches[part[off & (dist > far_um)]] = True
    return np.where(off & begins[part] & reaches[part], part, -1)


def measure_brain(brain):
    """A row for every merge site of the brain's pack: where the site is, whether the declared rule
    reaches it, the cable the capsule counts as added there, what the site's fragment does against
    the neuron's whole tracing, and the site's kind."""
    sys.path.insert(0, str(evaluator.REPO))
    from proofreader_evolve.harness.dataset import load_cached_graphs
    from proofreader_evolve.harness.native_pool import cache_path

    version = in_use()                                   # the packs, the capsule's record and the rule of one version (--metric)
    rule = RULES[version["name"]]
    near = rule["near"]
    folder = evaluator.brain_folder(brain)
    sites = pd.read_csv(folder / "truth" / "merge_sites.csv")
    reach = pd.read_csv(folder / "truth" / "merge_reach.csv")
    xyz = np.load(folder / "graph" / "xyz.npy").astype(float)
    edges = np.load(folder / "graph" / "edges.npy")
    piece = np.load(folder / "graph" / "fragment.npy")
    declared = np.load(folder / "truth" / "declared_merge.npy").ravel()
    edge_piece = piece[edges[:, 0]]
    edge_length = np.maximum(np.linalg.norm(xyz[edges[:, 0]] - xyz[edges[:, 1]], axis=1), 1e-6)

    fragments, gt, payload = load_cached_graphs(str(cache_path(brain, 100)), expect_brain=brain, expect_mcl=100)
    if not np.allclose(np.asarray(fragments.node_xyz, dtype=float), xyz):
        sys.exit(f"the cache of brain {brain} is not the graph of its pack")
    del fragments
    gt_xyz, gt_component = np.asarray(gt.node_xyz, dtype=float), np.asarray(gt.node_component_id)
    labels = np.asarray(payload["gt_node_canonical_label"])
    name_of = {int(component): str(gt.component_id_to_swc_id[component]) for component in np.unique(gt_component)}
    gt_edges = np.array(list(gt.edges()), dtype=np.int64).reshape(-1, 2)
    more, of_edge = polyline_points(gt_xyz, gt_edges[:, 0], gt_edges[:, 1])
    points = np.concatenate([gt_xyz, more])
    point_component = np.concatenate([gt_component, gt_component[gt_edges[of_edge, 0]]])
    everything = cKDTree(points)

    # the capsule's own record of the sites, for the cable it counts as added at each
    source = evaluator.RESULTS / "test_source" / brain if brain in evaluator.TEST else evaluator.REPO / "candidate" / "results" / brain
    record_path = source / "unedited" / version["capsule"] / "original" / "original_merge_sites.csv"
    recorded = pd.read_csv(record_path) if record_path.exists() else None
    world = None if recorded is None else np.array([ast.literal_eval(text) for text in recorded["World"]], dtype=float)
    own_of = {}

    def own(neuron):
        """The neuron's components, the tree of its polyline's points, the tree of its nodes and their labels."""
        if neuron not in own_of:
            components = [component for component, name in name_of.items() if neuron in name]
            mine = np.isin(gt_component, components)
            own_of[neuron] = ((components, cKDTree(points[np.isin(point_component, components)]), cKDTree(gt_xyz[mine]), labels[mine])
                              if components else (components, None, None, None))
        return own_of[neuron]

    def measure(site):
        row = sites.iloc[site]
        place = row[XYZ].to_numpy(dtype=float)
        record = {"brain": brain, "site": site, "neuron": row["neuron"], "segment": int(row["segment_id"])}
        if world is not None:
            nearest = int(np.argmin(np.linalg.norm(world - place, axis=1)))
            if np.linalg.norm(world[nearest] - place) < 0.05:
                record["added_um"] = float(recorded["Added Cable Length (μm)"].iloc[nearest])
        mine = reach[reach["site"] == site].sort_values("path_um")
        record["declared"] = int(np.isin(mine["node_id"].to_numpy(), declared).any())
        components, tree, node_tree, node_labels = own(row["neuron"])
        if not len(mine) or tree is None:
            return {**record, "kind": "no node" if tree is not None else "no tracing"}
        start = int(mine["node_id"].iloc[0])
        nodes = np.flatnonzero(piece == piece[start])
        inside = edge_piece == piece[start]
        a, b = np.searchsorted(nodes, edges[inside, 0]), np.searchsorted(nodes, edges[inside, 1])
        length = edge_length[inside]
        degree = np.bincount(np.concatenate([a, b]), minlength=len(nodes))
        here = int(np.searchsorted(nodes, start))
        away, _ = tree.query(xyz[nodes])
        part = (away_parts(len(nodes), a, b, length, degree, away) if version["name"] == capsule_version.OWN
                else away_parts_new(len(nodes), a, b, length, away, near, rule["far"], rule["gap"]))
        along = dijkstra(csr_matrix((length, (a, b)), shape=(len(nodes), len(nodes))), directed=False, indices=here)
        record.update(where="branch" if degree[here] > 2 else "path", fragment_nodes=len(nodes), fragment_um=float(length.sum()),
                      site_um=float(away[here]), farthest_um=float(away.max()), within_share=float((away <= near).mean()))
        # cable of the fragment by node (half of each edge at a node): how much of it is over the near distance (10 um, or
        # 5 at 4d3b20a) from the tracing, how much of that within it of another tracing, and what the nearest node of the
        # tracing carries (the fragment's label, none, another)
        weight = np.bincount(np.concatenate([a, b]), weights=np.concatenate([length, length]) / 2, minlength=len(nodes))
        off = away > near
        record.update(off_um=float(weight[off].sum()), off_other_um=0.0)
        if off.any():
            other_near = np.array([bool(set(point_component[found].tolist()) - set(components))
                                   for found in everything.query_ball_point(xyz[nodes[off]], near)])
            record["off_other_um"] = float(weight[off][other_near].sum())
        carried = node_labels[node_tree.query(xyz[nodes])[1]]
        told = np.where(carried == int(row["segment_id"]), 0, np.where(carried == 0, 1, 2))
        for number, name in enumerate(("same", "none", "another")):
            record[f"label_{name}_um"] = float(weight[told == number].sum())
            record[f"label_{name}_away"] = float(np.median(away[told == number])) if (told == number).any() else np.nan
        if (part >= 0).any():
            chosen = np.flatnonzero(part >= 0)
            first = int(chosen[np.argmin(along[chosen])])
            members = part == part[first]
            record.update(part_path_um=float(along[first]), part_um=float(length[members[a] & members[b]].sum()))
            if along[first] <= HERE_UM:
                beside = [set(point_component[found].tolist()) - set(components)
                          for found in everything.query_ball_point(xyz[nodes[members]], near)]
                share = float(np.mean([bool(found) for found in beside]))
                most = Counter(component for found in beside for component in found).most_common(1)
                record.update(kind="leaves_other" if share >= 0.5 else "leaves_none", other_share=share,
                              other=name_of[most[0][0]] if most else "")
            else:
                record["kind"] = "elsewhere"
        elif record["off_um"] <= STAYS_UM:
            record["kind"] = "stays"
        else:
            record["kind"] = "strays_other" if record["off_other_um"] >= 0.5 * record["off_um"] else "strays_none"
        return record

    table = pd.DataFrame([measure(site) for site in range(len(sites))])
    print(f"{brain}: {len(table)} merge sites against {len(name_of)} tracings; the declared rule reaches {int(table['declared'].sum())}; "
          f"{int(table['added_um'].notna().sum()) if 'added_um' in table else 0} with the capsule's added cable", flush=True)
    return table


def tables():
    """The sites of every group of brains whose brains each have a table, the brains of a group together."""
    held = {}
    for group, brains in evaluator.GROUPS.items():
        if not all(table_path(brain).exists() for brain in brains):
            print(f"{GROUP_WORDS[group].lower()}: not every brain has a table, the group is left out")
            continue
        parts = []
        for brain in brains:
            table = pd.read_csv(table_path(brain), dtype={"brain": str})
            errors = json.loads((evaluator.brain_folder(brain) / "truth" / "meta.json").read_text())["declared"]["merge"]["errors"]
            if len(table) != errors:
                sys.exit(f"{table_path(brain).name} holds {len(table)} sites and the pack of brain {brain} names {errors}")
            parts.append(table)
        held[group] = pd.concat(parts, ignore_index=True)
    return held


def summary(table):
    """A row a kind: its sites, how many of them are at a branch point and on a path, how many the
    declared rule misses, and their shares of the group's sites, of the kind's sites that the rule
    misses, and of the cable the capsule counts as added at the group's sites (percent)."""
    cable = table["added_um"].sum()
    rows = []
    for name, _ in KINDS:
        chosen = table[table["kind"] == name]
        missed = int((chosen["declared"] == 0).sum())
        rows.append({"kind": name, "sites": len(chosen), "branch": int((chosen["where"] == "branch").sum()),
                     "path": int((chosen["where"] == "path").sum()), "missed": missed, "share": 100 * len(chosen) / len(table),
                     "missed_share": 100 * missed / len(chosen) if len(chosen) else np.nan,
                     "added": 100 * chosen["added_um"].sum() / cable if cable else np.nan})
    return pd.DataFrame(rows).set_index("kind")


def text_width(words):
    """The width of a number at a bar, points."""
    return TextPath((0, 0), words, size=SMALL, prop=FontProperties(family="DejaVu Sans")).get_extents().width


def plot(out):
    held = tables()
    if not held:
        sys.exit("no group of brains has its tables")
    rows = {group: summary(table) for group, table in held.items()}
    pd.set_option("display.width", 200)
    for group, table in held.items():
        other = table[~table["kind"].isin([name for name, _ in KINDS])]
        print(f"\n== {GROUP_WORDS[group].lower()} ({', '.join(evaluator.GROUPS[group])}): {len(table)} merge sites, "
              f"{int((table['where'] == 'branch').sum())} at a branch point, {int((table['where'] == 'path').sum())} on a path; the declared "
              f"rule misses {int((table['declared'] == 0).sum())}; of no kind {len(other)} {other['kind'].value_counts().to_dict()}")
        print(rows[group].round(1).to_string())
        print(pd.crosstab(table["kind"], table["brain"]).reindex([name for name, _ in KINDS], fill_value=0).to_string())
    levels = np.arange(len(KINDS))
    thick = 0.76 / len(rows)
    with plt.rc_context(PAPER):
        figure, axes = plt.subplots(1, len(PANELS), figsize=(7.0, 4.5), sharey=True)
        figure.subplots_adjust(left=0.345, right=0.985, top=0.835, bottom=0.115, wspace=0.09)
        for axis, (column, title) in zip(axes, PANELS):
            most = 0.0
            for rank, (group, table) in enumerate(rows.items()):
                level = levels + (rank - (len(rows) - 1) / 2) * thick
                values = table[column].to_numpy(dtype=float)
                axis.barh(level, np.nan_to_num(values), height=0.86 * thick, color=GROUP_COLOURS[group], linewidth=0, zorder=2)
                for y, value, sites, missed in zip(level, values, table["sites"], table["missed"]):
                    first = "–" if np.isnan(value) else f"{value:.0f}%" if column == "missed_share" else f"{value:.1f}%"
                    second = {"share": f"{sites:,}", "missed_share": f"{missed}/{sites}" if sites else "", "added": ""}[column]
                    at = 0.0 if np.isnan(value) else value
                    axis.annotate(first, (at, y), xytext=(2.5, 0), textcoords="offset points", va="center", fontsize=SMALL,
                                  color=QUIET if np.isnan(value) else INK)
                    axis.annotate(second, (at, y), xytext=(5.0 + text_width(first), 0), textcoords="offset points", va="center",
                                  fontsize=SMALL, color=QUIET)
                most = max(most, float(np.nanmax(values)))
            axis.set_xlim(0, 1.62 * most)                        # room for the numbers beside the longest bar
            axis.set_xticks(np.arange(0, min(1.62 * most, 100) + 1e-9, 20 if most <= 50 else 50))
            axis.set_title(title, loc="left", fontsize=8, pad=5)
            axis.grid(axis="x", color="#e6e6e6", linewidth=0.5)
            axis.set_axisbelow(True)
            axis.tick_params(length=0)
            for side in ("top", "right", "bottom"):
                axis.spines[side].set_visible(False)
        version = in_use()
        rule = RULES[version["name"]]
        axes[0].set_yticks(levels, [words for _, words in kinds(rule["near"], rule["limit"])])
        axes[0].set_ylim(len(KINDS) - 0.5, -0.5)
        figure.legend([Patch(color=GROUP_COLOURS[group]) for group in rows],
                      [f"{GROUP_WORDS[group]}{' ' + evaluator.TEST[0] if group == 'test' else ''} ({len(held[group]):,} merge errors)"
                       for group in rows],
                      loc="upper left", bbox_to_anchor=(0.008, 0.995), ncol=len(rows), frameon=False, handlelength=1.0,
                      handleheight=0.9, columnspacing=1.8, handletextpad=0.5)
        figure.text(0.5, 0.026, "each merge error by what its fragment does against the whole tracing of its neuron, by the capsule's "
                    "thresholds; in grey, the number of errors"
                    + (f"\nerrors and thresholds of the metric package at {version['commit'][:7]}" if version["packs"] else ""),
                    ha="center", va="center", fontsize=6.5, color=QUIET, style="italic")
        path = saved(figure, "", "", out or FIGURES / f"{evaluator.of_metric('merge_site_kinds')}.png", dpi=300)
    print(f"\nfigure: {path}")


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brains", nargs="+", default=[], help="measure every merge site of these brains (a table that is there is kept)")
    parser.add_argument("--note", default="", help="at whose word a brain that chooses or the test brain is read (goes into the log)")
    parser.add_argument("--plot", action="store_true", help="draw the figure from the tables and print each group's table")
    parser.add_argument("--out", default=None, help="the figure's file, when it is not the version's in figures_combined/ "
                        "(merge_site_kinds_<commit>.png; no commit in the name by the capsule's own version)")
    capsule_version.add_option(parser)
    options = parser.parse_args()
    if not options.brains and not options.plot:
        parser.error("name brains to measure (--brains), or ask for the figure (--plot)")
    return options


def main():
    options = parse_args()
    chosen = capsule_version.use(options.metric)         # the packs, the capsule's record of the sites and the rule of this version
    note = "; ".join(filter(None, [f"by the metric package at {chosen['commit'][:7]}" if chosen["packs"] else "", options.note]))
    group_of = {brain: group for group, brains in evaluator.GROUPS.items() for brain in brains}
    for brain in options.brains:
        if brain not in group_of:
            sys.exit(f"{brain} is no brain of the search")
        if group_of[brain] != "search" and not table_path(brain).exists() and not options.note:
            sys.exit(f"{brain} is a brain the search did not see: say at whose word it is read (--note)")
    for brain in options.brains:
        if table_path(brain).exists():
            print(f"{table_path(brain).name} is there: nothing is measured or logged")
            continue
        if group_of[brain] != "search":
            note_use(Path(evaluator.of_metric("merge_site_kinds")), "what the fragment does at each of the brain's merge sites, measured "
                     "against the neuron's whole tracing by the capsule's thresholds (the pack's graph and sites, the cache's tracings, "
                     f"the capsule's record of the sites; no candidates of a search's rule read, no rule run); {note}",
                     (brain,), ("none",))
        table = measure_brain(brain)
        COMBINED.mkdir(parents=True, exist_ok=True)
        table.to_csv(table_path(brain), index=False)
        print(f"{table_path(brain)}: {table['kind'].value_counts().to_dict()}", flush=True)
    if options.plot:
        plot(options.out)


if __name__ == "__main__":
    main()
