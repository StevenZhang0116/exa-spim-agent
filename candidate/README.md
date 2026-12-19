# The candidate stage as it is: how many candidates, and how they stand against what the capsule counts

*Part of the [exa-spim-agent](../README.md) documentation.*

The sites that a policy ranks are not chosen by the policy. Fixed geometric rules enumerate them
from the fragment graph (`candidate_rules.py`, parameters in
`proofreader_evolve/candidate_pools.json`), and evolution only orders that fixed pool. Before an
agent is given a part in the choice of sites, this folder measures the stage as it is
(the user's question, 2026-11-26), with four things per brain:

1. how many candidates the rules produce;
2. how many of them the labels call an error (label 1), and how many ground truth can judge at all;
3. how the candidates stand against the errors that the CodeOcean capsule counts
   ([`evaluation/`](../evaluation/README.md)), the metric that judges an edited graph: how many of
   its merge sites and of its splits have a candidate, which candidates are at one, what the labels
   say there, and what its split count does when the split candidates labeled 1 are joined;
4. how much of the distance between the labels and the capsule is the distance between the
   capsule and the reference metric, the older version of its package that the labels follow
   (added 2026-11-28).

**The capsule is the standard here (the user, 2026-11-28: "we will use the capsule in the
candidate/ related calculation").** The two versions of the metric do not report the same merges
(section 5). In the calculations of this folder an error is what the capsule counts: a merge is a
merge site it reports on the cache graph, and a split is one of the places its split count is
made of. The labels of the
evolution runs follow the older version; every table keeps them, as what the policies are trained
and scored on, and no longer as the truth the candidates are measured against. Only this folder's
reading changes with that: the caches, their labels, the pools and the runs are as they were.
Since 2026-12-15 steps 4 and 5 can also read the capsule's runs with a newer version of its metric
package (`4d3b20a`, section 6), and since 2026-12-16 that version is what the scripts read when
none is named (`--metric`, default `new`; the user's request). Only the option's default moved:
the capsule itself still fixes `478aede`, every number outside section 6 is of that version, and
`--metric old` gives it again.

Nothing here feeds an evolution run, and no cache, pool table or file of the capsule is changed.

**What comes next, and what is left for later (the user, 2026-11-28).** The rules are heuristics,
and the aim is a candidate stage that an agent can discover. For now that discovery and its
evaluation use the caches only, judged by the capsule as above: "currently we only evaluate and
discover based on the new cache files, using the new segments, no need to worry about the
proofreader_evolve now". What a discovered stage would ask of the evolution runs (a figure that
does not depend on the pool, one definition of an error for both stages, the pool as an input of a
run, the roles of the brains) is listed as deferred in
[proofreader_evolve/TODO.md](../proofreader_evolve/TODO.md), section 9.

**The discovery (2026-11-29): [discovery/](discovery/README.md).** A search engine writes
candidate rules and an evaluator scores them by the capsule (the split trials below and the first
merge trials at the number of candidates the declared rule produces on each brain; since then by
all a rule returns at a price, below); the search sees the four TRAIN brains among the eight, the
other four choose among its best rules, and 794495 is the test, once per run or set. Thirty-six trials are kept:
thirteen for split with two search engines, twenty-three for merge (the last seven, of 2026-12-16 to 12-18, by the
newer metric version of section 6 and the present ground truth; below). The first split trial's rule reaches 94.4%
of the capsule's splits on the test brain against the declared rule's 84.6%, and 92.9% against
85.8% on the four brains the search never saw, mostly by reaching unlabeled stretches longer than
the declared rule's 80 um; read the other way, it reaches the declared rule's recall with 46% of
the declared rule's candidates on the test brain and with about 60% on the others. The rule of the
second (2026-11-30) reaches 95.6% on the test brain and 93.7% on those four brains, and the
declared rule's recall with 35% and 53% to 59% of its candidates. A third trial (2026-11-30), the
first engine again after the evaluator's report to the search was extended, found a rule that
reaches 94.5% and 93.1%, as the first did. The fourth and fifth (2026-12-01) are the second
engine with that report and 100 programs where the earlier searches had 40, twice with identical
settings: their rules reach 96.0% and 95.6% on the test brain and 94.4% and 94.1% on those four
brains. Each rule returns a ranked list that is cut at the declared rule's number (the first
generates 3.3 to 4.2 times as many, the second 9.5 to 12.7 times, the third 2.6 to 9.5 times, the
last two 3.9 to 4.8 times), so part of the gain is the order a rule gives its candidates; of the
splits the second rule misses, nine in ten have a candidate further down its list. The two runs
of one setting differ by 0.2 to 0.5 points and the other settings have one run each, so no
difference of that size between runs can be given to the engine, the report or the length of a
search. The merge searches followed the merge definition of 2026-12-01
(below). Eleven of them, made from 2026-12-01 to 12-05 by three merge scores no longer in use,
were deleted on 2026-12-08 with all they wrote, as an earlier one by the 20 um radius had been;
a brief record of them is in [discovery/](discovery/README.md) ("Earlier merge trials,
deleted"). Since 2026-12-02 a run's rule must be better than the declared rule on the brains
that choose before it is tested ("Procedure" there), and since 2026-12-03 a merge rule is
scored by the recall of all it returns less a price for the length of its list ("The task"
there). On
2026-12-04 and 12-05 an exploration of the four search brains with AutoDiscovery was built,
made and audited, as an optional stage in front of a merge search whose findings the engine's
model may use or not ([discovery/](discovery/README.md), "An exploration before a search"; the
same was made for split on 2026-12-07, and two of the four split searches of 2026-12-08 and two of the four of 2026-12-09 read its findings). Since 2026-12-06 the
price is one value for all brains, 0.04 for every 1% of a brain's nodes (N, the declared
rule's number of candidates on a brain, is 0.4% to 1.7% of them). Four searches with the findings were made with it on 2026-12-06, two of 40
programs and two of 80, each chosen and tested by itself: all four found a rule (0.81 to 0.86 by
that score on the four brains that choose against the declared rule's 0.72, 0.8441 to 0.8780 on
the test brain against 0.8166; [discovery/](discovery/README.md), their section). Three searches of 40 programs with the same
settings and without the findings followed on 2026-12-07, each chosen and tested by itself: all
three found a rule, with lists about as long as the declared rule's (0.76 to 0.77 by that score
on the four brains that choose, under the four; 0.8709 to 0.8888 on the test brain, above three
of the four; their section there). Six searches of 80 programs followed on 2026-12-07 and
12-08, three without the findings and three with them, each chosen and tested by itself: of the
eight searches of that length the five with the findings are higher in every run on the search
brains (0.88 to 0.90 by that score for 0.83 to 0.85) and on the brains that choose (0.80 to
0.86 for 0.78), and not apart on the test brain (0.8355 to 0.8780 for 0.8393 to 0.8850; the
last of their sections there). Three searches of 200 programs with the findings followed on
2026-12-09 and 12-10, one of them ended by the engine's cost limit after 180, each chosen and
tested by itself: the three searches end highest of the sixteen on the search brains (0.91 to
0.92 by that score) and all three found a rule, 0.81 to 0.87 on the brains that choose, where
one is the highest of the sixteen and the three lie as far apart as runs of 80 programs did,
and 0.8666 to 0.8856 on the test brain, each with an interval against the declared rule that
includes zero (their section there). Seven searches by the newer version of the capsule's
metric package (section 6) followed on 2026-12-16 to 12-18, with the findings of that
version's exploration, two of 40 programs and five of 100, each chosen and tested by itself on
the present ground truth: all seven found a rule, 0.72 to 0.80 by that score on the brains that
choose against the declared rule's 0.65 and 0.75 to 0.81 on the test brain against 0.67, every
interval against the declared rule above zero; the version counts other sites, so these do not
compare with the sixteen before (their section there). The report was extended once more on 2026-12-01
(what each class of errors costs of the score, and what a rule won and lost against the rule
it was made from); the merge searches had it, no split search before those of 2026-12-08. Since
2026-12-08 a split rule is scored as a merge rule is, by all it returns: the recall less 0.02 for
every pair per 100 nodes of a brain (the declared rule 0.7874 on the search brains;
[discovery/](discovery/README.md), "The task"). The first four searches with it,
`split_trial06` to `split_trial09` (2026-12-08, 40 programs, two with the findings of the split
exploration and two without), all found a rule, level on every group of brains: 0.863 to 0.870
on the brains that choose against the declared rule's 0.796 and 0.866 to 0.873 on the test
brain against 0.780, with 95.6% to 96.5% of its splits from lists of 1.3 to 1.5 N; no
difference shows between the searches with the findings and those without (their section
there). Four more of 100 programs (`split_trial10` to `split_trial13`, 2026-12-09) all found a
rule: three score 0.870 to 0.874 on the brains that choose and 0.874 to 0.882 on the test
brain, and `split_trial12`, without the findings, 0.891 and 0.897: it reaches what the others
reach (94.7% and 95.3% of the splits) with fewer pairs than the declared rule returns, because
it cuts its list by the price. Another search of its setting ended 1.5 to 1.9 points below it
there, so nothing is given to the setting (their section there). Several such rules are made one by the pairs of segments at least m of them return,
counted from the runs' stored candidates with no search ("The pairs several split rules return"
there). Of seven split rules (those four and three from searches of 100 programs of 2026-12-09) the
pairs at least four return score above each rule on the search brains; for merge the same vote
stays below its best rule there. What such combinations scored on the brains that choose and on
the test brain was taken out of the documents on 2026-12-17 at the user's word, with their rule
files and records. The five split rules found before
were then measured as section 4 measures the declared rule, on the four search brains
(2026-12-01): where their candidates lie, what the labels say of them and what joining them does.
Joined at every capsule split a found rule removes 91.8% to 94.0% of the capsule's splits against
the declared rule's 80.9%, but five sixths of that gain is in pairs the labels do not name
([discovery/](discovery/README.md), the section before its last). The same day cuts at the
declared candidates beside the capsule's merge sites were judged by the capsule there, and the
definition of a candidate at a capsule merge site was made from them (Definitions): the merge
figures by the capsule in this file are counted by it since then. The declared rules, the pools,
the labels and every other number of this folder are unchanged by the discovery.

**Brains.** Eight: 754610, 754612, 754613, 802449, 789202, 794491, 794493, 841260. 794495 is
left out of this folder's measurement as everywhere (in `discovery/` it is the test brain, by the
user's decision of 2026-11-29, with its candidates and capsule run under `discovery/results/`),
and 747807, 750318 and 751473 by the user's choice for this analysis
("these brains are old"). The roles of the brains in the evolution runs (TRAIN or development
validation) are not considered here (the user, 2026-11-26): the numbers are counts of the rules'
output, no model is fitted or compared. An exploration of single sites that is meant to change
the rules would have to respect those roles; `discovery/` does, its search and the exploration
in front of it (2026-12-04) read the TRAIN brains only. One figure here shows 794495 and the
roles that search gives the nine brains: the second
figure of the results, which counts the capsule's errors and the traced neurons and measures no
rule.

**Independent of other results.** Everything is computed again inside this folder: the
candidates are enumerated from the caches, the capsule is run on graphs written here, and every
later step reads only `candidate/results/` (step 6 and `merge_reach.py` also the cache once more;
the second figure also the truth tables of `discovery/`, see "The figure" below).
Nothing is read from `proofreader_evolve/feature_tables/` or `evaluation/results/`, so a rebuilt
pool table or a deleted evaluation result does not change what is recorded here. What the numbers
do depend on is written into each brain's `candidates.json`: the cache file (size, date,
SHA-256), the declared rules, the SHA-256 of `candidate_rules.py` and the commit. The code imports
the graph export, the piece-level truth, what a cut deletes and the capsule runner from
`evaluation/` and the rule loader from `proofreader_evolve/harness/candidate_pools.py`; it copies
none of them. One input is not computed here: step 6 reads the reference metric's output (its
merge sites and its table of neurons) from `metrics_out/`, and writes which run it read (folder,
size, date, SHA-256 of the site list) into `reference_comparison.json`.

| Path | Content | In Git |
|---|---|---|
| `enumerate_candidates.py` | step 1: the declared rules on a brain's cache; the candidates with their labels and the counts | yes |
| `build_capsule_inputs.py` | step 3: the cache graph as SWCs for the capsule, unedited and with the split candidates labeled 1 joined | yes |
| `merge_reach.py` | step 4, after the capsule's run on the unedited graph: per capsule merge site the nodes at which a cut removes it, which is what "a candidate at a capsule merge site" means here and in `discovery/` | yes |
| `compare_with_capsule.py` | step 5: the candidates by the capsule (its merge sites and its splits with and without a candidate, the candidates at one and their labels), the capsule's counts before and after the joins, and the tables of all brains | yes |
| `compare_with_reference.py` | step 6: the reference metric (the older version of the capsule's package, which the labels follow) beside the candidates and the capsule: its merge sites against the merge candidates and the capsule's merge sites, and its split count before and after the joins against the capsule's | yes |
| `plot_precision_recall.py` | the figure: recall and precision of the candidates by the capsule, per brain and per kind, from `results/summary.csv` (`--metric old`); it states that the candidates come from heuristic rules and gives each rule in a sentence, written from the parameters in the brains' `candidates.json`; with `--metric new`, the default since 2026-12-16, the same figure from `results/summary_4d3b20a.csv`, written to `figures/precision_recall_4d3b20a.png` (section 6) | yes |
| `plot_capsule_errors.py` | a second figure: how many merge sites and splits the capsule counts on each brain, how many traced neurons it judged the brain against and (since 2026-12-08) the share of their edges that no fragment covers, the capsule's `% Omit Edges`, each on the cache graph and, as a lighter bar, on every fragment SWC of the brain (`results/<brain>/raw_swcs`), with the brain's role in the rule search of `discovery/` (training, validation, test); nine brains, the folder's eight and the search's test brain 794495, from the rows of the truth tables in `discovery/results/` and of the capsule's results they were made from (`--metric old`); with `--metric new`, the default since 2026-12-16, the same figure from that version's packs and capsule runs (`unedited/capsule_4d3b20a`, `raw_swcs/capsule_4d3b20a`), written to `figures/capsule_errors_4d3b20a.png` (section 6) | yes |
| `run_brain.sh` | steps 1 to 4 for one brain, each in its environment; with a second argument that names another version of the metric package (`new`), step 4 alone in that version's environment | yes |
| `capsule_version.py` | the versions of `segmentation_skeleton_metrics` whose capsule runs a step can read (2026-12-15): `old`, the capsule's own `478aede` and the version of sections 1 to 5, and `new`, `4d3b20a`, which `--metric` is without a value since 2026-12-16; for each its environment, its script in `evaluation/` and the names of its files. It is the option `--metric` of `merge_reach.py`, `compare_with_capsule.py`, the two figures' scripts (2026-12-16) and `discovery/build_packs.py` and the second argument of `run_brain.sh` (section 6), and it reads the version a pack or a run of `discovery/` records | yes |
| `discovery/` | candidate rules found by a search and judged by the capsule: code, task texts, figure and results of its own ([discovery/README.md](discovery/README.md)); it reads this folder's `results/<brain>/` and writes only inside `discovery/` | yes (its `results/` is ignored) |
| `README.md` | this file, with the results | yes |
| `figures/precision_recall.png` | the figure of `plot_precision_recall.py --metric old`, shown at the head of the results | yes |
| `figures/capsule_errors.png` | the figure of `plot_capsule_errors.py --metric old`, shown after it | yes |
| `figures/precision_recall_4d3b20a.png`, `figures/capsule_errors_4d3b20a.png` | the two figures by the metric package at `4d3b20a` (`--metric new` of their scripts, 2026-12-16), shown at the end of section 6 | yes |
| `figures/search_workflow.png` | the workflow of [discovery/](discovery/README.md) as a picture, shown at the head of that README (2026-12-03, last revised 2026-12-08, when the split score's line followed that score; the brains of each stage are named in it since 2026-12-07; drawn by hand, no script) | yes |
| `figures/search_algorithms.png` | the three algorithms of [discovery/](discovery/README.md) much simplified, at the user's word of 2026-12-08: AutoDiscovery, which reads the data and gives findings, and the two search engines, AIDE (a tree of programs) and ShinkaEvolve (an archive of programs on two islands), each with what it sees of the data by its own design and in our runs: ShinkaEvolve sees only what an evaluator returns by design, AIDE's programs read the data by design and are kept here to the evaluator's score and report and a short optional analysis (drawn by hand, no script; shown in no section yet) | yes |
| `figures/combine_runs.png` | how `discovery/combine_runs.py` makes one rule of the rules of several searches, in the style of `search_workflow.png` (2026-12-08, the test brain's count added 2026-12-09; drawn by hand, no script, no result in it); shown in "The pairs several split rules return" of [discovery/](discovery/README.md) | yes |
| `figures/merge_criterion_4d3b20a.png` | when the metric package at `4d3b20a` counts a merge of a fragment with a traced neuron, as a picture in the style of `search_workflow.png` (2026-12-18, at the user's request; drawn by hand from `MergeCountMetric` of the installed package, no script, not to scale, no result in it): the distance of a fragment's nodes to the tracing, which nodes are along the neuron, which stretch off it is a merge, and where the site is put; shown in section 6 | yes |
| `figures/split_criterion.png` | when the capsule counts a split of a traced neuron, the companion of `merge_criterion_4d3b20a.png` (2026-12-18, at the user's request; drawn by hand from `OmitLengthsMetric` of the installed metric package, whose rule is the same at `478aede` and at `4d3b20a`, and from the capsule's relabelling of ground truth by fragment; no script, not to scale, no result in it): how a node of the tracing gets a fragment's label, which unlabeled stretches are filled, which places are splits and which truncations, and what is counted; shown in section 4 | yes |
| `results/<brain>/` | `merge_candidates.csv.gz`, `split_candidates.csv.gz`, `gt_merge_sites.csv`, `candidates.json`; `capsule_segments/`; `unedited/`, `joined/`, `joined_s50/` (each `fragments.zip`, `.json`, `capsule/`; the joined ones also `fragments_joins.csv`, `fragments_connections.txt`; `unedited/capsule/split_places.csv`, the places of the capsule's splits); `merge_reach.csv`, `merge_reach.json`; `merge_sites_vs_candidates.csv`, `merge_candidates_at_capsule_sites.csv`, `merge_labeled_1_vs_capsule.csv`, `split_places_vs_candidates.csv`, `split_candidates_at_capsule_splits.csv`, `comparison.json`; from step 6 `reference_merge_sites_vs_candidates.csv`, `reference_split_count.csv`, `reference_comparison.json`; `raw_swcs/` (2026-12-08, seven brains; 841260's of 2026-12-15, with its 100 neurons): the capsule on the brain's raw fragment SWCs, for the lighter bars of `figures/capsule_errors.png`; for another version of the metric package (section 6): `capsule_4d3b20a/` beside each of the three `capsule/` folders (the four search brains and the unedited graphs of the four others on 2026-12-15, the joined graphs of 789202, 794491 and 794493 and `joined_s50` of 841260 on 2026-12-16) and inside `raw_swcs/` (2026-12-16, for the lighter bars of `figures/capsule_errors_4d3b20a.png`), and `metric_4d3b20a/` with that version's `merge_reach` files, its tables of step 5 and `comparison.json` | no (`results/` is ignored) |
| `results/summary.csv`, `results/summary.md` | one row per brain with every number (`compare_with_capsule.py --metric old`); the tables of sections 1 to 4 below | no |
| `results/summary_4d3b20a.csv`, `results/summary_4d3b20a.md` | the same by another version of the metric package (`compare_with_capsule.py --metric new`; the four search brains on 2026-12-15, the eight brains since 2026-12-16); section 6 | no |
| `results/reference_summary.csv`, `results/reference_summary.md` | the same for step 6; the tables of section 5 | no |
| `results/<brain>.log`, `results/<brain>.enumerate.log`, `results/<brain>.places.log`, `results/<brain>.raw_swcs.log` | the console log of a brain; for the six brains measured on 2026-11-26, the log of step 1 run a second time that day, which added the neuron names to the tables (the candidates came out identical); the log of the capsule on the unedited graph run again on 2026-11-28 with `--split-places`; the log of the capsule on the raw fragment SWCs (2026-12-08); 841260, whose steps ran side by side as jobs on 2026-12-15, has a log per step instead (`841260.<step>.log`) | no |

## Procedure

```bash
# on a compute node, from the repository root; one brain (10 to 30 minutes; 802449, with 38 ground-truth neurons, an hour)
bash candidate/run_brain.sh 802449 > candidate/results/802449.log 2>&1
# all brains side by side, then the comparison (panda). --metric names the version of the capsule's metric
# package (candidate/capsule_version.py): old, the capsule's own, which sections 1 to 5 report, or new, which
# the scripts read since 2026-12-16 when the option is absent (section 6)
for b in 754610 754612 754613 802449 789202 794491 794493 841260; do
    bash candidate/run_brain.sh $b > candidate/results/$b.log 2>&1 &
done; wait
python candidate/compare_with_capsule.py --metric old
# the same by the newer version (section 6), after the brain's run above: step 4 alone, in that version's
# environment and into folders of its own, then step 5
bash candidate/run_brain.sh 754613 new > candidate/results/754613.new.log 2>&1
python candidate/compare_with_capsule.py
# the reference metric's merge sites and split count beside both (panda; loads the eight caches side by side, 2 minutes)
python candidate/compare_with_reference.py
# the figure of recall and precision by the capsule, from the summary of step 5 (panda, seconds)
python candidate/plot_precision_recall.py --metric old
# the capsule's errors and the traced neurons per brain, with the brains' roles in the rule search
# (panda, seconds; needs the truth tables of candidate/discovery/, steps 1 and 4 of its procedure).
# Its lighter bars need, once per brain, the capsule on the brain's raw fragment SWCs (the capsule's
# environment, a batch job each; 25 to 40 minutes and under 100 GB, 802449 about 110 GB: the package
# reads the archives in as many processes as the node has cores)
python -s -u evaluation/run_capsule_original.py --brain 802449 --out candidate/results/802449/raw_swcs
python candidate/plot_capsule_errors.py --metric old
# both figures by the newer version (section 6), written to figures/<name>_4d3b20a.png: after step 5
# by that version, and for the lighter bars the capsule of that version on the raw fragment SWCs (that
# version's environment), into a folder inside the capsule's own run (23 to 87 minutes a brain; 802449
# ran out of 100 GB and was given 220 GB)
python -s -u evaluation/run_capsule_latest.py --brain 802449 --out candidate/results/802449/raw_swcs/capsule_4d3b20a
python candidate/plot_precision_recall.py
python candidate/plot_capsule_errors.py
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
   graphs. On the unedited graph the runner's option `--split-places` also keeps the places the
   capsule's split count is made of (`unedited/capsule/split_places.csv`); the capsule's own files
   hold the count per neuron only. The option changes no file and no result of the capsule, and
   the run stops unless the kept places number the capsule's splits for every neuron. Since
   2026-12-01 the option also writes `split_sides.csv`, the labeled ground-truth nodes at the edge
   of each split, which [discovery/](discovery/README.md) measures the two nodes of a candidate
   against; the runs kept in `results/` were made before that and do not have the file. After
   the run on the unedited graph `merge_reach.py` (panda, the cache once more) lists for each of
   the capsule's merge sites the nodes at which a cut removes it (`merge_reach.csv`; Definitions).
5. **The candidates by the capsule** (`compare_with_capsule.py`, panda, half a minute), for all
   brains at once: which of the capsule's merge sites and of its splits have a candidate, which
   candidates are at one and what label they carry, and the capsule's counts before and after the
   joins. Steps 4 and 5 take the version of the capsule's metric package as an option and write
   another version's results into files of its own (`--metric`, section 6; since 2026-12-16 the
   option is `new` when it is absent, and `--metric old` gives the version of sections 1 to 5).
6. **The reference metric** (`compare_with_reference.py`, panda), for all brains at once. The
   labels follow the repository's reference metric, the older `segmentation_skeleton_metrics` of
   panda (`notebooks/evaluate_skeleton_metrics.py`, run on every fragment SWC;
   `metrics_out/<brain>/<segmentation>/`). The capsule is a later version of that package with
   another merge search and another split count. Merge: the step sets the reference sites against
   the candidates by position (a candidate of the site's segment within 20 um, the radius of the
   labels: a reference site is not a node of the cache graph, so the definition of step 5 does
   not apply to it), and against the capsule's sites one to one by position within 20 um. Split:
   it computes the reference metric's count from the labels the cache stores, in all and between
   the segments the cache holds, before and after the joins of step 3, beside the capsule's count
   on the same graphs. It refuses a reference run that is not of the cache's segmentation.

**The figure** (`plot_precision_recall.py`, panda, seconds) is drawn from the summary of step 5 and
from the rules that step 1 recorded. `figures/precision_recall.png` is in Git while `results/` is
not, so it is drawn again whenever step 5 has been run again. The second figure
(`plot_capsule_errors.py`, `figures/capsule_errors.png`) is the one thing here that reads
`discovery/`: the brains' roles from `discovery/rule_evaluator.py` and the truth tables of
`discovery/results/`, which `discovery/build_packs.py` makes from this folder's results (for
794495 from the discovery's own capsule run). It is drawn again whenever those tables are. Both
scripts take `--metric` and then draw the figure of another version of the metric package into a
file of its own (section 6).

## Definitions

* **Candidate.** Merge: a node of the fragment graph, either a branching node (degree 3 or
  more) or a shaft node within 20 um of another segment's tip, thinned to one per 20 um on a
  segment. Split: a pair of segments, found from a fragment tip to the nearest node of each of
  its 2 nearest other segments within 80 um. The exact rules are in the docstring of
  `candidate_rules.py`.
* **Label 1.** Merge: the candidate lies within 20 um of fragment cable of a merge site that the
  cache records (`gt_merge_sites`, label policy `length_v2`). Split: ground truth puts the two
  segments next to each other on one neuron (`candidate_rules.split_truth`). The label counts
  segments whose fragment the cache graph lacks, the capsule here does not
  (`markdowns/labeled_dataset_cache.md`, "Known gaps").
* **Judgeable.** Label 0 or 1 and not empty. Merge: the candidate's segment labels a
  ground-truth node and the candidate is within 150 um of one. Split: both segments label a
  ground-truth node.
* **A candidate at a capsule merge site** (since 2026-12-01). The candidate is one of the nodes at
  which a cut removes the site's merge by the capsule's own rule (`merge_reach.py`): within 12 um
  of path of a site that is a branch point, which is what a cut itself deletes; on the same
  unbranched path within 50 um of any other site. Until then it was a node of the site's segment
  within 20 um (Euclidean). That counted a site as missed where a cut 20 to 50 um away removes the
  merge, and as reached where a cut on an arm beside a branch point does not
  ([discovery/](discovery/README.md), "What a cut beside a merge site does"). Two sites are at
  the same place when they lie within 20 um of each other on one segment.
* **A merge by the capsule** (the folder's standard). A merge candidate at a capsule merge site of
  the unedited cache graph. A site is reached when it has such a candidate. The capsule reads only
  the fragments of the segments it finds under ground truth (step 2); a candidate on any other
  segment is outside what it can say.
* **The labels at a capsule site.** Each capsule site falls in the first class that applies: a
  candidate labeled 1 is there; one labeled 0; one that ground truth cannot judge; none.
* **A split by the capsule** (the folder's standard). A place where the neuron's ground truth,
  labeled by the fragments the capsule was given, passes from one fragment to another: an edge
  between two different labels, or a connected stretch of unlabeled nodes that holds no tip of the
  neuron. The capsule's split count is the number of these places; at `478aede` its files do not
  list them, and step 4 keeps them for both versions (the package at `4d3b20a` lists them itself,
  section 4). The fragments next to a place are its sides.
* **A split with a candidate.** A split candidate is a pair of segments, so a capsule split is
  reached when a candidate pairs two of the segments at its sides, wherever along the two
  fragments the candidate's nearest occurrence lies. The split takes the first class that applies
  among those candidates: labeled 1; labeled 0; one that ground truth cannot judge; none. A
  candidate is at a capsule split when it pairs the sides of at least one.
* **Recall and precision by the capsule** (the figure). Recall: of the errors the capsule counts,
  the share that has a candidate (merge sites reached; splits reached). Precision: of the
  candidates the capsule could judge, the share at one of its errors. For merge those are the
  candidates on the segments the capsule evaluated, for split the candidates between two such
  segments. Both describe the candidate rules alone: no policy ranks or chooses among the
  candidates, and the labels play no part.
* **Splits the joins remove.** The second measure on the split side: the change of the capsule's
  count when the candidates labeled 1 are joined, together with the merges the joins make.
* **Named on pieces.** A label belongs to a pair of segments, a join to two connected pieces of
  the graph. `named_on_pieces` says whether ground truth puts those two pieces next to each
  other (`join_split_candidates.piece_truth`, the reading `labels`).

## Results (2026-11-26; 789202 and 841260 again on 2026-11-27; section 5 and the first tables of sections 3 and 4 on 2026-11-28)

**Since 2026-12-15 841260 is measured against 100 traced neurons, where it had 13.** The bucket's
ground truth of the brain grew on 2026-12-04; at the user's decision its cache was rebuilt and
every step of this folder was run again for it, the earlier results overwritten
([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md), "Ground truth
changed in the bucket"). The seven other brains keep every number of both summaries. Of that day:
the two figures below with their tables, "841260 with 100 traced neurons" after them, "What this
says about the candidate stage" and "Limits". **Sections 1 to 5 were not written again: they are
the measurement the next paragraph describes, with 13 neurons on 841260, and their rows of 841260
and of all brains are not the present ones**, which are in `results/summary.md` and
`results/reference_summary.md`. Section 6 is of the four search brains and stands; its part "All
eight brains" (2026-12-16) is of the present truth.

Run on n08 at commit `b7f66e5` (plus this folder and the `--segments-only` option of the
capsule runner, not committed then), with the rules `junction+tip_to_shaft|nms=20|gap=20|k=2|r=150`
and `tip_to_any_node|r=80|k=2` and the label policy `length_v2`. Six brains are on their caches of
2026-11-11, measured on 2026-11-26. 789202 and 841260 are on caches built on 2026-11-27: that day
the user moved both from the segmentation `..._segment_09_it2` to `..._segment_09`, the model 802449
already had ([docs/dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)),
and every step of this folder was run again for the two brains (their earlier outputs were deleted;
their earlier rows are at the end of this section).
The tables are those of `results/summary.md`; every number is in `results/summary.csv`. Section 5
was measured on 2026-11-28 at commit `807c59b` (plus `compare_with_reference.py`) on the same
caches and candidates; its tables are those of `results/reference_summary.md`. The first table of
section 3 (the candidates by the capsule) was added the same day at commit `d262370` (plus the
change of `compare_with_capsule.py`), from the same candidates and capsule runs; step 5 run again
left every earlier number as it was. For the first table of section 4 (the capsule's splits with
and without a candidate) the capsule was run once more on the unedited graph of all eight brains
on 2026-11-28, at commit `ed8a7f0` plus the option `--split-places` of the runner, and those runs
replaced the earlier ones in `results/<brain>/unedited/capsule/`. On seven brains every figure of
the capsule and every merge site came out as before. On 802449 the split counts, the edge figures
and the total of 162 merges are the same, while four merge sites are now counted for another
neuron (N031-802449-JT instead of N032-802449-PP) and one of the four lies 10 um from where it
was, on the same segment: the capsule's merge count per neuron is not reproducible between runs
([evaluation/README.md](../evaluation/README.md)). No number of the tables below changed with it.
On 2026-12-01 the definition of a candidate at a capsule merge site changed (Definitions; the
user's decision after cuts beside sites were judged by the capsule). `merge_reach.py`, steps 5 and
6 and the figure were made again from the same candidates and capsule runs, so every merge figure
by the capsule below is by the new definition: the figure, section 3, and in section 5 the table
of the candidates at the sites of each group. The split figures and sections 1 and 2 are as they
were. The merge figures by the earlier definition (563 of 755 sites with a candidate, 568
candidates at a site) are in the Git history of this file.

### In one figure: recall and precision by the capsule

![Recall and precision of the candidates by the capsule, per brain and per kind](figures/precision_recall.png)

Drawn by `plot_precision_recall.py` from `results/summary.csv` (2026-11-28; again on 2026-12-01
with the merge definition of that day, and on 2026-12-15 with the 100 neurons of 841260); the
counts are those the first tables of sections 3 and 4 are made of. The candidates are chosen by a heuristic: one fixed
geometric rule per kind, read off the fragment graph alone, with no image, no ground truth and no
learned model or policy. The band above each kind's bars gives its rule in a sentence and by its
name in `proofreader_evolve/candidate_pools.json`; the sentence is written from the parameters that
each brain's `candidates.json` records, and the script stops if the brains do not share one rule.

| | Recall, all brains | by brain | Precision, all brains | by brain |
|---|---|---|---|---|
| Merge | 83.9% (1,547 of 1,843 capsule merge sites) | 59.3% to 89.7% | 2.0% (1,597 of 78,517 candidates) | 0.5% to 2.8% |
| Split | 82.7% (81,650 of 98,763 capsule splits) | 75.1% to 92.8% | 49.8% (74,728 of 149,922 candidates) | 44.9% to 73.6% |

The two kinds differ in precision, not in recall: the rules put a candidate at more than four of
five capsule merges and capsule splits, while one merge candidate in 49 is at a capsule merge and
one split candidate in two is at a capsule split. 841260 holds 1,279 of the merge sites and 54,354
of the splits, so the figures of all brains are mostly its own (86.5% and 2.8%, 83.3% and 44.9%);
with its 13 neurons they were 80.0% (604 of 755) and 1.4%, 82.1% (41,697 of 50,815) and 58.9%.

### The capsule's errors per brain, with the brains' roles in the rule search

![Traced neurons, the capsule's merge sites and splits and its share of omitted edges on each of the nine brains, on the cache graph and on every fragment, by the brain's role](figures/capsule_errors.png)

Drawn by `plot_capsule_errors.py` (2026-12-02) from the truth tables of
[discovery/](discovery/README.md), whose rule search gives the brains their roles: training (the
search brains), validation (the brains that choose among a search's best rules) and test. The
errors of the eight brains are the capsule merge sites and splits of the figure above; 794495 is
the search's test brain and not one of this folder's eight, and its capsule run is the
discovery's. The traced neurons are those the capsule judged the graph against (754613: 6, the
cache's ground truth has a seventh, "Ground truth of the two sides" in section 4). By role: 64,
131 and 22 traced neurons, 262, 1,581 and 83 merge sites, 26,478, 72,285 and 7,734 splits. Drawn
again on 2026-12-15 for two brains: 841260 with the 100 neurons the bucket holds (13 neurons, 191
sites and 6,406 splits before), and 794495 with one tracing edited in the bucket (82 sites and
7,736 splits before).

The fourth column (2026-12-08) is the capsule's `% Omit Edges` in the same results, so no new
run of the capsule was needed: per neuron the share of its edges that no fragment of the graph
covers, and for a brain the mean of its neurons weighted by their cable, which is the figure the
capsule's overview states. On the search brains 18.6% to 31.8% (754612), on the brains that
choose 6.8% and 8.6% (794491, 794493) to 23.2% (789202), on 794495 10.5%; by role 21.5%, 15.3%
and 10.5%, over the nine brains 16.3%. `results/summary.csv` (`unedited_omit_edges_pct`) has the
mean of a brain's neurons without the weights, up to 2.2 points from these (789202: 25.4).

The lighter bars (2026-12-08) are the same three figures by the capsule on every fragment SWC
the bucket holds for the brain, where the cache graph keeps the fragments of at least 100 um
(and resamples them at 5 um): the capsule's own sums and its overview's omitted edges, from
`results/<brain>/raw_swcs`, made that day for seven brains and on 2026-12-15 for 841260, and for
794495 from `discovery/results/test_source/794495/raw_swcs` of 2026-12-15 (until then both brains'
runs were those of 2026-11-27 in `evaluation/results/`). Nothing
of a rule search reads them: its truth tables and its scores are those of the cache graph.
"Fragments" are the segments at a traced node that have a fragment in the set.

| Brain | role | fragments: cache graph | every fragment | merge sites: cache graph | every fragment | splits: cache graph | every fragment | omitted edges: cache graph | every fragment |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | search | 3,111 | 14,270 | 54 | 59 | 3,091 | 16,038 | 21.3% | 19.4% |
| 754612 | search | 2,462 | 9,533 | 29 | 31 | 2,754 | 11,753 | 31.8% | 38.5% |
| 754613 | search | 1,754 | 7,664 | 17 | 16 | 1,955 | 9,369 | 18.6% | 26.8% |
| 802449 | search | 19,416 | 45,304 | 162 | 174 | 18,678 | 54,222 | 19.9% | 15.1% |
| 789202 | choice | 10,636 | 27,089 | 27 | 31 | 10,075 | 30,942 | 23.2% | 15.3% |
| 794491 | choice | 2,887 | 2,925 | 179 | 202 | 3,848 | 3,926 | 6.8% | 6.3% |
| 794493 | choice | 2,853 | 2,906 | 96 | 109 | 4,008 | 4,111 | 8.6% | 8.1% |
| 841260 | choice | 55,349 | 128,228 | 1,279 | 1,413 | 54,354 | 142,327 | 15.0% | 10.6% |
| 794495 | test | 8,113 | 22,422 | 83 | 87 | 7,734 | 25,067 | 10.5% | 7.4% |
| all nine | | | | 1,926 | 2,122 | 106,497 | 297,755 | 16.3% | 12.7% |

* **Merge sites** are about the same: up to 15% more with every fragment (789202), one fewer on
  754613, 2,122 for 1,926 over the nine brains.
* **Splits** are 2.6 to 5.2 times as many on the seven brains whose SWC folder holds every
  fragment. The folders of 794491 and 794493 were filtered at about 100 um before upload: their
  two sets hold nearly the same fragments, and the counts differ by 2% to 3%.
* **Omitted edges are not always fewer with every fragment**: fewer on seven brains (by 0.4 to
  8.0 points), more on 754612 and 754613 (by 6.7 and 8.2 points; on single neurons by up to 26
  points, 45.1% becoming 71.2%). The raw SWCs lie where the cache's fragments lie (a cache node is 0.7 um
  from the nearest node of its segment's raw SWC in the median and within 1.4 um for 99%; 400
  segments each of 754610, 754612, 754613 and 841260) and are dense (a node every 1.25 um in
  the median), so the difference is not one of positions. It comes from a rule of the
  capsule's packages, checked node by node on these two brains: a traced node keeps its
  segment's label only where that segment's fragment has a node within 20 um, and then every
  unlabeled stretch whose labeled neighbours all carry one label is given that label, whatever
  its length (`check_misalignment` of segmentation_skeleton_metrics, its rule for a tracing that
  leaves its segment's mask); a stretch with two labels at its border stays omitted.

  | share of edges with an unlabeled end, all edges of the brain's neurons together | 754612 | 754613 |
  |---|---:|---:|
  | the mask has no segment there (the labels the step begins with) | 39.25% | 26.73% |
  | after the 20 um rule: cache graph / every fragment | 55.81% / 44.76% | 44.95% / 30.52% |
  | after the fill, what the capsule counts: cache graph / every fragment | 31.75% / 38.41% | 18.66% / 26.75% |
  | traced nodes the fill labels: cache graph / every fragment | 498,257 / 131,348 of 2,075,454 | 358,211 / 51,208 of 1,365,465 |

  Before the fill every fragment leaves fewer edges unlabeled, as one expects; the fill turns
  the order round. On the cache graph it labels a quarter of the traced nodes, 98% of them in
  stretches that hold an end of the neuron: what lies beyond the last fragment of at least
  100 um hangs from one label and counts as covered, though the mask has no segment at most of
  it, so that the capsule's figure on the cache graph is below the share the mask leaves without
  a segment. With every fragment the short fragments in such a stretch carry their own labels,
  the stretch has two labels at its border and stays omitted: of the 309,497 nodes of 754612
  that are labeled on the cache graph and omitted with every fragment, all but 11 had their
  label from the fill (754613: 211,675, all but 2), and at 98% and 95% of them the mask has no
  segment. The other way, 174,998 and 105,032 nodes are omitted on the cache graph and labeled
  with every fragment. With every fragment the capsule's omitted edges come close to what the
  mask leaves without a segment (38.41% for 39.25%, 26.75% for 26.73%). Checked on 2026-12-08
  by running the capsule again on both sets with a copy of every traced node's label taken
  before and after the fill (its two functions wrapped in the process, no file of the capsule
  changed); the copies give the capsule's own omitted edges for every neuron, and the overview's
  figure of a brain, weighted by cable, is within 0.1 of the ones here.

### 841260 with 100 traced neurons (2026-12-15)

The rows of 841260 and of all eight brains as they are now, beside those sections 1 to 5 give
(13 neurons). The graph of 841260, the rules and their candidates are as they were (130,601 merge
and 571,197 split candidates); what changed is what ground truth can judge and what the capsule
can count. Every number is in `results/summary.csv` and `results/reference_summary.csv`, the
tables in the two `.md` files beside them.

| | 841260, 13 neurons | 841260, 100 neurons | all eight, before | all eight, now |
|---|---:|---:|---:|---:|
| Traced neurons of the cache | 13 | 100 | 109 | 196 |
| Merge candidates judgeable / labeled 1 (section 1) | 4,929 / 145 | 39,498 / 988 | 40,915 / 522 | 75,484 / 1,365 |
| Split candidates judgeable / labeled 1 | 8,792 / 4,051 | 95,913 / 33,906 | 61,656 / 28,192 | 148,777 / 58,047 |
| Merge sites the cache records / with a candidate at the label radius (section 2) | 167 / 145 | 1,161 / 1,027 | 597 / 523 | 1,591 / 1,405 |
| Split pairs the cache records / with a candidate | 4,437 / 4,051 | 37,822 / 33,906 | 31,963 / 28,192 | 65,348 / 58,047 |
| Capsule merge sites / with a candidate (section 3) | 191 / 163 | 1,279 / 1,106 | 755 / 604 | 1,843 / 1,547 |
| of the sites: a candidate labeled 1 there / only labeled 0 / none | 108 / 55 / 28 | 758 / 348 / 173 | 359 / 245 / 151 | 1,009 / 538 / 296 |
| Merge candidates at a capsule site / on evaluated segments | 165 / 5,258 | 1,136 / 40,421 | 626 / 43,354 | 1,597 / 78,517 |
| Capsule splits / with a candidate (section 4) | 6,406 / 5,338 | 54,354 / 45,291 | 50,815 / 41,697 | 98,763 / 81,650 |
| Split candidates at a capsule split / between evaluated segments | 5,175 / 8,889 | 43,503 / 96,981 | 36,400 / 61,830 | 74,728 / 149,922 |
| Capsule splits after the candidates labeled 1 are joined / with 50 um | 2,323 / 2,514 | 19,496 / 21,922 | 18,329 / 20,580 | 35,502 / 39,988 |
| Capsule merges unedited / joined / with 50 um | 191 / 269 / 172 | 1,279 / 2,556 / 1,339 | 755 / 850 / 606 | 1,843 / 3,137 / 1,773 |
| % merged edges unedited / joined / with 50 um | 3.52 / 27.02 / 20.56 | 6.31 / 37.03 / 27.13 | | |
| Edge accuracy unedited / joined / with 50 um | 81.16 / 59.38 / 65.75 | 77.82 / 48.90 / 58.65 | | |
| Reference metric's merge sites / in both lists (section 5) | 179 / 127 | 1,120 / 840 | 620 / 406 | 1,561 / 1,119 |
| Reference splits on the raw SWCs / between segments the cache holds | 17,890 / 6,765 | 153,970 / 56,878 | 159,408 / 50,108 | 295,488 / 100,221 |

* **The rules reach the same share of 841260's errors with eight times the ground truth**: a
  candidate at 86.5% of its capsule merge sites (85.3% with 13 neurons) and at 83.3% of its
  capsule splits (83.3%).
* **Fewer of its split candidates are at an error**: 44.9% of those between evaluated segments
  (58.2%); merge 2.8% (3.1%).
* **The joins cost more merges than the 13 neurons showed**: joining its candidates labeled 1
  adds 1,490 merge sites (109), 226 with the 50 um condition (9), and takes the merged edges from
  6.3% to 37.0% and 27.1%.
* **The eight-brain figures are now mostly this brain's**: it holds 1,279 of the 1,843 capsule
  merge sites (69%) and 54,354 of the 98,763 capsule splits (55%). The shares and ranges in the
  bullets of sections 1 to 5 were not computed again.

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

### 3. Merge candidates by the capsule

By the folder's standard a merge candidate is a merge when it is at a merge site that the capsule
reports on the unedited cache graph: one of the nodes at which a cut removes the site's merge
(Definitions). The capsule's sites by whether the rule put a candidate there, and the candidates
at a site with the label they carry:

| Brain | Capsule merge sites | with a candidate | without | a candidate of the segment within 150 um | Merge candidates | on a segment the capsule evaluated | at a capsule site | of those, labeled 1 | labeled 0 | not judgeable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 54 | 41 | 13 | 51 | 191,083 | 3,445 | 44 | 15 | 29 | 0 |
| 754612 | 29 | 26 | 3 | 27 | 70,950 | 2,373 | 29 | 15 | 14 | 0 |
| 754613 | 17 | 15 | 2 | 15 | 78,253 | 1,521 | 18 | 6 | 12 | 0 |
| 802449 | 162 | 118 | 44 | 126 | 79,621 | 11,599 | 119 | 87 | 32 | 0 |
| 789202 | 27 | 16 | 11 | 19 | 8,679 | 3,482 | 16 | 8 | 8 | 0 |
| 794491 | 179 | 150 | 29 | 166 | 542,686 | 9,419 | 158 | 100 | 58 | 0 |
| 794493 | 96 | 75 | 21 | 86 | 198,751 | 6,257 | 77 | 20 | 57 | 0 |
| 841260 | 191 | 163 | 28 | 169 | 130,601 | 5,258 | 165 | 107 | 58 | 0 |
| all | 755 | 604 | 151 | 659 | 1,300,624 | 43,354 | 626 | 358 | 268 | 0 |

* **The present rule puts a candidate at four fifths of the capsule's merge sites**: 604 of 755
  (80%), from 59% on 789202 to 90% on 754612. Of the 427 sites that are a branch point it has
  one at 414 (97%); of the 328 sites on a path at 190 (58%). Against the cache's own recorded
  sites the same rule reaches 88% (section 2).
* **The 151 sites it does not reach** are 138 on a path and 13 at a branch point. 18 have a
  candidate of their segment within 50 um (Euclidean) and 55 within 150 um, so 659 sites (87%)
  have one within 150 um. The other 96 have none within 150 um: at 27 the segment's nearest
  candidate is farther away, and 69 (9% of all sites) are on a segment that has no candidate at
  all.
* **626 candidates are merges by the capsule**, one at 579 of the sites reached and two at 25
  (the rule keeps one candidate per 20 um of a segment; 3 candidates are at two sites): 426
  branching nodes and 200 shaft nodes next to another segment's tip. They are 1.4% of the 43,354
  candidates on segments the capsule evaluated, one in 69 (0.5% on 789202 to 3.1% on 841260). The
  other 1.26 million candidates are on segments under no ground truth, which the capsule does not
  read.
* **The labels call 57% of them a merge.** 358 of the 626 are labeled 1 and 268 are labeled 0;
  ground truth can judge all of them. By brain 26% (794493) to 73% (802449). In the other
  direction 164 of the 522 candidates labeled 1 are not at a capsule site. A policy that ranked
  the labels perfectly would rank 268 merges of the capsule as non-errors and 164 places the
  capsule does not count as errors.

The same sites by the labels of the candidates at them, and the candidates labeled 1 by whether
they are at a capsule site.

| Brain | Capsule merge sites | a candidate labeled 1 there | labeled 0 | not judgeable | no candidate | a recorded cache site within 20 um | Candidates labeled 1 | at a capsule site |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 54 | 15 | 26 | 0 | 13 | 21 | 21 | 15 |
| 754612 | 29 | 14 | 12 | 0 | 3 | 15 | 22 | 15 |
| 754613 | 17 | 6 | 9 | 0 | 2 | 6 | 9 | 6 |
| 802449 | 162 | 87 | 31 | 0 | 44 | 99 | 128 | 87 |
| 789202 | 27 | 8 | 8 | 0 | 11 | 10 | 14 | 8 |
| 794491 | 179 | 100 | 50 | 0 | 29 | 111 | 142 | 100 |
| 794493 | 96 | 21 | 54 | 0 | 21 | 24 | 41 | 20 |
| 841260 | 191 | 108 | 55 | 0 | 28 | 121 | 145 | 107 |
| all | 755 | 359 | 245 | 0 | 151 | 407 | 522 | 358 |

* **Less than half of the capsule's merge sites have a candidate labeled 1**: 359 of 755 (48%),
  from 22% on 794493 to 57% on 841260.
* **The rule reaches more of them than the labels do.** At another 245 sites (32%) a candidate
  is there and its label is 0. At 151 sites (20%) no candidate is. (The 268 candidates labeled 0
  of the first table are 263 at these 245 sites and 5 at sites that also have a candidate labeled
  1.)
* **The two site lists differ.** 407 capsule sites have a merge site of the cache within 20 um;
  348 do not, and those are sites the labels cannot have. Of the 396 sites without a candidate
  labeled 1, 52 have a recorded cache site (45 of them in the class without any candidate: the
  rule did not reach a site the cache knows).
* **A wider look does not change this.** Of the 396 sites without a candidate labeled 1, 9 have
  one of their segment within 50 um (Euclidean) and 10 within 100 um.
* **In the other direction 69% of the candidates labeled 1 are at a capsule site** (358 of 522;
  49% on 794493, 57% on 789202, 67% to 74% on the others). Of the other 164, 144 have no capsule
  site of their segment within 100 um: places that the labels call a merge and the capsule does
  not count.
* On 841260 the unedited graph of this folder and the cache graph of `evaluation/README.md`
  (run separately on 2026-11-27) give the capsule the same totals: 191 merges and 6,406 splits.

### 4. Split candidates by the capsule

**When the capsule counts a split.**

![Every node of a traced neuron takes the fragment of the segment it lies in when that fragment is within 20 um, and no label otherwise; an unlabeled stretch with one fragment on every side of it takes that fragment's label, at a gap in one fragment and at the end of the neuron past one fragment; an edge between two fragment labels is a split of length 0, unlabeled nodes between two fragments are a split as long as the stretch, and a stretch that holds a tip of the neuron is a truncation and no split; the split count of a neuron is the number of these places, two fragments of one segment make a split too, and truncations are counted apart](figures/split_criterion.png)

The picture (2026-12-18, at the user's request; the companion of the merge picture in section 6)
is read from the installed sources: `OmitLengthsMetric` of the metric package, whose two rules are
the same at `478aede` and at `4d3b20a`, on ground truth that the capsule relabels by fragment
(`neuron_proofreading_evaluation` at `f15bd8d`, the same file in both environments). It is not to
scale and holds no result. It draws the definition of a split by the capsule (Definitions) and
the two rules that label the tracing before the count ("The capsule's errors per brain": a node
keeps its segment's label only within 20 um of that segment's fragment, and an unlabeled stretch
whose labeled neighbours all carry one label is given that label). One consequence is said
nowhere else: the end of a neuron past one fragment is filled the same way, so an unlabeled
stretch with a tip is left only where two fragments or none border it, and there it is a
truncation and no split, though two fragments end at it. The newer version also lists the
places: on 754613 its `original_omit_lengths.csv` holds 1,955 split rows and 260 truncation
rows, and each split row has a row of `split_places.csv` at the same position with the same
length (looked at on this brain alone); at `478aede` the file holds the two counts per neuron.

By the folder's standard a split is a place the capsule counts on the unedited cache graph, and a
candidate reaches it when it pairs two of the segments at its sides (Definitions). The capsule's
splits by whether the rule made such a candidate and by its label, and the candidates that are at
a split:

| Brain | Capsule splits | with a candidate | of those, labeled 1 | labeled 0 | not judgeable | without | one segment at the sides | Split candidates | between two segments the capsule evaluated | at a capsule split | of those, labeled 1 | labeled 0 | not judgeable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 3,091 | 2,699 | 2,022 | 670 | 7 | 392 | 0 | 401,056 | 3,375 | 2,370 | 1,683 | 681 | 6 |
| 754612 | 2,754 | 2,265 | 1,771 | 484 | 10 | 489 | 0 | 134,265 | 2,972 | 1,708 | 1,224 | 481 | 3 |
| 754613 | 1,955 | 1,739 | 1,388 | 345 | 6 | 216 | 0 | 107,076 | 2,129 | 1,315 | 962 | 350 | 3 |
| 802449 | 18,678 | 14,834 | 11,807 | 2,883 | 144 | 3,842 | 2 | 479,867 | 25,700 | 13,414 | 10,238 | 3,093 | 83 |
| 789202 | 10,075 | 7,571 | 5,745 | 1,800 | 26 | 2,500 | 4 | 29,743 | 9,886 | 7,278 | 5,382 | 1,881 | 15 |
| 794491 | 3,848 | 3,531 | 2,717 | 776 | 38 | 317 | 0 | 1,343,936 | 4,438 | 2,598 | 1,812 | 763 | 23 |
| 794493 | 4,008 | 3,720 | 2,918 | 780 | 22 | 288 | 0 | 510,914 | 4,441 | 2,542 | 1,751 | 778 | 13 |
| 841260 | 6,406 | 5,338 | 4,098 | 1,155 | 85 | 1,068 | 0 | 571,197 | 8,889 | 5,175 | 3,848 | 1,260 | 67 |
| all | 50,815 | 41,697 | 32,466 | 8,893 | 338 | 9,112 | 6 | 3,578,054 | 61,830 | 36,400 | 26,900 | 9,287 | 213 |

* **The present rule reaches 82% of the capsule's splits**: 41,697 of 50,815, from 75% on 789202
  and 79% on 802449 to 93% on 794493. The kept places are the capsule's own: on every neuron of
  the eight brains their number is the split count the capsule reports.
* **What it misses are long unlabeled stretches.** Of the 50,815 splits 13,258 are edges between
  two fragments and 37,557 are unlabeled stretches. A candidate pairs the sides of 99.3% of the
  edges (13,168) and of 76% of the stretches (28,529): 99% of the stretches up to 50 um, 91% of
  those of 50 to 100 um, 29% of those of 100 to 200 um and 12% of the longer ones. Of the 9,112
  splits without a candidate 9,028 are stretches, 8,310 of them longer than 100 um (median
  194 um); the rule looks 80 um from a fragment tip. Six splits have one segment at all their
  sides and no pair of segments can name them.
* **A candidate labeled 1 is at 64% of the capsule's splits** (32,466; 57% on 789202 to 73% on
  794493). The joins below agree with that number: joining the candidates labeled 1 takes 32,486
  off the capsule's count.
* **At another 17.5% the candidate is labeled 0** (8,893, of which 8,721 are stretches, median
  53 um against 15 um where the candidate is labeled 1). The two definitions explain it (counted
  on four of the brains on 2026-12-01, [discovery/](discovery/README.md)): the label calls two
  segments neighbours when no other labeled segment lies between them on the neuron, and it reads
  the labels of every segment, also of those whose fragment is under 100 um and not in the cache
  graph (`candidate_rules.split_truth`); the capsule was given the cache graph only, so the
  stretch of such a short fragment is unlabeled for it and the two fragments around it are the
  sides of one split. For the labels such a candidate is no error; by the capsule it joins the
  two sides of a split.
* **36,400 candidates are at a capsule split**, 59% of the 61,830 between two segments the capsule
  evaluated: 26,900 labeled 1, 9,287 labeled 0 and 213 that ground truth cannot judge. Of the
  28,192 candidates labeled 1, 26,900 (95%) are at one and 1,292 are not. A candidate at a split
  pairs the sides of 1.17 splits on average (1.22 for those labeled 1; 7% of them are at more than
  one): two fragments can lie side by side along a neuron at more than one place. That is why a
  join takes more than one split off the capsule's count (1.18 below).
* **The candidate is where the split is.** The middle of the candidate's nearest occurrence lies a
  median 3 um from the centre of the split it reaches, and within 50 um for 93% of them.
* 1,116 splits have three or more segments at their sides (a branch inside an unlabeled stretch);
  they count as reached when any two of them are paired (862 are).

The capsule's counts on the unedited cache graph, after every split candidate labeled 1 is
joined, and after only those with 50 um on both pieces are joined: the effect of using the
candidates the labels name.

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
* **About a third of the capsule's splits has no candidate labeled 1.** By the first table of
  this section half of that third has a candidate labeled 0 (17.5% of all splits) and half has no
  candidate (17.9%, nearly all unlabeled stretches longer than 100 um).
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
2026-11-11, measured on 2026-11-26; the eight-brain totals of that day in the last row; a
candidate at a capsule merge site by the definition of that time, within 20 um on the segment):

| Brain | Merge candidates | labeled 1 | Split candidates | labeled 1 | Capsule merge sites | a candidate labeled 1 there | labeled 0 | none | Capsule splits | after the joins | with 50 um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 789202 | 16,691 | 15 | 47,039 | 5,260 | 37 | 12 | 7 | 18 | 16,849 | 6,345 | 8,360 |
| 841260 | 174,038 | 131 | 884,923 | 3,322 | 189 | 97 | 60 | 32 | 7,185 | 3,296 | 3,699 |
| all eight | 1,352,073 | 509 | 3,909,076 | 27,219 | 763 | 357 | 212 | 194 | 58,368 | 21,268 | 25,663 |

On `segment_09` both brains have a quarter to a half fewer candidates of either kind and more
split candidates labeled 1; the capsule counts 40% fewer splits on 789202's cache graph and 11%
fewer on 841260's. With that change of source, and by the definitions of that time, the
eight-brain shares in the bullets above moved by at most four points (the split candidates
labeled 1 among the judgeable ones from 42% to 46%, the splits removed with the 50 um condition
from 56% to 60%).

### 5. The reference metric: how much of the gap is the metric's version

Section 3 says that fewer than half of the capsule's merge sites have a candidate labeled 1, and
section 4 that the candidates labeled 1 account for two thirds of its splits. This section says
where that distance comes from; the capsule stays the folder's standard, and the reference metric
is not a second one. The labels do not
follow the capsule. They follow the repository's reference metric, the older version of the
capsule's package (`metrics_out/<brain>/<segmentation>/`, computed in panda on every fragment SWC;
the runs of 789202 and 841260 are those of 2026-11-27, of their present segmentation). In short:
on the merge side the two versions report different merges, and that is most of the gap; on the
split side they count nearly the same number on the same graph, and the gap is what the cache and
the candidates do not hold.

#### Merge sites

The comparison of section 3 against the reference metric's own sites. A reference site is not a
node of the cache graph, so a candidate is at one by position: a node of the site's segment
within 20 um, the radius of the labels.

| Brain | Reference merge sites | a candidate labeled 1 there | labeled 0 | not judgeable | no candidate | of those, the cache lacks the segment | a recorded cache site there | Candidates labeled 1 | at a reference site |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 26 | 17 | 3 | 0 | 6 | 0 | 22 | 21 | 17 |
| 754612 | 23 | 18 | 3 | 0 | 2 | 0 | 20 | 22 | 19 |
| 754613 | 9 | 8 | 0 | 0 | 1 | 0 | 9 | 9 | 8 |
| 802449 | 157 | 117 | 12 | 0 | 28 | 5 | 133 | 128 | 117 |
| 789202 | 27 | 12 | 3 | 0 | 12 | 6 | 16 | 14 | 12 |
| 794491 | 148 | 127 | 10 | 0 | 11 | 1 | 136 | 142 | 127 |
| 794493 | 51 | 39 | 2 | 0 | 10 | 1 | 48 | 41 | 39 |
| 841260 | 179 | 133 | 11 | 0 | 35 | 9 | 151 | 145 | 134 |
| all | 620 | 471 | 44 | 0 | 105 | 22 | 535 | 522 | 473 |

* **Against the metric the labels follow, 76% of the merge sites have a candidate labeled 1**
  (471 of 620; 48% of the capsule's), from 44% on 789202 to 89% on 754613. 44 sites (7%) have only
  a candidate labeled 0 and 105 (17%) none; 22 of the 105 are on segments the cache does not hold
  (the reference metric reads every fragment, the cache keeps those of at least 100 um).
* **91% of the candidates labeled 1 are at a reference site** (473 of 522; 69% at a capsule site).
* The two sides describe the same data: the reference's neurons are the cache's on all eight
  brains (both read `voxel/`), and the 598 sites on a segment the cache holds lie at most 4.6 um
  from that segment's nearest cache node (median about 2 um).

The two site lists, matched one to one by position within 20 um:

| Brain | Reference sites | Capsule sites | in both | only the capsule | of those, on a segment without a reference site | only the reference | of those, on a segment without a capsule site |
|---|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 26 | 54 | 21 | 33 | 31 | 5 | 5 |
| 754612 | 23 | 29 | 15 | 14 | 14 | 8 | 6 |
| 754613 | 9 | 17 | 6 | 11 | 11 | 3 | 1 |
| 802449 | 157 | 162 | 95 | 67 | 62 | 62 | 53 |
| 789202 | 27 | 27 | 10 | 17 | 17 | 17 | 17 |
| 794491 | 148 | 179 | 109 | 70 | 61 | 39 | 22 |
| 794493 | 51 | 96 | 23 | 73 | 67 | 28 | 22 |
| 841260 | 179 | 191 | 127 | 64 | 59 | 52 | 51 |
| all | 620 | 755 | 406 | 349 | 322 | 214 | 177 |

* **The capsule counts more merge sites, and the two lists name different places.** It has 22%
  more (755 against 620), more on seven brains and the same number on 789202, up to twice as many
  (54 against 26 on 754610, 96 against 51 on 794493). Only 406 sites are in both lists: 54% of the
  capsule's and 65% of the reference's. 349 are the capsule's alone and 214 the reference's alone.
  Equal totals do not mean equal lists: 789202 has 27 and 27 with 10 in common, 802449 157 and 162
  with 95.
* **It is not a matter of position.** With 100 um instead of 20 um, 410 sites are in both lists,
  and all 406 pairs are on one segment.
* **The lists differ by segment.** 322 of the capsule's 349 own sites are on a segment where the
  reference has no site at all, and 177 of the reference's 214 own sites on a segment where the
  capsule has none (22 of them on segments the cache lacks, which the capsule cannot see here).
* **The different inputs explain little of it.** The reference ran on every fragment SWC and the
  capsule here on the cache graph, but the capsule's own lists on the two inputs are nearly the
  same (841260: 203 and 191 sites with 190 in common; 794495: 86 and 82 with 80,
  [evaluation/README.md](../evaluation/README.md)), and with both metrics on the raw SWCs of
  794495 the picture is the same (86 against 70; 57 in both, 29 only the capsule, 13 only the
  reference).

The candidate at the sites of each group (the capsule's sites by the definition of section 3,
the reference's own sites by position; for the sites in both lists, the class of the capsule's
site):

| Brain | In both | a candidate labeled 1 there | Only the capsule | labeled 1 | labeled 0 | no candidate | Only the reference | labeled 1 | labeled 0 | no candidate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 21 | 15 | 33 | 0 | 24 | 9 | 5 | 1 | 2 | 2 |
| 754612 | 15 | 13 | 14 | 1 | 11 | 2 | 8 | 5 | 2 | 1 |
| 754613 | 6 | 6 | 11 | 0 | 9 | 2 | 3 | 2 | 0 | 1 |
| 802449 | 95 | 80 | 67 | 7 | 28 | 32 | 62 | 36 | 9 | 17 |
| 789202 | 10 | 8 | 17 | 0 | 7 | 10 | 17 | 4 | 2 | 11 |
| 794491 | 109 | 91 | 70 | 9 | 42 | 19 | 39 | 31 | 4 | 4 |
| 794493 | 23 | 19 | 73 | 2 | 53 | 18 | 28 | 20 | 2 | 6 |
| 841260 | 127 | 101 | 64 | 7 | 43 | 14 | 52 | 32 | 1 | 19 |
| all | 406 | 333 | 349 | 26 | 217 | 106 | 214 | 131 | 22 | 61 |

* **Most of the gap of section 3 is the distance between the two versions of the metric.** Where
  both metrics report a merge, a candidate labeled 1 is there at 82% of the sites (333 of 406).
  At the sites only the capsule reports it is there at 7% (26 of 349), and a candidate of the
  present rule (labeled 1 or 0) at 70%. Of the 396 capsule sites without a candidate labeled 1,
  323 (82%) are sites the reference metric does not report, so the labels cannot have them.
* **In the other direction** 131 of the reference's 214 own sites have a candidate labeled 1:
  places the labels call a merge, rightly by their metric, that the capsule does not count
  (section 3 found 164 candidates labeled 1 that are not at a capsule site).
* **What is left to the rule and to the cache:** against the reference's 620 sites, 44 with only a
  candidate labeled 0, 83 without a candidate on a segment the cache holds, and 22 on segments
  the cache lacks.

The two merge searches, as read from the two versions of the package on 2026-11-26. The older
one (`MergeCountMetric`, commit `d76557d`): a fragment tip more than 50 um from the neuron is
walked back to a node within 6 um of it; the site is kept if that label holds a run of at least 50
ground-truth nodes; repeats within 30 um are dropped. The capsule's (`478aede`): the fragment's
nodes more than 10 um from the neuron; a connected group of them with a tip more than 100 um away;
at least 50 um of the fragment along the neuron; repeats within 40 um on a fragment. Which of
these conditions makes the 349 and the 214 was not traced.

#### Split count

The reference metric gives no position of a split (the capsule's places are kept since
2026-11-28, section 4), so the two can be compared by count only. The
reference metric counts, per neuron, the segments that label its ground truth minus one. That
count is computed here from the labels the cache stores, over every segment and over the segments
the cache holds a fragment of; a candidate can only name the latter.

| Brain | Reference splits on the raw SWCs | the same count from the cache's labels | Segments that label ground truth | held by the cache | Reference count between held segments | Capsule splits on the cache graph |
|---|---:|---:|---:|---:|---:|---:|
| 754610 | 16,199 | 15,064 | 15,074 | 3,122 | 3,112 | 3,091 |
| 754612 | 10,885 | 10,485 | 10,495 | 2,458 | 2,448 | 2,754 |
| 754613 | 9,031 | 8,564 | 8,571 | 1,877 | 1,870 | 1,955 |
| 802449 | 51,044 | 48,652 | 48,690 | 19,557 | 19,519 | 18,678 |
| 789202 | 30,571 | 29,383 | 29,395 | 10,630 | 10,618 | 10,075 |
| 794491 | 11,368 | 10,367 | 10,376 | 2,952 | 2,943 | 3,848 |
| 794493 | 12,420 | 11,619 | 11,629 | 2,843 | 2,833 | 4,008 |
| 841260 | 17,890 | 17,059 | 17,072 | 6,778 | 6,765 | 6,406 |
| all | 159,408 | 151,193 | 151,302 | 50,217 | 50,108 | 50,815 |

* **Two thirds of the reference metric's splits are out of the candidates' reach.** The reference
  run counts 159,408 splits on the raw SWCs, and the cache's labels give 151,193 by the same
  definition (95%; 91% to 96% by brain). Only 50,108 of them (33%; 21% on 754610 to 40% on 802449)
  are between two segments the cache holds. The rest involve a segment whose fragment is shorter
  than 100 um, which the cache drops and no candidate can name.
* **On the same graph the two versions count nearly the same number of splits.** Between held
  segments the reference definition gives 49,989 on the 108 neurons both sides have, the capsule
  50,815 on the cache graph (2% more). By brain the capsule has 4% to 5% fewer on 802449, 789202
  and 841260, about the same on 754610, and more on the others (12% on 754612 and 754613, 31% on
  794491, 41% on 794493).
  By neuron the two counts go together (correlation 0.96 over the 108 neurons, 0.90 to 0.99 within
  a brain); the capsule's is the higher one on 43 neurons and the lower one on 62.

With the candidates labeled 1 joined (the graphs of section 4; for the reference count the two
segments of a join become one), on the neurons both sides have:

| Brain | Joins made | Reference count between held segments | after the joins | Capsule splits | after the joins | Joins made, 50 um | reference count after | capsule splits after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 1,690 | 3,112 | 1,421 | 3,091 | 1,045 | 1,588 | 1,523 | 1,204 |
| 754612 | 1,227 | 2,448 | 1,221 | 2,754 | 947 | 1,189 | 1,259 | 1,056 |
| 754613 | 1,030 | 1,751 | 789 | 1,955 | 556 | 995 | 819 | 657 |
| 802449 | 10,720 | 19,519 | 8,724 | 18,678 | 6,959 | 10,402 | 9,049 | 7,765 |
| 789202 | 5,462 | 10,618 | 5,154 | 10,075 | 4,379 | 5,420 | 5,196 | 4,462 |
| 794491 | 1,797 | 2,943 | 1,102 | 3,848 | 1,090 | 1,581 | 1,329 | 1,542 |
| 794493 | 1,717 | 2,833 | 1,116 | 4,008 | 1,030 | 1,574 | 1,259 | 1,380 |
| 841260 | 3,958 | 6,765 | 2,803 | 6,406 | 2,323 | 3,775 | 2,987 | 2,514 |
| all | 27,601 | 49,989 | 22,330 | 50,815 | 18,329 | 26,524 | 23,421 | 20,580 |

* 754613: the capsule's ground truth has 6 of the cache's 7 neurons; the count between held
  segments is 1,870 on all of them and 1,751 on those the capsule has.
* **The candidates labeled 1 account for somewhat more than half of the splits by either count.**
  The 27,601 joins remove 55% of the reference count between held segments (49,989 to 22,330; 50%
  on 754612 to 63% on 794491) and 64% of the capsule's (50,815 to 18,329). With the 50 um
  condition: 53% and 60%. A join removes one split of the reference count (27,659 for 27,601
  joins) and 1.18 of the capsule's. The reference counts a pair of segments once; the capsule
  counts every place where the two lie side by side on the neuron, and a candidate labeled 1 is at
  1.22 such places on average (section 4).
* **Against the reference metric's whole count the candidates account for 18%** (27,731 of the
  151,193 from the cache's labels, all neurons), because of the two thirds the cache does not
  hold.
* The split side has no counterpart to the two different site lists: the totals agree within 2%
  on the same graph. Whether the two versions count the same splits cannot be told from counts.

### 6. The same steps by a newer version of the metric package (`--metric new`, 2026-12-15)

The capsule fixes `segmentation_skeleton_metrics` at `478aede` (5.9.11). The package has since
got another merge search (`4d3b20a`, 5.11.0); what that changes in the capsule's own figures is in
[evaluation/README.md](../evaluation/README.md) ("The newest metric version beside the
capsule's"). Steps 4 and 5 take the version as an option (the user's request, for both kinds):
`--metric old`, the capsule's own and the version of every other section, or `--metric new`,
which the option is when absent since 2026-12-16 (the user's request; `old` until then, and the
capsule itself still fixes `478aede`); the short commits are accepted as names, and
`capsule_version.py` holds what belongs to each (environment, script in `evaluation/`, file
names). The files of `new` stand beside those of `old` and replace none (Files), and a capsule
output is read only when its `run_info.json` names the version's commit. With `--metric old`
both steps write what they wrote before the option existed (checked in a scratch tree on
2026-12-15 and again when the default moved: `merge_reach.csv` of 754613 and the 24 files of
step 5 of the four brains below to the byte, their four rows of `summary.csv` in all 97
columns; without the option, the files of `new` the same way, the rows of
`summary_4d3b20a.csv` equal in every cell).

**When the newer version counts a merge.**

![A fragment's nodes are measured against the nodes of a traced neuron that lie in the fragment's segment; a node within 5 um is along the neuron, a gap of under 5 um of path between such nodes too, and an along run of under 50 um of path is off; a stretch off the neuron that begins at an along run and gets more than 50 um away is a merge, one that stays within 50 um is none, and one that comes back to the neuron gives a site at each end; the site is the last node on the neuron or a branch point of the fragment within 40 um that lies within 16 um of the tracing, and of two sites within 20 um the one with the longer stretch is kept](figures/merge_criterion_4d3b20a.png)

The picture (2026-12-18, at the user's request) is read from `MergeCountMetric` of the installed
package at `4d3b20a`; it is not to scale and holds no result. The rule in words is in
[discovery/](discovery/README.md) ("What a merge site is" under "A merge search by the newer
version"). The picture adds what those words leave out: the distance d is taken to the tracing's
nodes that carry the fragment's label alone, never to the rest of the tracing; a gap of under
5 um of path between two nodes along the neuron counts as along; of two sites within 20 um
that belong to different stretches, the one whose stretch has more cable stays; and a site moves
to a branch point only when its own node is none (the search begins there) and the branch point
lies within 16 um of the tracing, the one distance that is taken to the whole tracing.

Checked against the source a second time the same day (the user's request): the environment
holds the package at `4d3b20a` (5.11.0), which was still the head of the package's `main` branch
(no branch of the public repository held anything newer), and the evaluation builds the metric
with the class's own thresholds (5, 50, 50, 5 and 20 um). One drawing was wrong and was drawn
again: the site that moves to a branch point had been drawn at a node that is a branch point
itself, where the site would have stayed.

Measured first on the four search brains of [discovery/](discovery/README.md); the four brains
that choose follow in "All eight brains" below (2026-12-16). The capsule's runs
on the unedited graphs are those `evaluation/README.md` reports; the runs on the two joined
graphs were made for this section, at commit `b611f0c` plus the option. Every number is in
`results/summary_4d3b20a.csv` beside `results/summary.csv`. Each cell: `478aede` / `4d3b20a`.

| | 754610 | 754612 | 754613 | 802449 | all four |
|---|---:|---:|---:|---:|---:|
| Capsule merge sites | 54 / 147 | 29 / 63 | 17 / 33 | 162 / 318 | 262 / 561 |
| at a branch point | 19 / 28 | 18 / 32 | 7 / 13 | 90 / 154 | 134 / 227 |
| on a path | 35 / 119 | 11 / 31 | 10 / 20 | 72 / 164 | 128 / 334 |
| Sites with a candidate | 41 / 97 | 26 / 45 | 15 / 26 | 118 / 204 | 200 / 372 |
| share of the sites | 76% / 66% | 90% / 71% | 88% / 79% | 73% / 64% | 76% / 66% |
| Sites on a segment without any candidate | 0 / 11 | 2 / 4 | 2 / 4 | 27 / 71 | 31 / 90 |
| Merge candidates at a site | 44 / 107 | 29 / 46 | 18 / 28 | 119 / 204 | 210 / 385 |
| of those, labeled 1 | 15 / 17 | 15 / 16 | 6 / 9 | 87 / 121 | 123 / 163 |
| Sites with a candidate labeled 1 | 15 / 18 | 14 / 15 | 6 / 9 | 87 / 122 | 122 / 164 |
| Recorded cache sites at a capsule site | 21 / 20 | 15 / 16 | 6 / 9 | 100 / 144 | 142 / 189 |

* **The present rule reaches a smaller share of the new version's merge sites: 66% against 76%**
  (372 of 561 against 200 of 262), lower on each of the four brains. Sites at a branch point are
  reached as before (219 of 227 against 130 of 134); sites on a path less (153 of 334, 46%,
  against 70 of 128, 55%), and they are 60% of the sites where they were 49%.
* **The sites the new version adds are those the rule reaches least.** One to one within 20 um,
  224 sites are in both versions' lists, 337 only in the new one and 38 only in the old one. A
  candidate is at 172 of the 224 (77%) and at 200 of the 337 (59%). 90 sites are on a segment
  without any candidate (31).
* **The labels agree better with the new version and cover less of it.** 163 of the 180
  candidates labeled 1 are at one of its sites (91%; 123 by the old version), and so are 189 of
  the 210 merge sites the caches record (142). But a candidate labeled 1 is at 164 of its 561
  sites (29%; 122 of 262, 47%).
* 385 candidates are at a site, 2.0% of the 18,938 on segments the capsule evaluated (210, 1.1%).
* **The split side is the same by both versions**, as the versions' split counts are: 26,478
  splits, 21,537 with a candidate, 9,507 after the joins and 10,682 with the 50 um condition,
  every other split column of the summary, and the rows of the two split tables of each brain.
  The check of `--split-places` passes with `4d3b20a`.

The graphs with the split candidates labeled 1 joined, by `4d3b20a` (the rows of section 4 are
the same graphs by `478aede`; the joins and the split counts are those of section 4):

| Brain | Merges | joined | 50 um | Merge sites added | 50 um | % merged edges | joined | 50 um | Edge accuracy | joined | 50 um | ERL, um | joined | 50 um |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 754610 | 147 | 73 | 67 | 21 | 11 | 11.58 | 35.62 | 35.10 | 65.52 | 43.90 | 44.28 | 2,086 | 1,904 | 1,916 |
| 754612 | 63 | 50 | 42 | 15 | 7 | 10.69 | 28.62 | 28.20 | 56.30 | 39.81 | 40.22 | 3,271 | 3,276 | 3,299 |
| 754613 | 33 | 29 | 25 | 12 | 8 | 12.63 | 33.80 | 33.65 | 67.25 | 46.99 | 47.12 | 3,761 | 3,165 | 3,048 |
| 802449 | 318 | 398 | 277 | 149 | 20 | 14.22 | 35.93 | 34.43 | 66.41 | 47.49 | 48.89 | 811 | 1,570 | 1,626 |

* **By the new version the joins cost more.** The unedited graphs already have 11% to 14% of
  their edges merged (2% to 4% by the old version), and 29% to 36% after the joins. Edge
  accuracy falls by 16 to 22 points (7 to 14 by the old version), and ERL does not rise on three
  of the four brains (0.84 to 1.00 times the unedited graph's; 1.9 times on 802449), where by the
  old version it rose 1.4-fold to 4.6-fold. The joins add 197 merge sites (127 by the old
  version), 46 with the 50 um condition (29).

**All eight brains and the two figures by `4d3b20a` (2026-12-16, the user's request for the
figures).** The capsule by `4d3b20a` was run on the joined graphs of the four brains that choose
(of 841260 the one with the 50 um condition alone, last bullet) and on the raw fragment SWCs of
the nine brains (`raw_swcs/capsule_4d3b20a/`), and step 5 by the version for the eight brains;
the four search brains' rows and tables came out as they were. The two figures of the head of
the results, drawn from that (`--metric new` of their scripts; the figures of the capsule's own
version are not touched):

![Recall and precision of the heuristic candidates by the capsule with the metric package at 4d3b20a](figures/precision_recall_4d3b20a.png)

![Errors the capsule counts on each brain with the metric package at 4d3b20a](figures/capsule_errors_4d3b20a.png)

The four brains that choose and all eight, each cell `478aede` / `4d3b20a`:

| | 789202 | 794491 | 794493 | 841260 | all eight |
|---|---:|---:|---:|---:|---:|
| Capsule merge sites | 27 / 75 | 179 / 316 | 96 / 228 | 1,279 / 1,554 | 1,843 / 2,734 |
| at a branch point | 9 / 18 | 117 / 171 | 37 / 75 | 879 / 1,090 | 1,176 / 1,581 |
| on a path | 18 / 57 | 62 / 145 | 59 / 153 | 400 / 464 | 667 / 1,153 |
| Sites with a candidate | 16 / 29 | 150 / 264 | 75 / 160 | 1,106 / 1,336 | 1,547 / 2,161 |
| share of the sites | 59% / 39% | 84% / 84% | 78% / 70% | 86% / 86% | 84% / 79% |
| Sites on a segment without any candidate | 5 / 35 | 8 / 15 | 7 / 16 | 58 / 86 | 109 / 242 |
| Merge candidates at a site | 16 / 29 | 158 / 276 | 77 / 170 | 1,136 / 1,374 | 1,597 / 2,234 |

* **Merge recall of the present rule on the eight brains: 79.0% by the new version (2,161 of
  2,734 sites) for 83.9% (1,547 of 1,843).** It falls by 8 to 21 points on six brains, most on
  789202 (35 of its 75 sites are on a segment without any candidate), and by half a point or less
  on 794491 and 841260, which have 1,870 of the 2,734 sites.
* **Merge precision: 2.8% for 2.0%** (2,234 for 1,597 candidates at a site, of the same 78,517 on
  segments the capsule evaluated).
* **The split side is the same on the eight brains**: every split column of the two summaries,
  so both split panels of the figure are those of the capsule's own version.
* **The second figure differs in its merge sites alone**: 2,862 on the cache graphs of the nine
  brains (1,926 by `478aede`; by role 561, 2,173 and 128 for 262, 1,581 and 83) and 3,162 with
  every fragment (2,122); traced neurons, splits and omitted edges are the same brain by brain on
  both sets of fragments. Merge sites, cache graph / every fragment: 754610 147 / 170, 754612
  63 / 69, 754613 33 / 37, 802449 318 / 357, 789202 75 / 91, 794491 316 / 338, 794493 228 / 254,
  841260 1,554 / 1,711, 794495 128 / 135.
* The joined graphs of the brains that choose are in `results/summary_4d3b20a.md` and not
  discussed here. **841260's graph joined without the 50 um condition has no run of the version**:
  the version's merge search takes hours on that brain's joined graphs (100 neurons; the run with
  the condition took 3 h 4 min, the one without stood at its second neuron after two hours and was
  stopped at the user's word). Step 5 leaves a graph without a run empty for the brain and names
  it in the summary's notes (`compare_with_capsule.py`, since 2026-12-16).

Limits of this section:

* **The reach distances were measured with `478aede` and hold for `4d3b20a`.** 12 um at a branch
  point and 50 um on a path (Definitions): cut at the nearest candidate and judged by the new
  version, 371 of the 372 sites counted as reached lose their merge
  ([discovery/README.md](discovery/README.md), "What a cut beside a merge site does", 2026-12-15).
  `merge_reach.json` of this version says which commit its sites are of. Every site of the new
  version lies within 2.3 um of a node of its fragment.
* The self merges that `4d3b20a` also counts (887 on the four search brains, in a file of their
  own) are not sites here.
* One run a graph (27 GB of capsule output by the version: 17 GB on the three graphs of the
  eight brains, 10 GB on the raw SWCs of the nine). A second run of the four unedited graphs of
  the search brains gave the same sites and totals (two of the 318 sites of 802449 under another
  neuron's name). The tables and bullets before "All eight brains" are of the four search brains.
  794495 has the unedited graph and the raw SWCs alone by `4d3b20a` and, not being one of this
  folder's eight brains, no row in `summary_4d3b20a.csv`.
  [discovery/](discovery/README.md) can search by either version since 2026-12-15 ("The task"
  there); every search made read `478aede`.

### What this says about the candidate stage

The figures of this part are those of 2026-12-15 (841260 with 100 traced neurons); with 13 the
same sentences read 604 of 755 merge sites (80%), 41,697 of 50,815 splits (82%), a candidate
labeled 1 at 48% of the merge sites and at 64% of the splits.

* The pools are large against what can be judged: 4.9 million candidates on eight brains,
  224,261 of them judgeable, 59,412 labeled 1.
* **By the capsule, the folder's standard, the merge rule reaches five sixths of the errors.**
  A candidate is at 1,547 of the capsule's 1,843 merge sites (84%), and 1,597 of the 78,517
  candidates on the segments it evaluated are at one. It is at 97% of the sites that are a branch
  point (1,137 of 1,176) and at 61% of the sites on a path (410 of 667); 156 of the 296 sites the
  rule misses have no candidate of their segment within 150 um. This, and not the figure against the cache's own record, is the reach a
  rule or an agent that chooses sites is to be compared with. By a newer version of the capsule's
  metric package, measured on four of the brains, it is lower: 66% against 76% (section 6).
* **On the merge side the labels are another truth.** They mark 1,007 of those 1,597 candidates
  and 358 that are at no capsule site. A candidate labeled 1 is at 55% of the capsule's merge
  sites (1,009 of 1,843): a policy that ranked the labels perfectly would point at little more
  than half of the merges the capsule counts on these brains, and 26% of what the labels call a
  merge the capsule does not count. The merge side is limited by the labels before it is limited
  by the rule.
* Most of that is not the candidate stage. The labels follow the older version of the metric, and
  the two versions report different merges (section 5): 1,119 sites in common out of 1,561 and
  1,843. Against the older version's own sites a candidate labeled 1 is at 77%, and 641 of the 834
  capsule sites without one are sites the older version does not report. Policies are trained and
  scored on labels of one definition of a merge while `evaluation/` judges their edits by another.
* **By the capsule the split rule reaches 83% of the errors.** A candidate pairs the sides of
  81,650 of the capsule's 98,763 splits on the cache graph. What it misses are unlabeled stretches
  (16,911 of the 17,113 it misses), which with 13 neurons on 841260 were those longer than about
  100 um, beyond the 80 um the rule looks from a tip.
* **On the split side the labels cover less than the rule reaches.** A candidate labeled 1 is at
  64% of the capsule's splits, and at another 18.0% the candidate is labeled 0: the label reads the
  short fragments the cache graph does not hold, the capsule on that graph does not. Joining the
  candidates labeled 1 removes those 64%, and joining them is not safe as long as merges are in
  the graph.
* Measured against the cache's own ground truth, which is what the labels see, the rules reach
  about nine in ten of what is recorded (88% of the merge sites at the label radius, 89% of the
  pairs).
* On the split side the metric's version matters little: on the cache graph the older version
  counts as many splits as the capsule within 2%, and the candidates labeled 1 account for 57%
  of its count there. What limits the split side is the scope: 64% of the older version's
  splits on the raw SWCs involve a fragment under 100 um, which the cache does not hold and no
  candidate can name (section 5).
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
  fragments of at least 100 um. On the raw SWCs the capsule counts far more splits (142,327
  against 54,354 on 841260, the second figure above); no candidate reaches the rest.
* **Two definitions of a merge; the folder takes the capsule's.** The labels come from the
  cache's merge sites (`length_v2`, the older metric's walk on the cache graph), the capsule has
  its own rule, and since 2026-11-28 the capsule's is the standard here by the user's decision.
  Section 5 counts the difference between the two metrics. Which condition of the two searches
  makes it was not traced, here or in `evaluation/`, and no site of either list was looked at in
  the image: the capsule is taken because it is the metric that judges an edited graph, and
  neither list is shown to be the right one.
* **A merge by the capsule is a node at which a cut removes it.** A candidate counts when it is
  one of the nodes `merge_reach.py` lists for a capsule site (Definitions); the labels use 20 um
  along the fragment's cable from a site of the older metric. The definition rests on cuts at the
  present rule's candidates on four of the brains, each site cut at its nearest candidate and
  the capsule run again: of the 200 sites where it counts the cut's node the merge was gone at
  195, and of the 19 where it does not at 9 ([discovery/](discovery/README.md)). So it leaves out
  some cuts that work: 50 to 63 um along the path, and on the straying arm beside a branch point,
  which takes ground truth to tell from the other arms. Cut at the nodes of a rule that a search
  had found (2026-12-04, the same four brains), the merge was gone at 255 of the 259 sites that
  rule reaches, and at 58 of the 59 among them that the present rule does not reach
  (the rule of `merge_trial10`; that run and those cuts were deleted on 2026-12-08). A
  candidate that is not at a site is not thereby shown to be no merge:
  the capsule reports a site where a fragment leaves a traced neuron and reads only segments under
  ground truth. Of the 78,517 candidates on evaluated segments 3,179 are outside what the labels'
  ground truth can judge (farther than 150 um from a ground-truth node, or on a segment only the
  capsule's list has).
* **A split with a candidate is a pair of segments, not a tested join.** A capsule split counts as
  reached when a candidate pairs two of the segments at its sides. That the capsule's count falls
  when the pair is joined was measured only for the candidates labeled 1 (the joins of section 4,
  where the splits removed number the splits with such a candidate within 20 of 32,486). The
  candidates labeled 0 at a capsule split were not joined in this folder's runs, and the reading
  of why they are labeled 0 was not checked here. Both were measured on four of the eight brains
  on 2026-12-01 ([discovery/](discovery/README.md)).
* **The places are the capsule's, kept by our runner.** `--split-places` applies the two rules of
  the capsule's split count a second time to the graphs that count was made on, and a run stops
  when the two numbers differ for a neuron. It depends on that function of the package
  (`OmitLengthsMetric` of segmentation_skeleton_metrics at `478aede`); with a version of the
  package that counts splits otherwise the check would fail and the rules would have to be read
  again. With `4d3b20a` it passes on the unedited graphs of the four search brains (section 6).
* **The standard holds inside this folder.** The caches, the pool tables and the evolution runs
  keep the labels of `length_v2`; changing what a policy is trained and scored on would be another
  decision and another rebuild.
* **The reference metric is read, not run.** Section 5 takes its merge sites from `metrics_out/`
  (computed on every fragment SWC, not on the cache graph) and records which file it read. A
  reference run made again changes those numbers only if its output changes; the old package's
  merge total was the same in three runs on 794495.
* **The reference split count is computed from the cache's labels, not taken from the reference
  run.** It is that metric's definition (segments that label a neuron, minus one) on the labels
  the cache stores, and comes to 95% of the run's own total on the raw SWCs. The run gives no
  count restricted to the segments the cache holds, which is the figure the candidates and the
  capsule's count on the cache graph can be set against.
* **Joins on the unedited graph.** The joins measure what the candidates labeled 1 cover. They
  are not the edit procedure of `evaluation/`, where merges are cut first.
* **Counts, not sites.** No site was looked at in the image. The classes say where a candidate
  is, not why the labels and the capsule disagree.
* Four of the eight brains are development-validation brains of the evolution runs; see
  "Brains" above.
* One run per brain, except the capsule on the unedited graph, which was run twice (see the top
  of Results). The outputs take about 11 GB (`du` of 2026-11-28).
