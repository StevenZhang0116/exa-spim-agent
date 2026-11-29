# The candidate stage as it is: how many candidates, how many labeled 1, and what the capsule counts

*Part of the [exa-spim-agent](../README.md) documentation.*

The sites that a policy ranks are not chosen by the policy. Fixed geometric rules enumerate them
from the fragment graph (`candidate_rules.py`, parameters in
`proofreader_evolve/candidate_pools.json`), and evolution only orders that fixed pool. Before an
agent is given a part in the choice of sites, this folder measures the stage as it is
(the user's question, 2026-11-26), with three numbers per brain:

1. how many candidates the rules produce;
2. how many of them the labels call an error (label 1), and how many ground truth can judge at all;
3. how the candidates labeled 1 relate to the errors that the CodeOcean capsule counts
   ([`evaluation/`](../evaluation/README.md)), the metric that judges an edited graph.

Nothing here feeds an evolution run, and no cache, pool table or file of the capsule is changed.

**Brains.** Eight: 754610, 754612, 754613, 802449, 789202, 794491, 794493, 841260. 794495 is
left out as everywhere, and 747807, 750318 and 751473 by the user's choice for this analysis
("these brains are old"). The roles of the brains in the evolution runs (TRAIN or development
validation) are not considered here (the user, 2026-11-26): the numbers are counts of the rules'
output, no model is fitted or compared. An exploration of single sites that is meant to change
the rules would have to respect those roles.

**Independent of other results.** Everything is computed again inside this folder: the
candidates are enumerated from the caches, the capsule is run on graphs written here, and every
later step reads only `candidate/results/`. Nothing is read from
`proofreader_evolve/feature_tables/` or `evaluation/results/`, so a rebuilt pool table or a
deleted evaluation result does not change what is recorded here. What the numbers do depend on
is written into each brain's `candidates.json`: the cache file (size, date, SHA-256), the
declared rules, the SHA-256 of `candidate_rules.py` and the commit. The code imports the
graph export, the piece-level truth and the capsule runner from `evaluation/` and the rule loader
from `proofreader_evolve/harness/candidate_pools.py`; it copies none of them.

| Path | Content | In Git |
|---|---|---|
| `enumerate_candidates.py` | step 1: the declared rules on a brain's cache; the candidates with their labels and the counts | yes |
| `build_capsule_inputs.py` | step 3: the cache graph as SWCs for the capsule, unedited and with the split candidates labeled 1 joined | yes |
| `compare_with_capsule.py` | step 5: the capsule's merge sites against the merge candidates, the capsule's counts before and after the joins, and the tables of all brains | yes |
| `run_brain.sh` | steps 1 to 4 for one brain, each in its environment | yes |
| `README.md` | this file, with the results | yes |
| `results/<brain>/` | `merge_candidates.csv.gz`, `split_candidates.csv.gz`, `gt_merge_sites.csv`, `candidates.json`; `capsule_segments/`; `unedited/`, `joined/`, `joined_s50/` (each `fragments.zip`, `.json`, `capsule/`; the joined ones also `fragments_joins.csv`, `fragments_connections.txt`); `merge_sites_vs_candidates.csv`, `merge_labeled_1_vs_capsule.csv`, `comparison.json` | no (`results/` is ignored) |
| `results/summary.csv`, `results/summary.md` | one row per brain with every number; the tables below | no |
| `results/<brain>.log`, `results/<brain>.enumerate.log` | the console log of a brain; for the six brains measured on 2026-11-26, the log of step 1 run a second time that day, which added the neuron names to the tables (the candidates came out identical) | no |

## Procedure

```bash
# on a compute node, from the repository root; one brain (10 to 30 minutes; 802449, with 38 ground-truth neurons, an hour)
bash candidate/run_brain.sh 802449 > candidate/results/802449.log 2>&1
# all brains side by side, then the comparison (panda)
for b in 754610 754612 754613 802449 789202 794491 794493 841260; do
    bash candidate/run_brain.sh $b > candidate/results/$b.log 2>&1 &
done; wait
python candidate/compare_with_capsule.py
```

1. **Candidates** (`enumerate_candidates.py`, panda). `candidate_rules.build_universe` under the
   declared rule of each kind, on the cache `cache/dataset_cache_<brain>_mcl100_add.pkl`
   (fragments of at least 100 um). Each candidate gets the evaluator label that the evolution
   runs use (`candidate_rules.three_valued_labels`).
2. **Segments under ground truth** (`evaluation/run_capsule_original.py --segments-only`, the
   capsule's environment). The capsule loads the ground truth, reads the segmentation at every
   ground-truth node and lists the segments it finds; it evaluates only fragments of those
   segments. The option stops there. The list of the cache itself (the segments of
   `gt_node_canonical_label`) is not the same and was not used: on 841260 it lacks 74 of the
   7,124 segments whose fragments the capsule reads and holds 10 others.
3. **Graphs for the capsule** (`build_capsule_inputs.py`, panda). The cache's fragments of the
   listed segments as SWCs: unedited; with every split candidate labeled 1 joined by an edge
   between the two nodes of its closest occurrence (`joined`); and with only those in which both
   pieces label at least 50 um of the neuron's ground truth (`joined_s50`). Joins are made closest
   first, and a join between two pieces that earlier joins already connect is skipped.
4. **The capsule** (`evaluation/run_capsule_original.py`, unmodified capsule code) on the three
   graphs.
5. **Comparison** (`compare_with_capsule.py`, panda), for all brains at once.

## Definitions

* **Candidate.** Merge: a node of the fragment graph, either a branching node (degree 3 or
  more) or a shaft node within 20 um of another segment's tip, thinned to one per 20 um on a
  segment. Split: a pair of segments, found from a fragment tip to the nearest node of each of
  its 2 nearest other segments within 80 um. The exact rules are in the docstring of
  `candidate_rules.py`.
* **Label 1.** Merge: the candidate lies within 20 um of fragment cable of a merge site that the
  cache records (`gt_merge_sites`, label policy `length_v2`). Split: ground truth puts the two
  segments next to each other on one neuron (`candidate_rules.split_truth`).
* **Judgeable.** Label 0 or 1 and not empty. Merge: the candidate's segment labels a
  ground-truth node and the candidate is within 150 um of one. Split: both segments label a
  ground-truth node.
* **A capsule merge site and a candidate at the same place.** The candidate is a node of the
  site's segment within 20 um (Euclidean) of the site. Each capsule site falls in the first
  class that applies: a candidate labeled 1 is there; one labeled 0; one that ground truth
  cannot judge; none.
* **Splits the candidates account for.** The capsule counts splits per neuron and gives no
  positions (a split is a place where the neuron's ground truth passes from one fragment to
  another, directly or over an unlabeled stretch that reaches no tip). The measure is therefore
  the change of its count when the candidates labeled 1 are joined, together with the merges
  the joins make.
* **Named on pieces.** A label belongs to a pair of segments, a join to two connected pieces of
  the graph. `named_on_pieces` says whether ground truth puts those two pieces next to each
  other (`join_split_candidates.piece_truth`, the reading `labels`).

## Results (2026-11-26; 789202 and 841260 again on 2026-11-27)

Run on n08 at commit `b7f66e5` (plus this folder and the `--segments-only` option of the
capsule runner, not committed then), with the rules `junction+tip_to_shaft|nms=20|gap=20|k=2|r=150`
and `tip_to_any_node|r=80|k=2` and the label policy `length_v2`. Six brains are on their caches of
2026-11-11, measured on 2026-11-26. 789202 and 841260 are on caches built on 2026-11-27: that day
the user moved both from the segmentation `..._segment_09_it2` to `..._segment_09`, the model 802449
already had ([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)),
and every step of this folder was run again for the two brains (their earlier outputs were deleted;
their earlier rows are at the end of this section).
The tables are those of `results/summary.md`; every number is in `results/summary.csv`.

### 1. How many candidates, how many labeled 1

| Brain | GT neurons | Merge candidates | judgeable | labeled 1 | Split candidates | judgeable | labeled 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 10 | 191,083 | 3,408 | 21 | 401,056 | 3,384 | 1,707 |
| 754612 | 10 | 70,950 | 2,348 | 22 | 134,265 | 2,963 | 1,245 |
| 754613 | 7 | 78,253 | 1,620 | 9 | 107,076 | 2,323 | 1,048 |
| 802449 | 38 | 79,621 | 11,524 | 128 | 479,867 | 25,524 | 11,058 |
| 789202 | 12 | 8,679 | 3,474 | 14 | 29,743 | 9,863 | 5,504 |
| 794491 | 9 | 542,686 | 7,475 | 142 | 1,343,936 | 4,388 | 1,820 |
| 794493 | 10 | 198,751 | 6,137 | 41 | 510,914 | 4,419 | 1,759 |
| 841260 | 13 | 130,601 | 4,929 | 145 | 571,197 | 8,792 | 4,051 |
| all | 109 | 1,300,624 | 40,915 | 522 | 3,578,054 | 61,656 | 28,192 |

* Ground truth can judge 3.1% of the merge candidates and 1.7% of the split candidates. The
  rules run on every fragment of the cache; the tracings cover 109 neurons.
* Among the judgeable candidates 1.3% of the merge candidates are labeled 1 (522 of 40,915; by
  brain 0.4% on 789202 to 2.9% on 841260) and 46% of the split candidates (28,192 of 61,656;
  40% on 794493 to 56% on 789202). A merge site is one candidate in 78 that can be judged, a
  split nearly one in two.
* The counts equal those of the pool tables in `proofreader_evolve/feature_tables/` on the
  date of the measurement, row count, judgeable and labeled 1, for both kinds on all eight brains
  (for 789202 and 841260 the tables rebuilt on 2026-11-27). That is a check of the recomputation,
  not a dependency.

### 2. What the rules reach of the cache's own ground truth

The rule's own audit (`candidate_rules.merge_audit`, `split_audit`): of the merge sites that the
cache records, how many have a candidate within 20 um of fragment cable (the label radius) and
within 150 um; of the pairs of cache segments that ground truth puts next to each other, how
many have a candidate.

| Brain | Recorded merge sites | a candidate within 20 um of cable | within 150 um | Pairs of cache segments ground truth puts next to each other | with a candidate |
|---|---:|---:|---:|---:|---:|
| 754610 | 27 | 21 | 25 | 1,725 | 1,707 |
| 754612 | 23 | 21 | 22 | 1,383 | 1,245 |
| 754613 | 10 | 9 | 10 | 1,082 | 1,048 |
| 802449 | 150 | 129 | 136 | 13,758 | 11,058 |
| 789202 | 18 | 14 | 15 | 5,965 | 5,504 |
| 794491 | 152 | 143 | 148 | 1,839 | 1,820 |
| 794493 | 50 | 41 | 45 | 1,774 | 1,759 |
| 841260 | 167 | 145 | 150 | 4,437 | 4,051 |
| all | 597 | 523 | 551 | 31,963 | 28,192 |

* 88% of the recorded merge sites have a candidate at the label radius (523 of 597), 92% within
  150 um. 74 sites have none at the label radius.
* 88% of the pairs have a candidate (28,192 of 31,963). Four brains are at 97% or more; 789202 is
  at 92%, 841260 at 91%, 754612 at 90% and 802449 at 80%.

### 3. Merge candidates and the capsule's merge sites

The capsule's merge sites on the unedited cache graph, by the candidate of the site's segment
that lies within 20 um, and the candidates labeled 1 by whether a capsule site is there.

| Brain | Capsule merge sites | a candidate labeled 1 there | labeled 0 | not judgeable | no candidate | a recorded cache site there | Candidates labeled 1 | at a capsule site |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 54 | 16 | 17 | 0 | 21 | 21 | 21 | 16 |
| 754612 | 29 | 14 | 8 | 0 | 7 | 15 | 22 | 15 |
| 754613 | 17 | 6 | 7 | 0 | 4 | 6 | 9 | 6 |
| 802449 | 162 | 86 | 27 | 0 | 49 | 99 | 128 | 86 |
| 789202 | 27 | 8 | 6 | 0 | 13 | 10 | 14 | 8 |
| 794491 | 179 | 106 | 39 | 0 | 34 | 111 | 142 | 106 |
| 794493 | 96 | 20 | 47 | 0 | 29 | 24 | 41 | 20 |
| 841260 | 191 | 107 | 49 | 0 | 35 | 121 | 145 | 107 |
| all | 755 | 363 | 200 | 0 | 192 | 407 | 522 | 364 |

* **Less than half of the capsule's merge sites have a candidate labeled 1**: 363 of 755 (48%),
  from 21% on 794493 to 59% on 794491.
* **The rule reaches more of them than the labels do.** At another 200 sites (26%) a candidate
  of the segment is there and its label is 0. At 192 sites (25%) the segment has no candidate
  within 20 um. So 563 of the 755 sites (75%) have a candidate of the present rule.
* **The two site lists differ.** 407 capsule sites have a merge site of the cache within 20 um;
  348 do not, and those are sites the labels cannot have. Of the 392 sites without a candidate
  labeled 1, 45 have a recorded cache site (40 of them in the class without any candidate: the
  rule did not reach a site the cache knows).
* **The 20 um radius does not decide this.** Of the 392 sites without a candidate labeled 1,
  5 have one within 50 um and 6 within 100 um.
* **In the other direction 70% of the candidates labeled 1 are at a capsule site** (364 of 522;
  49% on 794493, 57% on 789202, 67% to 76% on the others). The other 158 have no capsule site of
  their segment within 20 um, and 144 of them none within 100 um: places that the labels call a
  merge and the capsule does not count.
* On 841260 the unedited graph of this folder and the cache graph of `evaluation/README.md`
  (run separately on 2026-11-27) give the capsule the same totals: 191 merges and 6,406 splits.

### 4. Split candidates and the capsule's split count

The capsule's counts on the unedited cache graph, after every split candidate labeled 1 is
joined, and after only those with 50 um on both pieces are joined.

| Brain | Capsule splits | Candidates labeled 1 | Joins made | splits after | merge sites added | Joins made, 50 um | splits after | merge sites added |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 3,091 | 1,707 | 1,690 | 1,045 | 4 | 1,588 | 1,204 | 2 |
| 754612 | 2,754 | 1,245 | 1,227 | 947 | 6 | 1,189 | 1,056 | 1 |
| 754613 | 1,955 | 1,048 | 1,030 | 556 | 6 | 995 | 657 | 4 |
| 802449 | 18,678 | 11,058 | 10,720 | 6,959 | 111 | 10,402 | 7,765 | 22 |
| 789202 | 10,075 | 5,504 | 5,462 | 4,379 | 7 | 5,420 | 4,462 | 0 |
| 794491 | 3,848 | 1,820 | 1,797 | 1,090 | 56 | 1,581 | 1,542 | 11 |
| 794493 | 4,008 | 1,759 | 1,717 | 1,030 | 16 | 1,574 | 1,380 | 1 |
| 841260 | 6,406 | 4,051 | 3,958 | 2,323 | 109 | 3,775 | 2,514 | 9 |
| all | 50,815 | 28,192 | 27,601 | 18,329 | 315 | 26,524 | 20,580 | 50 |

| Brain | Merges | joined | 50 um | % merged edges | joined | 50 um | Edge accuracy | joined | 50 um | ERL, um | joined | 50 um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 54 | 34 | 33 | 4.11 | 20.14 | 18.68 | 73.00 | 59.39 | 60.70 | 2,857 | 3,971 | 4,072 |
| 754612 | 29 | 25 | 20 | 2.25 | 11.15 | 11.04 | 64.73 | 57.28 | 57.38 | 3,740 | 7,047 | 7,036 |
| 754613 | 17 | 15 | 13 | 3.97 | 14.40 | 14.30 | 75.91 | 66.39 | 66.47 | 4,757 | 10,720 | 10,568 |
| 802449 | 162 | 241 | 158 | 2.78 | 12.48 | 9.23 | 77.85 | 70.95 | 74.09 | 1,080 | 4,948 | 5,249 |
| 789202 | 27 | 27 | 20 | 0.30 | 2.76 | 2.10 | 73.96 | 74.21 | 74.86 | 1,054 | 3,771 | 3,933 |
| 794491 | 179 | 181 | 143 | 18.43 | 53.47 | 50.54 | 74.08 | 39.70 | 42.52 | 6,607 | 9,950 | 9,766 |
| 794493 | 96 | 58 | 47 | 16.17 | 43.43 | 33.62 | 73.72 | 47.20 | 56.93 | 3,744 | 13,340 | 16,943 |
| 841260 | 191 | 269 | 172 | 3.52 | 27.02 | 20.56 | 81.16 | 59.38 | 65.75 | 1,162 | 3,593 | 4,170 |

Edge figures are unweighted means over the neurons of a brain.

* **The candidates labeled 1 account for about two thirds of the capsule's splits on the cache
  graph.** The 27,601 joins take the count from 50,815 to 18,329: 64% gone, 1.18 splits per
  join, from 57% on 789202 to 74% on 794493. With the 50 um condition 26,524 joins remove 60%
  (56% to 66%).
* **About a third of the capsule's splits has no candidate labeled 1.** What kind of place
  they are was not looked at here.
* **Every candidate labeled 1 joins two pieces that ground truth puts next to each other**
  (`named_on_pieces` equals the number labeled 1 on all eight brains): in these caches a
  segment is one connected piece, so the label of a pair and the join of its two nodes say the
  same thing. 96% of them pass the 50 um condition (27,098 of 28,192).
* **The joins make few new merge sites and still spoil the edge figures.** Joining all adds 315
  merge sites that were not there before (111 on 802449, 109 on 841260, 56 on 794491); with the
  50 um condition 50. The share of merged edges nevertheless rises on every brain, 2.7-fold to
  9.2-fold (for instance 2.78% to 12.48% on 802449, 3.52% to 27.02% on 841260 and 18.43% to
  53.47% on 794491), while ERL rises 1.4-fold to 4.6-fold. Edge accuracy falls by 7 to 34 points
  on seven brains; on 789202, where merged edges reach only 2.76% after the joins, it does not
  move (73.96 to 74.21). This is the effect that `evaluation/README.md` describes for 841260 and
  794495: the capsule counts every edge of a fragment that has a merge as merged, and a join makes
  the fragment longer. No merge was cut first here.
* **The merge count is not a reading of that damage.** After the joins it falls on four brains,
  stays at 27 on 789202 and rises on three (by 79 on 802449, 78 on 841260 and 2 on 794491); with
  the 50 um condition it is below the unedited count on all eight, with merged edges 2 to 7 times
  as high. Why the count falls was not traced.

Ground truth of the two sides:

* 754613: the cache's ground truth has N001-754613-YP and the capsule's has not (the cache
  reads `ground_truth_tracings/754613/voxel`, 7 neurons; the capsule `.../world/`, 6). 72 of
  the 1,048 split candidates labeled 1 are named by that neuron alone and 1 of the 10 recorded
  merge sites was found on it; the capsule cannot see them, and their joins are among those
  made. On the other seven brains the two sets of neurons have the same names.

The two brains before their source changed (segmentation `..._segment_09_it2`, caches of
2026-11-11, measured on 2026-11-26; the eight-brain totals of that day in the last row):

| Brain | Merge candidates | labeled 1 | Split candidates | labeled 1 | Capsule merge sites | a candidate labeled 1 there | labeled 0 | none | Capsule splits | after the joins | with 50 um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 789202 | 16,691 | 15 | 47,039 | 5,260 | 37 | 12 | 7 | 18 | 16,849 | 6,345 | 8,360 |
| 841260 | 174,038 | 131 | 884,923 | 3,322 | 189 | 97 | 60 | 32 | 7,185 | 3,296 | 3,699 |
| all eight | 1,352,073 | 509 | 3,909,076 | 27,219 | 763 | 357 | 212 | 194 | 58,368 | 21,268 | 25,663 |

On `segment_09` both brains have a quarter to a half fewer candidates of either kind and more
split candidates labeled 1; the capsule counts 40% fewer splits on 789202's cache graph and 11%
fewer on 841260's. The eight-brain shares in the bullets above move by at most four points (the
split candidates labeled 1 among the judgeable ones from 42% to 46%, the splits removed with the
50 um condition from 56% to 60%).

### What this says about the candidate stage

* The pools are large against what can be judged: 4.9 million candidates on eight brains,
  102,571 of them judgeable, 28,714 labeled 1.
* Measured against the cache's own ground truth the rules reach about nine in ten of what is
  recorded (88% of the merge sites at the label radius, 88% of the pairs).
* Measured against the capsule, the merge side is limited by the labels before it is limited by
  the rule: a candidate of the present rule is at 75% of the capsule's merge sites, a candidate
  labeled 1 at 48%. A policy that ranked the labels perfectly would point at fewer than half of
  the merges the capsule counts on these brains, and 30% of what the labels call a merge the
  capsule does not count.
* On the split side the candidates labeled 1 cover about two thirds of the capsule's splits on
  the cache graph, and joining them is not safe as long as merges are in the graph.
* Nothing here says how an agent would do. These are the reference numbers for the fixed rules.

### Limits

* **789202's segmentation is read through a workaround.** The folder of its segmentation,
  `from_google/789202/whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09/`,
  stores its `info` object without `Content-Encoding`, which the capsule's reader rejects, so the
  capsule runner decodes that object on our side (`scripts/gzip_info_fallback.py`); each run's
  `run_info.json` says so. The capsule's code is as for the other brains, and the cache builder
  reads the folder the same way
  ([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)). The
  `..._segment_09_it2` folder that the brain used until 2026-11-27 has the same defect.
* **The cache graph is the scope.** The candidates and the capsule's counts are those of
  fragments of at least 100 um. On the raw SWCs the capsule counts far more splits (16,551
  against 6,406 on 841260, `evaluation/README.md`); no candidate reaches the rest.
* **Two definitions of a merge.** The labels come from the cache's merge sites (`length_v2`),
  the capsule has its own rule. Which part of the two rules differs was not traced, here or in
  `evaluation/`.
* **Joins on the unedited graph.** The joins measure what the candidates labeled 1 cover. They
  are not the edit procedure of `evaluation/`, where merges are cut first.
* **Counts, not sites.** No site was looked at in the image. The classes say where a candidate
  is, not why the labels and the capsule disagree.
* Four of the eight brains are development-validation brains of the evolution runs; see
  "Brains" above.
* One run per brain. The outputs take about 11 GB (`du` of 2026-11-27).
