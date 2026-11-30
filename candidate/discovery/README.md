# Candidate rules found by a search

*Part of the [exa-spim-agent](../../README.md) documentation; a subfolder of [candidate/](../README.md).*

The candidates of the merge and split benchmarks come from two hand-made rules
(`candidate_rules.py`), and [candidate/](../README.md) measures what those rules reach of the errors
the capsule counts. This folder asks whether an agent can find a better rule. A rule is a small
program that reads a brain's fragment graph and returns candidates; an off-the-shelf search engine
([AIDE](https://github.com/WecoAI/aideml), a tree search over programs driven by a language model)
writes and improves such programs, and an evaluator of ours scores them by the capsule. The code
serves both kinds; one trial has been run, for split (results below).

Decisions of the user (2026-11-28 and 2026-11-29): the search and its evaluation use the caches
only and the capsule as the standard, as in `candidate/`; what a discovered pool would mean for
the evolution runs is left for later ([proofreader_evolve/TODO.md](../../proofreader_evolve/TODO.md),
section 9); a rule is judged by recall at the declared rule's number of candidates; split first;
AIDE as the first engine with Claude Opus 5.5; and the roles of the brains below.

## The task

**A rule.** One Python file that defines `propose(graph)`. `graph` holds plain arrays: `xyz`
(N x 3, um), `segment` (the segment id of a node), `fragment`, `degree` and `edges`. Split: the
rule returns pairs of node indices, each proposing the pair of segments its nodes lie on. Merge: it
returns node indices, each proposing a merge at that node. The candidates are returned in order of
priority.

**The same number of candidates.** The evaluator keeps the first N candidates of a brain, each
pair of segments (split) or node (merge) once, where N is the number the declared rule produces on
that brain. A rule is therefore compared with the declared rule at equal cost, and its order is
its ranking. Without this cut recall has no meaning: more candidates always reach more.

**The score.** By the capsule, with the definitions of [candidate/](../README.md): a split is
reached when a kept candidate pairs two of the segments at its sides, a merge site when a kept
candidate is a node of the site's segment within 20 um. Recall is the share of a brain's errors
that are reached; the score of a rule is the mean recall of the brains, so that no brain decides
alone. Precision is reported beside it and is not part of the score.

**The roles of the brains** (the user, 2026-11-29).

| Role | Brains | Who sees them |
|---|---|---|
| search | 754610, 754612, 754613, 802449 (the TRAIN brains of the evolution runs) | the search engine and the programs it writes: graphs, the capsule's errors, scores |
| choice | 789202, 794491, 794493, 841260 (the validation brains) | the evaluator only, after the search: the best few rules are run on them and one is chosen |
| test | 794495 | the evaluator only, once per run, for the chosen rule |

**Reference lines**, run through the same evaluator (`reference_lines.py`): the declared rule
written as a rule file, which must return exactly the stored candidates on every brain; for split,
the same family without its limit of two partner segments in order of the gap, and the same pairs
in random order; for merge, nodes at random.

## What keeps the numbers honest

* **A rule never sees what it is scored against.** The evaluator runs a rule's source in a process
  per brain that loads the graph, closes itself in with the repository's sandbox (no file, no
  network, no child process; `proofreader_evolve/harness/model_sandbox.py`) and only then executes
  the source. The truth tables are read by the calling process afterwards.
* **The search engine cannot open the other brains.** Before its first step `run_search.py` closes
  the whole process in with the same Landlock boundary: readable are the Python environment, the
  folder of the search brains, the evaluator and the sandbox module; writable is the run's folder.
* **No score of the engine is reported.** AIDE records for each solution a number that a model
  read from the solution's output. `choose_and_test.py` scores the solutions again from their
  code, chooses on the brains kept for that, and tests the chosen rule once.
* **The evaluator counts as `candidate/` does.** `build_packs.py` scores the stored candidates of
  the declared rules with the evaluator's functions and stops unless all five counts of both kinds
  equal `candidate/results/summary.csv` on every brain.

## Files

| Path | Content | In Git |
|---|---|---|
| `build_packs.py` | a brain's fragment graph as arrays and its truth tables, from the cache and the brain's folder of `candidate/results/` (panda) | yes |
| `rule_evaluator.py` | runs a rule on brains in closed processes and scores it; also the last call of a solution of the search, and the place in a rule's list at which each error is first reached | yes |
| `rules/declared_split.py`, `rules/declared_merge.py`, `rules/random_merge.py` | the declared rules and chance as rule files; the declared ones are the working example of the task text | yes |
| `reference_lines.py` | the reference lines of a kind on the search brains and the brains that choose; keeps each line's candidates in the line's order | yes |
| `task_split.md`, `task_merge.md` | the task text of the search, with places for the numbers of the search brains | yes |
| `run_search.py` | the search: AIDE's agent and search policy inside the boundary | yes |
| `choose_and_test.py` | the solutions scored again, the choice, the test; what the chosen rule and the declared rule each leave without a candidate; the recall of every line with fewer or more candidates than the declared rule's number | yes |
| `plot_trial.py` | the figures of a run of either kind, from its `summary.json`, `budget_curve.csv` and the chosen rule's stored output (panda; no rule is run): recall and precision per brain and role in three bars, the declared rule, the chosen rule with as many candidates and the chosen rule with all it generates, each with the number of candidates it stands for; and recall by the number of candidates kept. `load_run`, `comparison_figure`, `budget_figure` and `whole_output` can be called from other code | yes |
| `prepare_test_brain.sh` | the test brain through steps 1 to 4 of `candidate/`, written under this folder | yes |
| `figures/<run>.png`, `figures/<run>_budget.png` | the figures of `plot_trial.py`, shown in the results | yes |
| `results/visible/<brain>/`, `results/hidden/<brain>/` | `graph/*.npy` and `truth/` (the capsule's merge sites and splits, the evaluated segments, the declared candidates, `meta.json`) | no (`results/` is ignored) |
| `results/references_<kind>.csv` | the reference lines, one row per line and brain | no |
| `results/references/<kind>/<line>/<brain>/` | each reference line's candidates in the order its file returns them (`candidates.npy`); read by `choose_and_test.py` for the recall at other numbers of candidates, so they are kept (1.1 GB) | no |
| `results/runs/<run>/` | `task.md` (the task text as the search read it), AIDE's `logs/` (journal, tree) and `workspaces/`, `aide.log` (every request and reply), `done.json`; from `choose_and_test.py` `chosen_rule.py`, `summary.json`, `summary.md`, `budget_curve.csv` (recall by the share of the declared rule's number of candidates, per group and line) and the chosen rule's candidates (`rescored/step_<n>/`, `choice/step_<n>/`, `test/chosen/`, with the reference lines on the test brain beside them in `test/`); `rule_in_words.txt`, the rule in a sentence for the figure, written by whoever read the code | no |
| `results/runs/<run>.log`, `<run>.choose.log`, `<run>.test.log` | the console logs: one line per step of the search (steps counted from 1; the journal and `choose_and_test.py` count from 0), the choice, the test | no |
| `results/test_source/794495/` | the test brain's candidates and capsule run | no |
| `results/work/` | working folders of the evaluator's command line (`rule_evaluator.py --rule ...`); made by a call, safe to delete | no |
| `results/logs/` | the console logs of `build_packs.py` per brain, of `reference_lines.py` and of `prepare_test_brain.sh` | no |
| `results/hidden_use.log` | every run of a search's rules on the brains that choose and on the test brain | no |

The environment of AIDE is separate from panda:
`/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/aide_candidate`
(Python 3.11; `aideml` from its repository at commit `b39bb0e`, installed without its declared
dependencies, which pull in torch, transformers and more; numpy, scipy, pandas and networkx at
panda's versions; the modules AIDE imports). The PyPI release 0.2.2 cannot use Claude Opus 5.5 (it
forces a tool call and expects a reply of one block); the repository's version can.

## Procedure

```bash
# on a compute node, from the repository root
PANDA=/home/zihan.zhang/.conda/envs/panda/bin/python
AIDE=/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/aide_candidate/bin/python
# 1. arrays and truth tables of the eight brains of candidate/ (panda; one to two minutes a brain)
for b in 754610 754612 754613 802449 789202 794491 794493 841260; do $PANDA -u candidate/discovery/build_packs.py --brain $b; done
# 2. reference lines (the declared rule's file must give the stored candidates)
$AIDE -u candidate/discovery/reference_lines.py --kind split
# 3. the boundary and the evaluator from inside it, then the search (needs ANTHROPIC_API_KEY)
RUN=split_trial01            # a name is used once; the next split run is split_trial02
RUNS=candidate/discovery/results/runs
$AIDE -u candidate/discovery/run_search.py --kind split --name selftest --self-test --api
$AIDE -u candidate/discovery/run_search.py --kind split --steps 40 --name $RUN > $RUNS/$RUN.log 2>&1
# 4. the solutions scored again and the choice; the test brain; the test (once per run)
$AIDE -u candidate/discovery/choose_and_test.py --run $RUN > $RUNS/$RUN.choose.log 2>&1
bash candidate/discovery/prepare_test_brain.sh 794495
$AIDE -u candidate/discovery/choose_and_test.py --run $RUN --test > $RUNS/$RUN.test.log 2>&1
# 5. the two figures (panda, a minute); first write the rule in a sentence into $RUNS/$RUN/rule_in_words.txt
$PANDA candidate/discovery/plot_trial.py --run $RUN
```

For merge the same commands with `--kind merge` and a name such as `merge_trial01`; nothing else
changes. The search took 2 h 46 min for 40 steps, the scoring again and the choice 1 h 55 min, the
test 4 minutes. The summary and both figures can be made at any stage after the choice (before the
test they hold two groups of brains). No merge search exists yet; the read-out by the number of
candidates and the figures were tried for merge on the search brains with the declared merge rule
standing in for a chosen rule (2026-11-29), so the code is known to run for that kind.

**More runs.** Runs are numbered per kind, `<kind>_trial<NN>`, and everything a run writes carries
its name: `results/runs/<run>/`, the three logs `results/runs/<run>.*` and the two figures
`figures/<run>*.png`. A further run starts at step 3 with the next number; steps 1 and 2 and the
preparation of the test brain are shared by all runs and are not repeated (they would rewrite
`results/visible/`, `results/hidden/`, `results/references_<kind>.csv`,
`results/references/<kind>/` and `results/test_source/794495/`). Without `--name` the search takes
the number after the highest one in `results/runs`. `run_search.py` refuses a name that holds a
run, but the shell empties `results/runs/<run>.log` before it can refuse, so never redirect into
the log of an existing run. `results/hidden_use.log` is appended to. The script allows one test
per run, not one in all: every further run that reaches its test looks at 794495 again, and its
five finalists at the brains that choose.

## Results: `split_trial01`, the split trial of 2026-11-29

![Recall and precision of the split rule found by the search beside the declared rule, per brain](figures/split_trial01.png)

One search has been run, `split_trial01`: 40 steps of AIDE with Claude Opus 5.5 for split, then the
choice and the test. **With the declared rule's number of candidates, the rule it found reaches
more of the capsule's splits on each of the nine brains: 94.4% against 84.6% on the test brain,
92.9% against 85.8% on the four brains the search never saw. For the declared rule's recall it
needs 46% of that number on the test brain and about 60% on the others.** It is one run of one
engine with one model; nothing here says how much a second run would differ. The rule returns a
ranked list and is judged by its first candidates, so part of what it gains is the order it gives
them (see "What the trial does not show"). The run was made under the name `split_trial` and
renamed the same day, with its folder, logs and figure, so that runs are numbered. Numbers:
`results/runs/split_trial01/summary.md` and `summary.json`.

| Recall, mean of the brains | search brains (4) | brains that choose (4) | test brain 794495 |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| the declared family in order of the gap | 0.7899 | 0.8331 | 0.7945 |
| the same pairs in random order | 0.4771 | 0.5366 | 0.4814 |
| chosen rule | 0.9286 | 0.9292 | 0.9442 |
| chosen minus declared | +0.0838 (+0.0711 to +0.1011) | +0.0715 (+0.0619 to +0.0821) | +0.0981 (+0.0818 to +0.1153) |

The interval is the 2.5 to 97.5 percentile of the difference when the ground-truth neurons of each
brain are resampled 2,000 times (64, 44 and 22 neurons). It says how much the difference depends on
which neurons were traced. The brains are not resampled and the search was run once.

| Brain | role | capsule splits | candidates kept (N) | the chosen rule generates | recall, declared | recall, chosen | precision, declared | precision, chosen |
|---|---|---|---|---|---|---|---|---|
| 754610 | search | 3,091 | 401,056 | 1,527,370 | 0.8732 | 0.9440 | 0.7022 | 0.7247 |
| 754612 | search | 2,754 | 134,265 | 537,122 | 0.8224 | 0.9060 | 0.5747 | 0.6762 |
| 754613 | search | 1,955 | 107,076 | 413,768 | 0.8895 | 0.9478 | 0.6177 | 0.7067 |
| 802449 | search | 18,678 | 479,867 | 1,997,654 | 0.7942 | 0.9166 | 0.5219 | 0.6392 |
| 789202 | choice | 10,075 | 29,743 | 115,998 | 0.7515 | 0.8969 | 0.7362 | 0.8508 |
| 794491 | choice | 3,848 | 1,343,936 | 4,772,912 | 0.9176 | 0.9511 | 0.5854 | 0.6306 |
| 794493 | choice | 4,008 | 510,914 | 1,706,005 | 0.9281 | 0.9631 | 0.5724 | 0.6188 |
| 841260 | choice | 6,406 | 571,197 | 2,212,030 | 0.8333 | 0.9056 | 0.5822 | 0.6647 |
| 794495 | test | 7,736 | 302,077 | 1,141,453 | 0.8460 | 0.9442 | 0.5669 | 0.6243 |

On the nine brains together the chosen rule reaches 54,048 of the capsule's 58,551 splits and the
declared rule 48,242.

**What is kept and what a rule generates.** A rule returns a ranked list, and the evaluator keeps
its first N candidates on a brain, N being everything the declared rule generates there (30
thousand to 1.34 million; 3,880,131 on the nine brains). Recall and precision are those of the
kept candidates. The chosen rule generates more than it is allowed to keep: 3.3 to 4.2 times N on
a brain, 14,424,312 on the nine brains. How much it returns past N was never scored by the search
(the length of its list follows from the five partners it lists per tip), so that number is not a
pool size anyone chose; what the whole list reaches is the figure's third bar and the last column
of the table in "With fewer or more candidates". These are all candidates of a brain. The capsule can judge only those between two segments it evaluated: 1.9%
of the kept ones (0.3% to 35% of a brain's; the rest lies on neurons without a tracing, and
nothing is known about it). Precision is over that part; it was not part of the score and is
higher on every brain, by 2 to 12 points. The figure has three bars a brain: the declared rule,
the chosen rule with the first N of its list (the comparison above), and the chosen rule with all
it generates kept, which `plot_trial.py` counts from the rule's stored output (recall 0.952 to
0.987 a brain, precision 0.21 to 0.30). Each recall bar says how many candidates it stands for,
and beside each precision stands the number of candidates it is taken over (`summary.md` of the
run has the numbers of the first two for every brain).

### The rule

`results/runs/split_trial01/chosen_rule.py`: 292 lines of numpy and scipy, with no constant of a
brain and nothing read but the graph.

1. **A direction for every tip.** From each fragment tip the rule walks up to 30 nodes back along
   the fragment, taking the straightest continuation at a branch point. The direction is the tip
   minus the mean of the visited nodes; how straight the walked path is gives it a confidence
   between 0 and 1.
2. **Where it looks.** Nodes of other segments within 80 um of the tip, as the declared rule, and
   inside seven balls ahead of the tip along its direction, centred 60 to 520 um ahead with radii
   of 25 to 180 um: a cone that reaches about 700 um.
3. **The cost of a partner.** The gap times `(2 - alignment)^1.5`, where the alignment is the
   cosine between the tip's direction and the way to the partner, times the confidence (below 6 um
   the alignment counts as perfect). The cost is reduced by up to 55% when the partner node is a
   tip that points back. A tip keeps the cheapest node of each segment and its five cheapest
   segments.
4. **The order.** First every tip's best partner, together with up to two segments within 30 um of
   the tip; after them the second to fifth partners. Among the best partners the cost is lowered
   when the two segments propose each other from both sides (times 0.75, and a further 0.6 when each
   is the other's best), raised with the number of partner segments the partner has (to the power
   0.2), and lowered when the runner-up of the tip is much worse (the ratio of the two costs to the
   power 0.4).

### Where the gain is, and what it costs

Errors left without a candidate, declared rule → chosen rule, of all errors of the class:

| Class of split | search brains | brains that choose | test brain |
|---|---|---|---|
| edges between two fragments | 35 → 68 of 6,899 | 55 → 76 of 6,359 | 8 → 13 of 1,321 |
| unlabeled stretches up to 50 um | 74 → 132 of 10,460 | 84 → 79 of 10,392 | 42 → 43 of 4,182 |
| unlabeled stretches 50-100 um | 299 → 233 of 3,430 | 261 → 153 of 2,717 | 60 → 51 of 853 |
| unlabeled stretches 100-200 um | 2,273 → 589 of 3,104 | 1,698 → 540 of 2,524 | 521 → 99 of 749 |
| unlabeled stretches over 200 um | 2,260 → 1,069 of 2,585 | 2,079 → 1,132 of 2,345 | 560 → 226 of 631 |

* **The gain is the long stretches.** The declared rule looks 80 um from a tip and leaves 70% of
  the stretches of 100 to 200 um and 88% of the longer ones without a candidate (nine brains);
  the chosen rule leaves 19% and 44%.
* **It pays with a few near errors.** Edges and stretches up to 50 um without a candidate go from
  298 to 411 of 39,613 on the nine brains (0.8% to 1.0%).
* **Three of ten candidates are new.** Of the chosen rule's kept candidates 70.5% (search brains),
  69.4% (brains that choose) and 67.0% (test brain) are also kept by the declared rule.
* **The new candidates are far apart.** The two nodes of a kept candidate are at most 80 um apart
  under the declared rule (median 33 to 36 um). Under the chosen rule the median is 33 to 43 um,
  one candidate in ten is more than 207 to 281 um apart, and one in a hundred more than 560 um.
* **It takes four times as long.** 9 to 937 s per brain against 2 to 233 s for the declared rule.

### With fewer or more candidates

![Mean recall of each group of brains by the share of the declared rule's number of candidates that is kept](figures/split_trial01_budget.png)

Everything above compares the two rules at N, the number of candidates the declared rule produces
on a brain. What a rule reaches with another number can be read from files that exist: the
evaluator stores a rule's output in the rule's own order of priority (the declared rule's file
returns its candidates in order of the gap), so the recall at any cut follows without running a
rule (`choose_and_test.py`, `budget_curve.csv` of the run; added on 2026-11-29 after the test, and
part of every run's summary since).

| Mean recall of the brains, keeping a share of N | 25% | 50% | 75% | N | 150% | 200% | whole output (its size) |
|---|---|---|---|---|---|---|---|
| search brains, declared rule | 0.5431 | 0.7067 | 0.7857 | 0.8448 | | | 0.8448 (N) |
| search brains, declared family without its limit | 0.5403 | 0.6925 | 0.7496 | 0.7899 | 0.8390 | | 0.8589 (1.81 N) |
| search brains, chosen rule | 0.5960 | 0.8094 | 0.8971 | 0.9286 | 0.9457 | 0.9578 | 0.9736 (3.96 N) |
| brains that choose, declared rule | 0.6207 | 0.7425 | 0.8080 | 0.8576 | | | 0.8576 (N) |
| brains that choose, declared family without its limit | 0.6193 | 0.7380 | 0.7937 | 0.8331 | 0.8639 | 0.8745 | 0.8767 (1.84 N) |
| brains that choose, chosen rule | 0.6577 | 0.8073 | 0.8924 | 0.9292 | 0.9518 | 0.9615 | 0.9736 (3.67 N) |
| test brain, declared rule | 0.6291 | 0.7304 | 0.7930 | 0.8460 | | | 0.8460 (N) |
| test brain, declared family without its limit | 0.6262 | 0.7195 | 0.7647 | 0.7945 | 0.8351 | | 0.8596 (1.91 N) |
| test brain, chosen rule | 0.7434 | 0.8575 | 0.9261 | 0.9442 | 0.9589 | 0.9661 | 0.9780 (3.78 N) |

* **The same recall with about 60% of the candidates.** The chosen rule's mean recall reaches the
  declared rule's with 60% of N on the search brains (673 thousand of 1.12 million candidates),
  62% on the brains that choose (1.52 of 2.46 million) and 46% on the test brain (139 of 302
  thousand). Per brain, the share of N at which it has reached as many splits as the declared
  rule: 754610 62%, 754612 61%, 754613 72%, 802449 46%, 789202 67%, 794491 61%, 794493 57%,
  841260 57%, 794495 46%.
* **Ahead from about 15% of N upward.** From there the chosen rule is above the declared rule at
  every share, by the most between 58% and 77% of N (8.5 to 14.4 points, more than the 7.2 to 9.8
  at N). With fewer candidates the declared rule, which is the gap alone, is ahead by up to 1.7
  points: up to 5% of N on the search brains and the test brain, up to 14% on the brains that
  choose.
* **More candidates do not help the declared family.** Every segment within 80 um of a tip is 1.8
  to 1.9 N candidates and reaches 0.86 to 0.88, less than the chosen rule reaches with 75% of N.
  The declared rule's radius, not its number of candidates, is what keeps it from the long
  stretches.
* **More candidates help the chosen rule slowly.** Twice N reaches 0.958 to 0.966, and everything
  it generates 0.974 to 0.978: 4.48 million candidates on the search brains, 8.81 million on the
  brains that choose and 1.14 million on the test brain, 3.6 to 4.0 times the number kept. The
  list past N, 2.6 to 3.0 times N more candidates, adds 3.4 to 4.5 points of recall.

Two limits of this reading. The search scored a rule with N candidates only, so the order of the
chosen rule before N was never what it was searched for: a search scored at a smaller number may
find a better curve there, and none has been run. And on the brains that choose and the test
brain the curve is a description added after the test; a decision that follows from it, such as
another number of candidates, has to be taken from the search brains' curve. No interval was
computed for the shares.

### How the search went

Forty solutions in 2 h 46 min, none of which failed. AIDE drafted five rules (0.848, 0.903, 0.913,
0.913, 0.913 on the search brains; the declared rule has 0.845) and then improved the best one 35
times; 19 of the 40 steps set a new best. The best score was 0.9152 at step 10, 0.9239 at step 20,
0.9279 at step 30 and 0.9287 at step 39 (`results/runs/split_trial01.log`, one line per step):

* the drafts brought the direction of a tip, the cone ahead of it and the cost that mixes gap and
  alignment (0.845 to 0.913);
* a first group for close contacts, each tip's nearest segments within 20 and then 30 um, answered
  the near errors the drafts had lost (steps 10 to 12, to 0.922);
* a stronger weight on alignment, a confidence for the direction and a longer cone followed (steps
  16 to 20, to 0.924), then a direction taken from a longer walk that passes branch points (steps
  26 to 28, to 0.927);
* the last twelve steps reordered the first group (support from both sides, the penalty for
  partners with many partners, the ratio to the runner-up) for 0.001 more.

Nine steps scored exactly as an earlier one. Three of them had changed only the second group of
the order, from which the search concluded at step 29 that the kept candidates all come from the
first group, and it worked on the order inside that group from then on. The only feedback it used
was the evaluator's report (recall per brain and the misses by class); no solution printed an
analysis of the search brains' truth tables, which the task text allows.

`choose_and_test.py` scored the ten best recorded solutions again from their code, and all ten
scores equal the recorded ones. The five best went to the brains that choose: 0.92914, 0.92916,
0.92906, 0.92906 and 0.92911 (journal steps 38, 39, 35, 37, 36). They are one design with
different constants in the order of the first group and lie 0.0001 apart, a handful of splits
among 24,337, so the choice among them decided nothing. What the four brains add is a measurement
on brains the search never saw: the chosen rule (solution 40, journal step 39) has the same recall
there as on the search brains.

The search made 80 requests to Claude Opus 5.5, one that writes a solution and one that reads its
output per step: 1.24 M input and 0.23 M output tokens, about 9.6 USD (a two-step rehearsal
before it 0.4 USD). A step took mostly 2.5 to 3.5 minutes of computing on four brains side by
side (one draft 13 minutes).

### What the trial does not show

* **One run.** One search, one model, one engine, 40 steps. The interval covers the choice of
  neurons only.
* **Reaching is not repairing.** A split counts as reached when a kept candidate pairs two of the
  segments at its sides. The candidates behind the gain bridge hundreds of micrometres, where the
  cache graph has no fragment (it holds fragments of at least 100 um). Whether a policy can rank
  such candidates, what the labels of the pools say about them and what joining them does to the
  capsule's merged edges is not measured. The pools, labels and evolution runs are untouched; what
  a discovered pool would ask of them is deferred
  ([proofreader_evolve/TODO.md](../../proofreader_evolve/TODO.md), section 9).
* **The rule orders its candidates, and the comparison rests on that order.** The task asks for a
  ranked list and keeps its first N (`task_split.md`: "put first the pairs you believe in most"),
  so a rule that generates more than N has to score its candidates. The chosen rule's cost is such
  a score, made of the graph's geometry alone, without labels or images. Part of the gain at N is
  therefore selection, the kind of work the policies of the evolution runs do afterwards, and how
  much of it is generation and how much is order has not been separated. What is known: with no
  order involved, the whole list reaches 0.974 to 0.978 against 0.86 to 0.88 for every segment
  within 80 um; and within the declared family the order is worth about 30 points at N (0.48 to
  0.54 in random order against 0.79 to 0.83 in order of the gap). The chosen rule's list in
  random order was not counted. A rule also does not know N, which only the evaluator has: used
  alone it needs a threshold on its cost in place of the cut. Whether to keep this form or to
  search for the generation alone has not been decided.
* **No search for another number of candidates.** The search was scored at the declared rule's
  number of candidates, as asked. What the chosen rule reaches with fewer or more is read from its
  stored output (section "With fewer or more candidates"); a rule searched for a smaller number
  does not exist.
* **The declared rule's limit of two partners is not idle.** The same family ordered by the gap
  alone is 2 to 6 points below the declared rule at the same number of candidates.
* **The search's own reports missed one group.** Until the run was over, the class "up to 50 um"
  left out the stretches of length 0 (a single unlabeled node; 1,044 on the search brains, 7 of
  them without a candidate under the declared rule). The score counted them; the table above does.
  The numbers in the run's journal and task text are those without them.
* **The test brain's files were made before the choice, not after it** (`prepare_test_brain.sh`,
  00:57 to 01:14, the search having started at 01:13): the declared candidates and the capsule's
  errors of 794495. No rule of the search was run on it before the test; `results/hidden_use.log`
  holds the two uses of hidden brains, the five finalists on the brains that choose and the
  chosen rule on 794495.
* **Merge has not been searched.** The code and the task text for it exist
  (`task_merge.md`, `rules/declared_merge.py`), and its reference lines are in
  `results/references_merge.csv`.
