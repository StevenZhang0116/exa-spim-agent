# CodeOcean capsule 6960813 on our data: source audit, capsule metrics, edits judged by them

This directory holds three pieces of work around
[CodeOcean capsule 6960813](../external/codeocean/capsule_6960813/README.md) (Arborist
evaluation, imported 2026-11-04). None of them changes a cache, a candidate pool or a file
of the capsule:

1. a data audit of brain **794495**: are the ground-truth tracings and the image that this
   repository uses the same data as the capsule's (2026-11-04);
2. the capsule's own skeleton metrics, computed on our inputs for the unproofread
   segmentation of 794495 (2026-11-18), and, on four other brains, the newest version of the
   metric package beside the capsule's (2026-12-15);
3. the first steps toward judging edits with those metrics (841260, 2026-11-18): the
   fragment graph of a labeled cache, written out and evaluated by the capsule; then the
   same graph cut at the merge candidates that ground truth labels as merges, and then
   joined at the split candidates that ground truth puts next to each other: two upper
   bounds that involve no policy; then (2026-11-21) the same graph cut at the candidates
   that a finished run's merge policy ranks highest, and joined at the candidates its split
   policy ranks highest (a simplified form of the split stage); and the same edits on 794495
   as an exploratory look. The plan, its state and the open problems are in
   [Edits judged by the capsule: status and open problems](#edits-judged-by-the-capsule-status-and-open-problems).

The first two score no model of this repository. The third applies the stored scores of one
finished run to 841260, a development-validation brain of that run, and to 794495; it is
not a validation of the policy. Nothing here feeds an evolution run.

On 2026-11-27 the user replaced the segmentation of 794495 and of 841260 by
`unet_tri_denoised_2370000_move_09_segment_09`
([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)). The second and
the third piece were run again on the rebuilt caches that day, with the same policy scored again on
the new candidate pools, and the figures in this file are those of the new segmentation.

**Since 2026-12-15 every figure of 841260 in this file is of ground truth the brain no longer
has**: its cache was rebuilt with the 100 traced neurons the bucket now holds (13 before), and the
edit experiments were not made again (unedited graph then: 191 merges and 6,406 splits; now 1,279
and 54,354, [`candidate/`](../candidate/README.md)). The stored scores they used are of the
earlier pools, and the rebuilt cache numbers the nodes of the graph anew, so
`results/841260_*_20261127/` cannot be continued, only made again. One tracing of 794495 was
edited in the bucket's `world/` folder, which the capsule reads: its unedited graph now has 83
merges and 7,734 splits where this file says 82 and 7,736. What is owed is listed in
[proofreader_evolve/TODO.md](../proofreader_evolve/TODO.md), section 5; what changed, in
[docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md), "Ground truth
changed in the bucket".

It is a different thing from [`proofreader_evolve/evaluation/`](../proofreader_evolve/evaluation/README.md),
which records how the final policy of a finished evolution run scores on 794495.

| Path | Content | In Git |
|---|---|---|
| `compare_794495_sources.py` | the source comparison script | yes |
| `run_capsule_original.py` | runs the capsule's `main.py` on our inputs, "original" step; `--fragments` evaluates another fragment set; `--segments-only` (2026-11-26, for [`candidate/`](../candidate/README.md)) stops after writing the list of segments under ground truth, without reading a fragment; `--split-places` (2026-11-28, for `candidate/`) also writes `<out>/split_places.csv`, the places the capsule's split count is made of with the fragments at their sides (the capsule's files hold the count per neuron only; its results are the same with and without the option, and the run stops unless the places number its splits for every neuron) and, since 2026-12-01, `<out>/split_sides.csv`, the labeled ground-truth nodes at the edge of each of those places (for [`candidate/discovery/`](../candidate/discovery/README.md), which measures where the two nodes of a split candidate lie) | yes |
| `run_capsule_latest.py` | the same run with the newest `segmentation_skeleton_metrics` (`4d3b20a`, 2026-12-15) in a second environment, `arborist_eval_4d3b20a`; the options of `run_capsule_original.py`, an `--out` of its own ([result](#the-newest-metric-version-beside-the-capsules-2026-12-15-four-brains)) | yes |
| `export_cache_fragments.py` | writes fragments of a labeled cache as SWCs the capsule reads | yes |
| `cut_merge_sites.py` | cuts the cache's fragment graph at merge candidates (`--sites oracle`, or `--sites policy --scores --top` for a run's stored scores; rules `remove`, `detach`) and writes it for the capsule | yes |
| `join_split_candidates.py` | after those cuts (`--merge-sites oracle` or `policy`), joins split candidates: the pairs ground truth names, enumerated again on the cut graph (`--joins oracle`; `--truth labels` or `graph`, `--min-support-um`), or the pool rows a run's stored scores rank highest (`--joins policy --scores --top`, a simplified split stage) | yes |
| `compare_capsule_runs.py` | totals, per-neuron table and shared merge sites of two capsule outputs; `--cuts` relates the sites to the cuts made, apart by the candidates' labels for a policy's cuts | yes |
| `plot_merge_policy_cuts.py` | draws figures of `figure/` from capsule outputs that exist: the capsule's figures before and after a policy's merge cuts | yes |
| `plot_split_policy_joins.py` | the same for a policy's joins, one line per cut depth, and the table of every graph against the unedited one, the upper bound (ground truth's cuts, then its joins: `--oracle-cut`, `--oracle-joined`) in its first rows | yes |
| `plot_oracle_join_examples.py` | pictures of joins that ground truth names, apart by the 50 um support condition: a few joins made in both oracle runs and a few made only without the condition, drawn with the panels of `proofreader_evolve/plotting/plot_error_contexts.py` (image and skeletons, neighbourhood, ground truth, segmentation), with every join's supports | yes |
| `figure/` | for 841260 and for 794495: `<brain>_merge_policy_metrics.png`, `<brain>_merge_policy_sites.png`, `<brain>_split_policy_metrics.png`, `<brain>_split_policy_table.png`, and the plotted numbers in `<brain>_merge_policy.csv` and `<brain>_split_policy.csv` | no (`evaluation/figure/` is ignored; redraw with the scripts) |
| `policy_edit_overview.png` | diagram of how a policy is used here: its stored scores rank the candidates, the top C merge candidates are cut, the top J split candidates are joined, the capsule judges the edited graph (2026-11-23; no results in it) | yes |
| `README.md` | this file, with the results | yes |
| `results/794495_source_comparison_20261104/` | `comparison.json`, `report.md`, `patch_01..03.png` of the audit | no (`results/` is ignored) |
| `results/841260_baseline_alignment_20261127/` | `raw_swcs/` and `cache_graph/` (two capsule outputs), `cache_fragments.zip`, `comparison.txt` | no |
| `results/841260_merge_oracle_20261127/` | `remove0/`, `remove12/`, `detach/`: the cut graph (`fragments.zip`, `.json`, `fragments_cuts.csv`), the capsule's output (`capsule/`), `comparison.txt` | no |
| `results/841260_split_oracle_20261127/` | ten variants (eight `<cut>_<truth>[_s50]`, `remove12_graph_across`, `none_graph`), each with the joined graph (`fragments.zip`, `.json`, `fragments_joins.csv`, `fragments_connections.txt`), `capsule/`, `comparison_with_cut.txt`, `comparison_with_unedited.txt` | no |
| `results/841260_merge_policy_20261127/` | `top<T>/`, six depths: the graph cut at a policy's highest-ranked candidates (`fragments.zip`, `.json`, `fragments_cuts.csv` with rank, score and label), `capsule/`, `comparison.txt`; `depths.txt` | no |
| `results/841260_split_policy_20261127/` | twenty-five graphs `cut<C>_join<J>/` (five cut depths, C = 0 for none, by five join depths): `fragments.zip`, `.json`, `fragments_joins.csv` with rank, score and label, `fragments_connections.txt`, `capsule/`, `comparison_with_unedited.txt`, `comparison_with_cut.txt` | no |
| `results/794495_baseline_alignment_20261127/`, `794495_merge_oracle_20261127/` (`remove12`), `794495_split_oracle_20261127/` (`remove12_labels`, `remove12_labels_s50`), `794495_merge_policy_20261127/`, `794495_split_policy_20261127/` | the same on 794495, in the layout of the 841260 directories; the baseline folder also holds `comparison_with_reference_20261127.txt`, the capsule's figures of the raw SWCs beside the reference metrics | no |
| `results/794495_join_examples_20261127/` | `join_context_kept_794495_level0.png`, `join_context_dropped_794495_level0.png` (four joins each of the two oracle runs of `794495_split_oracle_20261127/`, in the layout of the error-context figures), `examples.csv`, `joins.csv` (every join with both pieces' supports and cable), `summary.json`, `dropped_join_check_20261127.log` (distances of the four dropped examples to the tracings) | no |
| (deleted 2026-11-28) `results/*_20261118/`, `*_2026112[1-3]/` | the same experiments on the segmentations the two brains had until 2026-11-27 (841260 `segment_09_it2`, 794495 its raw segmentation), 53 GB, deleted at the user's word; the dated notes in the sections below quote their figures, the earlier text of this file is in its Git history, and they cannot be made again, the caches they were cut from are gone | no |

Every graph of the `20261127` folders has its logs beside it (`fragments.build.log`,
`fragments.capsule.log`). The result sections below were written again on 2026-11-27 for the
segmentation `unet_tri_denoised_2370000_move_09_segment_09`, which both brains have used since that
day; where a statement comes from the earlier segmentations it says so.

## Where 794495 stands

- It has no role inside an evolution run: not TRAIN, not selection / OOF, not
  development validation or promotion. Launch commands name their brains explicitly.
- Since 2026-11-14 (user decision) the final policy of a finished run is applied to it
  once, as post-analysis. Those figures and the rules of that step are in
  `proofreader_evolve/evaluation/README.md`; they are not fed back to any run.
- It is not an untouched brain. It was used in feature discovery and detector fitting,
  and as a TRAIN brain of evolution runs in 2026-10.
- A formal independent validation protocol has not been designed.
- Its segmentation changed on 2026-11-27 (user decision): from
  `raw.unet_449_792_202_splits_and_merges_831600` to
  `denoised.unet_tri_denoised_2370000_move_09_segment_09`. Cache, pool tables and post-analysis were
  made again that day; everything measured on the brain before belongs to the raw segmentation.

The two tools that read 794495 (the audit and the capsule metrics of the next two
sections) do not touch this: the audit compares data sources, and the capsule metrics
describe the segmentation itself. Both read the ground truth of 794495; neither reads a
label table, a feature table, a score or a model of this repository. The edit experiments
further down run on 841260, a development-validation brain, and do read its candidate
pools and evaluator labels, and since 2026-11-21 a finished run's stored scores. By the plan
794495 comes into them only as the last step, once. On 2026-11-21 the user asked for the same
edits on 794495 as an exploratory look, with the depths tried on the brain itself (made again
on 2026-11-27 on the brain's new segmentation); that is
recorded in the last section, reads the brain's cache, pool tables and stored post-analysis
scores without changing them, and is not the plan's last step. The pictures in
that section also read the brain's image volume and its segmentation, read only.

## Source audit: repository vs capsule

### Why the two sources were compared

The capsule evaluates the Arborist proofreading pipeline on 794495 with its own data
paths. The repository reaches the same brain through different ones:

| | Repository | Capsule |
|---|---|---|
| GT tracings | `gs://allen-nd-goog/ground_truth_tracings/794495/voxel` (cache builder) | `gs://allen-nd-goog/ground_truth_tracings/794495/world/` (`code/main.py`) |
| Image | `s3://aind-open-data/exaSPIM_794495_2026-01-21_14-25-07_processed_2026-07-28_08-24-11/fusion/fused.zarr/` (`configs/image_alignment.json`) | `gs://allen-nd-goog/from_aind/exaSPIM_794495_2026-01-21_14-25-07_training-data/whole-brain-denoised/fused.zarr/0/` (`code/review_merges/build_review.py`) |

Before a figure from one side is set beside a figure from the other, the two have to
describe the same neurons and the same pixels.

### What the script does

`compare_794495_sources.py` makes a small comparison and changes nothing:

- Lists the `voxel/` GT directory and the `world/` GT directory and compares the file
  names.
- Samples three shared neuron files spread across the sorted inventory. Matches SWC
  node IDs, converts voxel xyz with the cache builder's default spacing
  `[0.748, 0.748, 1.0]` um, and compares coordinates, parents and node types.
- Compares the image metadata and one seeded random GT-node-centered patch per sampled
  neuron (48 um per side, level 0, channel and timepoint 0 by default). Pixels are
  compared only when the two grids match; the script fits no registration and
  resamples nothing.
- Reports exact pixel equality, absolute differences, RMSE, Pearson correlation and
  intensity summaries. The three-plane PNGs use common intensity limits for each pair,
  so brightness differences stay visible.

The repository image comes from `configs/image_alignment.json` through the usual
reviewed-source resolver. The capsule's image and GT paths are read from the imported
Python source by AST parsing; the capsule's programs are not executed.

### Run it

In the `panda` environment **on a compute node**, from the repository root:

```bash
/home/zihan.zhang/.conda/envs/panda/bin/python -u \
  evaluation/compare_794495_sources.py --samples 3 \
  --out evaluation/results/794495_source_comparison
```

For an existing allocation, prefix the command with
`srun --jobid=<JOB_ID> --overlap --exact --nodes=1 --ntasks=1 --cpus-per-task=2 --nodelist=<NODE>`.
Normal GCS and S3 read access is required. Existing credential configuration is reused;
no credentials are written into the reports.

Options: `--samples` (default 3), `--radius-um` (24), `--level` (0), `--seed` (0),
`--out`. Outputs are `comparison.json`, `report.md` and `patch_*.png` in the output
directory. The report records the source URIs, the sampled files, the GT objects'
generations and hashes, the image metadata hashes, the seed and the host. The image
metadata hashes describe the headers, **not** the image contents.

### What it cannot show

- It reads the current cloud sources. It does not examine an existing `_add.pkl` cache
  or the data assets attached to the capsule on CodeOcean.
- A few matching patches do not establish that two volumes are equal everywhere, and
  the patches are centered on neurites, not drawn from the whole volume.
- Different intensities do not by themselves prove a registration error.
- No dense segmentation is compared.

### Result of 2026-11-04

Run on **n06** with the defaults (three samples, seed 0, level 0, 24 um radius).

**GT: the same tracings.** Both directories held the same 22 SWC file names. The
sampled neurons N001, N011 and N023 have 920,902 nodes in total; node IDs, parent IDs
and node types matched, and the largest coordinate error after conversion was 0 um.

**Image: the same grid, similar structure, different pixel values.** Shapes, spacing,
translations and the two metadata hashes matched, and all three patches lay fully
inside both volumes (202,800 voxels each).

| GT neuron used as image anchor | Pearson | Exactly equal voxels | Mean absolute intensity difference |
|---|---:|---:|---:|
| N001 | 0.993053 | 10.36% | 2.9916 |
| N011 | 0.984458 | 20.01% | 1.5439 |
| N023 | 0.973548 | 14.53% | 1.5511 |

So the two sides trace the same neurons, and their images show the same structure
without being pixel-identical. The comparison does not say which processing step
produces the intensity difference, and three patches do not prove equivalence
everywhere. It gives no reason to replace the image URI that the repository's features
are computed from: image descriptors read pixel values, and these differ.

Synthetic coordinate and pixel checks of the script and `pyflakes` passed on the
compute node.

### Since the audit

- The comparison has not been rerun. `comparison.json` keeps the GT objects'
  generations and hashes of 2026-11-04, so a later run can tell whether a tracing
  changed.
- The repository's image source for 794495 is still the S3 volume above (checked in
  `configs/image_alignment.json` on 2026-11-18; the alignment receipt was re-recorded
  on 2026-11-11 after a label-only refresh of the cache, which does not touch the
  image).
- Recorded on 2026-11-09 ([docs/stage3_evolution.md](../docs/stage3_evolution.md), image
  sources): that S3 `fused.zarr` is itself a denoised fusion (AIND denoise-net on the
  tiles before flat-field correction and fusion). Both images are therefore processed
  products of the same acquisition, which fits what the patches show; which steps
  differ between them is still not established.

## Capsule metrics of the unproofread segmentation

The capsule's main program computes skeleton metrics for every step of an Arborist
proofreading result that it reads from S3: the segmentation as it was, then after each
correction. We have no Arborist result. We do have what the first step needs: the
ground truth, the fragment SWCs and the segmentation. `run_capsule_original.py` runs the
capsule's `code/main.py` unmodified on them, which gives the capsule's "original" step.
The corrected steps, and the capsule's two other tools, need the output of an Arborist
run and are not covered.

It differs from a run of the capsule on an Arborist result in four ways (details in the
script's docstring):

1. No list of the segments the pipeline kept (`segment_ids.txt`), so no segment is
   dropped.
2. No list of reviewed false-positive merge sites (`ignored_merges.swc`), so no merge
   site is ignored.
3. The fragment SWCs of the Google segmentation hold voxel indices; the capsule expects
   um. They are converted before the capsule's loader sees them. Without this every edge
   counts as omitted (seen in the first test).
4. Fragment SWCs are parsed only for the segment IDs that label a ground-truth node. By
   the code this cannot change a result; it was not checked against an unrestricted run.

One more adaptation applies to a single brain. The folder of 789202's segmentation (since
2026-11-09) stores its `info` object as gzip bytes without `Content-Encoding`, and the capsule's
reader takes it for an invalid path. `run_capsule_original.py` therefore decodes that object on
our side (`scripts/gzip_info_fallback.py`, 2026-11-26) and names the folder in `run_info.json`;
every other folder is read as the capsule reads it. Background:
[docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md).

Run it on a compute node in the capsule's environment `arborist_eval` (never in
`panda`), from the repository root:

```bash
conda activate /allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval
python -u evaluation/run_capsule_original.py --brain 794495 \
    --out evaluation/results/794495_capsule_original
```

Run every ground-truth neuron together. A test with N001 alone counted 8 merges for it;
with all 22 neurons loaded the same neuron has 5. Counts of one neuron depend on which
other neurons are present.

### Result of 2026-11-27 (segmentation `segment_09`, the brain's source since that day)

n08, 14 minutes. The 7,094,284 ground-truth nodes fall in 22,424 segments, and every one of them
has a fragment SWC: the fragments are read from the folder's `swcs_unfiltered/`, which holds every
fragment (the raw segmentation's `swcs/` held only fragments of about 100 um and more, so that
3,980 of its 12,941 segments under ground truth had one). The run is
`results/794495_baseline_alignment_20261127/raw_swcs/`.

Beside it, the repository's reference metrics of the same segmentation
(`metrics_out/794495/denoised.unet_tri_denoised_2370000_move_09_segment_09/`, 2026-11-27, older
metric version, same script):

| | capsule version (`478aede`) | reference (`d76557d`) |
|---|---:|---:|
| Merges, total | 86 | 70 |
| Splits, total | 25,069 | 22,879 |
| Truncations, total | 402 | not reported |
| % merged edges | 11.14 | 11.32 |
| % omit edges | 7.38 | 6.51 |
| % split edges | 0.60 | 0.58 |
| Edge accuracy | 80.88 | 81.59 |

The edge figures are each version's overview averages; the unweighted means over the 22 neurons
are 10.74, 7.91, 0.61 and 80.73 for the capsule's `original_results.csv` and 10.94, 7.04, 0.59 and
81.43 for the reference.

* **Against the raw segmentation** (the result below): two fifths of the merged edges (27.7% to
  11.1%) and of the merges (210 to 86), more than five times the splits (4,656 to 25,069) and more
  omitted edges (2.9% to 7.4%), by the capsule's figures.
* **Merge sites.** Matched one to one within 20 um, 57 sites are in both, 29 only in the capsule
  version and 13 only in the reference; a matched pair is the same place (median distance 1.1
  um), and 100 um adds two pairs. Per neuron the merge counts correlate at 0.86 and are equal for
  6 of 22 neurons.
* **Splits.** The two counts are now close (25,069 against 22,879). On the raw segmentation the
  capsule version counted a third of the reference's. The likely reason is the fragment folder and
  not the metric: the capsule keeps a ground-truth node's label only when a skeleton of the node's
  segment is nearby, two thirds of the segments under ground truth had no skeleton in the raw
  segmentation's pre-filtered folder, and here every one has. This was not traced node by node.
* **Edges.** For 21 of the 22 neurons the shares of merged and omitted edges agree within two
  points; omitted edges are 0.9 points higher in the capsule version on average. The largest
  difference in merged edges is 2.7 points (N006, 1.3% against 4.0%). N004, N019 and N017, which
  differed strongly on the raw segmentation, do not differ here (0.0% against 1.9%, 0.6% against
  1.2%, 30.6% against 30.6%).
* The reference package's per-neuron merge counts are not reproducible from run to run either:
  three runs on these inputs gave the same total of 70 and three different averages over neurons
  (3.42, 3.38, 3.42).

The per-neuron table is `results/794495_baseline_alignment_20261127/comparison_with_reference_20261127.txt`.

### Result of 2026-11-18 (the raw segmentation, the brain's source until 2026-11-27)

n243, 19 minutes (4 of them labeling 7,094,284 ground-truth nodes, about 6 downloading
the 10,000 fragment archives). The ground-truth nodes fall in 12,941 segments, of which
3,980 have a fragment SWC. No archive failed.

Beside it, the repository's reference metrics of the same segmentation
(`metrics_out/794495/`, 2026-10-14), computed in `panda` with the older
`segmentation_skeleton_metrics` (commit `d76557d`) by `notebooks/evaluate_skeleton_metrics.py`:

| | capsule version (`478aede`) | reference (`d76557d`) |
|---|---:|---:|
| Merges, total | 210 | 198 |
| Splits, total | 4,656 | 12,687 |
| Truncations, total | 109 | not reported |
| % merged edges | 27.65 | 29.48 |
| % omit edges | 2.92 | 1.86 |
| % split edges | 0.11 | 0.34 |
| Edge accuracy | 69.31 | 68.32 |

The four edge figures are those of each version's overview file (`*results_overview.txt`), the
package's own average. The unweighted means over the 22 neurons of the capsule's
`original_results.csv`, which the later sections of this file use, are 27.30, 3.23, 0.12 and
69.35.

The run was repeated on 2026-11-21 with the same inputs (for the list of segments under
ground truth). Totals, the 210 merge sites and every edge figure are the same; the merge
count of four of the 22 neurons is not (N003 14 and 13, N006 5 and 6, N008 1 and 3, N018 10 and
8). The capsule's merge count per neuron is not reproducible from run to run; read the total.
A site can move with it: two runs on the cache graph of 802449 (2026-11-26 and 2026-11-28,
[`candidate/`](../candidate/README.md)) both count 162 merges, give four of the sites to
different neurons, and place one of the four 10 um apart on the same segment. Split counts and
edge figures were the same in every repeated run.

**Merge sites.** The totals are close, the sites less so. Matched one to one within
20 um (positions taken from the voxel columns; the reference file's `World` column has
its axes permuted), 147 sites are in both, 63 only in the capsule version and 51 only in
the reference. A matched pair is the same place: the median distance from a capsule
site to the nearest reference site is 1.7 um, and widening the radius to 100 um adds
four pairs. Per neuron the two merge counts correlate at 0.94 and are equal for 4 of 22
neurons. The merge search was rewritten between the two commits; this repository's
`length_v2` merge labels follow the older walk.

**Splits.** The capsule version reports about a third as many and has a separate count
of truncations. The two counts are not the same quantity.

**Edges.** For 19 neurons the shares of merged and omitted edges agree within about two
points. Omitted edges are higher throughout (by 1.1 points on average), as expected: the
capsule keeps a ground-truth node's label only when a skeleton node of the node's own
segment lies within 20 um, and two thirds of the segments under the ground truth have no
skeleton. Three neurons differ strongly in merged edges: N004 (3.2% against 30.6%), N019
(4.1% against 17.4%) and N017 (7.5% against 11.7%). The definition of a merged edge is
the same in both versions (a label shared by two neurons with more than 50 nodes each),
so the difference comes from the relabeling step; which nodes lost their label was not
traced. Until it is, do not read the edge-level figures of these three neurons as a
finding about the segmentation.

**Lengths.** Run length and ERL are not compared. The reference loaded voxel coordinates
without scaling, so its lengths are not in um (N001: 354,311 against 294,442).

The per-neuron table of this comparison was `results/794495_capsule_original_20261118/comparison_with_reference_20261014.txt`;
the folder was deleted on 2026-11-28 with the other results of the replaced segmentations.

### The newest metric version beside the capsule's (2026-12-15, four brains)

The capsule fixes `segmentation_skeleton_metrics` at `478aede`. Its repository has since replaced the
merge search and added a count of self merges (`4d3b20a`, version 5.11.0, 2026-12-08).
`run_capsule_latest.py` runs the capsule with that version in an environment of its own,
`arborist_eval_4d3b20a`, which differs from `arborist_eval` in that one package;
`run_capsule_original.py` in `arborist_eval` is the control, and each arm writes to a folder of its
own. The environment, and the one call of the capsule that had to be adapted, are in the
[capsule README](../external/codeocean/capsule_6960813/README.md#second-local-environment-arborist_eval_4d3b20a-2026-12-15).

```bash
ENV=/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/arborist_eval_4d3b20a
OUT=candidate/results/754610/unedited
PYTHONNOUSERSITE=1 $ENV/bin/python -s -u evaluation/run_capsule_latest.py --brain 754610 --overwrite \
    --split-places --fragments $OUT/fragments.zip --out $OUT/capsule_4d3b20a      # arborist_eval_4d3b20a
python evaluation/compare_capsule_runs.py old=$OUT/capsule new=$OUT/capsule_4d3b20a \
    --out $OUT/capsule_4d3b20a/against_capsule.txt                                # panda
```

Run on the unedited cache graphs of the four search brains of
[`candidate/discovery/`](../candidate/discovery/README.md) (n243 and n245, 2 to 18 minutes a brain).
The control's outputs are those of 2026-11-28 (`candidate/results/<brain>/unedited/capsule/`, not
written again); the new ones lie beside them in `capsule_4d3b20a/` (1.7 GB), each with its comparison,
`against_capsule.txt`. Merge sites are matched one to one within 20 um; the edge figures and ERL are
unweighted means over a brain's neurons, `478aede` first.

| | 754610 | 754612 | 754613 | 802449 | all |
|---|---:|---:|---:|---:|---:|
| Ground-truth neurons | 10 | 10 | 6 | 38 | 64 |
| Merges, `478aede` | 54 | 29 | 17 | 162 | 262 |
| Merges, `4d3b20a` | 147 | 63 | 33 | 318 | 561 |
| Merge sites in both | 41 | 21 | 13 | 149 | 224 |
| only `478aede` | 13 | 8 | 4 | 13 | 38 |
| only `4d3b20a` | 106 | 42 | 20 | 169 | 337 |
| of these, under 100 um of added cable | 60 | 17 | 9 | 145 | 231 |
| Splits, both versions | 3,091 | 2,754 | 1,955 | 18,678 | 26,478 |
| Truncations, both versions | 396 | 298 | 260 | 1,893 | 2,847 |
| Self merges, `4d3b20a` | 74 | 101 | 55 | 657 | 887 |
| % merged edges | 4.11 to 11.58 | 2.25 to 10.69 | 3.97 to 12.63 | 2.78 to 14.22 | |
| Edge accuracy | 73.00 to 65.52 | 64.73 to 56.30 | 75.91 to 67.25 | 77.85 to 66.41 | |
| ERL, um | 2,857 to 2,086 | 3,740 to 3,271 | 4,757 to 3,761 | 1,080 to 811 | |

* **Only the merge side differs.** Splits and truncations are the same for every one of the 64
  neurons, split and omitted edges to four decimals, and both arms read the same inputs (the counts
  of `run_info.json`: neurons, ground-truth nodes, segments, fragments, split places).
* **Twice the merges, most of the old sites among them.** 224 of the 262 sites of `478aede` (85%)
  have a site of `4d3b20a` within 20 um; 38 have none, and whether those moved further or are gone
  was not looked at. Of the 337 sites that only `4d3b20a` reports, 231 add less than 100 um of
  cable. The old search asks for a part of a fragment more than 10 um from the neuron that ends in a
  tip more than 100 um away; the new one (read in the installed source) marks every place where a
  fragment leaves the neuron, a node within 5 um of it beside one further off, and counts the place
  when the part that leaves gets more than 50 um away. So 7 of the old version's 262 sites add less
  than 100 um of cable (the smallest 92 um) and 233 of the new version's 561 (the smallest 45 um).
  The other 106 sites that only `4d3b20a` reports add 100 um or more; what they are was not looked
  at.
* **Self merges are a count of their own**, listed in `original_self_merge_sites.csv` and not part
  of "# Merges": a fragment that joins two places of one neuron whose path along the tracing is more
  than 100 um longer than the fragment's own.
* **Merged edges, edge accuracy and ERL do not compare across the two versions.** Both count every
  ground-truth edge of a fragment with a merge as merged, and the new version flags the fragment of
  a self merge as well (its `_record_site`, read in the installed source). The share of merged edges
  rises by 7.5 to 11.4 points on the four brains and edge accuracy falls by as much, also where no
  merge is counted: on 802449, N033 has no merge in either version and 39 self merges, and its
  merged edges go from 0.00% to 39.72% (N039: none, 22, 0.00% to 33.99%).
* **Limits.** Four brains, and the figures above are of one run a brain; a second run of the four
  the same day gave the same sites and totals. The brains that choose in the candidate discovery
  and 794495 were run later that day for the rule search and have no figure here. Every other
  figure of this file, and every score of a rule search made, are of `478aede`. Since the same day
  two steps of `candidate/` can read the new version's runs beside that (`--metric new`, with the
  capsule also run on the two joined graphs of the four brains), and a rule search can be made by
  either version (since 2026-12-16 the new one where that option is not given; the capsule and
  this file stay at `478aede`); what the present rules' candidates reach of its sites is in section 6 of
  [`candidate/README.md`](../candidate/README.md), since 2026-12-16 on that folder's eight brains
  and with the version's runs on the raw fragment SWCs of the nine.

## Edits judged by the capsule: status and open problems

Aim: apply the merge and split decisions of an evolved policy to a brain's fragment graph and
let the capsule's metrics judge the edited graph. Merges are cut first, and the split stage
works on the graph the cuts left (the user's rule, 2026-11-18). How many cuts and how many
joins to make is to be chosen on development brains and frozen; 794495 is then evaluated
once. Everything is stated for the user's scope of 2026-11-18, the fragments of the cache
(at least 100 um).

![How a policy's scores become merge cuts and joins, and how the capsule judges the edited graph](policy_edit_overview.png)

The diagram shows the procedure in its present form (steps 3 and 4 below); the results are in
the sections that follow.

**A policy has chosen merge cuts (step 3) and, in a simplified form, joins (step 4); no depth
is chosen, and the split stage of the plan is not built.** What exists is the way to evaluate
an edited graph, two upper bounds on 841260 in which ground truth chooses the edits, the
merge cuts of one finished run's policy on 841260 at six depths, and that policy's joins after
none, 144, 288, 578 and 1,445 of those cuts, from scores measured on the unedited graph; and the same
on 794495 (both upper bounds, the policy's cuts and joins), as an exploratory look with the
depths tried on that brain. All of it was first made on 2026-11-18 to 2026-11-23, on the
segmentations the two brains had then, and made again on 2026-11-27 on
`unet_tri_denoised_2370000_move_09_segment_09`, with the same policy scored again on the new
candidate pools. The sections below hold the results of 2026-11-27.

| Step | What | State |
|---|---|---|
| 1 | The cache's fragment graph through the capsule, against the raw SWCs | done: [the cache's fragment graph](#the-caches-fragment-graph-as-the-capsule-sees-it) |
| 2a | Upper bound: cut at every merge candidate labeled as a merge | done: [merge cuts](#merge-cuts-at-the-candidates-that-ground-truth-labels-as-merges) |
| 2b | Upper bound: on the cut graph, join the split candidates that ground truth names | done: [joins](#joins-at-the-split-candidates-that-ground-truth-puts-next-to-each-other) |
| 3 | Merge cuts chosen by a policy's scores, at several depths | done for one policy (2026-11-21, again 2026-11-27): [a policy's cuts](#merge-cuts-at-the-candidates-a-policy-ranks-highest) |
| 4 | Joins chosen by a policy's scores, on the cut graph | simplified form done (2026-11-21, again 2026-11-27; an upper estimate from stored scores): [a policy's joins](#joins-at-the-candidates-a-policy-ranks-highest-after-its-merge-cuts-simplified-step-4); scoring on the cut graph is not built |
| 5 | 794495 once, with the frozen choices | not done. An exploratory look with the depths tried on 794495 itself was made on 2026-11-21 at the user's request and again on 2026-11-27 on the brain's new segmentation: [the same edits on 794495](#the-same-edits-on-794495-an-exploratory-look); it is not this step |

### Open problems

All six come from one brain, 841260; the figures are those of the sections below (segmentation
`segment_09`, 2026-11-27; the same six were found on `segment_09_it2` a week earlier, with
other numbers). The same edits on 794495 show the same mechanisms; its upper bound repeats
problems 2 and 3 (merges 28 to 60 when every named pair is joined; with the 50 um condition
merged edges 0.3% to 5.7%) and still ends better than the unedited graph on every figure, as
do seven of the twenty-five graphs of the policy there, against two on 841260 (problem 6).

1. **The merge labels cover a little more than half of the capsule's merges.** Cutting every
   candidate labeled as a merge takes the capsule's count from 191 to 83. Of the 191 sites, 107
   have such a candidate within 20 um, 49 have a candidate labeled 0 and 35 have no candidate.
   The labels and the capsule's count come from two versions of the merge search; which
   part of the rules differs was not traced. How far the two versions' own site lists are
   apart is counted in [`candidate/`](../candidate/README.md), section 5 (2026-11-28, eight
   brains): on 841260 the older version reports 179 sites and the capsule 191, with 127 in
   common, and a candidate labeled as a merge is at 101 of the 127 and at 7 of the capsule's
   other 64 (by that folder's count since 2026-12-01, a candidate where a cut removes the site's
   merge; 100 and 7 within 20 um). A policy that follows these labels perfectly stops at 83.
   Details: "The reach".
2. **About 5% of the pairs that the split truth names are joins the capsule counts as
   merges.** In 214 of 3,955 joins one of the two fragments labels less than 50 um of the
   neuron. Joining every named pair takes the merges from 83 to 174; without those 214 they
   end at 71. The split truth has no minimum length, while the capsule's merge count takes
   a fragment as part of a neuron only after 50 um. Whether such a fragment is a crossing
   fiber or a side branch that the ground truth does not trace was not looked at in the
   image of 841260. On 794495, where 91 of 4,968 joins are of this kind, four were drawn
   ("What the 50 um condition drops, in pictures"): two joins to a fragment of another
   traced neuron, one piece that runs along the stronger one's bright band 9 um away in z,
   and one true continuation that carries cable off the tracing. Four joins are an
   illustration, not a count.
3. **Joins enlarge the merges that are left.** The capsule counts every ground-truth edge
   of a fragment that has a merge as merged, and joined fragments count as one fragment.
   With the 3,741 joins of the 50 um condition the merge count falls (83 to 71), yet merged
   edges rise from 1.03% to 7.49% and edge accuracy falls below the unedited level (78.80
   against 81.16), while ERL rises fivefold. This follows from problem 1: the more merges
   the cuts miss, the more a join spoils.
4. **A policy's cuts remove merges at a rising price in splits** (step 3, the final merge
   policy of run `precision_20261115_234249_byxx989h`). Every cut adds about two splits,
   right or wrong. Its 144 highest-ranked cuts take the merges from 191 to 136 and add 296
   splits; 1,445 cuts reach 56 merges, below the upper bound of problem 1, and add 3,052
   splits (48%). A merge removed costs 4 to 7 splits up to 144 cuts and 15 to 50 beyond.
   The policy also removes merges that the labels do not have (28 of the capsule's sites
   at 1,445 cuts), which bears on problem 1.
5. **The capsule's figures disagree on how deep to cut and how much to join.** Edge accuracy
   rises with every cut depth, to 83.86 at 1,445 cuts (unedited 81.16), because a wrong cut
   costs almost no edges, and it never rises with a join, because split edges are 0.4% of
   the edges. ERL and the split count do the opposite: the split count improves with every
   join, ERL with the joins until the merges take over (at the deepest join depth it falls
   in four of the five blocks, where 43% to 57% of the edges are merged), and both get worse
   with deep cuts (ERL 922 at 1,445 cuts, unedited 1,162). None of them can choose a depth
   alone.
6. **The split stage of the plan cannot be run from what a run stores.** Stored scores cover
   the candidates between two segments under ground truth (8,889 on 841260) and not those
   between a segment under ground truth and one outside it (17,999), whose joins are what
   the capsule would count as merges; they were measured on the unedited graph; and
   candidates never pair two pieces of one cut fragment. The simplified step 4 is therefore
   an upper estimate. Even so its joins raise the merged edges from the first few hundred
   on, by an amount that depends on how many merges the cuts left (about 2,400 joins: 3.52%
   to 11.12% without cuts, 0.73% to 2.63% after 1,445 cuts), and only two of the twenty-five
   graphs tried are better than the unedited one on all five figures, each with few joins
   (about 600 after 288 cuts, about 1,200 after 578) and one join depth away from losing
   one or two of the five.

### Not decided

* **How an edit is judged.** No figure of the capsule can be read alone (problems 3 and 5),
  and "the share of merged edges must not rise" fails even the upper bound of the joins.
  Suggested, not agreed: merge count, share of merged edges, edge accuracy and split count
  together, ERL for reference.
* **How deep the merge stage cuts and how much the split stage joins.** It follows from the
  judge. On 841260 the joins are cheap only after deep cuts.
* **How the split stage treats a cut.** Most of a policy's cuts are not at a merge (88 of
  144, 1,310 of 1,445). The splits they add can only be undone by joining two pieces of one
  cut fragment, which the split stage does not do unless `--across-cuts` is given; with the
  upper bound's cuts that option brought merges back.
* **Whether to build the split stage on the cut graph.** It needs the scorer to run on an
  edited graph: a candidate table for that graph, the 44 descriptors (16 from the image) for
  its rows, and scores for the candidates that touch a fragment outside ground truth. Nothing
  of this exists; it touches caches and pool tables and waits for the user's go-ahead.
* **Whether the labels change.** Nothing was changed. The merge labels (`length_v2`) and the
  split truth (`candidate_rules.split_truth`) are those the evolution runs were trained and
  measured on. Changing either means new labels and pool tables on every brain
  ([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)), and
  the figures of earlier runs would no longer compare.

## The cache's fragment graph as the capsule sees it

The candidates of this repository point at nodes of the fragment
graph in a labeled cache, so an edit can only be made on that graph, and the capsule then has
to evaluate that graph before and after. The cache's graph is not the raw SWCs: it keeps
fragments of at least 100 um and resamples them at 5 um. The first question is therefore how
the capsule's picture of the cache's graph compares with its picture of the raw SWCs.

```bash
# 1. the raw SWCs (arborist_eval); also writes segments_under_gt.txt
python -u evaluation/run_capsule_original.py --brain 841260 --out <exp>/raw_swcs
# 2. the same segments from the cache (panda)
python -u evaluation/export_cache_fragments.py --brain 841260 \
    --segments <exp>/raw_swcs/segments_under_gt.txt --out <exp>/cache_fragments.zip
# 3. the exported graph (arborist_eval)
python -u evaluation/run_capsule_original.py --brain 841260 \
    --fragments <exp>/cache_fragments.zip --out <exp>/cache_graph
# 4. side by side (either environment)
python evaluation/compare_capsule_runs.py raw=<exp>/raw_swcs cache=<exp>/cache_graph --out <exp>/comparison.txt
```

### Result on 841260 (2026-11-27, segmentation `segment_09`)

841260 is a development-validation brain of the evolution runs, chosen on 2026-11-18 because
its segmentation method was the closest to 794495's (both UNet; since 2026-11-27 both are the
same model). 13 ground-truth neurons, 3,447,287 nodes, labeled by 17,649 segments. Of these,
15,340 have a raw SWC and 6,786 are in the cache; the other 10,863 are shorter than the cache's
100 um or have no skeleton.

| | raw SWCs | cache graph |
|---|---:|---:|
| Merges, total | 203 | 191 |
| Splits, total | 16,551 | 6,406 |
| Truncations, total | 405 | 541 |
| % merged edges, unweighted mean over neurons | 3.26 | 3.52 |
| % omit edges | 10.59 | 14.95 |
| % split edges | 0.84 | 0.37 |
| Edge accuracy | 85.31 | 81.16 |
| ERL, um, mean over neurons | 943 | 1,162 |

**Merges carry over.** Of the 203 merge sites on the raw SWCs, 190 are found again on the
cache graph within 20 um; 13 are lost and 1 is new. The share of merged edges moves by 0.3
points on average and by at most 1.4 for one neuron. A merge edit on the cache graph can be
judged with these metrics, against the cache-graph column as its starting point.

**Splits do not.** The cache graph shows two fifths of the splits. A ground-truth node whose
segment is too short for the cache has no fragment there, so it counts as omitted (plus 4.4
points) instead of sitting between two splits (the net on this brain: the capsule also counts
an unlabeled stretch that borders on one fragment alone as covered, and on two other brains the
cache graph has the fewer omitted edges; [candidate/README.md](../candidate/README.md), "The
capsule's errors per brain"). A split edit on the cache graph can only
join fragments of at least 100 um; on this brain that leaves most of the fragmentation out
of reach, whatever the policy does. A cache with a lower minimum cable length would be
needed to reach it; none was built or evaluated here. The user's choice (2026-11-18): edits
are limited to the fragments of the cache, what is shorter is left out, and every result is
stated for that scope, against the cache-graph column. The 15% of omitted edges cannot
change under any edit.

The two brains differ less than they did before the source change. On 794495 a tenth of the
edges is merged (10.7% on the raw SWCs, 86 merges), on 841260 3.3% (203 merges), and both are
fragmented (25,069 and 16,551 splits on the raw SWCs). On 794495's raw segmentation 27.7% of the
edges were merged and 0.1% split. How many merges to cut and how many splits to join still
cannot be set on one of them and carried to the other.

## Merge cuts at the candidates that ground truth labels as merges

An upper bound, with no policy in it: cut the cache's fragment graph at every merge candidate
whose evaluator label is 1, and let the capsule evaluate the result. It answers how many of
the capsule's merges the candidates can remove at best, what a cut costs in splits, and which
cut rule to use. A candidate says where a merge is, not which arm belongs to the other
neuron, so `cut_merge_sites.py` has two rules:

* `remove`: delete the nodes within `--radius-um` of path length from the site, extended
  around every other branching node inside that neighbourhood. With 12 um this is the
  Arborist pipeline's own rule (`FragmentsGraph.remove_merge_sites` of neuron-proofreader);
  with 0 only the site's node goes. Every arm becomes a fragment of its own.
* `detach`: remove one edge, the one to the arm that continues no other arm (directions over
  30 um of path). The straightest pair of arms stays connected through the site.

```bash
# the cut graph (panda), once per rule
python -u evaluation/cut_merge_sites.py --brain 841260 --sites oracle --rule remove --radius-um 12 \
    --segments <base>/raw_swcs/segments_under_gt.txt --out <exp>/remove12/fragments.zip
# the capsule on it (arborist_eval)
python -u evaluation/run_capsule_original.py --brain 841260 \
    --fragments <exp>/remove12/fragments.zip --out <exp>/remove12/capsule
# against the unedited cache graph (either environment)
python evaluation/compare_capsule_runs.py cache=<base>/cache_graph remove12=<exp>/remove12/capsule \
    --cuts <exp>/remove12/fragments_cuts.csv --out <exp>/remove12/comparison.txt
```

The pieces of a cut fragment are written as SWCs of their own, named `<segment id>.<k>` with
numbers the segment has not used; the capsule assigns a ground-truth node to the nearest
piece of the node's segment. The script refuses a pool that was not built from the present
cache file, and a candidate whose node does not have the row's position, degree and segment.

### Result on 841260 (2026-11-27, segmentation `segment_09`)

The merge pool of 841260 has 130,601 candidates, 145 of them labeled as merges (135
junctions, 10 shaft nodes next to another segment's tip), all on segments under ground truth.
All 145 were cut.

| | unedited | `remove`, 0 um | `remove`, 12 um | `detach` |
|---|---:|---:|---:|---:|
| Merges, total | 191 | 107 | 83 | 122 |
| Splits, total | 6,406 | 6,578 | 6,634 | 6,468 |
| % merged edges, unweighted mean over neurons | 3.52 | 1.26 | 1.03 | 1.56 |
| % omit edges | 14.95 | 14.95 | 14.95 | 14.95 |
| % split edges | 0.37 | 0.37 | 0.38 | 0.37 |
| Edge accuracy | 81.16 | 83.42 | 83.64 | 83.12 |
| ERL, um, mean over neurons | 1,162 | 1,234 | 1,236 | 1,254 |
| Merge sites gone / new (20 um) | | 84 / 0 | 108 / 0 | 71 / 2 |
| Splits added per merge removed | | 2.0 | 2.1 | 0.9 |
| Of the 107 sites with a cut within 20 um, gone | | 82 | 106 | 70 |

**The cut rule.** Where a cut is made, the Arborist rule removes the merge almost always (106
of 107); deleting only the site's node leaves 25 of them, and detaching one arm leaves 37:
the arm that continues no other arm is the foreign one in about two cases of three. The
price of `remove` is two new splits per merge removed, against one for `detach`; the omitted
share does not move although 1,344 nodes are deleted. After the joins of the next section
the Arborist rule stays ahead on everything but the split count.

**The reach.** The cuts remove a little more than half of the capsule's merges, and the cut
rule is not what limits it. The 191 merge sites of the unedited graph, by what lies within 20 um
(the classes are those of [`candidate/`](../candidate/README.md), which counted them with the same
rule until 2026-12-01 and counts since then a candidate where a cut removes the site's merge):

| | sites | still there after `remove`, 12 um |
|---|---:|---:|
| a candidate labeled as a merge | 107 | 1 |
| a candidate of the same segment, labeled 0 (all judgeable) | 49 | 82 of the 84 sites of these two rows |
| no candidate of the segment | 35 | (not counted apart) |

* The 49 are places where a candidate exists and the cache's labels do not call it a merge,
  the 35 places where the candidate rule has nothing. On the `_it2` graph (2026-11-18: 60 and
  32 sites) the first group lay at junctions (36) and shaft nodes (24) and not at ground-truth
  tips, and the second group at nodes of degree 2; that breakdown was not repeated.
* In the other direction, 38 of the 145 cuts have no merge site of the capsule within 20 um
  (34 within 100 um), and of the cache's 167 merge sites 122 have one.

So the cache's merge labels (`length_v2`, a port of the merge walk of the metric version in
`panda`) and the capsule's merge count (segmentation_skeleton_metrics 478aede: fragment nodes
more than 10 um from the ground truth that the fragment labels, in a component anchored by a
tip more than 100 um away) name about 120 common sites; 70 of the capsule's 191 are not in
the labels and 45 of the labels' 167 are not the capsule's. Which part of the two rules
differs was not traced; the site lists of the two metric versions themselves are set side by
side in [`candidate/`](../candidate/README.md), section 5 (406 common sites on eight brains out
of the older version's 620 and the capsule's 755). A policy trained and measured on these labels is aimed at the first
group only; relabeling by the capsule's rule would put a candidate within 20 um of 156 of the
191 sites (`candidate/` takes the capsule's sites as its standard since 2026-11-28 and counts
this on eight brains in its section 3: 563 of 755 sites by that radius; since 2026-12-01 it counts a
candidate where a cut removes the site's merge, 604 of 755, and 1,547 of 1,843 with the 100 neurons
841260 has since 2026-12-15). (A policy's cuts do remove some sites of
the second group all the same: see the section on a policy's cuts.)

Limits: one brain here (the cut of every labeled merge with the Arborist rule was repeated on
794495 on 2026-11-21, last section); ground truth chose the sites, so nothing here measures a
policy.

## Joins at the split candidates that ground truth puts next to each other

The second upper bound, again with no policy in it. The split stage works on the graph that
the merge stage left (the user's rule, 2026-11-18): `join_split_candidates.py` applies the
merge cuts of the section above, enumerates the split candidates again on the cut graph with
the declared rule (`tip_to_any_node|r=80|k=2`, through `candidate_rules.pair_occurrences`),
and joins the candidates that ground truth names, closest first, never closing a loop. A cut
fragment is several pieces of one segment, so a candidate is a pair of pieces; the rule runs
on segment IDs as for the pools, so no join crosses a cut unless `--across-cuts` is given.
Two readings of "ground truth names the pair" (`--truth`):

* `labels`: the repository's split truth (`candidate_rules.split_truth`) carried to pieces: the
  two sides of an edge that the cache classes as a split, or two flanks of an unlabeled
  stretch. A segment that the cache has no fragment of is a label nothing can be joined to.
* `graph`: the same rule on the fragments that exist. A ground-truth node belongs to the
  nearest piece of its segment within 20 um and to nothing when the cache has no fragment of
  the segment, so two fragments on either side of a missing short one are a pair.

```bash
python -u evaluation/join_split_candidates.py --brain 841260 --merge-rule remove --radius-um 12 \
    --joins oracle --truth labels --min-support-um 50 \
    --segments <base>/raw_swcs/segments_under_gt.txt --out <exp>/<name>/fragments.zip      # panda
python -u evaluation/run_capsule_original.py --brain 841260 --fragments <exp>/<name>/fragments.zip \
    --connections <exp>/<name>/fragments_connections.txt --out <exp>/<name>/capsule       # arborist_eval
```

`--connections` hands the capsule the joined segment pairs in the form of a pipeline step's
`connections.txt`; its own label handler then gives a ground-truth node of either segment to
the joined fragment.

### Result on 841260 (2026-11-27, segmentation `segment_09`)

After the Arborist cut (`remove`, 12 um). "50 um" is `--min-support-um 50`, explained below.

| | unedited | cut | `labels` | `labels`, 50 um | `graph` | `graph`, 50 um |
|---|---:|---:|---:|---:|---:|---:|
| Joins made | | | 3,955 | 3,741 | 5,337 | 5,065 |
| Merges, total | 191 | 83 | 174 | 71 | 178 | 61 |
| Merge sites not there before the joins (20 um) | | | 111 | 6 | 130 | 11 |
| Splits, total | 6,406 | 6,634 | 2,554 | 2,785 | 1,444 | 1,723 |
| % merged edges, unweighted mean over neurons | 3.52 | 1.03 | 15.65 | 7.49 | 35.64 | 18.80 |
| % omit edges | 14.95 | 14.95 | 13.44 | 13.52 | 10.79 | 11.01 |
| Edge accuracy | 81.16 | 83.64 | 70.73 | 78.80 | 53.47 | 70.08 |
| ERL, um, mean over neurons | 1,162 | 1,236 | 5,281 | 6,076 | 10,155 | 15,394 |

After the `detach` cut:

| | cut | `labels` | `labels`, 50 um | `graph` | `graph`, 50 um |
|---|---:|---:|---:|---:|---:|
| Joins made | | 3,956 | 3,755 | 5,337 | 5,082 |
| Merges, total | 122 | 215 | 106 | 217 | 95 |
| Splits, total | 6,468 | 2,391 | 2,608 | 1,276 | 1,539 |
| % merged edges | 1.56 | 18.53 | 10.68 | 39.57 | 26.88 |
| Edge accuracy | 83.12 | 67.86 | 75.63 | 49.57 | 62.03 |
| ERL, um | 1,254 | 5,279 | 6,022 | 9,784 | 14,014 |

Two more runs, both `graph` without the 50 um condition: joins on the uncut graph give 263
merges, 1,199 splits, 47.04% merged edges; joins after the Arborist cut with `--across-cuts`
give 199 merges (178 without it), 1,266 splits, 42.07% merged edges, 146 of the 5,480 joins
being between two pieces of one cut fragment.

**A pair that ground truth names is not yet a safe join.** Joining every named pair takes
away three fifths of the splits and more than doubles the merges (83 to 174 under `labels`),
with 111 merge sites that were not there before the joins. The repository's split truth takes
any pair of segments that meet along a neuron; the capsule's merge count takes a fragment as on
the neuron only after 50 um (`MergeCountMetric.min_intersection_length`). With that condition on
both pieces (`--min-support-um 50`) 214 of the 3,955 joins fall away, 6 new merge sites remain,
and the merge count falls (83 to 71). On the `_it2` graph (2026-11-18) the joins that made new
merge sites were looked at: 94 of the 98 new sites had a join within 50 um, and in those joins
the weaker piece labeled a median of 9 um of the neuron's ground truth and had a median of 438
um of cable elsewhere (175 um and 28 um in the other joins), fragments that touch the neuron at
a few ground-truth nodes and run on. That measurement was not repeated on the present graph.

**What the candidates reach.** With the condition, the splits of the cut graph fall from
6,634 to 2,785 under the cache's labels (58%) and to 1,723 when two fragments around a missing
short one also count (74%). Without the condition, 4,048 of the 4,619 `labels` pairs between
existing pieces have a candidate, and 5,525 of the 8,563 `graph` pairs.

**Joins enlarge the merges that are left.** The share of merged edges rises although the
merge count does not: 1.03% to 7.49% (`labels`, 50 um) and to 18.80% (`graph`, 50 um). The
metric counts every ground-truth edge of a fragment that has a merge, so each of the 71 or 61
merges that the cuts did not reach now spoils a longer fragment. Edge accuracy falls below
the unedited level (78.80 and 70.08 against 81.16) while ERL, which gives a merged fragment a
run length of zero, still rises five- to thirteenfold. A split stage therefore pays for every
merge the merge stage left, in proportion to how much it joins; ERL and the split count alone
do not show this.

**Cut rule and cuts.** After the joins the Arborist cut stays ahead of `detach` on merges,
merged edges, edge accuracy and ERL, and behind by about 170 splits. Letting joins cross a
cut brings merges back (199 against 178), which supports keeping them apart.

Limits: one brain; ground truth chose the cuts and the joins, so nothing here measures a
policy; the fragments that label less than 50 um of a neuron were not looked at in the image,
so whether they are crossing fibers or side branches missing from the ground truth is open;
the rise of merged edges was not broken down by fragment; why some merge sites disappear
after joins (18 under `labels`, 50 um) was not traced.

## Merge cuts at the candidates a policy ranks highest

Step 3 of the plan: the merge stage alone, with a policy choosing the sites.
`cut_merge_sites.py --sites policy` cuts the `--top` candidates that a scorer ranks highest,
with the Arborist rule (`remove`, 12 um). The scores are read from a file of a finished run's
`validation_scores/` (the scores of one measured submission on the development-validation
pools), so the policy is not run again. Such a file holds scores only for the rows that
ground truth can judge: a candidate on a segment under ground truth, within 150 um of a
ground-truth node. On 841260 these are 4,929 of the pool's 130,601 candidates. The ranking is
over those rows and no candidate elsewhere is cut. The script refuses a file whose pool or
labels are not those of the present tables. Labels take no part in the choice; each site's
label goes into the cuts file, and `compare_capsule_runs.py --cuts` then reports the cuts
labeled as merges and the cuts labeled 0 apart.

```bash
python -u evaluation/cut_merge_sites.py --brain 841260 --sites policy --top 145 \
    --scores proofreader_evolve/runs/<run>/validation_scores/<file>.npz \
    --rule remove --radius-um 12 --segments <base>/raw_swcs/segments_under_gt.txt \
    --out <exp>/top145/fragments.zip                                              # panda
```

The capsule run and the comparison are those of the oracle cuts above.

### Result on 841260 (2026-11-27, segmentation `segment_09`)

The final merge policy of run `precision_20261115_234249_byxx989h`. The run's own stored scores
(`validation_scores/gen003.npz`, used here on 2026-11-21) belong to the pools of `segment_09_it2`
and the script refuses them now. The run's TRAIN brains did not change, so its final policy
(`best_scorer.py`, the merge policy of generation 3 and the split policy of generation 9) was
scored again on the new validation pools without evolving anything: run
`precision_20261127_174232_ptucfcr7`, zero generations, whose `validation_scores/seed.npz` is the
file used here (the seed of that run is the policy; its figures on TRAIN and on the three
unchanged validation brains equal the original run's). The policy's merge average precision is
0.170 over the five development-validation brains and 0.305 on 841260 (0.152 and 0.256 on the
earlier pools). Six depths, from a quarter of the brain's 145 labeled merges to ten times; a few
of the chosen candidates lie on segments outside the capsule's list and are not cut, hence 144
cuts for the top 145. Run on n08. The last column is the oracle of the earlier section (every
labeled merge, no policy).

| | unedited | top 36 | top 73 | top 145 | top 290 | top 580 | top 1,450 | oracle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cuts made | | 36 | 73 | 144 | 288 | 578 | 1,445 | 145 |
| of them labeled as merges | | 18 | 35 | 56 | 79 | 103 | 136 | 145 |
| of them within 20 um of a merge site of the capsule | | 19 | 36 | 56 | 75 | 95 | 135 | 107 |
| Merges, total | 191 | 172 | 156 | 136 | 117 | 93 | 56 | 83 |
| Merge sites gone / new (20 um) | | 19 / 0 | 36 / 1 | 56 / 1 | 74 / 0 | 98 / 0 | 135 / 0 | 108 / 0 |
| Splits, total | 6,406 | 6,485 | 6,559 | 6,702 | 6,981 | 7,625 | 9,458 | 6,634 |
| % merged edges, unweighted mean over neurons | 3.52 | 3.22 | 3.02 | 2.70 | 2.10 | 1.72 | 0.73 | 1.03 |
| % omit edges | 14.95 | 14.95 | 14.95 | 14.95 | 14.95 | 14.95 | 14.96 | 14.95 |
| % split edges | 0.37 | 0.37 | 0.37 | 0.38 | 0.38 | 0.40 | 0.45 | 0.38 |
| Edge accuracy | 81.16 | 81.46 | 81.66 | 81.98 | 82.57 | 82.93 | 83.86 | 83.64 |
| ERL, um, mean over neurons | 1,162 | 1,164 | 1,158 | 1,155 | 1,184 | 1,099 | 922 | 1,236 |
| Splits added per cut | | 2.2 | 2.1 | 2.1 | 2.0 | 2.1 | 2.1 | 1.6 |
| Splits added per merge removed, since the depth before | | 4.2 | 4.6 | 7.2 | 14.7 | 26.8 | 49.5 | |

Figures (not in Git): `python evaluation/plot_merge_policy_cuts.py` (panda, compute node,
seconds) reads the outputs above and writes `figure/`.
`841260_merge_policy_metrics.png` shows merges, splits, merged edges, edge accuracy, ERL and
the share of cuts at a merge site of the capsule against the number of cuts, with the unedited
graph as a line and the oracle as a single point. `841260_merge_policy_sites.png` shows how
many of the 191 merge sites each depth removes, apart by the label of the candidates cut
nearby. `841260_merge_policy.csv` holds the plotted numbers.

**A cut that hits a merge removes it.** Of the capsule's merge sites with a cut within 20 um,
all are gone at the first three depths (19, 36, 56), and 73 of 75, 93 of 94 and 131 of 133 at
the others, as with the oracle's cuts (106 of 107).

**The policy removes merges that the labels do not have.** Merge sites of the capsule with
only cuts labeled 0 nearby: 3, 6, 9, 13, 15 and 29 at the six depths, all gone but one at the
fourth and one at the last. They belong to the 49 sites of "The reach" where a candidate exists
and the cache's labels do not call it a merge. Among the 144 highest-ranked cuts, 9 of the 88
labeled 0 are at such a site, while about one in a hundred of all candidates labeled 0 is. At
that depth the capsule's count and the labels give the policy the same precision by different
cuts (56 of 144 cuts are at a site of the capsule and 56 are labeled as merges; 9 sites have
only cuts labeled 0 nearby, and 9 cuts labeled as merges have no site nearby). Part of what an
evolution run counts as its false positives are merges for the capsule, and at 1,445 cuts the
merge count (56) is below what cutting every labeled merge reaches (83).

**A cut costs two splits, right or wrong.** 2.0 to 2.2 splits per cut at every depth (1.6 for
the oracle's). Up to 73 cuts a merge removed costs 4 to 5 splits; 7 between 73 and 144 cuts,
15 to 27 beyond, and 50 between 578 and 1,445 cuts.

**The capsule's figures disagree on the depth.** Edge accuracy rises with every depth, to
83.86 at 1,445 cuts, above the oracle's 83.64. A cut that removes a merge frees every
ground-truth edge of the fragment, while a cut elsewhere costs almost no edges: over 1,445
cuts the split edges go from 0.37% to 0.45% and the omitted edges from 14.95% to 14.96%. ERL
moves the other way: within 2% of the unedited value up to 288 cuts (highest there, 1,184)
and down to 922 at 1,445, 21% under the unedited graph; the split count is then 48% higher.
Edge accuracy alone asks for as many cuts as possible, as ERL alone asked for as many joins
as possible in the section above. Neither can choose the depth.

**What this leaves for the split stage.** 88 of the 144 cuts and 1,310 of the 1,445 are not
within 20 um of a merge site of the capsule. The splits they add can only be undone by joining
two pieces of one cut fragment, which `join_split_candidates.py` does not do unless
`--across-cuts` is given; with the oracle's cuts, all at labeled merges, that option brought
merges back. How the split stage treats a cut is open for step 4.

**Against the earlier segmentation.** On `segment_09_it2` (2026-11-21, the run's own scores,
depths 33 to 1,310) the same policy took the merges from 189 to 136 with 130 cuts and to 62
with 1,305, at 1.9 to 2.1 splits per cut. The picture is the same on both segmentations.

Limits: one policy, and one brain here (repeated on 794495, last section);
841260 is a development-validation brain of that run, whose
promotions were decided on its scores on the earlier pools among others, so nothing here
validates the policy; the ranking covers only the rows that ground truth can judge, while a
threshold applied to a whole brain would also cut elsewhere, where the capsule sees nothing;
no depth is chosen.

## Joins at the candidates a policy ranks highest, after its merge cuts (simplified step 4)

Step 4 of the plan is a split stage that enumerates and scores its candidates on the cut
graph. What a finished run stores does not allow that:

* A file of `validation_scores/` holds scores only for the rows that ground truth can judge.
  Of the 571,197 split candidates of 841260, 8,889 pair two segments under ground truth and
  17,999 pair a segment under ground truth with one outside it. The second group has no
  scores (25 rows), and a join of such a pair is what the capsule would count as a merge.
* The scores were measured on the unedited graph. The run's final split scorer reads 52
  columns, 44 of them descriptors (28 from geometry, 16 from the image) that were computed for
  the judgeable rows only. A candidate that a cut creates has none of them.
* A candidate pairs two segments, so two pieces of one cut fragment are never paired and a
  wrong cut cannot be undone.

What the stored scores do allow is an upper estimate. `join_split_candidates.py --joins policy`
takes the `--top` rows of the pool that the scorer ranks highest among the judgeable rows,
drops a row when a cut removed one of its nodes, and joins the rest best first, never closing a
loop. With `--merge-sites policy --merge-scores --merge-top` the merge cuts of the section above
are made first. Nothing is enumerated or scored on the cut graph, and no join to a fragment
outside ground truth is ever proposed.

```bash
python -u evaluation/join_split_candidates.py --brain 841260 \
    --merge-rule remove --radius-um 12 --merge-sites policy --merge-top 1450 \
    --merge-scores proofreader_evolve/runs/<run>/validation_scores/<merge file>.npz \
    --joins policy --top 2431 --scores proofreader_evolve/runs/<run>/validation_scores/<split file>.npz \
    --segments <base>/raw_swcs/segments_under_gt.txt --out <exp>/cut1450_join2431/fragments.zip   # panda
```

`--merge-rule none` joins on the unedited graph. The capsule run is that of the oracle joins
(`--fragments`, `--connections`).

### Result on 841260 (2026-11-27, segmentation `segment_09`)

The final policy of run `precision_20261115_234249_byxx989h`, scored again on the new pools as
described in the section above (`precision_20261127_174232_ptucfcr7/validation_scores/seed.npz`,
one file for both kinds: 8,792 judgeable split rows, 4,051 of them labeled as splits; split
average precision 0.9081 over the five development-validation brains and 0.9148 on 841260). Five
cut depths by five join depths, n08; the join depths are 0.15, 0.3, 0.6, 1 and 1.5 times the
labeled splits, the cut depths none, 1, 2, 4 and 10 times the labeled merges. A row with zero
joins is the graph before the joins.

| Merge cuts first | Joins made | labeled as splits | Merges | Merge sites the joins add (20 um) | Splits | % merged edges | Edge accuracy | ERL, um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| none | 0 | | 191 | | 6,406 | 3.52 | 81.16 | 1,162 |
| | 608 | 603 | 191 | 2 | 5,697 | 4.50 | 80.28 | 1,403 |
| | 1,213 | 1,192 | 193 | 12 | 4,995 | 6.03 | 78.85 | 1,550 |
| | 2,425 | 2,292 | 211 | 40 | 3,742 | 11.12 | 74.13 | 2,629 |
| | 4,000 | 3,328 | 272 | 114 | 2,354 | 27.39 | 59.13 | 4,369 |
| | 5,458 | 3,804 | 329 | 207 | 1,199 | 56.67 | 32.46 | 3,839 |
| 144 | 0 | | 136 | | 6,702 | 2.70 | 81.98 | 1,155 |
| | 606 | 601 | 136 | 2 | 5,997 | 3.53 | 81.23 | 1,392 |
| | 1,209 | 1,188 | 139 | 12 | 5,299 | 4.61 | 80.26 | 1,559 |
| | 2,412 | 2,279 | 156 | 38 | 4,064 | 8.73 | 76.50 | 2,638 |
| | 3,986 | 3,313 | 223 | 114 | 2,676 | 23.85 | 62.66 | 4,227 |
| | 5,489 | 3,793 | 296 | 212 | 1,519 | 53.80 | 35.24 | 3,645 |
| 288 | 0 | | 117 | | 6,981 | 2.10 | 82.57 | 1,184 |
| | 603 | 598 | 117 | 1 | 6,280 | 2.82 | 81.94 | 1,418 |
| | 1,201 | 1,180 | 123 | 11 | 5,593 | 3.60 | 81.26 | 1,597 |
| | 2,393 | 2,260 | 139 | 36 | 4,374 | 7.41 | 77.82 | 2,389 |
| | 3,969 | 3,292 | 207 | 114 | 3,012 | 20.87 | 65.60 | 3,263 |
| | 5,505 | 3,778 | 283 | 210 | 1,846 | 51.69 | 37.20 | 1,618 |
| 578 | 0 | | 93 | | 7,625 | 1.72 | 82.93 | 1,099 |
| | 601 | 596 | 93 | 1 | 6,927 | 2.33 | 82.41 | 1,301 |
| | 1,196 | 1,175 | 99 | 11 | 6,250 | 2.77 | 82.07 | 1,495 |
| | 2,383 | 2,251 | 116 | 35 | 5,041 | 5.50 | 79.70 | 2,264 |
| | 3,963 | 3,286 | 187 | 113 | 3,700 | 16.10 | 70.31 | 3,189 |
| | 5,537 | 3,778 | 286 | 223 | 2,595 | 43.26 | 45.23 | 1,964 |
| 1,445 | 0 | | 56 | | 9,458 | 0.73 | 83.86 | 922 |
| | 590 | 585 | 57 | 1 | 8,779 | 0.86 | 83.83 | 1,051 |
| | 1,166 | 1,146 | 64 | 11 | 8,127 | 1.09 | 83.70 | 1,156 |
| | 2,329 | 2,198 | 81 | 33 | 6,955 | 2.63 | 82.51 | 1,516 |
| | 3,898 | 3,221 | 152 | 109 | 5,652 | 7.68 | 78.65 | 1,955 |
| | 5,513 | 3,718 | 265 | 228 | 4,612 | 22.03 | 66.05 | 2,022 |

Figures (not in Git): `python evaluation/plot_split_policy_joins.py` (panda, compute node)
writes `figure/841260_split_policy_metrics.png`, the same figures against the number of joins
with one line per cut depth (one hue, darker with more cuts); `figure/841260_split_policy_table.png`, this table as an image
with the unedited graph as its first row, the upper bound of the two earlier sections after
it (ground truth's cuts alone, then its joins under `labels` with and without the 50 um
condition; `--oracle-cut`, `--oracle-joined`), every figure marked better or worse than
the unedited graph's and the policy's rows that are better on all five framed in red (the upper
bound's rows are never framed: ground truth chose their edits); and
`figure/841260_split_policy.csv`.

**The first thousand joins add few merges; later ones add many.** The joins add 1 or 2 merge
sites at about 600 joins, 11 or 12 at 1,200, 33 to 40 at 2,400, 109 to 114 at 4,000 and 207 to
228 at 5,500, nearly the same after every cut depth. The joins that the labels call wrong number
5, 21, 133, 672 and 1,654 at these depths without cuts. Ground truth's own 3,955 joins under
`labels` add 111 sites (section above), about as many as the policy's 4,000 joins (114), of
which 3,328 are labeled as splits; which joins make the sites was not traced.

**Joins pay for the merges that are left, as the oracle's did.** Without cuts, 2,425 joins take
the merged edges from 3.52% to 11.12% and the edge accuracy from 81.16 to 74.13, with 40 new
merge sites. After 1,445 cuts about as many joins (2,329) end at 2.63% and 82.51, and the depths
between fall in order (8.73%, 7.41% and 5.50% after 144, 288 and 578 cuts). How much a join
costs depends on how many merges the cuts left, far more than on the join itself.

**Edge accuracy never rises with a join.** At best it stays nearly level (83.86 to 83.83 for the
first 590 joins after 1,445 cuts, 83.70 after 1,166); everywhere else it falls. Split edges are
0.4% of the edges, so repairing splits can gain no more than that, while every enlarged merge
costs a whole fragment. The split count falls with every join at every cut depth. ERL rises with
the joins up to about 4,000 and then falls in four of the five blocks (after 288 cuts from 3,263
to 1,618), where the joins leave 43% to 57% of the edges merged; after 1,445 cuts, with 22%
merged, it still rises. Edge accuracy rewards cuts and cannot reward a join; the split count
rewards every join, and ERL rewards joins until the merges take over. No single figure of the
capsule can choose either depth.

**Cuts and joins together.** The unedited graph has 191 merges, 6,406 splits, 3.52% merged
edges, edge accuracy 81.16 and ERL 1,162. Two of the twenty-five graphs are better on all
five figures:

| Cuts | Joins | Merges | Splits | % merged edges | Edge accuracy | ERL, um |
|---:|---:|---:|---:|---:|---:|---:|
| 288 | 603 | 117 | 6,280 | 2.82 | 81.94 | 1,418 |
| 578 | 1,196 | 99 | 6,250 | 2.77 | 82.07 | 1,495 |

More cuts leave room for more joins before the merged edges pass the unedited graph's: about
600 joins after 288 cuts, about 1,200 after 578. After 144 cuts the first join depth already
passes it by a hundredth of a point (606 joins: 3.53% against 3.52%, the other four figures
better). Each of the two is one join depth away from losing a figure: at 1,201 joins after 288
cuts the merged edges are at 3.60%, worse than unedited, with the edge accuracy still ahead
(81.26); at 2,383 joins after 578 cuts the merged edges are at 5.50% and the edge accuracy at
79.70, both worse. The gains are in merges (down by two fifths and by a half) and ERL (up by
22% and 29%); splits fall by 2%. After 1,445 cuts no graph is better on all five. With 2,329
joins: 81 merges, 2.63%, 82.51 and 1,516, better on four figures with 9% more splits (6,955);
with fewer joins the splits are further above the unedited graph's and ERL is below it. With
3,898 joins: 152 merges, 5,652 splits and ERL 1,955, but 7.68% merged edges and edge accuracy
78.65, both worse than unedited; a join depth between these two was not run. Without cuts every
join depth is worse than unedited on merged edges and edge accuracy, and none has fewer merges.

**The cuts take few candidates away.** A cut removed a node of 24 of the 6,077 highest-ranked
rows after 144 cuts, of 53 after 288, 67 after 578 and 146 after 1,445. Many joins touch a
piece of a cut fragment (429 of 5,489, 760 of 5,505, 1,272 of 5,537 and 2,129 of 5,513).

**Against the result of 2026-11-21 (the brain's earlier segmentation).** The findings above are
those of the earlier run with other figures, with two differences. Three graphs were then better
on all five figures (130 cuts with 499 joins, 260 with 497, 522 with 986), now two. And ERL then
rose with every join; the deepest join depth of that run (4,835 joins without cuts) left 40% of
the edges merged, where this run's leaves 57%.

Limits: an upper estimate, for the three reasons at the head of this section; above all the
17,999 candidates that pair a fragment under ground truth with one outside it are never joined
here, and a split stage on a whole brain would join some of them; one policy, and one brain
here, a development-validation brain of that run (repeated on 794495 the same day, last
section); no depth is chosen, and the depths are multiples of the labeled positives fixed before
the graphs were made; why some merge sites disappear after joins (up to 69) was not traced, as
with the oracle's joins; the twenty-five outputs take 12 GB.

## The same edits on 794495: an exploratory look

At the user's request the procedure above was repeated on 794495 on 2026-11-21 to 23: the cache
graph through the capsule, the oracle merge cut, the oracle joins on the graph it leaves, a
policy's merge cuts at six depths, and its joins (simplified step 4) after four of them. On
2026-11-27 the user replaced the brain's segmentation (raw
`unet_449_792_202_splits_and_merges_831600` by
`denoised.unet_tri_denoised_2370000_move_09_segment_09`, the model of the other three brains
with a denoised segmentation) and asked for the results to be made again on it. This section
holds the results of 2026-11-27; the paragraph "Against the first look" near its end compares
them with the earlier ones.

**This is not the single evaluation of step 5.** The first look tried its depths on 794495
itself, "with full knowledge" in the user's words, to see what the edits do on the brain. The
second look uses the multiples of the labeled positives that the first one ended with, the same
as on 841260 (cuts at 0.25, 0.5, 1, 2, 4 and 10 times the labeled merges; joins at 0.15, 0.3,
0.6, 1 and 1.5 times the labeled splits, after none, 1, 2, 4 and 10 times the labeled merges in
cuts), fixed before any graph was made. Nothing was chosen for an evaluation either time, and a
later evaluation with frozen choices would no longer be a first look. The brain's cache, pool
tables and alignment receipt were rebuilt for the new segmentation that day, with the user's
go-ahead ([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md));
the edits here only read them.

The policy is the final one of run `precision_20261115_234249_byxx989h`. Its scores on 794495
are those of the post-analysis of 2026-11-27 (`proofreader_evolve/evaluation/`, evaluation run
`precision_20261127_204409_z5d4t1_n`, `validation_scores/seed.npz`; the seed of that run is the
final policy): merge average precision 0.0838 over 6,852 judgeable rows of 56,735 with 64
labeled merges, split 0.9154 over 11,047 judgeable rows of 302,077 with 5,138 labeled splits.
The scripts refuse the file unless pool and labels are the present ones; they were. That folder
keeps the artifacts of one evaluation at a time, so the file goes with the next post-analysis;
its SHA-256 is in the `fragments.json` of every graph cut or joined with it. Run on n08, 36
runs of the capsule.

**Baseline.** 22 ground-truth neurons; 22,424 segments under ground truth, 8,115 of them in the
cache. As on 841260, the cache graph gives the capsule the merges of the raw SWCs and a third of
their splits: fragments under 100 um are not in the cache, and what they covered counts as
omitted instead of split.

| | raw SWCs | cache graph |
|---|---:|---:|
| Merges, total | 86 | 82 |
| Splits, total | 25,069 | 7,736 |
| % merged edges, unweighted mean over neurons | 10.74 | 10.93 |
| % omit edges | 7.91 | 11.04 |
| % split edges | 0.61 | 0.23 |
| Edge accuracy | 80.73 | 77.80 |
| ERL, um, mean over neurons | 4,853 | 5,473 |

80 merge sites are in both within 20 um, 6 only on the raw SWCs, 2 only on the cache graph. The
raw SWCs are those of the folder `swcs_unfiltered`, which the cache is built from.

**Merge cuts** (`remove`, 12 um), against the cache graph:

| | unedited | top 16 | top 32 | top 64 | top 128 | top 256 | top 640 | oracle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cuts made | | 16 | 32 | 64 | 128 | 256 | 639 | 64 |
| of them labeled as merges | | 3 | 3 | 10 | 16 | 25 | 38 | 64 |
| of them within 20 um of a merge site of the capsule | | 4 | 4 | 11 | 18 | 27 | 40 | 56 |
| Merges, total | 82 | 79 | 79 | 72 | 66 | 56 | 46 | 28 |
| Merge sites gone / new (20 um) | | 4 / 1 | 4 / 1 | 11 / 1 | 18 / 2 | 28 / 2 | 38 / 2 | 55 / 1 |
| Splits, total | 7,736 | 7,790 | 7,860 | 7,992 | 8,262 | 8,719 | 9,805 | 7,899 |
| % merged edges | 10.93 | 10.72 | 9.98 | 8.75 | 6.72 | 4.52 | 1.78 | 0.34 |
| % omit edges | 11.04 | 11.04 | 11.04 | 11.04 | 11.04 | 11.04 | 11.05 | 11.04 |
| Edge accuracy | 77.80 | 78.02 | 78.75 | 79.98 | 82.01 | 84.19 | 86.91 | 88.39 |
| ERL, um | 5,473 | 5,477 | 5,548 | 5,527 | 4,837 | 4,435 | 3,590 | 8,524 |
| Splits added per cut | | 3.4 | 3.9 | 4.0 | 4.1 | 3.8 | 3.2 | 2.5 |

* Right cuts are worth a great deal on this brain. The oracle's 64 cuts take the merges from
  82 to 28, the merged edges from 10.9% to 0.3%, the edge accuracy from 77.8 to 88.4 and the
  ERL from 5,473 to 8,524, for 2% more splits. Labels and capsule agree better than on 841260:
  57 of the capsule's 82 merge sites have a labeled cut within 20 um (107 of 191 there).
* The policy does not reach that edge accuracy with ten times as many cuts, and pays in
  fragmentation: at 639 cuts the merged edges are at 1.8% and the edge accuracy at 86.9, with
  27% more splits (9,805) and an ERL of 3,590, 34% under the unedited graph. At the oracle's
  number of cuts it has 72 merges, 8.8% merged edges and an ERL of 5,527. Of its cuts, 25% are
  at a merge site of the capsule at 16 and 6% at 639.
* ERL holds up to 64 cuts (5,477, 5,548, 5,527 against 5,473) and falls from 128 on. A cut
  adds three to four splits, against two on 841260.
* Few merge sites appear after the cuts (1 or 2 at every depth, 1 with the oracle's).
* The policy finds few merges beyond the labels here: sites removed by cuts labeled 0 only are
  1, 1, 1, 2, 2 and 2 at the six depths.

**Upper bound of both stages**: the oracle's 64 cuts, then the joins that ground truth names
among the split candidates of the cut graph (`--joins oracle --truth labels`, with and without
`--min-support-um 50`, as on 841260):

| | unedited | cut | `labels`, 50 um | `labels` |
|---|---:|---:|---:|---:|
| Joins made | | | 4,878 | 4,968 |
| Merges, total | 82 | 28 | 25 | 60 |
| Merge sites not there before the joins (20 um) | | | 4 | 42 |
| Splits, total | 7,736 | 7,899 | 2,821 | 2,712 |
| % merged edges | 10.93 | 0.34 | 5.65 | 17.61 |
| % omit edges | 11.04 | 11.04 | 9.75 | 9.72 |
| Edge accuracy | 77.80 | 88.39 | 84.50 | 72.57 |
| ERL, um | 5,473 | 8,524 | 31,372 | 21,088 |

* With the 50 um condition the upper bound is better than the unedited graph on all five
  figures: 25 merges against 82, about a third of the splits, merged edges 5.7% against 10.9%,
  edge accuracy 84.5 against 77.8 and an ERL 5.7 times as long. On 841260 the same graph is
  better on three (merged edges and edge accuracy are worse there).
* Against the cut graph the joins still cost what they cost on 841260. The merge count hardly
  moves (28 to 25), yet merged edges rise from 0.3% to 5.7% and edge accuracy falls from 88.4
  to 84.5, because the merges that the cuts did not reach now sit on longer fragments. Four of
  the 22 neurons carry three quarters of the rise (N011 1.6% to 31.5%, N005 0.1% to 21.3%,
  N009 0.9% to 21.1%, N006 0.03% to 17.8%).
* Without the condition the joins bring merges back, as on 841260 (83 to 174 there): 28 to
  60, 42 merge sites that were not there before, merged edges 17.6% and edge accuracy 72.6,
  both worse than unedited. The two graphs differ by 90 joins.
* What the candidates reach: with the condition the splits of the cut graph fall from 7,899 to
  2,821 (64%). Of the pairs that ground truth names between existing pieces, 5,048 of 5,626
  have a candidate with the condition and 5,140 of 5,800 without.

**What the 50 um condition drops, in pictures.** `plot_oracle_join_examples.py`
rebuilds the cut graph and measures, for every join made without the condition, how much of
the naming neuron each of the two pieces labels (`results/794495_join_examples_20261127/`:
`joins.csv`, `summary.json`). Of the 4,968 joins, 4,877 are also made with the condition and
91 are not; one join of the run with the condition is skipped as a loop in the other run,
hence the difference of 90.

| | made in both runs (4,877) | only without the condition (91) |
|---|---:|---:|
| Weaker piece: um of the naming neuron it labels, median | 207 | 8 |
| Weaker piece: cable, median, um | 203 | 234 |
| Weaker piece: cable beyond what it labels, median, um | 0 | 230 |
| Weaker piece labels more than one neuron | 26 | 39 |
| Gap of the join, median, um | 8.2 | 7.6 |

`join_context_kept_794495_level0.png` and `join_context_dropped_794495_level0.png` draw four
joins of each group in the layout of the error-context figures
(`proofreader_evolve/plotting/plot_error_contexts.py`, whose panels the script uses as they
are): one column per join, and as rows the level-0 image patch (60 um, XY maximum projection;
the cache's reviewed S3 volume) with the two pieces' skeletons, the two pieces within 150 um
with the patch's footprint, the ground truth in the same voxel box (one colour per neuron), and
the dense segmentation in the same box. Blue is the piece that labels more of the neuron,
orange the one that labels less; the ground truth's colours follow the order in which the
neurons appear in the box and say nothing about which neuron names the pair. Within a group
the joins are ordered by the weaker piece's support and taken at the quantiles 1/8, 3/8, 5/8,
7/8, so they are not picked by eye (`examples.csv`). In the four kept columns both pieces lie
on one neuron's ground truth on either side of the gap. In the four dropped ones the weaker
piece labels 4, 4, 12 and 33 um of the naming neuron; the distances below are measured between
the pieces' skeleton nodes and the tracings (2026-11-27, a one-off check whose output is
`dropped_join_check_20261127.log` in that folder; the stronger piece stays within 4 um of its
tracing in all four, 1.1 to 1.4 um at the median):

1. N010, 4 um. The weaker piece (1,007 um) is a fragment of another traced neuron, N011: it
   labels 997 um of N011 and all of its 232 nodes are within 3 um of N011's tracing. N010's
   tracing crosses it, and one tracing node falls in its segment; 20 um along the piece from
   the join it is 16 to 23 um from N010's tracing. The join would merge N010 with N011.
2. N003, 4 um. The weaker piece (126 um) runs along the same bright band as the stronger one
   in the XY projection, and one tracing node falls in its segment. It is 9 to 12 um from the
   tracing for most of its length, 5 um in XY and 9 um in z at the median, and 2 to 7 um about
   40 um from the join; 15 of its 29 nodes are further than 10 um from every tracing. Two
   fibres stacked in z and one fibre segmented twice are both possible; the picture does not
   decide.
3. N009, 12 um. The weaker piece (2,615 um) is a fragment of another traced neuron, N007: it
   labels 2,647 um of N007 and all of its 601 nodes are within 5 um of N007's tracing. The two
   tracings run side by side at the join, where three tracing nodes of N009 fall in its
   segment; 30 um along the piece from the join it is about 20 um from N009's tracing and
   from 200 um on more than 30 um. The join would merge N009 with N007.
4. N015, 33 um. The tracing runs from the stronger piece onto the weaker one, which stays
   within 3 um of it for 30 um; a tip of the tracing lies 8 um from the piece, 44 um along it
   from the join. The weaker piece is 259 um: the rest leaves the tracing (9 to 18 um from it
   at 50 um from the join, 25 to 28 um at 150 um) and is on no traced neuron. The join is a
   true continuation that carries a fibre the tracing does not follow.

These are four joins of 91, an illustration and not a count.

**Joins** (simplified step 4, the same upper estimate), after none, 64, 128, 256 and 639
cuts. Of the brain's 302,077 split candidates, 11,058 pair two segments under ground truth and
3,929 pair a segment under ground truth with one outside it; the stored scores cover the first
group (11,044 rows) and three rows of the second.

| Merge cuts first | Joins made | labeled as splits | Merges | Merge sites the joins add (20 um) | Splits | % merged edges | Edge accuracy | ERL, um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| none | 0 | | 82 | | 7,736 | 10.93 | 77.80 | 5,473 |
| | 771 | 760 | 80 | 1 | 6,840 | 10.88 | 77.93 | 7,842 |
| | 1,540 | 1,507 | 83 | 5 | 5,960 | 12.98 | 75.93 | 9,313 |
| | 3,077 | 2,887 | 99 | 24 | 4,329 | 18.74 | 70.51 | 12,105 |
| | 5,052 | 4,253 | 120 | 56 | 2,436 | 33.09 | 56.97 | 21,883 |
| | 6,715 | 4,766 | 193 | 139 | 1,098 | 60.08 | 31.94 | 8,703 |
| 64 | 0 | | 72 | | 7,992 | 8.75 | 79.98 | 5,527 |
| | 770 | 759 | 71 | 1 | 7,104 | 10.11 | 78.69 | 7,208 |
| | 1,538 | 1,505 | 74 | 5 | 6,229 | 11.96 | 76.95 | 8,648 |
| | 3,075 | 2,884 | 90 | 24 | 4,617 | 17.08 | 72.16 | 11,188 |
| | 5,056 | 4,251 | 115 | 59 | 2,707 | 30.88 | 59.15 | 20,624 |
| | 6,759 | 4,774 | 192 | 148 | 1,345 | 55.00 | 36.95 | 20,492 |
| 128 | 0 | | 66 | | 8,262 | 6.72 | 82.01 | 4,837 |
| | 768 | 757 | 66 | 1 | 7,378 | 8.64 | 80.16 | 6,360 |
| | 1,535 | 1,502 | 69 | 5 | 6,505 | 10.36 | 78.55 | 7,616 |
| | 3,070 | 2,879 | 85 | 24 | 4,914 | 14.45 | 74.78 | 9,735 |
| | 5,058 | 4,246 | 110 | 58 | 3,040 | 28.65 | 61.36 | 17,487 |
| | 6,801 | 4,780 | 191 | 150 | 1,563 | 52.12 | 39.81 | 20,249 |
| 256 | 0 | | 56 | | 8,719 | 4.52 | 84.19 | 4,435 |
| | 766 | 755 | 56 | 1 | 7,839 | 5.95 | 82.83 | 5,969 |
| | 1,528 | 1,495 | 60 | 6 | 6,982 | 7.27 | 81.61 | 6,924 |
| | 3,057 | 2,867 | 76 | 25 | 5,398 | 10.43 | 78.78 | 8,998 |
| | 5,049 | 4,238 | 104 | 60 | 3,552 | 23.21 | 66.77 | 14,921 |
| | 6,853 | 4,780 | 191 | 159 | 2,042 | 48.18 | 43.64 | 18,515 |
| 639 | 0 | | 46 | | 9,805 | 1.78 | 86.91 | 3,590 |
| | 761 | 750 | 46 | 1 | 8,936 | 2.46 | 86.30 | 4,390 |
| | 1,519 | 1,486 | 50 | 6 | 8,088 | 3.56 | 85.30 | 4,986 |
| | 3,036 | 2,846 | 68 | 27 | 6,527 | 5.95 | 83.23 | 6,099 |
| | 5,031 | 4,216 | 99 | 64 | 4,711 | 15.17 | 74.75 | 9,129 |
| | 6,950 | 4,779 | 189 | 164 | 3,298 | 34.66 | 56.93 | 13,801 |

* Seven of the policy's twenty-five graphs are better than the unedited one on all five
  figures (unedited: 82 merges, 7,736 splits, 10.93% merged edges, edge accuracy 77.80, ERL
  5,473):

  | Cuts | Joins | Merges | Splits | % merged edges | Edge accuracy | ERL, um |
  |---:|---:|---:|---:|---:|---:|---:|
  | none | 771 | 80 | 6,840 | 10.88 | 77.93 | 7,842 |
  | 64 | 770 | 71 | 7,104 | 10.11 | 78.69 | 7,208 |
  | 128 | 768 | 66 | 7,378 | 8.64 | 80.16 | 6,360 |
  | 128 | 1,535 | 69 | 6,505 | 10.36 | 78.55 | 7,616 |
  | 256 | 1,528 | 60 | 6,982 | 7.27 | 81.61 | 6,924 |
  | 256 | 3,057 | 76 | 5,398 | 10.43 | 78.78 | 8,998 |
  | 639 | 3,036 | 68 | 6,527 | 5.95 | 83.23 | 6,099 |

  More cuts leave room for more joins, as on 841260: the first join depth after none or 64
  cuts, the first two after 128, the second and third after 256, the third after 639. Before
  that range the cuts' splits are not yet bought back (after 639 cuts, 1,519 joins leave 8,088
  splits and an ERL of 4,986); after it the merges take over (after 639 cuts, 5,031 joins: 99
  merges, 15.17% merged edges, edge accuracy 74.75).
* The widest margins on merged edges and edge accuracy are after 639 cuts with 3,036 joins:
  5.95% against 10.93% and 83.23 against 77.80, with 17% fewer merges, 16% fewer splits and an
  ERL 11% longer. Its merged edges and edge accuracy are near the upper bound's (5.65%, 84.50);
  its merges, splits and ERL are far from it (25, 2,821 and 31,372 there).
* Without cuts the first 771 joins leave the merge figures where they were (merges 82 to 80,
  merged edges 10.93% to 10.88%, edge accuracy 77.80 to 77.93) and every deeper join depth
  makes them worse (1,540 joins: 12.98% and 75.93; 6,715 joins: 60.1% merged edges, edge
  accuracy 31.9). On 841260 the first join depth already raised the merged edges (3.52% to
  4.50%). Why the first joins cost less here was not traced.
* The depths were fixed before the graphs were made, as multiples of the labeled positives.
  The grid of multiples is the one the first look arrived at on this brain, the scores are an
  upper estimate (no join reaches a fragment outside ground truth), and it is one policy on
  one brain: the seven graphs show that the policy's edits can end better than the unedited
  graph on every figure over a range of depths here, and they are not an evaluation.
* ERL is not monotone in the joins. At the last join depth it falls without cuts (21,883 to
  8,703, with 60% of the edges merged) and stops rising after 64 cuts (20,624 to 20,492); after
  128, 256 and 639 cuts it still rises, with 52%, 48% and 35% merged.
* The joins add merge sites as on 841260: 1, 5 or 6, 24 to 27, 56 to 64 and 139 to 164 at the
  five depths. A cut removed a node of 13, 22, 39 and 74 of the 7,707 highest-ranked rows after
  64, 128, 256 and 639 cuts.

What the two brains have in common: a cut that hits a merge removes it, joins enlarge the
merges that are left, edge accuracy rewards cuts and ERL rewards joins. What differs: 794495
has fewer merges that hold more of the edges (82 with 10.9%, against 191 with 3.5% on 841260),
so right cuts move the edge figures by ten points; its ERL is nearly five times as long, and a
cut costs three to four splits instead of two. The policy's edits end better than the unedited
graph on every figure in seven of the twenty-five graphs, against two on 841260. With
ground truth choosing both stages the edited graph of 794495 is better than the unedited one on
every figure by wide margins; the policy's best graph comes near that bound on merged edges and
edge accuracy and stays far from it on merges, splits and ERL.

**Against the first look (2026-11-21 to 23, the brain's raw segmentation).** The two looks are
on different fragment graphs, with the same policy and the same ground truth, and their figures
do not compare one to one. The cache graph then had 202 merges holding 27.4% of the edges, 4,556
splits and an ERL of 10,511; now 82 merges with 10.9%, 7,736 splits and 5,473. The oracle's cuts
ended at 5.4% merged edges then and at 0.3% now, and with its joins (50 um) at 18.0% and 5.7%,
both times better than the unedited graph on all five figures. The policy's cuts cost ERL from
the first depth then (10,511 to 7,228 at 43 cuts) and hold it up to 64 cuts now. Without cuts
every join depth then made the merged edges worse; the first one does not now. One of the
policy's twenty-five graphs was better than the unedited one on all five figures then, by narrow
margins (692 cuts with 2,443 joins: merged edges 25.98% against 27.36%); seven are now.

Figures (not in Git), drawn by the two plotting scripts with `--unedited`, `--policy` or
`--cuts`, `--oracle`, `--joined`, and for the table `--oracle-cut`, `--oracle-joined`, pointed
at the results of 794495: `figure/794495_merge_policy_metrics.png`,
`794495_merge_policy_sites.png`, `794495_split_policy_metrics.png`, `794495_split_policy_table.png`
(the upper bound in its first rows) and the two CSV files.

Limits: those of the two sections above (stored scores, judgeable rows only, joins an upper
estimate, no join to a fragment outside ground truth); one policy; the grid of depths comes
from the first look on this brain; 794495 was used in discovery and detector fitting and as a
TRAIN brain of earlier runs; the upper bound's joins were run for `labels` only, not for
`graph`, `detach` or `--across-cuts`; the outputs take about 33 GB
(`results/794495_*_20261127/`).
