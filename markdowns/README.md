# markdowns/

Self-contained documents for agents: the cache schemas and the task specifications
handed to AutoDiscovery together with one labeled cache. `proofreader_evolve` does not
read these files.

The recorded 794495 submissions and baselines below describe historical discovery
work. Since 2026-11-04 that brain has no development role (since 2026-11-14 it is used
only for post-analysis of finished evolution runs); do not reuse those examples as new
training or discovery instructions. On 2026-11-27 the segmentation of 794495 was replaced
(`docs/labeled_caches.md`): its cache and companions were regenerated that day, and on
2026-11-28 the counts and baselines of the two specifications were recomputed from them.
The runs of 2026-10-19 and 2026-10-20 and their detectors were made on the earlier
segmentation.
Prepare new inputs from the explicitly selected development brains. See the
[current dataset split](../docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run).

## Current documents

| File | Purpose |
|---|---|
| `labeled_dataset_cache.md` | Schema of the labeled `_add.pkl` caches: fragment and GT graphs plus the baked-in merge/split/omit labels. Loads offline. The reference cited by README, CLAUDE.md, the detector-builder agent and `agentic/run_detector_build_workflow.py`. |
| `dataset_cache.md` | Schema of the plain `dataset_cache_<brain>_mcl<N>.pkl` (GT and U-Net skeleton graphs only, no labels), for trials that receive a collection of plain caches. |
| `merge_features_for_proofreader_evolve.md` | **Merge feature discovery for `proofreader_evolve`** (2026-10-12, revised 10-13, 10-15, 10-17, 10-21, 11-12 and 11-28). Submitted to AutoDiscovery with `dataset_cache_794495_mcl100_add.pkl` and `rerank_companion_794495_merge.{npz,json}`. Dataset only: discover GT-blind per-candidate features (whole fragment graph, label-free candidate columns, raw image) on the fixed merge candidates (junctions and, since 10-17, tip-to-shaft nodes), judged by out-of-fold top-of-ranking precision over GT-labeled rows (1 / 0; NaN excluded). No detector scores, earlier features or feature catalogue are provided. Results go through `agentic/run_discovery_workflow.py` and `agentic/run_detector_build_workflow.py` to a new frozen detector, whose score is `detector_score` (p_0) in `proofreader_evolve`. |
| `split_features_for_proofreader_evolve.md` | **Split feature discovery for `proofreader_evolve`** (2026-10-12, revised 10-13, 10-15 twice, 10-21 and 11-28), the same task for the fixed split segment pairs. Submitted with the same pkl and `rerank_companion_794495_split.{npz,json}`. |
| `rerank_companion_<brain>_{merge,split}.{npz,json}` | Companion files of the two specifications: candidates, three-valued labels, folds, manifest. Gitignored; regenerate on a compute node with `python -m proofreader_evolve.cli.export_rerank_companion --brain 802449 --kinds split --pool-only` (rows and labels straight from the cache with the pool declared in `proofreader_evolve/candidate_pools.json`, minutes; without `--pool-only` it needs prepared tables and sidecars). Pass them to `agentic/run_discovery_workflow.py` with `--companion` when auditing a run, always the files that run was given. Present for 794495 (the submission) and 802449 (audit confirmation). Split: regenerated 2026-10-15 for the `tip_to_any_node|r=80|k=2` pool; the r=50 files of 2026-10-13/14, which split runs 1 and 2 were given, were deleted on 2026-10-17 with those runs. Merge: regenerated 2026-10-17 for the `junction+tip_to_shaft|nms=20|gap=20|k=2|r=150` pool and the relabeled caches; the 2026-10-13/14 exports were deleted. Present files: 802449 of 2026-11-12 (denoised segmentation, `length_v2` labels: merge 79,621 rows with 128 positives, split 479,867 with 11,058) and 794495 of 2026-11-27 (after its segmentation changed: merge 56,735 rows with 64 positives, split 302,077 with 5,138; before, 192,177 with 173 and 689,677 with 2,497). `scripts/check_rerank_spec_code.py` runs a specification's code on its four files and compares it with the evolution readers (both kinds passed on the 794495 files on 2026-11-28). |

Each error type is one AutoDiscovery submission: its specification, the pkl and its
two companion files. Plan: `proofreader_evolve/plans/autodiscovery_rerank_spec.md`.

The earlier detector-discovery specifications (`merge_detection_from_fragmentsv2.md`,
`split_detection_from_fragmentsv3.md`, `merge_detection_from_imagev2.md`,
`split_detection_from_imagev3.md`) are in `archive/` since 2026-10-12. They are not
aligned with `proofreader_evolve`: they use free candidate sets, count every
non-positive as negative, report AUC/AP or set metrics, and allow coordinates as
inputs.

All task specifications share one rule: a GT firewall. Phase 2 code (detector or feature) may read
only the fragment reconstruction (and, where allowed, the raw image), never GT fields.
The specification names the forbidden cache fields.

## Lineage (dates are when the file was added to git)

| Family | Versions, oldest to newest | Current |
|---|---|---|
| Merge, fragments | `merge_detection_from_fragments.md` (07-28) → `_orig` (08-07, earlier "blind detection" framing saved as a copy) → `v2` (08-24) | archived |
| Split, fragments | `split_detection_from_fragments.md` and `_orig` (08-07) → `_simple` (08-11, simpler computation only) → `v2` (08-24, adds open exploration) → `v3` (08-24, two candidate views) | archived |
| Merge, image | `merge_detection_from_image.md` (08-11) → `v2` (08-20) | archived |
| Split, image | `split_detection_from_image.md` (08-11) → `v2` (08-20, disciplined discovery) → `v3` (08-24) | archived |
| Feature discovery for `proofreader_evolve` | combined draft (10-11, not committed) → one specification per error type (10-12) → both revised (10-13: substitute-data ban, measured baseline figures on the companions regenerated from the rebuilt 794495 cache, increment-over-baseline rule; the 10-12 texts are `archive/{merge,split}_features_for_proofreader_evolve_20261012.md`) → both revised again (10-15: tie-aware average precision with corrected baseline figures, AP-difference and subgroup reporting rules, the `INPUTS READ` line, fewer constraints on what to explore; the 10-13 texts are `archive/{merge,split}_features_for_proofreader_evolve_20261013.md`) → split revised a second time the same day (10-15: candidate pool `tip_to_any_node|r=80|k=2` instead of r=50, row and label counts and gap baseline from the regenerated companion; the text before it is `archive/split_features_for_proofreader_evolve_20261015.md`) → merge revised (10-17: tip-to-shaft candidate family, relabeled counts, degree baseline and labeled-share reference recomputed, per-family reporting; the 10-15 text is in git history only, since the runs given it were deleted) → both revised (10-21, after the audits of new-merge-1_2026-10-19 and new-split-1_2026-10-20: the scoring code gains `paired_bootstrap_delta_ap` and `tie_break_null`, the raw baseline is told apart from the refit control, `VARIANTS COMPARED` and the image read count become printed checks, feature-validity rules name the recurring faults; merge adds the degree-4 model rule and within-family contrasts, split adds matched-gap contrasts and the non-tip-partner rule; the texts given to those runs are `archive/merge_features_for_proofreader_evolve_20261017.md` and `archive/split_features_for_proofreader_evolve_20261015b.md`) → merge revised (11-07: the 802449 reference figures after that brain's source change; 11-12: `length_v2` relabel, 146 to 173 positives, degree baseline recomputed; the 10-21 text is in git history, commit `e78266b`) → both revised (11-28: the segmentation of 794495 was replaced on 11-27, so every count and baseline figure is recomputed from the companions of that day, the cable-length example included; rules and code unchanged; the texts before it are in git history, commits `1da2db3` for merge and `e78266b` for split) | `merge_features_for_proofreader_evolve.md`, `split_features_for_proofreader_evolve.md` |
| Cache intent | `labeled_dataset_cache_section3_discovery.md` (06-29): an alternative "§3 Intent", open discovery of what splits, merges and omits are associated with; superseded by the task specifications | — |

Superseded versions are kept in `archive/` unchanged, so past AutoDiscovery runs can
still be matched to the text they were given. The repository does not record which
specification each AutoDiscovery run used; check that run's export.
