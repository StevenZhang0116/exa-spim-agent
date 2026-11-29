# Fragment length of split candidate pairs (2026-10-21; tables of 2026-11-28)

> **Tables brought to the present outputs on 2026-11-28.** The first version of this note (2026-10-21)
> held 794495 on its raw segmentation, 802449 on the segmentation it had until 2026-11-05, and 754613.
> Four sources have been replaced since (802449 on 2026-11-05; 794495, 789202 and 841260 on
> 2026-11-27, `docs/labeled_caches.md`) and all twelve brains are measured. Every row below is read
> from `notebooks/split_fragment_length/` as it stands; the first table gives the day each brain was
> measured, and each of those outputs carries the pool digest and the label counts of the brain's
> present split table (checked 2026-11-28). The conclusions are those of 2026-10-21; where a figure
> behind them moved, the text says so.

Script: `notebooks/split_fragment_length.py` (`--measure` per brain on a compute node, `--plot`,
`--canonical` on the companion brains). Pool: the declared split pool `tip_to_any_node|r=80|k=2`,
enumerated through `export_rerank_companion.pool_only_bank` (same rows and labels as the
companions; pool and label digests checked against `notebooks/label_counts/`). Fragment length is
the cable length of a segment in the cached (smoothed, 2 um resampled) fragment graph, summed over
the graph's edges per connected component and then per segment id.

    srun --jobid=<job> --overlap -n1 -c4 bash -lc 'cd exa-spim-agent && \
        /home/zihan.zhang/.conda/envs/panda/bin/python -u notebooks/split_fragment_length.py \
        --measure --brains <brains> --force'
    python -u notebooks/split_fragment_length.py --canonical --brains 794495 802449
    python notebooks/split_fragment_length.py --plot

## Distributions (median cable length, um)

Classes are the labels of the pair: 1 a split, 0 judged by GT and no split, NaN not judgeable.

| brain | measured | rows 1 / 0 / NaN | shorter fragment 1 / 0 / NaN | longer fragment 1 / 0 / NaN | all fragments (median) |
|---|---|---|---|---|---|
| 794495 | 2026-11-27 | 5,138 / 5,909 / 291,030 | 209 / 194 / 124 | 798 / 667 / 235 | 189,899 (139) |
| 802449 | 2026-11-06 | 11,058 / 14,466 / 454,343 | 176 / 176 / 113 | 479 / 500 / 191 | 314,965 (125) |
| 789202 | 2026-11-27 | 5,504 / 4,359 / 19,880 | 175 / 176 / 134 | 456 / 462 / 301 | 31,518 (168) |
| 841260 | 2026-11-27 | 4,051 / 4,741 / 562,405 | 185 / 172 / 151 | 544 / 455 / 408 | 315,847 (158) |
| 794491 | 2026-10-21 | 1,820 / 2,568 / 1,339,548 | 232 / 230 / 121 | 1,411 / 1,079 / 202 | 678,895 (131) |
| 794493 | 2026-10-21 | 1,759 / 2,660 / 506,495 | 250 / 227 / 124 | 1,660 / 1,013 / 229 | 273,988 (134) |
| 747807 | 2026-10-21 | 1,509 / 1,853 / 2,208,376 | 143 / 133 / 127 | 475 / 386 / 399 | 830,993 (140) |
| 750318 | 2026-10-21 | 1,156 / 1,272 / 1,234,684 | 160 / 153 / 127 | 523 / 549 / 386 | 606,890 (141) |
| 751473 | 2026-10-21 | 5,063 / 5,716 / 1,981,442 | 182 / 151 / 125 | 886 / 605 / 384 | 896,082 (139) |
| 754610 | 2026-10-21 | 1,707 / 1,677 / 397,672 | 148 / 130 / 120 | 414 / 328 / 327 | 236,185 (134) |
| 754612 | 2026-10-21 | 1,245 / 1,718 / 131,302 | 158 / 135 / 117 | 498 / 363 / 254 | 99,632 (134) |
| 754613 | 2026-10-21 | 1,048 / 1,275 / 104,753 | 159 / 148 / 119 | 461 / 384 / 275 | 95,617 (137) |

On its raw segmentation (2026-10-21) 794495 had 2,497 / 3,579 / 683,601 rows, shorter fragment
307 / 308 / 148 um, longer fragment 2,543 / 1,997 / 304 um and 366,904 fragments (median 160 um).

## Label 1 versus 0 (AUC, shorter length first; `auc.csv`)

| brain | shorter fragment, pooled | within gap tertiles | longer fragment, pooled | within gap tertiles | gap itself |
|---|---|---|---|---|---|
| 794495 | 0.479 | 0.495 / 0.523 / 0.474 | 0.463 | 0.504 / 0.507 / 0.503 | 0.898 |
| 802449 | 0.497 | 0.500 / 0.485 / 0.482 | 0.509 | 0.528 / 0.506 / 0.488 | 0.836 |
| 789202 | 0.498 | 0.508 / 0.482 / 0.470 | 0.505 | 0.501 / 0.496 / 0.487 | 0.841 |
| 841260 | 0.466 | 0.493 / 0.478 / 0.481 | 0.466 | 0.486 / 0.479 / 0.499 | 0.898 |
| 794491 | 0.510 | 0.496 / 0.520 / 0.478 | 0.470 | 0.480 / 0.491 / 0.499 | 0.911 |
| 794493 | 0.466 | 0.461 / 0.482 / 0.423 | 0.425 | 0.448 / 0.488 / 0.515 | 0.925 |
| 747807 | 0.466 | 0.515 / 0.479 / 0.473 | 0.465 | 0.530 / 0.472 / 0.508 | 0.870 |
| 750318 | 0.499 | 0.594 / 0.541 / 0.554 | 0.534 | 0.642 / 0.574 / 0.556 | 0.902 |
| 751473 | 0.442 | 0.484 / 0.460 / 0.422 | 0.446 | 0.482 / 0.436 / 0.427 | 0.918 |
| 754610 | 0.448 | 0.480 / 0.470 / 0.507 | 0.439 | 0.456 / 0.479 / 0.525 | 0.916 |
| 754612 | 0.438 | 0.498 / 0.473 / 0.427 | 0.440 | 0.496 / 0.465 / 0.413 | 0.878 |
| 754613 | 0.455 | 0.482 / 0.436 / 0.507 | 0.445 | 0.477 / 0.427 / 0.542 | 0.899 |

## Canonical measurement (`canonical_<brain>.json`, per-fold logistic fits, raw gap baseline)

794495 on its companion of 2026-11-27 (11,047 labeled rows, 5,138 positives, raw gap 0.8846);
802449 on its present pool, measured 2026-11-07 (25,524 labeled rows, 11,058 positives, raw gap
0.8211).

| brain | variant | AP | delta to raw gap | bootstrap 95% |
|---|---|---|---|---|
| 794495 | shorter fragment length alone | 0.4861 | -0.398 | |
| 794495 | both lengths | 0.5086 | -0.376 | |
| 794495 | refit control: gap alone | 0.8835 | -0.0011 | [-0.0024, +0.0004] |
| 794495 | gap + both lengths | 0.8825 | -0.0021 | [-0.0038, -0.0004] |
| 802449 | shorter fragment length alone | 0.4242 | -0.397 | |
| 802449 | both lengths | 0.4272 | -0.394 | |
| 802449 | refit control: gap alone | 0.8206 | -0.0005 | [-0.0011, +0.0000] |
| 802449 | gap + both lengths | 0.8144 | -0.0068 | [-0.0095, -0.0044] |

The positive share of the labeled rows is 0.47 on 794495 and 0.43 on 802449, so length alone (AP
0.42 to 0.51) ranks at chance. Added to gap, length is a small LOSS on both brains (on the raw
segmentation of 794495 it was NULL: -0.0013, interval -0.0105 to +0.0075). `VARIANTS COMPARED 4`
per brain.

## Reading

1. Fragment length does not separate true splits from GT-judged non-splits: the pooled AUCs lie
   between 0.42 and 0.53 on the twelve brains, the matched-gap AUCs scatter on both sides of 0.5
   (750318 is the one brain where they lie above 0.5 in every tertile, 0.54 to 0.64, on 1,156
   positives), and the canonical increment over the raw gap ranking is negative on both companion
   brains. Not a feature.
2. What length does separate is judgeable from unjudgeable rows, on most brains: the shorter
   fragment of a labeled pair is longer than that of an unlabeled pair on every brain (by 5 to 13%
   on 747807, by about 60 to 70% on 794495, and it is about twice as long on 794491 and 794493), and
   the longer fragment is about three times as long on 794495 and four to seven times on 794491 and
   794493, because a long fragment is more likely to touch a traced neuron (`segment_on_gt`). On
   747807, 754610 and 841260 the difference in the longer fragment is small (label-0 pairs within
   12% of the unlabeled median).
   The canonical `label_shift` of the length-only scores is KS 0.10 to 0.43. Any feature that
   correlates with fragment length (node counts, branch counts, path lengths to a soma, total
   intensity sums) inherits this shift: it is measured out of fold on the long-fragment rows and
   deployed on the short-fragment majority. The Firewall rule of the split specification
   (labeled-versus-unlabeled share) already flags this; the length distributions here are the
   mechanism.
3. Side observation: 22.5% of the fragments of 754613 are shorter than 100 um in the cache
   (minimum 70 um) although the caches are `mcl100`. The loader applies the minimum to the raw
   swc path length and then smooths and resamples each irreducible edge
   (`GraphLoader.resample_curve_3d`), which shortens it. Cache lengths are therefore not the
   filter's lengths; thresholds on cable length must be read off the cache. The same holds on
   every brain: the shortest fragment in a cache is 66 to 79 um.
