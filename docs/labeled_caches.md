# Labeled caches: data preparation

*Part of the [exa-spim-agent](../README.md) documentation.*

The caches consumed by every stage are built once per brain and minimum cable
length (MCL) and checked against the official
[`segmentation-skeleton-metrics`](https://github.com/AllenNeuralDynamics/segmentation-skeleton-metrics)
results:

```text
same source brain + segmentation
        |
        +--> python -m labeled_cache: base .pkl --> labels --> policy --> _add.pkl -+
        |                                                                         |
        +--> evaluate_skeleton_metrics.py ----> official results.csv ------------+
                                                                                  |
                                                                                  v
                                                             verify_add_cache_metrics.py
```

Run the pipeline in the `panda` conda environment. Cloud-reading steps require
GCS credentials in `configs/allen-nd-goog-f5d46dbfa2cd.json`.
Run every Python command on a compute node. Use explicit development-brain lists:
794495 has no development role (since 2026-11-14 it is used only for post-analysis of
finished evolution runs), and legacy all-cache defaults do not enforce that. See the
[current split](stage3_evolution.md#32-prepare-tables-and-launch-a-run).

## A1. Generate the base cache

Run [`notebooks/load_skeletons.py`](../notebooks/load_skeletons.py), selecting the
brain and minimum cable length with command-line arguments, for example:

```bash
python notebooks/load_skeletons.py --brain-id 802449 --min-cable-length 100
```

It reads the GT and UNet-fragment SWCs, constructs two `SkeletonGraph` objects,
and writes:

```text
cache/dataset_cache_<brain>_mcl<N>.pkl
```

This base cache contains skeletons but no baked-in error labels.

## A2. Generate the official reference metrics

Run
[`notebooks/evaluate_skeleton_metrics.py`](../notebooks/evaluate_skeleton_metrics.py)
for the same brain (panda env, compute node):

```bash
python -u notebooks/evaluate_skeleton_metrics.py --brains 802449
```

It runs the official `segmentation-skeleton-metrics` package and writes:

```text
metrics_out/<brain>/<segmentation_id>/results.csv
metrics_out/<brain>/<segmentation_id>/merge_sites.csv
```

This step is independent of the cache. It produces the canonical answers used
to validate the labeled cache later.

## A3. Generate the labeled `_add.pkl`

Run from the repository root (panda, compute node):

```bash
python -m labeled_cache --brains 802449 --mcl 100 --policy length_v2
```

One command covers every state: no cache yet (skeletons from GCS, then labels), a
base cache without labels (labels only), or a labeled cache whose merge-threshold
policy differs from the request (relabeled in place from its stored GT node labels).
A reused cache has its GT compared with the current GCS tracings first. Several
brains can be listed; they are processed one after the other. `--dry-run` prints
the stages, `--help` the options.

The builder reads the dense segmentation, labels GT nodes and edges, identifies
merge labels and sites, and writes the labeled file next to the base cache:

```text
cache/dataset_cache_<brain>_mcl<N>_add.pkl
```

The added fields are:

- `gt_node_canonical_label`
- `gt_edge_error`
- `gt_merge_labels`
- `gt_merge_sites`
- `gt_label_policy` (the merge-threshold policy the labels were computed with)

See [`markdowns/labeled_dataset_cache.md`](../markdowns/labeled_dataset_cache.md)
for the complete schema.

The labels keep every segment of the dense segmentation, while the fragment graph holds only the
fragments of at least `--mcl`. What that means for split labels is under "Known gaps" in the
schema document; read it before split labels are made, changed or compared with another count.

### Check that the two sources are one segmentation run

The base stage loads the fragment SWCs (`fragments_path`) and the label stage reads the
dense segmentation (`segmentation_path`); nothing in the build compares them, and a wrong
pair (a re-exported segmentation with older skeletons, a mistyped folder in
`configs/segmentation_paths.json`) would only surface later as near-zero GT label
coverage. Before building a new brain, or after either entry changes, run (compute node,
seconds, GCS credentials):

```bash
python -m labeled_cache.source_check --brains 751473 --record
```

It samples interior fragment nodes, converts them to voxels the way the builder does,
reads the segmentation at those voxels and reports how many carry the fragment's own id.
Matched sources give close to 100% (exact or within one voxel; the present sources of the twelve
brains gave 97.9-100%, the older-microscope brains at the low end because more of their resampled
nodes sit one voxel off the centre line); an unrelated segmentation gives close to 0%, and the exit
code is 1 below `--min-agreement` (95%). It refuses an entry whose fragments prefix reaches more
than one folder (below). `--record` appends the table to
[`docs/fragment_segmentation_match.md`](fragment_segmentation_match.md), which says at its top
which section holds each brain's present receipt.

On 2026-11-05 the sources of 789202 and 802449 were replaced by the denoised Google
segmentations and 841260 was added, all as explicit entries in `configs/segmentation_paths.json`;
their receipts are the 2026-11-05 section of `docs/fragment_segmentation_match.md`. Their caches
were rebuilt on 2026-11-06 (n252; `--rebuild-base` for the two replaced brains, 3 h for the pair,
3.5 h for 841260; logs `notebooks/log/labeled_cache_20261106_*.log`). The GT graphs are unchanged;
the denoised segmentations carry far fewer merges and more omissions than the sources they
replace: merged GT edges 802449 36.7% -> 2.3% and 789202 17.7% -> 0.3%, omitted 2.8% -> 17.3% and
3.2% -> 11.9%, split 0.6% -> 0.7% and 0.5% -> 3.5%; merge sites 1143 -> 121 and 84 -> 17; fragment
nodes 36.9 M -> 12.2 M and 4.49 M -> 2.81 M. 841260: 13 GT neurons, split 2.6%, omit 9.5%, merged
3.4%, 136 merge sites. Merge positives therefore shrink on both replaced brains, and earlier merge
baselines on them are not comparable.

From 2026-11-26 to 2026-11-27 the entry of 789202 named
`denoised.unet_tri_denoised_2370000_move_09_segment_09_it2`: the folder of 2026-11-05
(`denoised_v2...`) was removed from the bucket and that one, written 2026-11-09, is the same
segmentation under a new name. The cache was not rebuilt for it. The check against the cache and
the one defective object of that folder (an `info` without `Content-Encoding`) are described in
[dataset_artifact_dependencies.md](dataset_artifact_dependencies.md); the receipt is the
2026-11-26 section of `docs/fragment_segmentation_match.md`.

On 2026-11-27 the user put the four brains that have a denoised Google segmentation on one model,
`unet_tri_denoised_2370000_move_09_segment_09`: 794495 moved there from its raw segmentation, 789202
and 841260 from `..._segment_09_it2`; 802449 already used it. The three caches were rebuilt that day
on n08 (`--rebuild-base`; 62, 41 and 64 min; logs `notebooks/log/labeled_cache_<brain>_segment09_20261127.log`),
with the receipts of that date in `docs/fragment_segmentation_match.md`. The GT graphs are unchanged
(22, 12 and 13 neurons). What the change does, old source to new:

| | 794495 (raw to `segment_09`) | 789202 (`_it2` to `segment_09`) | 841260 (`_it2` to `segment_09`) |
|---|---|---|---|
| Fragment nodes in the cache | 20.9 M to 9.1 M | 2.81 M to 2.06 M | 28.0 M to 20.7 M |
| Merge sites of the cache | 210 to 78 | 19 to 18 | 152 to 167 |
| Reference metrics: merges | 198 to 70 | 29 to 27 | 172 to 179 |
| Reference metrics: splits | 12,687 to 22,879 | 49,444 to 30,571 | 26,371 to 17,890 |
| % merged edges | 29.5 to 11.3 | 0.33 to 0.32 | 3.87 to 3.99 |
| % omitted edges | 1.9 to 6.5 | 9.0 to 14.2 | 6.0 to 8.7 |
| % split edges | 0.34 to 0.58 | 1.69 to 0.87 | 1.37 to 0.92 |
| Edge accuracy | 68.3 to 81.6 | 89.0 to 84.6 | 88.7 to 86.4 |
| Merge candidates, labeled 1 | 192,177 / 173 to 56,735 / 64 | 16,691 / 15 to 8,679 / 14 | 174,038 / 131 to 130,601 / 145 |
| Split candidates, labeled 1 | 689,677 / 2,497 to 302,077 / 5,138 | 47,039 / 5,260 to 29,743 / 5,504 | 884,923 / 3,322 to 571,197 / 4,051 |

The edge figures are the averages of the reference run's overview file. For 794495 the change is
the one 802449 and 789202 went through on 2026-11-05: far fewer merges, more omissions and splits.
For the two validation brains `segment_09` has a third fewer splits than `_it2` and more omitted
edges; merges hardly move. Everything measured on these three brains before 2026-11-27 belongs to
the replaced sources. Two things found on the way are described in
[dataset_artifact_dependencies.md](dataset_artifact_dependencies.md): 794495's folder holds two
fragment folders and its entry names `swcs_unfiltered`, and 789202's folder has the `info` defect of
its predecessor, which the builder's label stage now reads through `scripts/gzip_info_fallback.py`.
The rebuilt caches agree with the reference metrics as the earlier ones did
(`notebooks/verify_add_cache_metrics.py`, `notebooks/split_canonical_gap.py`): of the canonical
pairs whose segments are both in the fragments graph the caches hold 98.5%, 99.4% and 97.2%.

On 2026-12-15 the cache of 841260 was rebuilt for the ground truth the bucket holds since
2026-12-04: 100 neurons (28,358,279 nodes) where it held 13 (3,447,287); the user's decision, the
earlier cache overwritten. `--rebuild-base`, 4 h 2 min with 20 cores: 53 min for the base stage
and 3 h 8 min for the label stage, which prints nothing and mostly waits for the segmentation's
chunks (log `notebooks/log/labeled_cache_841260_gt_20261215.log`). The sources are those of
2026-11-27, so the fragment graph has the same 20,654,298 nodes in 315,887 fragments and the
declared rules produce as many candidates (merge 130,601, split 571,197); what changed is what
ground truth can judge. Merge sites of the cache 167 to 1,161; merge candidates judgeable 4,929
to 39,498 and labeled 1 145 to 988; split candidates labeled 1 4,051 to 33,906 (95,913
judgeable). Nothing measured on 841260 before that day compares. The alignment receipt was
recorded again (`figs/candidate_image_alignment_20261215`); what else was made again and what is
still of the earlier cache is in
[dataset_artifact_dependencies.md](dataset_artifact_dependencies.md) ("Ground truth changed in
the bucket"). Against the reference metric run of the same day
(`notebooks/verify_add_cache_metrics.py`, no failed check): the same 100 neurons, split counts
r = 1.000, merged edges r = 0.989 (mean difference 0.38 points), edge accuracy r = 0.986,
geometric merge sites 1,075 against 1,120 (4.0%); its three warnings are the merge counts
neuron by neuron (mean difference 2.53, at most 11 more in the cache) and the share of split
edges (r = 0.488).

## A4. Verify the labeled cache

Run [notebooks/verify_add_cache_metrics.py](../notebooks/verify_add_cache_metrics.py)
from the repository root on a compute node. Its legacy default scans every brain
with an `_add.pkl` at the requested MCL; pass `--brain` explicitly to keep reserved
794495 out of routine development checks:

```bash
srun --partition=aibs_debug --constraint=cpu \
  --nodes=1 --ntasks=1 --cpus-per-task=2 --mem=100G --time=01:00:00 \
  --chdir="$PWD" "$HOME/.conda/envs/panda/bin/python" -u \
  notebooks/verify_add_cache_metrics.py --mcl 100 --brain 802449
```

Use `--mcl 10` for mcl10, or `--brain 802449 794493` to select several development brains.
`--cache-dir`, `--metrics-dir` and `--output-dir` override the repository defaults.
Memory and time requests may need increasing for larger caches or more brains.
Brains missing a canonical `results.csv` are reported as skipped without loading
their caches. Multiple reference runs for one brain are rejected rather than
silently choosing one. Other brains continue after a failure; errors and hard
consistency failures produce exit code 1, while metric warnings alone do not.

The script reconstructs per-neuron split, omit, merge, and edge-accuracy
metrics using only the stored labels, then compares them with the official
`results.csv` from step A2. It opens no image readers, requires no cloud credentials,
and never modifies the caches or reference results. It overwrites matching
`<brain>_mcl<N>_per_neuron.csv`, `_summary.csv`, and `_scatter.png` files under:

```text
notebooks/verify_stats/
```

Canonical `# Merges` comparisons use geometric-walk sites only. Supplemental
two-GT-only, shared-evidence and combined site counts are exported separately;
combined counts are not counts of independent biological merge events. Missing
site data remains unavailable, not zero. Existing columns remain compatible with
[notebooks/compare_add_cache_metrics_across_datasets.py](../notebooks/compare_add_cache_metrics_across_datasets.py).

Expect close agreement, not byte-for-byte equality. Small differences remain
because the cached graphs are resampled and the merge-site implementations have
minor snapping and deduplication differences. For a detailed merge-site check,
run [`notebooks/verify_add_cache_merge_info.py`](../notebooks/verify_add_cache_merge_info.py).

## A5. Compare brains and MCLs

Once verification CSVs are available, run the lightweight comparison script on
a compute node. It does not load skeleton caches, access cloud data, or rewrite
verification CSVs:

```bash
srun --partition=aibs_debug --constraint=cpu \
  --nodes=1 --ntasks=1 --cpus-per-task=1 --mem=3G --time=00:05:00 \
  --chdir="$PWD" "$HOME/.conda/envs/panda/bin/python" -u \
  notebooks/compare_add_cache_metrics_across_datasets.py
```

All generated figures are saved in `notebooks/verify_stats/`:

- `compare_mcl100_across_brains.png`
- `compare_mcl10_across_brains.png`
- `compare_<brain>_mcl100_vs_mcl10.png` for each brain with both MCLs

Missing MCLs are reported and skipped. Use `--stats-dir` for another input
directory; figures go there by default, or to `--output-dir` if provided.
`--dpi` defaults to 160. Re-running overwrites matching comparison PNGs but
leaves the verifier's `<brain>_mcl<N>_scatter.png` files and CSVs untouched.
Legacy tables remain supported via their MCL column or matching summary; MCL-named
tables take precedence over duplicate legacy rows. The plots reflect the saved
CSVs, so rerun verification first if the underlying caches have changed.
