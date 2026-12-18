"""The merge sites of a brain that few of the chosen rules reach, or some that all of them reach,
each in three panels.

``combine_runs.py --kind merge --sites <brain>`` counts for every merge site of a brain which of
the chosen merge rules reach it (``results/combined/merge_sites_by_rule_<brain>.csv``; by another
version of the capsule's metric package than its own the name carries the commit,
``..._<brain>_4d3b20a.csv``), and draws the brain's errors by that number. This script shows the
sites at the low end of that figure, the ones at most ``--most`` rules reach (1 unless given: the
sites no rule reaches, then those one rule reaches, each in the order of the table; 0: those no
rule reaches), a column each, in ``figures_combined/<the table's name>_places.png``; with
``--every N`` it shows instead N of the sites at the high end, those every rule reaches, drawn at
random (``--seed``, 0 unless given), in ``..._places_every_rule.png``. More than six columns stand
in rows of columns, as in ``rule_parts.py``. A column is the three panels of the
places ``rule_parts.py`` draws, which are those of
``proofreader_evolve/plotting/plot_error_contexts.py``, here all three of one field, a box around
the site that is 150 um across on every axis unless ``--field`` gives other widths, a figure for
each in one run (a figure of another width has it in its name, ``..._places_300um.png``;
``rule_parts.py`` shows the image and the ground truth in a box of 100 um and the skeleton in one
of 300 um): the image (XY maximum projection of the box) with the skeleton, the skeleton with the
nodes the rules return, and the ground truth. A ring is the site the column is about, a star
another merge site of the capsule, the nodes at which a cut removes a site's merge are laid under
the skeleton in yellow, a black dot is a node at least one of the table's rules returns, and a
blue plus a node by which a rule reaches the column's site. The skeleton of the site's own
fragment is dark blue; every other fragment in view has one of four colours, given so that two
fragments of one colour lie apart (``fragment_colours``). When ``site_kinds.py`` has measured the
brain (its table of the same version in ``results/combined/``), a column's header also names the
site's kind, what its fragment does against the whole tracing of its neuron, in that script's
words.

Nothing is counted and no rule is run: the sites are the table's, the nodes are those of the
candidates each chosen rule left on the brain (what the table was counted from), and the script
stops when they do not give the table's rules at a site it draws. A search brain or the test
brain, as the table. On the test brain the figure is a look at the brain, made at the user's word
only: a use of it, one line of ``results/hidden_use.log`` for every run of the script, written
before anything of the brain is read.

``--metric`` names the version of the capsule's metric package (``candidate/capsule_version.py``;
``new``, ``4d3b20a``, when it is absent, as for the folder's other scripts): the table, its runs,
the brain's pack and the kinds are that version's, and the figure's title and the log's line name
it. The tables by the capsule's own version (2026-12-10) were deleted on 2026-12-17 with the four
figures made from them, so ``--metric old`` runs again only after ``combine_runs.py --kind merge
--sites <brain> --metric old`` has counted a brain again.

Run on a compute node from the repository root, in panda (it loads the brain's labelled cache,
over 20 GB, and reads the image from S3):

    AWS_EC2_METADATA_DISABLED=true python -I -B candidate/discovery/site_places.py --sites 794495
"""
import argparse
import itertools
import sys
import textwrap
import time
from pathlib import Path
from types import SimpleNamespace

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.legend_handler import HandlerTuple
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import capsule_version  # noqa: E402
import rule_evaluator as evaluator  # noqa: E402
from choose_and_test import WORK, note_use  # noqa: E402
from combine_runs import ERRORS, FIGURES, ROLE, runs_of, sites_table, table_runs  # noqa: E402
from plot_trial import PAPER, saved  # noqa: E402
from rule_parts import HALO, MARKS, OWN, PER_ROW, column_axes, fragment  # noqa: E402
from site_kinds import RULES, kinds, table_path  # noqa: E402

KIND = "merge"
FIELD_UM = 150.0                                             # how wide the box of the three rows is, across, unless --field gives another
XYZ = ["x_um", "y_um", "z_um"]
FEW = {0: "none of the {many} chosen merge rules reaches", 1: "none or one of the {many} chosen merge rules reaches"}
# The fragments in view other than the site's own, which keeps the blue of rule_parts.py. Four colours that stay apart
# (distance in OKLab x 100, measured 2026-12-10): from each other by 21 or more for a normal eye and 15 or more under
# simulated protan and deutan vision; from the own blue by 20 or more (9 or more under those: the ring and the yellow
# tell the site's fragment too); from the yellow, the light panel and the first two colours of the ground truth's
# palette by 14.9 or more for a normal eye.
OTHERS = ("#E69F00", "#882255", "#56B4E9", "#EE3377")


def fragment_colours(graph, near, centre, own):
    """A colour for every fragment in view: the site's own blue, and one of OTHERS for every other,
    the nearest to the site first, each time the colour whose fragments so far lie farthest from it
    in the panels' plane (the first of OTHERS while one is unused), so that two fragments of one
    colour lie apart."""
    flat = {int(piece): graph.xyz[near[graph.piece[near] == piece]][:, :2] - centre[:2] for piece in np.unique(graph.piece[near])}
    colours = {own: OWN}
    for piece in sorted((piece for piece in flat if piece != own), key=lambda piece: (np.hypot(*flat[piece].T).min(), piece)):
        def clear(colour):                                   # how far the nearest fragment of this colour is
            same = [flat[other] for other, taken in colours.items() if taken == colour]
            return min((np.linalg.norm(flat[piece][:, None] - nodes[None], axis=2).min() for nodes in same), default=np.inf)
        colours[piece] = max(OTHERS, key=clear)
    return colours


def box(geometry, centre, half):
    """The box within ``half`` um of a place on every axis, in voxels of the image: its origin, its
    shape, and the boxes it is read in, each with its centre and the distance to its sides. One
    read of the image spans at most a cube of 256 um (``image_coordinates.MAX_PATCH_EXTENT_UM``),
    so a wider box is read as eight boxes of half its side."""
    try:
        origin, shape, _ = geometry.crop(centre[None], half)
        return origin, shape, [(centre, origin, shape, half)]
    except ValueError:                                       # wider than one read may be
        pieces = []
        for shift in itertools.product((-half / 2, half / 2), repeat=3):
            start, size, _ = geometry.crop((centre + np.array(shift))[None], half / 2)
            pieces.append((centre + np.array(shift), start, size, half / 2))
        origin = np.min([start for _, start, _, _ in pieces], axis=0)
        return origin, np.max([start + size for _, start, size, _ in pieces], axis=0) - origin, pieces


def read_box(source, origin, shape, pieces):
    """The image of the box of ``box``, put together from its reads, as the showcase's panels take
    a patch."""
    image, valid = None, np.zeros(tuple(shape), dtype=bool)
    for at, start, size, radius in pieces:
        part, _ = source.read(at[None], radius_um=radius, level=0)
        if image is None:
            image = np.zeros(tuple(shape), dtype=part["image_zyx"].dtype)
        where = tuple(slice(int(a), int(a + b)) for a, b in zip(start - origin, size))
        image[where] = np.where(part["valid_zyx"], part["image_zyx"], image[where])
        valid[where] |= part["valid_zyx"]
    return {"image_zyx": image, "valid_zyx": valid, "spacing_zyx_um": part["spacing_zyx_um"]}


def draw_column(axes, site, rules, data, context):
    """Three panels for one site, each of the box within ``data.half`` um of it: the image with the
    skeleton, the skeleton with the nodes the rules return there, and the ground truth. ``rules``
    are the runs whose rule reaches the site. Returns what was drawn."""
    showcase, gt, spacing0, source = context
    graph, row = data.graph, data.table.iloc[site]
    centre = data.sites[site]
    geometry = source.level(0)
    if not np.allclose(geometry.scale_xyz_um[::-1], spacing0):
        sys.exit(f"brain {data.brain}: the image's voxels are not the cache's ({geometry.scale_xyz_um[::-1]}, {spacing0} um)")
    origin, shape, pieces = box(geometry, centre, data.half)  # the image and the ground truth in the skeleton's field
    near = np.flatnonzero(np.all(np.abs(graph.xyz - centre) <= data.half, axis=1) & (graph.segment > 0))
    cut_here = data.reach.loc[data.reach["site"] == site, "node_id"].to_numpy()
    colours = fragment_colours(graph, near, centre, int(graph.piece[cut_here[0]]))
    seen = np.flatnonzero(np.all(np.abs(data.sites - centre) <= data.half, axis=1))
    by = cut_here[np.isin(cut_here, data.listed)]            # the nodes by which a rule reaches the site
    listed = near[np.isin(near, data.listed) & ~np.isin(near, by)]
    marks = {"reach": graph.xyz[near[np.isin(near, data.reach.loc[data.reach["site"].isin(seen), "node_id"])]],
             "listed": graph.xyz[listed], "enters": graph.xyz[by], "site": data.sites[seen[seen != site]], "shown": centre[None]}
    nowhere = np.zeros((0, 3))                               # the showcase's own mark of a candidate is not drawn

    def in_patch(points):
        """Where points of the graph lie in the image panel, without those outside the patch."""
        zyx = geometry.graph_to_voxel(np.asarray(points, dtype=float).reshape(-1, 3)) - origin
        zyx = zyx[np.all((zyx >= -1) & (zyx <= shape), axis=1)]
        return (zyx[:, 2] + 0.5) * spacing0[2], (zyx[:, 1] + 0.5) * spacing0[1]

    header = (f"brain {data.brain}, site {site} on {row['neuron']}\n{'at a branch point' if row['branch_point'] else 'on a path'}; "
              f"{int(row['reach_nodes'])} nodes whose cut removes it")     # short enough for a column at a branch point too
    try:
        patch = read_box(source, origin, shape, pieces)
    except Exception as error:                                # a stalled or missing read leaves the other panels
        print(f"site {site}: image not read: {type(error).__name__}: {error}", flush=True)
        patch = None
        axes[0].text(0.5, 0.5, "no image", ha="center", va="center")
        axes[0].set_title(header, fontsize=9)
        axes[0].axis("off")
    else:
        zyx = geometry.graph_to_voxel(graph.xyz[near].astype(float)) - origin
        boxed = np.all((zyx >= -1) & (zyx <= shape), axis=1)
        showcase.draw_image_panel(axes[0], {**patch, "anchors_zyx": nowhere}, fragment(data.drawn, near[boxed], centre, zyx[boxed]),
                                  colours, header)
        for name in ("listed", "enters", "site", "shown"):
            axes[0].scatter(*in_patch(marks[name]), **MARKS[name])
        axes[0].scatter(*in_patch(marks["shown"]), **HALO)
    words = {data.many: f"Reached by all {data.many} rules", 0: "Reached by no rule",
             1: f"Reached by one rule ({KIND}_trial{rules[0]:02d})" if rules else ""}
    kind = data.words.get(data.kinds[site]) if data.kinds is not None else None      # what the site's fragment does (site_kinds.py)
    if kind:
        axes[0].annotate(f"Kind: {kind}", xy=(0.5, 1), xycoords="axes fraction", xytext=(0, 32), textcoords="offset points",
                         ha="center", va="bottom", fontsize=8.6, fontstyle="italic", linespacing=1.15)
    axes[0].annotate(words.get(len(rules), f"Reached by {len(rules)} rules"), xy=(0.5, 1), xycoords="axes fraction",
                     xytext=(0, 32 + (12 + 11 * kind.count("\n") if kind else 0)), textcoords="offset points", ha="center", va="bottom",
                     fontsize=9.2, fontweight="bold")
    showcase.draw_fragment_panel(axes[1], fragment(data.drawn, near, centre), colours, None, data.half,      # no box of an image patch
                                 "the skeleton in the same box")
    for name, points in marks.items():
        axes[1].scatter(points[:, 0] - centre[0], points[:, 1] - centre[1], **MARKS[name])
    axes[1].scatter([0], [0], **HALO)
    showcase.draw_ground_truth_panel(axes[2], gt, origin, shape, spacing0, patch, nowhere, "ground truth")
    for name in ("site", "shown"):
        axes[2].scatter(*in_patch(marks[name]), **MARKS[name])
    axes[2].scatter(*in_patch(marks["shown"]), **HALO)
    return {"site": site, "neuron": row["neuron"], "rules": len(rules), "nodes_drawn": len(near), "fragments_in_view": len(colours),
            "listed_in_view": len(listed),
            "by": len(by), "sites_in_view": len(seen)}


def legend_handles(showcase, many):
    def marker(name, label, **more):
        style = MARKS[name]
        return Line2D([0], [0], linestyle="", marker=style.get("marker", "o"), markersize=more.pop("size", 6),
                      markerfacecolor=style.get("color", "none"), markeredgecolor=style.get("edgecolors", style.get("color")),
                      markeredgewidth=style.get("linewidths", 0.5), label=label, **more)
    others = tuple(Line2D([0], [0], color=colour, linewidth=2, label="other fragments, each in one of these colours") for colour in OTHERS)
    return [marker("shown", "the merge site the column is about", size=11), marker("site", "another merge site of the capsule", size=10),
            marker("reach", "nodes at which a cut removes a site's merge", size=7, alpha=0.6),
            marker("listed", f"node at least one of the {many} rules returns", size=4),
            marker("enters", "node by which a rule reaches the site", size=7.5),
            Line2D([0], [0], color=OWN, linewidth=2, label="skeleton of the site's fragment"), others,
            Line2D([0], [0], color=showcase.GT_PALETTE(0), linewidth=2, label="ground truth, one colour per neuron")]


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sites", required=True, metavar="BRAIN", help="the brain of the table: a search brain or the test brain "
                        "(on the test brain a use of it, logged)")
    parser.add_argument("--most", type=int, default=1, help="draw the sites at most this many rules reach (1: none or one; 0: none)")
    parser.add_argument("--every", type=int, default=0, metavar="N", help="draw instead N of the sites that every rule reaches, drawn at "
                        "random (the figure's name then ends in _places_every_rule)")
    parser.add_argument("--seed", type=int, default=0, help="the seed of that draw (0)")
    parser.add_argument("--field", type=float, nargs="+", default=[FIELD_UM], metavar="UM", help="how wide the box of the three rows is, "
                        f"in um across (default {FIELD_UM:.0f}: {FIELD_UM / 2:.0f} um to each side of the site); several widths give a "
                        "figure each in one run, another width than the default goes into the figure's name")
    parser.add_argument("--note", default="", help="words added to the line of results/hidden_use.log (the test brain)")
    parser.add_argument("--out", type=Path, help="another file for the figure than figures_combined/<the table's name>_places.png "
                        "(a width other than the default is added to its name too)")
    capsule_version.add_option(parser)
    return parser.parse_args()


def main():
    options = parse_args()
    chosen = capsule_version.use(options.metric)             # the table, its runs, the brain's pack and the kinds of this version
    counted = f"by the metric package at {chosen['commit'][:7]}" if chosen["packs"] else ""
    brain, most = options.sites, options.most
    if not all(0 < field <= 512 for field in options.field):  # eight reads of 256 um
        sys.exit("--field: widths in um, at most 512")
    path = sites_table(KIND, brain)
    if not path.exists():
        sys.exit(f"{path} is not there: combine_runs.py --kind {KIND} --sites {brain} --metric {chosen['name']} counts it")
    group = next((name for name, brains in evaluator.GROUPS.items() if brain in brains), None)
    if group not in ("search", "test"):
        sys.exit(f"{brain} is neither a search brain nor the test brain")
    taken = runs_of(KIND, table_runs(path))
    table, columns = pd.read_csv(path), [f"trial{number:02d}" for number in taken]
    reached_by, many = table[columns].to_numpy().sum(axis=1), len(taken)
    if options.every:                                        # some of the sites every rule reaches, drawn at random
        pool = np.flatnonzero(reached_by == many)
        if len(pool) < options.every:
            sys.exit(f"all {many} rules reach {len(pool)} sites of brain {brain}, fewer than {options.every}")
        shown = sorted(int(site) for site in np.random.default_rng(options.seed).choice(pool, size=options.every, replace=False))
        which = (f"{len(shown)} of its {len(pool)} {ERRORS[KIND]} (of {len(table)}) that all {many} chosen merge rules reach, "
                 f"drawn at random (seed {options.seed})")
        logged = (f"{len(shown)} of the {len(pool)} merge sites every chosen rule reaches, drawn at random with seed {options.seed}",
                  "_every_rule")
    else:
        shown = [int(site) for site in np.argsort(reached_by, kind="stable") if reached_by[site] <= most]
        if not shown:
            sys.exit(f"every site of brain {brain} is reached by more than {most} of the {many} rules")
        few = FEW.get(most, "at most {most} of the {many} chosen merge rules reach").format(most=most, many=many)
        which = f"the {len(shown)} of its {len(table)} {ERRORS[KIND]} that {few}"
        logged = (f"the merge sites at most {most} of the chosen rules reach", "")
    stored = [run / WORK[group].format(step=step) / brain / "candidates.npy" for run, step in taken.values()]
    if not all(file.exists() for file in stored):
        sys.exit(f"a run of the table no longer holds its chosen rule's candidates on brain {brain}")
    for file in stored:                                  # before the use is logged: lists of an earlier graph are not drawn
        evaluator.of_present_graph(brain, file)
    print(f"brain {brain} ({group}): sites {shown} of {len(table)}, reached by {[int(reached_by[site]) for site in shown]} of "
          f"{many} rules", flush=True)
    if group == "test":
        note_use(Path(evaluator.of_metric(f"{KIND}_sites_by_rule") + f"_places{logged[1]}"),
                 f"the image, the skeleton and the ground truth around {logged[0]} "
                 f"(sites {', '.join(map(str, shown))} of the table), in boxes of {', '.join(f'{field:.0f}' for field in options.field)} "
                 f"um, drawn with the nodes the rules' stored candidates name there (site_places.py)"
                 + "".join(f"; {words}" for words in (counted, options.note) if words), (brain,),
                 [f"{step} of {run.name}" for run, step in taken.values()])
    folder = evaluator.brain_folder(brain)
    sites, reach = evaluator.load_truth(folder, KIND).errors, pd.read_csv(folder / "truth" / "merge_reach.csv")
    if len(table) != len(sites) or not np.allclose(table[XYZ].to_numpy(dtype=float), sites[XYZ].to_numpy(dtype=float)):
        sys.exit(f"{path.name} does not hold the sites of the pack of brain {brain}")
    graph = SimpleNamespace(xyz=np.load(folder / "graph" / "xyz.npy"), edges=np.load(folder / "graph" / "edges.npy"),
                            segment=np.load(folder / "graph" / "segment.npy"), piece=np.load(folder / "graph" / "fragment.npy"))
    lists = [evaluator.stored_list(brain, file) for file in stored]
    reaching = {}
    for site in shown:                                       # the stored candidates give the table's rules at each site drawn
        cut_here = reach.loc[reach["site"] == site, "node_id"].to_numpy()
        reaching[site] = [number for number, nodes in zip(taken, lists) if np.isin(cut_here, nodes).any()]
        if reaching[site] != [number for number, column in zip(taken, columns) if table[column].iloc[site]]:
            sys.exit(f"site {site}: the stored candidates reach it by the rules of {reaching[site]}, not by those of the table")
    held = pd.read_csv(table_path(brain))["kind"].tolist() if table_path(brain).exists() else None      # a kind a site
    if held is not None and len(held) != len(table):
        sys.exit(f"{table_path(brain).name} does not hold the sites of {path.name}")
    rule = RULES[chosen["name"]]                             # the kinds' words with the version's thresholds
    data = SimpleNamespace(brain=brain, table=table, sites=sites[XYZ].to_numpy(dtype=float), reach=reach, graph=graph, kinds=held,
                           words=dict(kinds(rule["near"], rule["limit"])),
                           many=many, half=None,                              # half: of the figure being drawn
                           listed=np.unique(np.concatenate(lists)),          # and the graph as the panels colour it, by fragment
                           drawn=SimpleNamespace(xyz=graph.xyz, edges=graph.edges, segment=graph.piece))

    sys.path.insert(0, str(evaluator.REPO))
    from proofreader_evolve.harness.image_context import ImageSource
    from proofreader_evolve.plotting import plot_error_contexts as showcase
    from scripts.dataset_config import get_reviewed_img_path
    started = time.time()
    (fragments, gt, anisotropy), metadata = showcase.load_graphs(brain)
    if not np.array_equal(np.asarray(fragments.node_xyz), graph.xyz):
        sys.exit(f"brain {brain}: the nodes of the cache are not those of the pack {folder}")
    del fragments
    source = ImageSource(get_reviewed_img_path(brain, fallback=metadata["img_path"]))
    print(f"brain {brain}: cache loaded in {time.time() - started:.0f} s, image {source.root}", flush=True)
    context = (showcase, gt, anisotropy[::-1], source)
    target = options.out or FIGURES / f"{path.stem}_places{logged[1]}.png"
    blocks = -(-len(shown) // PER_ROW)                       # over PER_ROW columns: in rows of columns, as rule_parts.py
    wide = -(-len(shown) // blocks)
    for field in options.field:                              # a figure for every width
        data.half = field / 2
        with plt.rc_context(PAPER):
            figure, axes = plt.subplots(3 * blocks, wide, figsize=(3.3 * wide, 9.9 * blocks), layout="constrained", squeeze=False)
            for column in range(len(shown), blocks * wide):
                for ax in column_axes(axes, wide, column):
                    ax.axis("off")
            for column, site in enumerate(shown):
                print(f"  {field:.0f} um: {draw_column(column_axes(axes, wide, column), site, reaching[site], data, context)}", flush=True)
            for ax in axes[:, 1:].ravel():
                ax.set_ylabel("")
            handles = legend_handles(showcase, many)         # the other fragments' colours side by side in one entry
            figure.legend(handles, [(handle[0] if isinstance(handle, tuple) else handle).get_label() for handle in handles],
                          handler_map={tuple: HandlerTuple(ndivide=None, pad=0.2)}, handlelength=3.2, loc="outside lower center",
                          ncol=min(wide, 5 if wide > 4 else 3), frameon=False, fontsize=8)
            title = (f"{ROLE[group]} {brain}: {which}; boxes of {field:.0f} um" + (f"; errors {counted}" if counted else ""),
                     "Rows: the image (XY maximum projection of the box) with the skeleton, the skeleton with the nodes the rules "
                     "return, the ground truth"
                     + ("; a site's kind is what its fragment does against the whole tracing of its neuron" if held is not None else ""))
            figure.suptitle("\n".join(textwrap.fill(line, 34 * wide) for line in title), fontsize=10)  # as wide as the columns
            width = "" if field == FIELD_UM else f"_{field:.0f}um"
            out = saved(figure, "", "", target.with_name(f"{target.stem}{width}{target.suffix}"), dpi=150)
            plt.close(figure)
        print(f"written: {out}", flush=True)


if __name__ == "__main__":
    main()
