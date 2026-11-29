# Fragment / segmentation source agreement

Receipts of `python -m labeled_cache.source_check`: sampled interior fragment nodes read back from the
dense segmentation, agreement = exact + within-1-voxel matches over nodes read. Matched sources give
close to 100%; an unrelated segmentation run gives close to 0%.

Sections are appended, so a brain can have several rows, and the receipt of its present source is
its latest one: the 2026-10-29 section for 794491, 794493 and the six older-microscope brains, the
2026-11-05 section for 802449, and the sections of 2026-11-27 for 789202 and 841260 (16:25) and for
794495 (17:17). Every other row of 794495, 802449, 789202 and 841260 describes a source that was
replaced and stays as the record of that check.

## 2026-10-29T13:58:45-07:00 on hpc-code.corp.alleninstitute.org

`python -m labeled_cache.source_check --brains 794495 802449 789202 794493 794491 747807 754610 754612 754613 750318 751473 --record`

The 802449 and 789202 rows of this table are the sources replaced on 2026-11-05; the receipts of their
denoised replacements are in the next section. The 794495 row is the raw segmentation replaced on
2026-11-27 (receipt in the last section of that date). The rows stay as the record of that check.

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 794495 | `raw.unet_449_792_202_splits_and_merges_831600` | 60 | 240 | 230 | 10 | 0 | 0 | 0 | 100.0% | matched |
| 802449 | `raw.unet_r3_ckpt_425250_seedfix_overlapfix` | 60 | 240 | 223 | 17 | 0 | 0 | 0 | 100.0% | matched |
| 789202 | `raw.unet_r3_ckpt_425250_seedfix_overlapfix_rempm` | 30 | 120 | 116 | 4 | 0 | 0 | 0 | 100.0% | matched |
| 794493 | `mean40.stddev105.mask.136168199.no_omitted_20k.ffn.mt_0.1` | 60 | 240 | 237 | 3 | 0 | 0 | 0 | 100.0% | matched |
| 794491 | `mean40.stddev105.mask.136168199.no_omitted_20k.ffn.mt_0.1` | 60 | 240 | 235 | 4 | 0 | 1 | 0 | 99.6% | matched |
| 747807 | `202501_73227862_855_mean80.mask.136168199.no_omitted_20k.ffn.mt_0.1` | 60 | 240 | 215 | 25 | 0 | 0 | 0 | 100.0% | matched |
| 754610 | `202503_73227862_855_mean80.mask.136168199.no_omitted_20k_v3.ffn.mt_0.1` | 60 | 240 | 203 | 37 | 0 | 0 | 0 | 100.0% | matched |
| 754612 | `202505_73227862_855_mean50.mask.136168199.no_omitted_20k.ffn.mt_0.1` | 60 | 240 | 209 | 30 | 1 | 0 | 0 | 99.6% | matched |
| 754613 | `202504_73227862_855_mean50.mask.136168199.no_omitted_20k.ffn.mt_0.1` | 60 | 240 | 193 | 42 | 3 | 2 | 0 | 97.9% | matched |
| 750318 | `202504_73227862_855_mean80_dynamic` | 53 | 212 | 180 | 32 | 0 | 0 | 0 | 100.0% | matched |
| 751473 | `202503_73227862_855_mean80.mask.136168199.no_omitted_20k_v3.ffn.mt_0.1` | 60 | 240 | 233 | 6 | 1 | 0 | 0 | 99.6% | matched |

## 2026-11-05T23:30:35-08:00 on n266

`python -m labeled_cache.source_check --brains 789202 802449 841260 --record`

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 789202 | `denoised_v2.unet_tri_denoised_2370000_move_09_segment_09_it2` | 31 | 124 | 103 | 20 | 1 | 0 | 0 | 99.2% | matched |
| 802449 | `denoised_v2.unet_tri_denoised_2370000_move_09_segment_09` | 59 | 236 | 178 | 56 | 2 | 0 | 0 | 99.2% | matched |
| 841260 | `denoised.unet_tri_denoised_2370000_move_09_segment_09_it2` | 38 | 152 | 117 | 31 | 3 | 1 | 0 | 97.4% | matched |

The 802449 row is that brain's present source. The 789202 and 841260 rows are the `_it2` sources
replaced on 2026-11-27 (receipts in the sections of that date).

## 2026-11-26T23:33:40-08:00 on n08

`python -m labeled_cache.source_check --brains 789202 --record`

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 789202 | `denoised.unet_tri_denoised_2370000_move_09_segment_09_it2` | 31 | 124 | 103 | 20 | 1 | 0 | 0 | 99.2% | matched (info object decoded here) |

The folder of the 2026-11-05 receipt (`denoised_v2...`) no longer exists on the bucket. This
folder, written 2026-11-09, gives that receipt's counts node for node; its `info` object lacks
`Content-Encoding` and is decoded on our side (`scripts/gzip_info_fallback.py`). The check of this
folder against the labeled cache of 2026-11-06 is in
[dataset_artifact_dependencies.md](dataset_artifact_dependencies.md).

## 2026-11-27T15:23:55-08:00 on n08

`python -m labeled_cache.source_check --brains 794495 --record`

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 794495 | `denoised.unet_tri_denoised_2370000_move_09_segment_09` | 60 | 240 | 200 | 39 | 1 | 0 | 0 | 99.6% | matched |

Superseded the same day. The entry then named `.../swcs`, which this check read as the folder `swcs/`
(10,000 archives). The builder and the metrics list by prefix and also took in `swcs_unfiltered/`
(11,000 archives, every long fragment twice); that build was stopped. The entry now names
`swcs_unfiltered`, receipt below, and the check refuses an entry whose prefix reaches two folders.

## 2026-11-27T16:25:58-08:00 on n08

`python -m labeled_cache.source_check --brains 789202 841260 --record`

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 789202 | `denoised.unet_tri_denoised_2370000_move_09_segment_09` | 42 | 168 | 136 | 30 | 2 | 0 | 0 | 98.8% | matched (info object decoded here) |
| 841260 | `denoised.unet_tri_denoised_2370000_move_09_segment_09` | 60 | 240 | 191 | 47 | 2 | 0 | 0 | 99.2% | matched |

## 2026-11-27T17:17:52-08:00 on n08

`python -m labeled_cache.source_check --brains 794495 --record`

| brain | segmentation_id | fragments | nodes | exact | within 1 vox | background | other id | failed | agreement | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 794495 | `denoised.unet_tri_denoised_2370000_move_09_segment_09` | 46 | 184 | 158 | 26 | 0 | 0 | 0 | 100.0% | matched |

Fragments of 794495 from `swcs_unfiltered/` (1,000 archives, 3,021,040 SWCs). The three sections of
2026-11-27 are the receipts of the source change of that day (794495 from its raw segmentation,
789202 and 841260 from `segment_09_it2`, all to `segment_09`):
[dataset_artifact_dependencies.md](dataset_artifact_dependencies.md).

## Which fragment folders hold every fragment (2026-11-28, n08)

A fragment folder holds one SWC skeleton per segment, in zip archives. Some were written with every
segment's skeleton, some only with skeletons of about 100 um and more; the folder name does not
always say which. Measured for the twelve brains: every folder beside the configured one was listed,
and archives of each fragment folder were read until about 3,000 SWCs were in hand (at most 40
archives). Cable length is measured as the cache builder measures it (SWC coordinates times the
anisotropy 0.748, 0.748, 1.0, summed over the edges of one file). SWC totals are estimates from the
archives read, except the two exact counts of 794495.

| brain | fragment folder used | size | SWCs | shortest read | read below 100 um | content |
|---|---|---:|---:|---:|---:|---|
| 747807 | `swcs` | 6.48 GB | about 9.6 M | 7.5 um | 91% | every fragment |
| 750318 | `swcs_4is_10kic` | 4.90 GB | about 7.7 M | 7.5 um | 94% | every fragment |
| 751473 | `swcs` | 7.89 GB | about 12.6 M | 8.8 um | 93% | every fragment |
| 754610 | `swcs` | 2.71 GB | about 5.2 M | 8.2 um | 96% | every fragment |
| 754612 | `swcs` | 0.76 GB | about 1.2 M | 8.0 um | 92% | every fragment |
| 754613 | `swcs` | 0.84 GB | about 1.5 M | 8.4 um | 94% | every fragment |
| 789202 | `swcs` | 0.29 GB | about 0.64 M | 7.5 um | 95% | every fragment |
| 802449 | `swcs` | 2.20 GB | about 4.7 M | 7.5 um | 94% | every fragment |
| 841260 | `swcs` | 2.56 GB | about 4.9 M | 7.5 um | 94% | every fragment |
| 794495 | `swcs_unfiltered` | 1.37 GB | 3,021,040 | 0.0 um | 95% | every fragment |
| 794491 | `swcs` | 1.57 GB | about 0.70 M | 81.2 um | 1.9% | filtered at about 100 um before it was written |
| 794493 | `swcs` | 0.67 GB | about 0.31 M | 90.9 um | 2.2% | filtered at about 100 um before it was written |

Each folder is the only fragment folder of its segmentation, except on 794495, whose folder also
has `swcs/` (0.40 GB, 156,326 SWCs, shortest read 87.1 um, 1.6% below 100 um): the filtered copy of
`swcs_unfiltered/`, not used. So ten caches are built from every fragment and two, 794491 and 794493,
from folders that were filtered already; the bucket has nothing else for those two. The builder
applies its own 100 um rule in every case, so each cache holds fragments of at least 100 um either
way. What a filtered folder costs is the fragments near the threshold, where the two length measures
disagree: on 794495, 3,626 fragments of 100 to 139 um are in `swcs_unfiltered/` and not in `swcs/`
(about 2% of the fragments the cache keeps). The same loss on 794491 and 794493 cannot be measured.
A program that reads a fragment folder directly instead of the cache (the capsule on the raw SWCs,
the reference metrics) sees skeletons of short segments only where the folder holds every fragment.
