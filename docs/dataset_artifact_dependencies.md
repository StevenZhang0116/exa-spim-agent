# What depends on a dataset cache, and what to rerun when it changes

Role of 794495 (2026-11-04; post-analysis since 2026-11-14): it is excluded from
development training, selection, tuning and evolution promotion, and used only for
post-analysis of a finished run's final policy
([record](../proofreader_evolve/evaluation/README.md)). The 794495 rebuild
measurements below are historical evidence, not instructions to rebuild or reuse
that brain. Its raw pool tables were rebuilt on 2026-11-14 for the post-analysis, and its
cache and everything derived from it on 2026-11-27, when the user replaced its segmentation
source (below); its artifacts are rebuilt only at the user's request. Use the explicit
[current split](stage3_evolution.md#32-prepare-tables-and-launch-a-run) for new runs.

Segmentation source update (2026-11-05): the Google "denoised" segmentations replace the
sources of 789202 (`whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09_it2`)
and 802449 (`whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09`), and
841260 (`whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09_it2`, 13 GT
neurons, image `exaSPIM_841260_2026-07-07_15-13-51_processed_2026-07-26_09-25-11`) is a new brain.
All three are explicit entries in `configs/segmentation_paths.json` (fragments in `<id>/swcs`; the
formats are unchanged, 748 nm sharded precomputed and zip-sharded voxel SWCs). 820994 was not
added: the shared folder did not exist and the brain has no GT tracings. For 789202 and 802449
this is the graph reload of section 3 (`--rebuild-base`, tables, the 802449 companions, alignment
receipts, preflight, then a new seed baseline; `metrics_out/<brain>/` gets a new segmentation-id
directory; old runs are deleted, not archived). 841260 needs the full build,
its image prefix (added) and an alignment review. All of this was done on 2026-11-06/07 (caches,
raw pools, 802449 companions, receipts from the `figs/candidate_image_alignment_20261106` overlays,
preflight); the old 789202/802449 lines were removed from `configs/segmentation_datasets.rtf` on
2026-11-07 because `configs/segmentation_paths.json` takes precedence. The cache file name carries no
segmentation id, so the old and new sources of one brain cannot coexist in `cache/`.

Folder of 789202 renamed on the bucket (found 2026-11-26): the folder adopted on 2026-11-05,
`whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09_it2`, holds no object
any more and cannot be restored (the bucket keeps deleted objects for seven days and has no
versioning; our last read was 2026-11-06). `whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09_it2`,
written 2026-11-09 (dense volume 13.6 GB, 10,000 SWC archives 1.5 GB), is the same segmentation
under a new name, and since 2026-11-26 the entry of `configs/segmentation_paths.json` points at it
(the user's go-ahead). This is not a graph reload: the cache of 2026-11-06, its pool tables and
labels are untouched, and the cache payload still names the old folder as its source. What the
identity rests on, checked that day against the cache (outputs in
`notebooks/log/segmentation_source_789202_20261126.log`, not in Git):

* the dense volume carries the fragment's own segment id at 1,500 of 1,500 interior nodes of 1,500
  sampled cache fragments (1,270 at the node's voxel, 230 within one voxel);
* it carries the stored label at 2,945 of 3,000 sampled labeled GT nodes (55 read background, none
  another id) and background at 1,000 of 1,000 unlabeled ones;
* 18 of 18 SWCs longer than 150 um from 8 of its archives are segments of the cache and lie on the
  cache's fragments (95th percentile of the distance 2.4 um);
* `labeled_cache.source_check` gives the counts of the 2026-11-05 receipt, node for node (31
  fragments, 124 nodes, 103 exact, 20 within one voxel, 1 background);
* the other folder written at that time (`denoised.unet_tri_denoised_2370000_move_09_segment_09`)
  and the source used before 2026-11-05 give no match on any of these.

It is a sample, not a comparison of every byte; the old folder no longer exists. One object of the
new folder is defective: `info` is stored as gzip bytes without `Content-Encoding`, so TensorStore
readers take the folder for an invalid path. The repository's credential can read the bucket and
cannot change the object. `scripts/gzip_info_fallback.py` decodes the object on our side for the
readers that have it installed: `evaluation/run_capsule_original.py` and
`labeled_cache.source_check` since 2026-11-26, and since 2026-11-27 the label stage of
`python -m labeled_cache`, `notebooks/evaluate_skeleton_metrics.py` and
`notebooks/split_canonical_gap.py`. It does nothing for a folder whose `info` reads as JSON, so it
can be deleted with its five calls once the objects are repaired (set `Content-Encoding: gzip` and
`Content-Type: application/json` on them). This folder was the brain's source for one day; see the
next paragraph.

Segmentation source update (2026-11-27, user decisions): the four brains with a denoised Google
segmentation now use one model, `unet_tri_denoised_2370000_move_09_segment_09`. 794495 moved from
its raw segmentation (`whole_brain/raw.unet_449_792_202_splits_and_merges_831600`, its RTF entry,
removed from `configs/segmentation_datasets.rtf` on 2026-11-28 as the superseded lines of 789202 and
802449 were on 2026-11-07) to
`whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09`; 789202 and 841260 moved
from `..._segment_09_it2` to the folder of the same name without `_it2`; 802449 already used
`denoised_v2.unet_tri_denoised_2370000_move_09_segment_09`. That the four folders hold one model
rests on their names (802449's carries the prefix `denoised_v2`, the other three `denoised`);
nothing on the bucket says more. The bucket holds no segmentation of this kind for the other eight
brains (794491, 794493 and the six older-microscope brains have FFN folders only). All three are
explicit entries of `configs/segmentation_paths.json`, and all three are graph reloads (section 3).
Outputs of the checks made before the switch are in
`notebooks/log/segmentation_source_794495_20261127.log` (not in Git). Two things were found:

* **A fragments entry is listed by prefix.** The folder of 794495 holds `swcs/` (156,326 SWCs, a
  pre-filtered subset of about 100 um and more) and `swcs_unfiltered/` (3,021,040 SWCs, every
  fragment). An entry ending in `.../swcs` made the builder and the reference metrics read both
  (11,000 archives where the folder has 10,000): every long fragment was loaded twice, and the
  builder spent 82 minutes renaming the repeated names (`SkeletonGraph.check_swc_ids`) before the
  build was stopped. `labeled_cache.source_check` had listed `<entry>/` and passed (99.6%); it now
  refuses an entry whose prefix reaches more than one folder. The entry names `swcs_unfiltered`
  (chosen during the rebuild, confirmed by the user on 2026-11-28):
  every file of `swcs/` is byte-identical to its copy there (size and CRC of all 156,326), the
  `swcs/` folders of 802449, 789202 and 841260 also hold every fragment, and the builder applies its
  own 100 um rule. `swcs_unfiltered/` has 3,626 fragments of 100 to 139 um that `swcs/` lacks. The
  entries of the other eleven brains reach one folder each. A "Read SWCs" total that is not the
  folder's archive count is the symptom.
* **789202's `segment_09` folder has the `info` defect of its predecessor** (written 2026-11-08),
  which is why the builder's label stage, the reference metrics and the split canonical gap got
  the decoding call above. The cache of 2026-11-27 was built with that call installed by a
  one-off wrapper around the builder's entry point, because the builder's file was in use by
  another build at that hour; the call was added to `labeled_cache/build.py` the same evening.

Rebuilt on 2026-11-27 on n08, in the order of section 3: receipts of the source check
(`docs/fragment_segmentation_match.md`), the three caches (62, 41 and 64 min), raw pool tables and
sidecars, the 794495 companions (`--pool-only`; the tables' pools match them), alignment receipts
from six overlays per brain (`figs/candidate_image_alignment_20261127`), the reference metrics
(`metrics_out/<brain>/denoised.unet_tri_denoised_2370000_move_09_segment_09/`; the runs of the
replaced sources were deleted) and the eleven-brain raw preflight with the run's roles
(`proofreader_evolve/log/preflight_segment09_20261127.log`, passed). What the new sources do to the
error profile of the three brains is in [labeled_caches.md](labeled_caches.md).

Measured again on the new caches the same day, because no check invalidates these and they would
otherwise describe graphs that no longer exist:

* the site-dependent notebooks (verification against the reference metrics, both canonical gaps,
  label counts, fragment and GT length, site counts, census, shaft reach, GT tips, blind sites and
  both pool sweeps; `notebooks/log/notebook_reruns_segment09_20261127_*.log`), and from them the
  evidence blocks of `proofreader_evolve/candidate_pools.json`, whose rule fields are untouched;
* `candidate/results/` of 789202 and 841260 ([candidate/README.md](../candidate/README.md));
* the final policy of run `precision_20261115_234249_byxx989h` on the changed validation pools,
  loaded with zero generations (`proofreader_evolve/runs/precision_20261127_174232_ptucfcr7`,
  [stage3_evolution.md](stage3_evolution.md)), and the same policy on 794495
  ([post-analysis record](../proofreader_evolve/evaluation/README.md));
* the edit experiments on 841260 and 794495
  ([evaluation/README.md](../evaluation/README.md), `evaluation/results/*_20261127/`).

Follow-up of 2026-11-28, on the user's decisions:

* the feature specifications in `markdowns/` were brought to the 794495 companions of 2026-11-27:
  every count and baseline figure recomputed with `agentic/canonical_stats.py` (merge 56,735
  candidates, 6,852 labeled, 64 positives, degree baseline 0.020; split 302,077, 11,047, 5,138, gap
  baseline 0.885), rules and code unchanged, and `scripts/check_rerank_spec_code.py` passed for both
  kinds on the new files (`notebooks/log/feature_spec_figures_794495_20261128.log`,
  `notebooks/log/feature_spec_check_794495_{merge,split}_20261128.log`, not in Git).
  `markdowns/labeled_dataset_cache.md` now gives the cache-against-reference
  omit difference of the twelve present caches (+1.3 to +3.7 points);
* everything made on the replaced segmentations and still on disk was deleted: the
  `evaluation/results/` folders of 2026-11-18 to 23 (their figures are in the dated notes of
  evaluation/README.md and in its Git history), the 794495 figures in `figs/` (`error_context_*`,
  `gt_merge_sites/`, `positive_merge_sites/`) and the alignment overlays of the three brains older than
  `figs/candidate_image_alignment_20261127`;
* the merge rule keeps `gap=20` (`proofreader_evolve/candidate_pools.json`);
* every stored output of `notebooks/` was compared with the present caches and candidate tables
  (cache size and time, pool digest, row and label counts, site counts, segmentation path). The
  outputs of 2026-11-27 are those of the three rebuilt caches, and the older outputs of the other
  nine brains describe their present caches and pools, with one exception: the split canonical gap
  of eight brains dated from 2026-10-14 and the `r=50` pool. It was measured again for all twelve
  brains and its two readers now refuse a result of another pool (section 4);
  `notebooks/errors_per_neuron/` was drawn again from it. Also that day:
  `verify_add_cache_merge_info.py` on the three rebuilt caches (passes: site frame and placement,
  2.6 to 3.2 um median to the reference site of the same segment;
  `notebooks/log/verify_add_cache_merge_info_segment09_20261128.log`),
  `notebooks/split_fragment_length_findings.md` brought to the present outputs, script headers that
  quoted earlier counts or the retired `mcl10` caches corrected, and the merge sweep computed again
  for the twelve brains because its header changed (the same figures in every configuration). The
  audit's table, with nothing stale at the end, is `notebooks/log/notebooks_provenance_audit_20261128.log`.
  Not rerun, because they are records of finished runs or of decisions on the pools of their day:
  `acceptance_rule_replay/`, `promotion_rule_replay/`, `feedback_use_audit/`, `k_rule_check/`,
  `evaluable_precision_test/`, `merge_label_shadow/` and `split_rank_curves/` (which needs
  detector-native tables); `merge_junction_study/` opens the six TRAIN brains only and
  `raw_vs_denoised_image/` reads images only;
* the tracked files were searched for what the change left behind (the names of the replaced
  segmentations, counts of the earlier caches, deleted folders, dated default paths). What was
  found and corrected: `scripts/visualize_napari.py` and `scripts/train_and_run_neuron_proofreader.py`
  named a fixed 794495 segmentation (`raw.unet_449_splits_and_merges_900000`, not the brain's source
  even before the change) and now take the brain's configured one from `scripts/dataset_config.py`;
  the superseded 794495 line of `configs/segmentation_datasets.rtf` was removed, so a missing JSON
  entry fails instead of falling back to the raw segmentation; `docs/fragment_segmentation_match.md`
  says at its top which receipt is each brain's present one. Earlier names and figures that remain
  are dated records;
* `candidate/` got a sixth step (`compare_with_reference.py`, [candidate/README.md](../candidate/README.md),
  section 5): the reference metric of `metrics_out/` beside the candidates and the capsule, merge
  sites and split count. It is the folder's only reader of `metrics_out/`. After a brain's cache
  changes, its `candidate/results/` are made again in this order: `run_brain.sh <brain>`,
  `compare_with_capsule.py`, `plot_precision_recall.py` (its figure,
  `candidate/figures/precision_recall.png`, is in Git while the results are not, so it is drawn
  again from the new summary), then, once the brain's reference metrics have been run for the new
  segmentation, `compare_with_reference.py`, which refuses a reference run of another segmentation.
  Since 2026-11-28 the capsule is that folder's standard for an error (the user's decision; the
  labels and the pools are not affected), and `compare_with_capsule.py` also writes each brain's
  `merge_candidates_at_capsule_sites.csv`; the order above is unchanged. The same day
  `run_brain.sh` began to run the capsule on the unedited graph with `--split-places` (the places
  of the capsule's splits, `unedited/capsule/split_places.csv`), from which `compare_with_capsule.py`
  counts the splits a candidate reaches; a brain whose unedited run predates the option has that
  table left out until the run is made again. Since 2026-12-15 a brain can also hold the same
  by another version of the metric package (`run_brain.sh <brain> new`, then
  `compare_with_capsule.py --metric new`; the eight brains since 2026-12-16, 841260 without its
  graph `joined`, and for the unedited graph alone 794495): its folders
  (`<graph>/capsule_4d3b20a/`, `raw_swcs/capsule_4d3b20a/`, `metric_4d3b20a/`,
  `summary_4d3b20a.*`) are made from the graphs of the brain's own run and are made again after
  it, in that order, and then the two figures `candidate/figures/*_4d3b20a.png` (`--metric new`
  of the two plot scripts). Since 2026-12-16 `new` is what `--metric` is when it is not given
  (`candidate/capsule_version.py`; the user's request): the commands of this item that name no
  version (`compare_with_capsule.py`, `plot_precision_recall.py`) take `--metric old` for the
  files of the capsule's own version. `run_brain.sh <brain>` without a second argument stays the
  brain's own run.

Ground truth changed in the bucket (found 2026-12-15, when the capsule was run again on the
graphs of 2026-11-28; the bucket's dates of all twelve brains were then set beside the caches):

* 841260: `gs://allen-nd-goog/ground_truth_tracings/841260/` holds 100 neurons (28,358,279
  nodes) where it held 13 (3,447,287), 87 tracings written to `voxel/` and `world/` on
  2026-12-04.
* 794495: `voxel/`, which the cache builder reads, is unchanged since 2026-09-01. In `world/`,
  which the capsule reads, N001-794495-JT was written again on 2026-11-30 with a branch removed
  (261,006 nodes for 262,683, 271.59 mm of cable for 273.30); the 21 other neurons are the same
  trees in both folders. For that neuron the labels and the capsule no longer read one tracing.
* No other brain's `voxel/` is newer than its cache. The seven other brains of `candidate/` load
  as many neurons and nodes in the capsule as on 2026-11-28, labeled by the same segments.

What was done that day, by the user's decisions (the 100 neurons are used and what was there is
overwritten; no kept run of the rule search is chosen or tested again; `proofreader_evolve/` and
`evaluation/` follow later):

* **841260 made again:** the cache ([labeled_caches.md](labeled_caches.md)) and its alignment
  receipt, the reference metric (`metrics_out/841260/`), every step of `candidate/` with the
  capsule's run on the raw SWCs, steps 5 and 6 and the two figures of `candidate/` for its eight
  brains, the brain's packs of both metric versions and the reference lines of split, merge and
  merge by `4d3b20a`. The fragments are those of 2026-11-27, but **the rebuilt cache numbers the
  nodes of the graph anew** (all five graph arrays of the pack differ from those of 2026-11-29).
* **794495:** the cache was not rebuilt, its source being unchanged (a rebuild would give the
  same labels and other node numbers). The capsule's side was made again on the present `world/`
  tracings: `candidate/discovery/results/test_source/794495/` by both metric versions, both packs
  and the run on the raw SWCs (83 merge sites for 82 and 7,734 splits for 7,736 by the capsule's
  own version).
* **Not made again, and of the earlier truth:** the choice and the test of every kept run of
  `candidate/discovery/` (`results/runs/<run>/summary.json`, the figures and comparisons made of
  them) and the combinations, site tables and site figures of `combine_runs.py` (those of the
  kept runs were deleted on 2026-12-17 at the user's word): counted on
  841260 against 191 merge sites and 6,406 splits of 13 neurons, on 794495 against 82 sites and
  7,736 splits. **A kept run's stored lists of 841260 (`choice/step_<n>/841260/candidates.npy`)
  are node numbers of the earlier graph**, and nothing in a list records which graph it is of:
  counted against the rebuilt pack they would give wrong numbers without an error. Since that
  evening (the user's word) every script of `candidate/discovery/` reads a stored list through
  `rule_evaluator.stored_list`, which stops at a list written before the cache file the brain's
  pack is built from (`cache.modified` in the pack's `truth/meta.json`; `of_present_graph` is the
  check alone, made before a use of a hidden brain is logged). It stops at the 29 lists of 841260
  in the kept runs and reads their 303 others and the reference lines' 56. So a kept run's own
  figures (`plot_trial.py --run`), `compare_runs.py`, `combine_runs.py --choice` and `--sites
  841260` (with `--metric old`, the kept runs' version, since 2026-12-16) stop; what reads the
  search brains alone runs as before. The check goes by the
  files' dates and can be wrong two ways: a stale list copied without its date is read, and after
  a pack is built again from a cache file that was only rewritten, good lists are refused. A kept
  run comes onto the present truth only by running its rule on the brain again, which is a use of
  a hidden brain. The stored lists of 794495 are
  of its present graph (the pack's graph arrays and declared candidates are the bytes of the day
  before) and are read; its truth moved by one merge site and two splits, so a count of them made
  now (`combine_runs.py --sites 794495 --metric old`) is a new count against 83 sites, not the
  earlier record.
  **That check is of the graph, not of the truth.** `plot_trial.py --progress` reads no stored
  list: it takes a run's stars from its `summary.json` (the earlier truth) and the declared rule's
  line from the packs (the present one). Drawn that night into a scratch file for `merge_trial26`
  to `merge_trial28`, the figure had the same stars and the line at 76.9% for 76.6% on the brains
  that choose and at 84.3% for 84.1% on the test brain. Since then (the user's word) it stops at a
  run whose choice or test is dated, in its summary, before the truth of a brain of that group was
  made again (`plot_trial.of_present_truth`: a pack's `date`, for merge also the date its
  `merge_reach` was copied): all 29 kept runs, at 841260. A search without a choice has no star
  there and is drawn. The tracked progress figures are the record of the kept runs.
* **Owed:** for 841260 the raw pools and sidecars, the raw descriptor bank, the raw preflight,
  the site-dependent notebooks, a re-scoring of a finished policy and the edit experiments of
  `evaluation/` (`evaluation/results/841260_*_20261127/` are of the 13 neurons, those of 794495
  of its tracings of that day): [proofreader_evolve/TODO.md](../proofreader_evolve/TODO.md),
  section 5.

The 87 added tracings of 841260, checked as files the same day (user request; a scratch script,
one line of the log of hidden use; no capsule figure): written to `voxel/` and `world/` in one
upload on 2026-12-04, named like the 13 (twelve tracers, six of them among the seven of the 13).
Every file of the 100 is one tree with one soma root, unique ids and no missing parent, the same
node spacing (median edge 1.0 to 1.06 um, 99th percentile 1.95) and `world` = `voxel` x (0.748,
0.748, 1); the 13 are unchanged. No two
neurons are one traced twice (at most 3.5% of a neuron's 5 um cells shared with another, the
nearest two roots 149 um apart). They lie on the cache graph as the 13 do: 79.3% of their nodes
have a graph node within 5 um against 80.1% (per neuron 0.44 to 0.93 against 0.60 to 0.87; five
of the 87 below the lowest of the 13). Five neurons hold one or two edges over 20 um, the
longest of each 340 to 570 um, a jump inside the tracing (seven edges; N481 of the 13 is one of
the five). The capsule's loader read all 100 that day (24 minutes; 148,941 segments label their
nodes, 5.3 a thousand nodes against 5.1 for the 13). Not checked: whether the upload is final,
which only the tracers can say, and no site was looked at in the image.
Using them means 8.2 times the ground-truth nodes (26,267 mm of cable added to 3,641) and about
56,000 fragments of the cache graph with a node within 5 um of a tracing for 7,000 (a quarter of
the graph's nodes for 3%), and everything of 841260 made again (what was, and what is owed, is
in the list above), after which no figure of 841260 made before compares, the stored choices of
the kept runs included.

Not redone: no evolution run has yet been made on the new validation pools, and the two default
frozen detectors are still those fitted on 794495 in 2026-10, on the segmentation it had then
([stage2_detector_build.md](stage2_detector_build.md), section 2.4); raw runs do not use them.

Written 2026-10-14 after the 794495 rebuild. Every derived artifact of a brain descends from
its labeled dataset cache `cache/dataset_cache_<brain>_mcl<N>_add.pkl`. This page lists those
artifacts, what each one is bound to (the check that fails when the cache changes), the order
in which to rebuild them, and the things that are *not* invalidated automatically but stop
being comparable. Times are what the 794495 rebuild of 2026-10-13 took on n268 (16 CPUs).

## 1. Upstream of the cache

| Input | Where it is defined | Used by |
|---|---|---|
| GT tracings (one SWC per neuron, `voxel/` copy) | `gs://allen-nd-goog/ground_truth_tracings/<brain>/voxel` (`labeled_cache/io.py`, `GT_PATH_TEMPLATE`) | `gt_graph` and every GT-derived label in the cache |
| Predicted segmentation (`label_mask`) and fragment SWCs | `configs/segmentation_paths.json` (new layout, takes precedence) or `configs/segmentation_datasets.rtf` + legacy template, resolved by `scripts/dataset_config.py` | `fragments_graph`; `label_gt_from_segmentation`. The two must be one segmentation run: `python -m labeled_cache.source_check --brains <b>` reads sampled fragment node voxels back from the segmentation and reports the id agreement (`docs/fragment_segmentation_match.md`, which says at its top which receipt is each brain's present one; the present sources of the twelve brains gave 97.9-100%) |
| Fused image prefix | `configs/exaspim_image_prefixes.json` | `img_path` in the cache (written by the base stage; `python -m labeled_cache --brains <b> --refresh-image-path` rewrites it in both pkl files after a volume moves). Image reads use the URI reviewed in `configs/image_alignment.json` first: on-demand descriptors and companions through `image_context`, the plotting scripts through `scripts/dataset_config.get_reviewed_img_path` / `get_cache_img_path` |
| Benchmark candidate pools | `proofreader_evolve/candidate_pools.json` (schema 2: split `tip_to_any_node|r=80|k=2` since 2026-10-15; merge `junction+tip_to_shaft|nms=20|gap=20|k=2|r=150` since 2026-10-16), applied by `candidate_rules.py` at the repository root (also copied beside every detector built since 2026-10-16) | the candidate rows of every native table and companion of that kind. The rule and the module's SHA-256 are in the table provenance, so editing either gives new table directories: items 2 and 3 below are redone for that kind on every brain. `pool_sha256` hashes the rows only; when the rows change (the usual case for an edited entry), items 4, 6 and 7 are redone too, while a module edit that keeps the rows keeps them valid (check with a pool-only companion export, as on 2026-10-17 for split). The cache itself is untouched |

`python -m labeled_cache` (2026-10-15; before it, `notebooks/generate_add_caches.py` and
`scripts/relabel_cache.py`) builds `dataset_cache_<brain>_mcl<N>.pkl` (graphs loaded), then
`_add.pkl` (labels baked in), and applies the merge-threshold policy to an existing `_add.pkl`
in place. Before reusing either pkl it compares the cached GT neurons with the current GCS
tracings (node counts and coordinates after the same resampling) and refuses a stale cache
unless `--rebuild-base` is given. The old generator reused a base cache without that check,
which is how the stale 794495 cache of 2026-09-23 came about
(`cache/ground_truth_inventory_20261013.md` has the full account).

Two kinds of change have different blast radii:

- **Graph reload** (new or revised GT, new segmentation, rebuilt base cache): node ids are
  renumbered because `SkeletonGraph.load` assigns component ids in load order, even when the
  fragments are unchanged. Everything keyed by node ids or by the pool hash changes.
- **Label-only refresh** (the `policy` stage of `python -m labeled_cache`, for example
  `--policy length_v2`): graphs and node ids stay, only `gt_*` label arrays,
  `gt_merge_sites` and `gt_label_policy` change. Candidate pools and folds stay identical;
  labels, sidecars, companions and anything carrying labels must still be redone.

## 2. Derived artifacts

| # | Artifact | Path | Bound to (the check that fails) | Rerun after graph reload | Rerun after label-only refresh | Command | Time |
|---|---|---|---|---|---|---|---|
| 1 | Image-alignment receipt | `configs/image_alignment.json` (`brains.<brain>`) | cache identity (path, size, mtime, inode) and image identity; `image_context.source` raises `Image/cache identity changed since alignment review` | yes | yes (the pkl file changes) | `python -u scripts/check_image_alignment_from_cache.py --brains <b> --mcl <N> --out figs/candidate_image_alignment_<date>` (samples fragment nodes from the cache; no tables, no detector), inspect the six overlays, then the same command with `--record-reviewed --review-note "..."` (or `--review-notes <json>` for several brains; no cache load). `python -m proofreader_evolve.cli.check_image_alignment` writes the same receipt from table rows once tables and frozen detectors exist | about 1 min per brain (cache load) plus the visual review |
| 2 | Candidate pool tables: raw pools (`--detector-prior raw`, since 2026-11-06) or detector-native tables (`frozen` / `no-score`) | `proofreader_evolve/feature_tables/<brain>/<table_digest>/` (digest of the table provenance: cache identity, declared rule, implementation hashes including `candidate_rules.py`, plus the detector for detector-native tables or the raw column version for raw pools; `candidates.pkl`, `features.pkl`, `evaluator_labels.npy`, `meta.json`; the two kinds of table share `pool_sha256`, which hashes the rows only) | `meta.provenance.source_cache` (cache identity), `pool_sha256` (candidate identities), detector run ids | yes (new pool hash) | yes (labels inside) | raw pools: `python -u proofreader_evolve/prepare_feature_tables.py --brains <b> --mcl <N> --threads all --detector-prior raw` (`cli/precompute_raw_pools.py` per brain, then step 3 and a raw preflight); detector-native tables: the same command without `--detector-prior raw` and with `--image-workers -1` (also writes step 3 before its closing preflight, since 2026-10-23) | raw pools: one cache load plus the enumeration, minutes per brain, no detector; detector-native tables: about 16 h for 794495 with the 2026-10 detectors, dominated by their image pass (merge 68 min at 47 rows/s with 40 workers; split 15 h for 689,677 rows on 2026-10-23/24 while three nodes read S3); 2 h 52 min with the 2026-08 detectors, which had no image features |
| 3 | GT-availability sidecars | `feature_tables/<brain>/<table_digest>.availability/` | table rows, `pool_sha256`, candidate-key digest, labels digest, `source_cache` (`AvailabilityMismatch`) | yes | yes | written by step 2; alone: `python -u -m proofreader_evolve.cli.precompute_availability --brains <b> --mcl <N> --detector-prior raw` for raw pools, without the flag for detector-native tables (valid sidecars are reused) | about 1.5 min |
| 4 | AutoDiscovery companions | `markdowns/rerank_companion_<brain>_{merge,split}.{npz,json}` (gitignored); stale companions are deleted when they are regenerated (2026-10-17) | manifest `pool_sha256`, `labels_sha256`, `npz_sha256`, `source_cache` (file, size); `agentic/rerun_experiments.bind_companions` refuses a companion whose `source_cache.file` is not one of the run's pkls or whose npz differs from its digest | yes | yes | `python -u -m proofreader_evolve.cli.export_rerank_companion --brain <b> --mcl <N> --kinds <kind> --pool-only` (cache only; same rows, labels and `pool_sha256` as the tables built later), or without `--pool-only` from prepared tables and sidecars (needs 2 and 3) | a few minutes (cache load) |
| 5 | Feature specifications | `markdowns/{merge,split}_features_for_proofreader_evolve.md` | label counts and baseline figures quoted from the 794495 companion | yes (figures) | yes (figures) | recompute with the specification's own scoring code (`agentic/canonical_stats.py card` on the companion) and edit the Baselines sections; the previous text stays in git history | minutes |
| 6 | Descriptor contexts | Read on demand from the matching fragment graph and reviewed image source | Source identity, geometry settings, image request and implementation hashes | regenerated on demand | regenerated on demand | no precompute step or saved context directory | charged to descriptor wall budget |
| 7 | Descriptor bank | `proofreader_evolve/descriptor_bank/<brain>/<kind>/<pool_sha256>/<code_sha256>/<scope>/` | pool, feature/source identities, geometry/image configuration, descriptor code and implementation hashes | recomputed on use | recomputed on use when identity changes | nothing to run; evolution reuses only matching numeric results | lazy; cold source IO can dominate |
| 8 | Canonical metrics | `metrics_out/<brain>/<segmentation_id>/` (`results.csv`, `merge_sites.csv`) | nothing automatic; reads GT and segmentation from GCS itself, so it must simply be the same GT version as the cache | yes when GT changed (move the old run aside: the comparison scripts want exactly one run directory) | no | `python -u notebooks/evaluate_skeleton_metrics.py --brains <b>` | about 30 min for 794495 (2026-10-14); GCS credentials |
| 9 | Alignment overlays and error-context figures | `figs/candidate_image_alignment_<date>/<brain>/`, `figs/error_context_*_<brain>_*.png` | produced from labeled graphs and on-demand image crops | regenerate when wanted (`plotting/plot_error_contexts.py --brain <b>`) | no | optional | minutes |

Preflight checks items 2 and 3; source loading and reviewed image access for item 6 are exercised when descriptors run; item 4 is checked by the
AutoDiscovery audit (`bind_companions`); items 1 and 8 are the ones that surprised us.

## 3. Rebuild order after a graph reload

```bash
conda activate panda            # compute node; one brain at a time; with srun always add -n1
rm -rf proofreader_evolve/feature_tables/<b> proofreader_evolve/descriptor_bank*/<b>
python -u -m labeled_cache --brains <b> --mcl 100 --rebuild-base                      # deletes both pkl files, GCS load; 58 min (794495)
python -u proofreader_evolve/prepare_feature_tables.py --brains <b> --mcl 100 --threads all --detector-prior raw   # raw pools + sidecars, minutes (raw runs, since 2026-11-06)
# frozen / no-score runs only: the same command without --detector-prior raw and with --image-workers -1 (detector image pass, about 16 h for 794495)
python -u -m proofreader_evolve.cli.export_rerank_companion --brain <b> --mcl 100 --pool-only   # minutes; without --pool-only it needs detector-native tables
python -u scripts/check_image_alignment_from_cache.py --brains <b> --mcl 100 --out figs/candidate_image_alignment_<date>
python -u scripts/check_image_alignment_from_cache.py --brains <b> --mcl 100 --out figs/candidate_image_alignment_<date> \
    --record-reviewed --review-note "<what you saw in the six overlays>"
python -m proofreader_evolve.cli.preflight --brains <development brains> --train-brains <TRAIN brains> --selection-brains all --detector-prior raw --mcl 100 --min-positives 10
rm -rf metrics_out/<b>; python -u notebooks/evaluate_skeleton_metrics.py --brains <b>   # only if GT or the segmentation changed; old runs are deleted, not archived
```

After a label-only refresh keep the pkl files: run
`python -m labeled_cache --brains <b> --mcl 100 --policy length_v2 --check-reproduce` instead (the `policy` stage, no
cloud reads apart from the GT check), then steps 2 to 4, then re-record the receipt. Descriptor inputs are read on demand; there is no context-cache rebuild.

As done on 2026-11-11 for the `length_v2` refresh of the twelve caches: relabel (minutes per brain, four groups on two
nodes); delete `proofreader_evolve/feature_tables/<b>` and `proofreader_evolve/descriptor_bank_raw/<b>`; `bash
proofreader_evolve/rebuild_brains.sh <brains>` (one call per node; 25 to 35 min for a large brain because of the split
pool); regenerate the 802449 and 794495 companions with `--pool-only`; run the alignment audit and compare the six
overlays per brain with the previously reviewed set (same seed, same nodes: pixel-identical overlays mean the earlier
review stands, `figs/candidate_image_alignment_20261111/overlay_comparison.json`) before `--record-reviewed`; the
eleven-brain preflight; `notebooks/merge_canonical_gap.py --measure` and `--plot`. Every `pool_sha256` and every split
label were unchanged; only merge labels moved.

The notebooks that read the cache's merge sites were rerun the next day, and their order matters: the site census
(`notebooks/merge_topology_diagnosis.py --mcl 100`, then `notebooks/merge_diagnosis_followup.py --mcl 100`) writes
`merge_diagnosis/mcl100/followup/bridge_sites.csv`, which `merge_shaft_candidate_reach.py`, `merge_site_gt_tip.py` and
`plot_merge_blind_sites.py` read; `merge_site_gt_tip.py` and `plot_merge_blind_sites.py` also read the reach JSONs; and
`merge_shaft_candidate_reach.py` checks its junction family against `log_merge_site_counts.py`'s summary. So: site
counts, census, follow-up, reach (the brains can be split over processes, then `--summarize`), GT tip, blind sites.
Independent of these: `label_counts.py` (then `plot_label_availability.py`), `merge_candidate_pool_sweep.py`
(about 1 h 45 min for twelve caches), `verify_add_cache_metrics.py`, `merge_canonical_gap.py`,
`plot_errors_per_neuron.py`, and `agentic/canonical_stats.py card` for the merge feature specification. A census
older than the cache makes `plot_merge_blind_sites.py` stop with "the census predates this cache".

## 4. Not invalidated automatically, but no longer comparable

- **Frozen detectors** (`autodiscovery-application/<run>/*.joblib`, selected by
  `precompute_error_scores.resolve_detector_runs`): fitted on the cache of their time; a
  rebuilt cache changes their training labels only if they are refitted. Decide explicitly.
  The 2026-08 detectors and all AutoDiscovery results were deleted on 2026-10-17 (fitted
  before the relabel, on the old pools); since 2026-10-23 the defaults point at the 2026-10
  builds (`new-merge-1_2026-10-19`, `new-split-1_2026-10-20`, run directory
  `runs/794495-with-figures`). Companions and the candidate-pool sweeps do not need a
  detector. Since 2026-11-06
  raw runs need no detector either: they load raw pools. The detector-native table directories
  (32.6 GiB of `features.pkl` across nine brains) were deleted on 2026-11-07, so `feature_tables/`
  holds only raw pools; a `frozen` / `no-score` run first re-prepares its tables (item 2 without
  `--detector-prior raw`, hours per brain) with the detector deliverables, whose run directories
  under `autodiscovery-application/` were deleted on 2026-11-06 and restored on 2026-11-08 from
  the `mindscope_daily_2026-11-05_19:00` filesystem snapshot.
- **Evolution runs** (`proofreader_evolve/runs/<run>/`): `best_scorer.py` and
  `descriptors.json` stay executable, but Precision@K on a rebuilt brain is against new labels
  and a new pool hash; the seed baseline of the next run is the reference.
- **AutoDiscovery exports** (`autodiscovery/<run>.json`): their recorded code names the
  companion files, so the audit (`run_discovery_workflow.py --pkl ... --companion ...`) re-runs
  on whatever companion matches the pkl. Row indices in hypotheses stay valid only if the pool's
  row order survived: after the 794495 reload the split rows kept their order (same segment
  pairs, node ids renumbered), the merge rows did not (NMS sorts by node id).
- **Notebook outputs**: `notebooks/merge_label_shadow/`, `notebooks/merge_canonical_gap/`,
  `notebooks/merge_diagnosis/`, `notebooks/merge_candidate_pool_sweep_outputs*/` record the
  cache identity they used (`cache_identity` in the per-brain meta), and
  `notebooks/split_fragment_length/` and `notebooks/gt_neuron_length/` record it as
  `source_cache` in the per-brain JSON (`gt_neuron_length` also reads the GT SWCs from GCS, so
  a GT edit on GCS changes it too); results for a rebuilt brain must be recomputed, not
  merged with old ones. `notebooks/errors_per_neuron/` (`plot_errors_per_neuron.py`, 2026-11-07)
  reads only item 8 and the two canonical-gap outputs and checks their segmentation ids, so it is
  rerun after `evaluate_skeleton_metrics.py` or either `*_canonical_gap.py --measure` (seconds).
  `notebooks/split_canonical_gap/` depends on the brain's split **table** as well as on its cache:
  the `in_pool` flag of every canonical pair is read from the table of the day. Since 2026-11-28
  each result stores that pool (`split_pool`: policy, rows, digest), and both
  `split_canonical_gap.py --plot` and `plot_errors_per_neuron.py` refuse a result whose pool is
  not the brain's present split table. Nothing checked this before: until that day the results of
  eight brains (the six older-microscope ones, 794491, 794493) were those of 2026-10-14, measured
  against the `r=50` pool the tables held before the split rule changed on 2026-10-15, and the
  figure's title still named that pool. All twelve were measured again on 2026-11-28
  (`notebooks/log/split_canonical_gap_r80_20261128_*.log`); measure again whenever the split
  tables are prepared with another rule or from another cache. The merge sweep binds a brain's
  checkpoint to the script's own source as well as to the cache, so an edit of
  `merge_candidate_pool_sweep.py`, its header included, recomputes all twelve brains; the split
  sweep binds its checkpoints to the cache only.
- **The rule search of `candidate/discovery/`** (2026-11-29): the arrays and truth tables its
  evaluator reads (`candidate/discovery/results/{visible,hidden}/<brain>/`) are made from the cache
  and from the brain's `candidate/results/<brain>/` (794495: `results/test_source/794495/` of that
  folder), and `truth/meta.json` records the cache (path, size, date, SHA-256); nothing checks a
  pack against the cache later (since 2026-12-15 a stored list of candidates is checked against
  that date, `rule_evaluator.stored_list`: "Ground truth changed in the bucket", above). After a
  brain's cache changes, and after its `candidate/results/` are made again:
  `candidate/discovery/build_packs.py --brain <b>` (794495: `prepare_test_brain.sh 794495`), then
  `reference_lines.py --kind <kind>` (the table and the lines' kept candidates,
  `results/references/<kind>/`), and `candidate/plot_capsule_errors.py` (2026-12-02: the
  capsule's errors, the traced neurons and since 2026-12-08 its omitted edges per brain by role, on the cache graph and
  on every fragment (the capsule's runs `candidate/results/<brain>/raw_swcs`; 794495: `results/test_source/794495/raw_swcs` of the discovery), `candidate/figures/capsule_errors.png`,
  drawn from the truth tables and in Git; with `--metric new` the figure of the other version's packs and runs, `capsule_errors_4d3b20a.png`, since 2026-12-16). The number of candidates the declared rule produces, by
  which every rule is measured (the cut of a list, for split until 2026-12-08; for merge the unit
  a list's length was priced in from 2026-12-03 to 2026-12-06; the unit a list's length is
  reported in), changes with the cache, and so does the number of nodes of the brain's graph, by
  whose share a list is priced (merge since 2026-12-06, split since 2026-12-08;
  `graph.nodes` of the pack's `truth/meta.json`), so a finished search's figures for that brain
  (`results/runs/<run>/summary.json`) no longer compare
  ([candidate/discovery/README.md](../candidate/discovery/README.md)). A run's `reached/` (the
  errors its rules reached, kept by their row in a brain's truth table for the evaluator's report)
  belongs to the packs the run was made with in the same way. So do that folder's
  `results/position/`, `results/replay/` and `results/replay_cuts/` (2026-12-01): the scripts
  check their inputs against the packs and the cache, and all three are made again after a brain's
  cache changes (steps 7 to 9 of that README). `results/rule_parts/` (2026-12-07, step 10) is
  of the packs a run was chosen with: after a search brain's cache has changed, `rule_parts.py`
  stops in both steps (`--measure` because the rule's list on the new graph is not the one the
  choice stored, `--plot` because the pack no longer has the numbers of nodes and sites that
  `--measure` recorded), so its figures (`candidate/discovery/policy_illustration/`, the folder
  of the figures that show what a found rule does, since 2026-12-08; `figures/` before) stay
  those of the earlier packs, as a run's own do.
  Since 2026-12-01 a pack's merge truth also holds
  `merge_reach.csv`, the nodes at which a cut removes each capsule merge site, copied from
  `candidate/results/<brain>/` where `candidate/merge_reach.py` writes it (inside `run_brain.sh`
  and `prepare_test_brain.sh`). After a change of that script alone: `merge_reach.py` per brain,
  `compare_with_capsule.py`, `compare_with_reference.py`, `plot_precision_recall.py`, then
  `build_packs.py --brain <b> --merge-truth` and `reference_lines.py --kind merge`; the split
  side of every pack and result stays as it is. Since 2026-12-15 a pack and a search's
  `engine.json` name the commit of the capsule's metric package the truth is of (`metric`; absent
  before, when every pack was of the capsule's own `478aede`), and `choose_and_test.py` reads the
  packs of the version a run was searched with. A pack of another version
  (`build_packs.py --metric new`, from that version's capsule runs and `merge_reach` files in the
  brain's `candidate/results/`) goes to `results/visible_<commit>/` or `results/hidden_<commit>/`
  and is made again after them, and after it the version's merge reference lines
  (`reference_lines.py --kind merge --metric new`: `results/references_<commit>_merge.csv`,
  `results/references_<commit>/`) and cut replay (`results/replay_cuts_<commit>/`). The nine
  brains hold those of `4d3b20a` since 2026-12-15. Since 2026-12-16 `--metric` is `new` when it
  is not given: `build_packs.py`, `reference_lines.py`, `replay_cuts.py` and
  `plot_capsule_errors.py` as this item names them without a version take `--metric old` for
  the packs, lines, replay and figure of the capsule's own version, and are run a second time
  without it for those of `4d3b20a` (split has no reference lines of that version).
  `prepare_test_brain.sh 794495` without a second argument stays the brain's own preparation.
- **Documents quoting numbers**: `proofreader_evolve/TODO.md` (pool counts in its data section;
  its section 9 quotes dated figures of `candidate/`),
  `notebooks/merge_label_shadow_findings.md`, the feature specifications (item 5).

## 5. Verification after a rebuild

Before the build of a new brain, or after its `configs/segmentation_paths.json` entry changes,
`python -m labeled_cache.source_check --brains <b> --record` confirms that the fragment SWCs and
the dense segmentation are one segmentation run (close to 100% of sampled fragment node voxels
carry the fragment's own segment id). After the build:

1. `preflight` passes for every brain (tables and sidecars).
2. GT matches GCS: `python -m labeled_cache --brains <brain> --mcl 100` compares a reused cache's GT
   with the current GCS tracings (same resampling) before any stage runs and rebuilds a stale cache;
   a current cache reports no changed or added neurons.
3. On-demand contexts: probe a few TRAIN candidates with the chosen geometry/image descriptor
   on a compute node; verify source access, alignment and finite outputs before a full call.
4. Pool identity: compare the new companion with the previous one (same segment pairs or
   junction coordinates; which labels changed) as done for 794495 in
   `cache/ground_truth_inventory_20261013.md` section 8.
5. Canonical agreement: `notebooks/merge_canonical_gap.py --measure --brains <b>` then
   `--plot`; cache precision against canonical near 90% means the two sides use the same GT.
   For splits, `notebooks/split_canonical_gap.py --measure --brains <b>` (labels the raw GT with
   the segmentation itself, about 5 to 10 min per brain): cache labels should hold about 97%
   of the canonical pairs whose segments both exist in the fragments graph.

## 6. Lessons recorded this week

- The base cache is reused silently; a GT update needs both pkl files removed.
- The alignment receipt binds the cache file identity, so every cache rebuild needs the
  review redone before any image read.
- A graph reload renumbers node ids and therefore pool hashes, even with identical fragments.
- S3 image volumes can be deleted: 794491's 2025-10-26 volume was, and its cached `img_path`
  failed with `NOT_FOUND ... .zarray` (2026-10-16). Point the prefix and the alignment review at
  the surviving volume, then run `--refresh-image-path`; `BrainDataset.load_from_cache` opens
  `img_path` eagerly, so the base cache is unusable until then. The rewrite changes the file
  identity, so the alignment receipt is re-recorded afterwards.
  On 2026-11-08 AIND deleted the raw `fused.zarr` of 754613 and 751473 (levels and root metadata
  removed over the day); both prefixes keep a `fused-denoised.zarr` with the same shape, spacing and
  chunking, and the only other fusions of these brains are separate runs on a grid about eight times coarser. The prefixes, the cache
  `img_path` (`--refresh-image-path`, 522 s for both brains), the raw pools and sidecars (new cache
  identity) and the receipts (`figs/candidate_image_alignment_20261108`) were redone the same day;
  On 2026-11-09 the raw `fused.zarr` of 747807, 750318 and 754610 were found deleted as well (read
  the evening before) and the same steps were repeated for them (`--refresh-image-path` 911 s for the
  three brains, receipts `figs/candidate_image_alignment_20261109`); before the switch their denoised
  volumes were checked against the fragments and, on the same voxel windows, against the dense
  segmentation. The same evening 754612 and 794493, whose raw volumes were still present, were switched
  to their `fused-denoised.zarr` after the same checks (raw and denoised patches coincide at zero shift),
  so that a later deletion cannot interrupt a run. These seven brains, 841260 and the reserved 794495
  (whose `fused.zarr` AIND denoised at the tile level before fusion) read denoised pixels; 802449, 789202
  and 794491 read unprocessed fusions and have no denoised volume on the same grid
  (`cache/dataset_source_status_20261108.md`).
- `prepare_feature_tables.py` exits 1 when its final preflight finds no sidecars; the tables
  are complete nonetheless.
- Inside the user's Slurm job use `srun --jobid=<job> --overlap -n1 ...`; without `-n1` the
  command runs once per job task and large steps are OOM-killed.
