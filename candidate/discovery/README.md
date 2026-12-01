# Candidate rules found by a search

*Part of the [exa-spim-agent](../../README.md) documentation; a subfolder of [candidate/](../README.md).*

The candidates of the merge and split benchmarks come from two hand-made rules
(`candidate_rules.py`), and [candidate/](../README.md) measures what those rules reach of the errors
the capsule counts. This folder asks whether an agent can find a better rule. A rule is a small
program that reads a brain's fragment graph and returns candidates; an off-the-shelf search engine driven
by a language model writes and improves such programs, and an evaluator of ours scores them by the
capsule. Two engines can be chosen (section "Engines"): [AIDE](https://github.com/WecoAI/aideml), a
tree search over programs, and [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve), an
evolving archive of programs. The code serves both kinds; three trials have been run, all for
split: `split_trial01` with AIDE, `split_trial02` with ShinkaEvolve and `split_trial03` with AIDE
again, after the evaluator's report had been extended (results below, each in its section, then the
runs side by side).

Decisions of the user (2026-11-28 and 2026-11-29): the search and its evaluation use the caches
only and the capsule as the standard, as in `candidate/`; what a discovered pool would mean for
the evolution runs is left for later ([proofreader_evolve/TODO.md](../../proofreader_evolve/TODO.md),
section 9); a rule is judged by recall at the declared rule's number of candidates; split first;
AIDE as the first engine with Claude Opus 5.5; the roles of the brains below; and ShinkaEvolve as
a second engine, with migration between its two islands, then its first search with the choice
and the test. On 2026-11-30: the form of the task stays as it is, a ranked list cut at the declared
rule's number of candidates; the report a search is given after an evaluation says where the
errors it misses stand in its list (section "What a search is told after an evaluation"); and a
third search, AIDE with that report, with its choice and its test.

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
  No program can be executed inside it, so an engine and what it starts are forks of one process.
* **No score of the engine is reported.** AIDE records for each solution a number that a model
  read from the solution's output; ShinkaEvolve records the number our evaluator gave it.
  Whichever engine made the run, `choose_and_test.py` scores the solutions again from their code,
  chooses on the brains kept for that, and tests the chosen rule once.
* **The evaluator counts as `candidate/` does.** `build_packs.py` scores the stored candidates of
  the declared rules with the evaluator's functions and stops unless all five counts of both kinds
  equal `candidate/results/summary.csv` on every brain.

## Files

| Path | Content | In Git |
|---|---|---|
| `build_packs.py` | a brain's fragment graph as arrays and its truth tables, from the cache and the brain's folder of `candidate/results/` (panda) | yes |
| `rule_evaluator.py` | runs a rule on brains in closed processes, scores it and writes the report a search is given; also the last call of a solution AIDE writes, and the place in a rule's list at which each error is first reached | yes |
| `rules/declared_split.py`, `rules/declared_merge.py`, `rules/random_merge.py` | the declared rules and chance as rule files; the declared ones are the working example of the task text | yes |
| `reference_lines.py` | the reference lines of a kind on the search brains and the brains that choose; keeps each line's candidates in the line's order | yes |
| `task_split.md`, `task_merge.md` | the task text of the search, with places for the numbers of the search brains; the parts that speak to one engine's way of working stand between `[[only <engine>]]` and `[[end]]` | yes |
| `run_search.py` | the search: the task text, the boundary and an engine inside it (`--engine aide` or `shinka`) | yes |
| `engine_aide.py`, `engine_shinka.py` | one module per engine with the same functions: its configuration, its self-test, the search, and the reading of a run's solutions for `choose_and_test.py` | yes |
| `shinka_evaluate.py` | the evaluation ShinkaEvolve has made of a program: its source goes to `rule_evaluator`, the score and the report come back as the two files the engine reads | yes |
| `choose_and_test.py` | the solutions scored again, the choice (the solutions of a stage several at a time, `--jobs`), the test; what the chosen rule and the declared rule each leave without a candidate; the recall of every line with fewer or more candidates than the declared rule's number | yes |
| `plot_trial.py` | the figures of a run of either kind, from its `summary.json`, `budget_curve.csv` and the chosen rule's stored output (panda; no rule is run): recall and precision per brain and role in three bars, the declared rule, the chosen rule with as many candidates and the chosen rule with all it generates, each with the number of candidates it stands for; and recall by the number of candidates kept. With `--progress`, the searches of several runs of one kind step by step in one figure, read from each engine's own record of its search, so a run needs no choice or test for it. `load_run`, `comparison_figure`, `budget_figure`, `whole_output`, `search_record` and `progress_figure` can be called from other code | yes |
| `compare_runs.py` | two runs side by side, counted from the stored outputs of their chosen rules (panda; no rule is run): recall per brain and group with an interval of the difference between the runs, what each rule never generates and what it places after the cut, and what the two kept lists share; prints Markdown | yes |
| `prepare_test_brain.sh` | the test brain through steps 1 to 4 of `candidate/`, written under this folder | yes |
| `figures/<run>.png`, `figures/<run>_budget.png`, `figures/<kind>_search_progress.png` | the figures of `plot_trial.py`, shown in the results | yes |
| `results/visible/<brain>/`, `results/hidden/<brain>/` | `graph/*.npy` and `truth/` (the capsule's merge sites and splits, the evaluated segments, the declared candidates, `meta.json`) | no (`results/` is ignored) |
| `results/references_<kind>.csv` | the reference lines, one row per line and brain | no |
| `results/references/<kind>/<line>/<brain>/` | each reference line's candidates in the order its file returns them (`candidates.npy`); read by `choose_and_test.py` for the recall at other numbers of candidates, so they are kept (1.1 GB) | no |
| `results/runs/<run>/` | `task.md` (the task text as the search read it), `engine.json` (engine, model, start), `done.json`; of an AIDE run `logs/` (journal, tree), `workspaces/` and `aide.log` (every request and reply); of a ShinkaEvolve run `shinka/` (`initial.py`, the starting program; `results/gen_<n>/` with each program, its evaluation and the model's replies; `results/programs.sqlite`, the archive; `results/evolution_run.log`); from `choose_and_test.py` `chosen_rule.py`, `summary.json`, `summary.md`, `budget_curve.csv` (recall by the share of the declared rule's number of candidates, per group and line) and the chosen rule's candidates (`rescored/step_<n>/`, `choice/step_<n>/`, `test/chosen/`, with the reference lines on the test brain beside them in `test/`); `rule_in_words.txt`, the rule in a sentence for the figure, written by whoever read the code; `against_<run>.md`, the output of `compare_runs.py` with an earlier run, where it was kept | no |
| `results/runs/<run>.log`, `<run>.choose.log`, `<run>.test.log` | the console logs: the search (AIDE: one line per step, counted from 1, while its journal and `choose_and_test.py` count from 0; ShinkaEvolve: the engine's own log, then one line per program with the steps of its record), the choice, the test | no |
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
ShinkaEvolve has its own: `.../conda_envs/shinka_candidate` (Python 3.11; `shinka-evolve` 0.0.8
from PyPI with its dependencies; numpy, scipy, pandas and networkx at panda's versions; 3.0 GB).
Both are used with `PYTHONNOUSERSITE=1`.

## Engines

What a rule is, how it is scored, what the search may read and how a run is chosen from and tested
are the same for every engine; `run_search.py --engine` chooses who writes the rules.

| | AIDE (`aide`) | ShinkaEvolve (`shinka`) |
|---|---|---|
| The search | a tree: five first drafts, then at each step the best solution so far is improved, or a failed one repaired | an archive of all scored programs, kept as two islands; a step takes one island, samples a parent on it (the better ones more often, the much-used ones less) and changes it; after every ten programs a tenth of each island's programs (at least one, never its best) move to the other |
| What the model writes | a whole solution each time | a patch of the parent (60% of the steps), a rewrite (30%) or a crossover with another program of the archive (10%); these are the engine's defaults |
| What it is shown | the task text, the code of the solution to improve and a memory of every working solution so far (its plan, a summary of its output written by a second request, its score); an output itself only when a failed solution is repaired | the task text, the parent with its score and the evaluator's report, up to two other programs of the parent's island, and after every ten programs one recommendation from a summary of the whole run written by the same model |
| Where it starts | from the task text, which holds the declared rule as an example | from the declared rule, which is the first program of the archive (step 0 of the run) |
| Who calls the evaluator | the solution itself, as its last line; a second request to the model reads the score from the output | the engine, once per program (`shinka_evaluate.py`); the score is the evaluator's number |
| Requests to the model | two per step (write, read the output) | one per step, more when a patch does not apply (up to nine); a summary takes one request per program since the last summary and two more |

`engine_shinka.py` holds the settings that are ours, as constants: two islands with migration (the
user, 2026-11-29: the engine's default is two islands that exchange nothing, its paper describes
occasional migration as part of the method, and the run is to stand for the method as described;
the values are those of the engine's "small" preset, a rate of 0.1 every ten programs, which moves
one program of an island while it holds fewer than twenty); one program at a time, proposals and
evaluations taking turns; reasoning effort `high` and at most 32,000 tokens a reply;
the summaries every ten programs; the engine's check for near-copies off, because it sends the
programs to an embedding model of another provider; 25 minutes per evaluation; and a cost limit of
30 USD after which the engine proposes nothing more. Two things in that module reach into the
engine and are tied to its version 0.0.8: the engine starts an evaluation as a new Python, which
the boundary forbids, so its launcher is replaced by one that forks the search process and calls
`shinka_evaluate.main` in the child; and the engine is given the score in percent, because it
shows scores with two decimals.

What was checked before the engine's first search (2026-11-29): its self-test passes inside the
boundary (the declared rule alone goes through the engine and comes back with its known score,
0.8448; one short request reaches the model through the engine's client), `shinka_evaluate.py`
gives the declared rule and the rule of `split_trial01` exactly their known scores, and
`choose_and_test.py` reads, scores again and summarises the engine's archive (tried on the
self-test's run with the search brains standing in for the brains that choose).

The rehearsal (`split_dryrun_shinka`, two steps, 9 minutes, 0.87 USD) took proposals through the
engine: one rewrite and one patch, each applied at the first attempt and scored inside the
boundary (0.8928 and 0.9006 on the search brains; a rehearsal, not a result). What it measured:

* A proposal took about 5,000 input tokens and 13,500 to 15,700 output tokens, of which 9,100 to
  10,800 were reasoning: 0.29 and 0.33 USD, and two to two and a half minutes of waiting. The
  evaluation of a program took 70 s. The summary at the end took five requests and 0.24 USD.
* Proposals and evaluations took turns: the second proposal started after the first program had
  been scored and stored.
* The second program was made from the declared rule on the second island and was shown nothing
  of the first. The rehearsal ran with the engine's default, two islands without migration, under
  which a search of 40 programs is two lineages of about 20 that share only the summaries. The
  migration chosen after it was checked without a model: on a copy of the rehearsal's archive,
  filled up to 21 programs with made-up scores through the engine's own database, one program of
  each island moved at program 10 and again at program 20, the best of an island stayed, a program
  moved by changing its island (no copy is made), and the reader of `choose_and_test.py` gave one
  row per step.

`split_trial02`, the first ShinkaEvolve search (split, 40 programs, the settings above), ran on
2026-11-29 from 18:26 to 22:32, and its choice and test in the night that followed (section
"Results: `split_trial02`"). In it one program of each island moved after programs 10 and 20, and
three programs in all after programs 30 and 40, when an island held twenty or more. The rehearsal's
folder and log were deleted once the search had been made.

## What a search is told after an evaluation

The evaluator's report is the same for every engine (`rule_evaluator.report_text`): a line per
brain (the errors reached, the recall beside the declared rule's, the candidates kept of the rows
returned, the precision, the seconds), then two lines for the brains together. For the rule of
`split_trial02` on the search brains they read:

```
still without a candidate, all brains (of these: in the list after the first N / not in the list): edges between two fragments 91 of 6,899 (85 / 6); unlabeled stretches 0-50 um 141 of 10,460 (132 / 9); unlabeled stretches 50-100 um 125 of 3,430 (124 / 1); unlabeled stretches 100-200 um 312 of 3,104 (300 / 12); unlabeled stretches over 200 um 970 of 2,585 (811 / 159)
recall with another number of candidates kept, mean of the brains: 0.25 N 0.6045; 0.5 N 0.8327; N 0.9323; 2 N 0.9675; 4 N 0.9827; the whole list 0.9911 (10.44 to 12.72 N)
```

The two numbers in brackets and the second line are there since 2026-11-30 (the user's decision
that day: the form of the task stays, the feedback changes). An error that the first N candidates
miss is either reached by a candidate further down the rule's list, which is a matter of the
rule's order, or by none of the list, which is a matter of what the rule generates. Both are read
from the rows the evaluator has in any case, a rule's first 20 N, as the place in the list at
which each error is first reached (`first_reach`, `along_list`). The score is not made of them:
it is counted as before, and the evaluator stops if the two countings ever disagree about what the
first N reach. The task texts explain the lines in a section of their own, "The report".

**Why.** Both trials were made with a report whose last line gave the misses by class and nothing
more, and both searches steered by that line. It does not say which of the two an error is, and
the two call for opposite changes:

* In each trial nine of the 40 solutions scored exactly as an earlier one: their changes did not
  change what the first N candidates reach. Three of AIDE's had changed only the order after its
  first group, from which its model concluded at step 29 that "the budget of N pairs is used up
  inside the first tier"; four programs of ShinkaEvolve (23, 25, 27, 30) carried the design of
  program 20 to another parent or added farther probes and scored 0.924593 as it did, while
  returning 0.3% to 4.4% more rows on 754610.
* Of the recommendations ShinkaEvolve's summaries gave with the programs 11 to 30, 14 of 20 asked
  for more reach or a deeper search (a reading of their first lines). Its summary of program 39
  names "long-range gap bridging" as the main limit, while 811 of the 970 stretches over 200 um
  that program misses on the search brains, and 1,452 of its 1,639 misses in all, are in its list.

**How the report reaches the model that writes.** With AIDE it does not reach it as it is. A
second request reads a solution's output and writes a summary, and every later request holds the
plan, that summary and the score of all working solutions (74,300 characters once the 40 solutions
of `split_trial01` were in it) beside the code of the solution to improve; an output itself is
shown only when a failed solution is repaired. So AIDE's task text tells the reviewer which lines
to repeat. Its own instructions say "Don't suggest to do EDA", and none of the 40 solutions made
the analysis of the truth tables that its task text allows. ShinkaEvolve hands the report word for
word to the model, with the parent and with each of the up to two other programs it shows, and to
its summaries (`use_text_feedback`, off by default in the engine, on here); a request of
`split_trial02` was 5,300 to 78,000 characters beside the task text, half of them over 39,000, and
36 of the 40 held three programs' code and three reports.

**What the engines' papers say.** AIDE (arXiv 2502.13138): the evaluator gives a scalar, and a
summary of the tree (the idea of each attempt, its metrics, hints from repairs) stands in for the
logs. ShinkaEvolve (arXiv 2509.19349): an evaluation gives the fitness, public metrics and textual
feedback, which enter the prompt with the parent, and every T programs a summary with
recommendations. Neither says what the feedback should hold or measures what it is worth;
ShinkaEvolve's ablations are of the parent sampling, the model ensemble and the check for
near-copies.

**Checked on 2026-11-30, on the search brains only and without a request to a model.** The stored
outputs of the three reference lines and of the two chosen rules (split) and of the declared rule
and random nodes (merge) went through `evaluate` with no rule run. Every score is the recorded
one; the two numbers in brackets of the two chosen rules are those `compare_runs.py` counts; the
recall with 0.25, 0.5, 1 and 2 N and with the whole list is that of each run's `budget_curve.csv`
and summary; under the declared rule nothing stands after N. Three evaluations through the whole
path, the declared rules of both kinds and the rule of `split_trial02`, gave 0.844833, 0.707992
and 0.932293, the last with the same two lines as from its stored output. A stand-in rule that
fails on two of the brains or on all, or returns a short or an empty list, gets its report: the
first of the two lines counts the brains the rule ran on, and the second is left out when a brain
failed. The self-test of both engines passed for both kinds inside the boundary (the task texts
are made without a token left; ShinkaEvolve stores the new report as a program's text feedback),
and `compare_runs.py` printed for the first two runs what it had printed before. A split report is
1,170 to 1,200 characters (900 before), a merge report 920. Finding the places takes 2 s for the
declared split rule on the four search brains, 5 s for the rule of `split_trial01` and 17 s for
that of `split_trial02`, whose lists are three times as long and whose evaluation takes eight
minutes.

**The first search with it** is `split_trial03` (AIDE with the settings of `split_trial01`,
2026-11-30; section "Results: `split_trial03`"). One of its 40 solutions repeats an earlier score,
against nine. Its plans use both numbers: the sixth says that most misses "are already in the list
but ranked after the first N, so ordering is the lever", and the two that lengthen the list name
"the largest class that no pair in the list reaches". Its rule scores as that of `split_trial01`
on every group of brains.

**What this does not show.** One run was made with each report, so neither the equal score nor the
fewer repeats can be given to the report beyond what the plans say of themselves. The paragraph
"Optional analysis" of AIDE's task text is as it was, and again no solution used it.

## Procedure

```bash
# on a compute node, from the repository root
export PYTHONNOUSERSITE=1
PANDA=/home/zihan.zhang/.conda/envs/panda/bin/python
ENVS=/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs
ENGINE=aide                  # or shinka
PY=$ENVS/${ENGINE}_candidate/bin/python
# 1. arrays and truth tables of the eight brains of candidate/ (panda; one to two minutes a brain)
for b in 754610 754612 754613 802449 789202 794491 794493 841260; do $PANDA -u candidate/discovery/build_packs.py --brain $b; done
# 2. reference lines (the declared rule's file must give the stored candidates)
$ENVS/aide_candidate/bin/python -u candidate/discovery/reference_lines.py --kind split
# 3. the boundary and the evaluator from inside it, then the search (needs ANTHROPIC_API_KEY)
RUN=split_trial01            # a name is used once; the next split run is split_trial03
RUNS=candidate/discovery/results/runs
$PY -u candidate/discovery/run_search.py --kind split --engine $ENGINE --name selftest_$ENGINE --self-test --api
$PY -u candidate/discovery/run_search.py --kind split --engine $ENGINE --steps 40 --name $RUN > $RUNS/$RUN.log 2>&1
# 4. the solutions scored again and the choice (five solutions at a time; --jobs 1 for one after
#    another); the test brain; the test (once per run)
$PY -u candidate/discovery/choose_and_test.py --run $RUN > $RUNS/$RUN.choose.log 2>&1
bash candidate/discovery/prepare_test_brain.sh 794495
$PY -u candidate/discovery/choose_and_test.py --run $RUN --test > $RUNS/$RUN.test.log 2>&1
# 5. the run's two figures (panda, a minute); first write the rule in a sentence into $RUNS/$RUN/rule_in_words.txt;
#    then the searches of the kind's runs step by step, in one figure (seconds; needs no choice or test)
$PANDA candidate/discovery/plot_trial.py --run $RUN
$PANDA candidate/discovery/plot_trial.py --progress split_trial01 split_trial02 split_trial03
# 6. beside an earlier run, from the stored outputs of the two chosen rules (panda, four minutes)
$PANDA candidate/discovery/compare_runs.py split_trial01 $RUN > $RUNS/$RUN/against_split_trial01.md
```

The search needs its engine's environment. Step 4 runs in either engine's environment for a run of
either engine, and step 5 in panda: reading a run's record does not need the engine's package.
`--steps` is the number of solutions the engine writes: AIDE's 40 steps are 40 solutions,
ShinkaEvolve's are the declared rule (step 0) and 40 programs after it. The self-test makes no
search: it checks the boundary from the inside and the declared rule's score, and for ShinkaEvolve
it passes the declared rule alone through the engine; only with `--api` does it send a request to
the model (two short ones for AIDE, one for ShinkaEvolve).

For merge the same commands with `--kind merge` and a name such as `merge_trial01`; nothing else
changes. The AIDE search of `split_trial01` took 2 h 46 min for 40 steps, the scoring again and the choice 1 h 55 min, the
test 4 minutes. The ShinkaEvolve search of `split_trial02` took 4 h 5 min for 40 programs, the
scoring again 1 h 21 min, the choice 2 h 53 min and the test 9 minutes: its rules take twice as
long on a brain (33 minutes on 794491, the largest), and in those two runs `choose_and_test.py`
evaluated one solution after another. The AIDE search of `split_trial03` took 1 h 48 min, the
scoring again 6 minutes, the choice 15 minutes and the test 5 minutes, with five solutions at a
time (below). The summary and both figures can be made at any stage after the choice (before the
test they hold two groups of brains). No merge search exists yet; the read-out by the number of
candidates and the figures were tried for merge on the search brains with the declared merge rule
standing in for a chosen rule (2026-11-29), so the code is known to run for that kind.

**Several solutions at a time** (2026-11-30, after the first two runs). `choose_and_test.py` now evaluates
the solutions of a stage `--jobs` at a time, 5 by default: with four brains a solution that is 20
processes, one per core of the allocation the runs are made on (20 cores, 400 GB). Each solution
is evaluated in a process of its own that calls the evaluator as before, so the evaluator, its
limits and what it stores are unchanged, and `--jobs 1` is the earlier way. The limits are per
brain and by the clock: a solution that fails on a brain beside others is evaluated again by
itself once the others have ended, and that result is its result (the summary lists it under
`again_by_itself`, and `results/hidden_use.log` has a line for it when the brains are those that
choose). The number at a time therefore changes how long a stage takes and the seconds a rule is
measured to take, never a score. The test makes one evaluation at a time.

It was rehearsed on the search brains with the record of `split_trial02`, the search brains
standing in for the brains that choose (no hidden brain was opened and nothing was noted as a
use). The ten scores scored again equal the recorded ones; the five finalists are those of the
run's own chain and score the same in both stages; the candidates of program 39 are, element for
element, those that chain kept. No solution had to be evaluated again by itself. Scoring the ten
again took 19 minutes instead of 81, and the five finalists on four brains 10 minutes (about 40
one after another). Beside 19 other processes a rule's slowest brain took 12% to 16% longer
(program 39 on 802449: 512 s against 444 s) and its short brains up to 38% longer (116 s against
84 s on 754613); the longest evaluation used 564 of the 900 s a search brain is allowed. All
processes together peaked at 33 GB (the step's memory, file cache included).

On the brains that choose themselves, which no rehearsal may use, it was first used for
`split_trial03` (2026-11-30): the ten solutions were scored again in 5.6 minutes, the five
finalists ran on the four brains in 15 minutes, none had to be evaluated again by itself, and the
chain after the search took 26 minutes. That rule is a fast one (642 s on 794491 beside the
others). A stage cannot be shorter than its slowest brain, and the rule of `split_trial02` took 33
of its 60 minutes on 794491 alone: by the rehearsal's figures the chain after a search like that
one would take 1 h 10 min to 1 h 20 min (19 minutes, 40 to 50, and 9 for the test) instead of
4 h 23 min, which is not measured. One solution on the four brains peaked at 12 and 19 GB in the
first two runs (Slurm's record of the two chains). Seconds measured several at a time are not
those of the first two runs; `compare_runs.py` says so when two runs differ in the number at a
time.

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
five finalists at the brains that choose. Three runs have done so (`results/hidden_use.log` has
their six lines).

## Results: `split_trial01`, the split trial of 2026-11-29

![Recall and precision of the split rule found by the search beside the declared rule, per brain](figures/split_trial01.png)

The first search, `split_trial01`: 40 steps of AIDE with Claude Opus 5.5 for split, then the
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
  alone it needs a threshold on its cost in place of the cut. The user kept this form on
  2026-11-30; a search for the generation alone is not pursued.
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

## Results: `split_trial02`, the ShinkaEvolve trial of 2026-11-29 and 30

![Recall and precision of the split rule found by the ShinkaEvolve search beside the declared rule, per brain](figures/split_trial02.png)

The second search, `split_trial02`: 40 programs of ShinkaEvolve with Claude Opus 5.5 for split,
begun from the declared rule, then the choice and the test (both at the user's word). **With the
declared rule's number of candidates, the rule it found reaches 95.6% of the capsule's splits on
the test brain against 84.6%, and 93.7% against 85.8% on the four brains the search never saw.
For the declared rule's recall it needs 35% of that number on the test brain and 53% to 59% on
the others.** It is one run of this engine. The rule generates about twelve times the candidates
it may keep and is judged by the first of them, so most of what the search worked on is the order
of a list ("What the trials do not show"). How it stands beside the rule of `split_trial01`
is in "The runs side by side". Numbers: `results/runs/split_trial02/summary.md` and
`summary.json`.

| Recall, mean of the brains | search brains (4) | brains that choose (4) | test brain 794495 |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| the declared family in order of the gap | 0.7899 | 0.8331 | 0.7945 |
| the same pairs in random order | 0.4771 | 0.5366 | 0.4814 |
| chosen rule | 0.9323 | 0.9368 | 0.9563 |
| chosen minus declared | +0.0875 (+0.0741 to +0.1049) | +0.0792 (+0.0696 to +0.0893) | +0.1103 (+0.0931 to +0.1265) |

The interval is that of `split_trial01`: the ground-truth neurons of each brain resampled 2,000
times (64, 44 and 22 neurons); the brains are not resampled.

| Brain | role | capsule splits | candidates kept (N) | the chosen rule generates | recall, declared | recall, chosen | precision, declared | precision, chosen |
|---|---|---|---|---|---|---|---|---|
| 754610 | search | 3,091 | 401,056 | 4,397,355 | 0.8732 | 0.9437 | 0.7022 | 0.6230 |
| 754612 | search | 2,754 | 134,265 | 1,498,713 | 0.8224 | 0.9016 | 0.5747 | 0.6263 |
| 754613 | search | 1,955 | 107,076 | 1,117,815 | 0.8895 | 0.9417 | 0.6177 | 0.6498 |
| 802449 | search | 18,678 | 479,867 | 6,103,073 | 0.7942 | 0.9422 | 0.5219 | 0.5885 |
| 789202 | choice | 10,075 | 29,743 | 283,375 | 0.7515 | 0.9074 | 0.7362 | 0.8270 |
| 794491 | choice | 3,848 | 1,343,936 | 16,635,894 | 0.9176 | 0.9550 | 0.5854 | 0.6025 |
| 794493 | choice | 4,008 | 510,914 | 5,721,919 | 0.9281 | 0.9618 | 0.5724 | 0.6014 |
| 841260 | choice | 6,406 | 571,197 | 6,337,962 | 0.8333 | 0.9230 | 0.5822 | 0.6220 |
| 794495 | test | 7,736 | 302,077 | 3,473,827 | 0.8460 | 0.9563 | 0.5669 | 0.6024 |

On the nine brains together the chosen rule reaches 54,822 of the capsule's 58,551 splits, the
rule of `split_trial01` 54,048 and the declared rule 48,242.

**What is kept and what the rule generates.** The evaluator keeps the first N candidates of a
brain, as before. This rule generates far more than that: 9.5 to 12.7 times N on a brain,
45,569,933 candidates on the nine brains for the 3,880,131 that are kept (the rule of
`split_trial01`: 3.3 to 4.2 times N). The length of its list again follows from constants that
no score ever saw, the 4, 8 or 12 partners a tip keeps from each of its sources. Everything it
generates reaches 0.983 to 0.996 of a brain's splits, at a precision of 0.10 to 0.14 (the figure's
third bar); the first N reach 0.902 to 0.962. On every brain 3 to 9 points of recall therefore lie
in candidates the rule has generated and placed after N. Precision with N kept is higher than the
declared rule's on eight brains (by 1.7 to 9.1 points) and lower on 754610 (0.623 against 0.702).

### The rule

`results/runs/split_trial02/chosen_rule.py`: 597 lines of numpy and scipy, with no constant of a
brain and nothing read but the graph. It builds one pool of candidates, orders it twice and merges
the two orders.

1. **A direction for every tip.** From each fragment tip the rule walks back along the fragment
   through nodes of degree two, up to 25 nodes. The tip minus the node ten steps back is its short
   direction, the tip minus the last node of the walk its long one; partners nearby are judged by
   the short direction, everything farther by the mean of the two. A tip whose walk has fewer than
   five steps takes its direction from the centre of its fragment's nodes within 40 um.
2. **Where it looks.** Four sources fill one pool. Nodes of other segments within 80 um of the
   tip, as the declared rule. Balls ahead of the tip along its direction, centred 100, 200 and
   340 um ahead with radii of 70, 90 and 130 um, of which the nodes within 41, 32 and 26 degrees
   of the direction count: a cone that reaches 470 um. For a tip whose short and long directions
   differ by more than about 15 degrees, the two farther balls again along the continued bend.
   And other tips: the 160 nearest within 650 um, and the 96 nearest to the point 300 um ahead.
3. **Two costs for every pair.** *Chance*: the logarithm of the number of unrelated segments
   expected to lie that close and that well in line, which is the number of other segments within
   80 um of the tip (for a cone, mixed with the number inside the cone's ball), times the cube of
   the gap, times the share of all directions that are as near to the tip's; a pair of two tips
   counts the other tips nearby in place of the segments, and the partner's angle as well.
   *Distance*: the gap times one plus the misalignment, with
   gaps over 120 um counted less than in proportion (to the power 0.8, in cones 0.7), and for two
   tips the misalignment of both. A tip keeps its cheapest node of each segment.
4. **Two orders and their fusion.** In the distance order a tip's partners are put in tiers: its
   best before its second, a pair proposed from both sides one tier earlier, further partners of
   a tip that already has a close partner on both sides one tier later, and a pair closer than
   6 um in the first tier; a tier weighs as much as 120 um of cost. In the chance order the cost
   rises with the logarithm of a partner's place in its tip's list and falls for a pair proposed
   from both sides. Each order holds a pair of segments once. The rule's final order is a power
   mean of a pair's two places, `(a^-1.5 + b^-1.5)^(-1/1.5)`: a pair that is early in one order
   is early in the result, and earlier still when both orders agree.

### Where the gain is, and what it costs

Errors left without a candidate, declared rule → chosen rule, of all errors of the class:

| Class of split | search brains | brains that choose | test brain |
|---|---|---|---|
| edges between two fragments | 35 → 91 of 6,899 | 55 → 83 of 6,359 | 8 → 23 of 1,321 |
| unlabeled stretches up to 50 um | 74 → 141 of 10,460 | 84 → 111 of 10,392 | 42 → 48 of 4,182 |
| unlabeled stretches 50-100 um | 299 → 125 of 3,430 | 261 → 112 of 2,717 | 60 → 28 of 853 |
| unlabeled stretches 100-200 um | 2,273 → 312 of 3,104 | 1,698 → 345 of 2,524 | 521 → 45 of 749 |
| unlabeled stretches over 200 um | 2,260 → 970 of 2,585 | 2,079 → 1,101 of 2,345 | 560 → 194 of 631 |

* **The gain is again the long stretches.** Of the stretches of 100 to 200 um the declared rule
  leaves 70% without a candidate and the chosen rule 11% (702 of 6,377 on the nine brains); of
  the longer ones 88% and 41% (2,265 of 5,561).
* **It pays with more near errors.** Edges and stretches up to 50 um without a candidate go from
  298 to 497 of 39,613 on the nine brains (0.8% to 1.3%; 411 under the rule of `split_trial01`).
* **A third of the candidates are new.** Of the chosen rule's kept candidates 66.7% (search
  brains), 65.9% (brains that choose) and 63.8% (test brain) are also kept by the declared rule.
* **The new candidates are far apart, less so than those of `split_trial01`.** The median
  distance between the two nodes of a kept candidate is 41 to 46 um, one candidate in ten is more
  than 166 to 186 um apart and one in a hundred more than 336 to 344 um (561 to 588 um under the
  rule of `split_trial01`).
* **It takes eight times as long as the declared rule.** 14 to 2,005 s per brain against 2 to
  238 s, and twice as long as the rule of `split_trial01`; the largest brain, 794491, takes 33 of
  the 60 minutes the evaluator allows a brain.

### With fewer or more candidates

![Mean recall of each group of brains by the share of the declared rule's number of candidates that is kept](figures/split_trial02_budget.png)

Read from the stored outputs as for `split_trial01`, whose table has the rows of the declared
rule and of its family.

| Mean recall of the brains, keeping a share of N | 25% | 50% | 75% | N | 150% | 200% | whole output (its size) |
|---|---|---|---|---|---|---|---|
| search brains, chosen rule | 0.6045 | 0.8327 | 0.9015 | 0.9323 | 0.9566 | 0.9675 | 0.9911 (11.3 N) |
| brains that choose, chosen rule | 0.6533 | 0.8270 | 0.9047 | 0.9368 | 0.9602 | 0.9704 | 0.9932 (11.1 N) |
| test brain, chosen rule | 0.7544 | 0.9064 | 0.9400 | 0.9563 | 0.9699 | 0.9762 | 0.9942 (11.5 N) |

* **The same recall with 53% to 59% of the candidates, 35% on the test brain.** The chosen rule's
  mean recall reaches the declared rule's with 53% of N on the search brains (595 thousand of 1.12
  million candidates), 59% on the brains that choose (1.45 of 2.46 million) and 35% on the test
  brain (106 of 302 thousand). Per brain: 754610 54%, 754612 56%, 754613 70%, 802449 30%, 789202
  64%, 794491 51%, 794493 57%, 841260 48%, 794495 35%.
* **Ahead from 6% to 15% of N upward.** The declared rule, the gap alone, is ahead with very few
  candidates: up to 8% of N on the search brains (by at most 2.9 points), 14% on the brains that
  choose (0.4) and 5% on the test brain (1.0). The chosen rule's lead is largest at 57%, 75% and
  47% of N (13.4, 9.7 and 17.8 points).
* **More candidates help slowly.** Twice N reaches 0.968 to 0.976, and the whole list of eleven
  to twelve times N 0.991 to 0.994.

The two limits stated for `split_trial01` hold here as well: the search was scored at N only, and
on the brains outside the search the curve is a description, not something to decide from.

### How the search went

Forty programs in 4 h 5 min, none of which failed; every proposal applied at its first attempt,
so the search made one request per program. The archive began with the declared rule on both
islands (0.8448). Eleven programs were rewrites, 27 patches and two crossovers, and 13 set a new
best (six rewrites, seven patches). The best score was 0.9214 after ten programs, 0.9246 after
twenty, 0.9315 after thirty and 0.9324 at program 38 (`results/runs/split_trial02.log`, one line
per program at its end):

* **The first program did most of it.** Program 1, a rewrite of the declared rule, has a
  direction per tip, a cost of gap and alignment, and pairs of tips that point at each other up
  to 300 um apart: 0.8448 to 0.9171 (the best first draft of `split_trial01` had 0.913).
* **The two islands grew two orders.** The first island kept that cost and added the tiers, the
  cones ahead of a tip and a weaker penalty for long gaps (0.9246 at program 20). The second
  island began at program 7 with another rewrite of the declared rule, which orders candidates
  by how many unrelated segments would match as well by chance (0.9095, then 0.9214 at program
  9).
* **Their fusion was the one large step after the first.** The migration after program 20 moved
  program 19 of the first island to the second. Program 26, a rewrite on the second island that
  was shown it, ranks one pool of candidates with both orders and merges the two ranks: 0.9246
  to 0.9315. Its own description gives the reason: the distance order was better on 754610,
  754612 and 754613, the chance order on 802449, by about 1.3 points.
* **The last fourteen programs brought 0.001.** Deeper cones, wider lists per tip, a third order
  and the density inside a cone's ball were tried. Program 38, the fusion with a stronger reward
  for agreement, reached 0.9324, and program 39, which was chosen, 0.9323.

Nine programs scored exactly as an earlier one (5, 15, 21, 23, 25, 27, 28, 30 and 35, four of
them as program 20). They carried an earlier program's design over to another parent or added
farther cones, and what they added did not change what the first N candidates reach. The
engine's check for near-copies was off, and nothing else keeps a program from repeating a score.

What the model was shown of the brains is the evaluator's report alone (recall per brain, the
misses by class, the seconds), as in `split_trial01`. With this engine a program cannot print
anything of its own, so an analysis of the search brains' truth tables, which the task of
`split_trial01` allowed and no solution made, is not possible here. The summaries of the whole
run were written after programs 10, 20, 30 and 40 and once more at the end, and several programs
name the recommendation they follow (16, 19, 26, 32, 33 and 38).

`choose_and_test.py` scored the ten best recorded programs again; all ten scores equal the
recorded ones, which with this engine are the evaluator's own numbers. The five best went to the
brains that choose: 0.93676, 0.93683, 0.93604, 0.93623 and 0.93600 (programs 38, 39, 26, 28 and
32). All five are the fusion and lie 0.0008 apart; program 39 is ahead of program 38, the best on
the search brains, by 0.00007, about one split among 24,337. As in `split_trial01` the choice
among the finalists decided nothing, and here it took 2 h 53 min.

The search made 91 requests to Claude Opus 5.5: 40 proposals (0.90 M input and 0.30 M output
tokens, 0.12 M of them reasoning; 9.61 USD in the engine's accounting) and 51 for the five
summaries (3.20 USD), 12.82 USD in all (the rehearsal before it 0.87 USD, the summaries of the
first self-test 0.10 USD). About 194 of the 245 minutes were evaluations, four brains side by
side: 65 s for the first program, five to eight minutes from program 20 on.

## Results: `split_trial03`, the AIDE trial of 2026-11-30 with the extended report

![Recall and precision of the split rule found by the second AIDE search beside the declared rule, per brain](figures/split_trial03.png)

The third search, `split_trial03`: 40 solutions of AIDE with Claude Opus 5.5 for split, with the
settings of `split_trial01`, then the choice and the test (at the user's word for all three,
given before the search). What differs from `split_trial01` is what the search is told: the
evaluator's report with its two further lines and the section of the task text that explains them
("What a search is told after an evaluation"). **With the declared rule's number of candidates,
the rule it found reaches 94.5% of the capsule's splits on the test brain against 84.6%, and
93.1% against 85.8% on the four brains the search never saw. That is the rule of `split_trial01`
to within 0.14 points on every group of brains, and each interval of the difference includes
zero.** What changed is how the search went: one of its 40 solutions repeats an earlier score,
against nine. Numbers: `results/runs/split_trial03/summary.md` and `summary.json`, and beside the
earlier runs `against_split_trial01.md` and `against_split_trial02.md` in the same folder.

| Recall, mean of the brains | search brains (4) | brains that choose (4) | test brain 794495 |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| the declared family in order of the gap | 0.7899 | 0.8331 | 0.7945 |
| the same pairs in random order | 0.4771 | 0.5366 | 0.4814 |
| chosen rule | 0.9292 | 0.9305 | 0.9448 |
| chosen minus declared | +0.0843 (+0.0734 to +0.0999) | +0.0729 (+0.0636 to +0.0829) | +0.0988 (+0.0836 to +0.1134) |
| chosen minus the rule of `split_trial01` | +0.0006 (-0.0050 to +0.0061) | +0.0014 (-0.0020 to +0.0047) | +0.0006 (-0.0044 to +0.0054) |

The intervals are those of the other runs: the ground-truth neurons of each brain resampled 2,000
times (64, 44 and 22 neurons); the brains are not resampled.

| Brain | role | capsule splits | candidates kept (N) | the chosen rule generates | recall, declared | recall, chosen | precision, declared | precision, chosen |
|---|---|---|---|---|---|---|---|---|
| 754610 | search | 3,091 | 401,056 | 1,829,836 | 0.8732 | 0.9401 | 0.7022 | 0.6627 |
| 754612 | search | 2,754 | 134,265 | 583,019 | 0.8224 | 0.9009 | 0.5747 | 0.6343 |
| 754613 | search | 1,955 | 107,076 | 372,872 | 0.8895 | 0.9468 | 0.6177 | 0.6670 |
| 802449 | search | 18,678 | 479,867 | 3,320,245 | 0.7942 | 0.9288 | 0.5219 | 0.6096 |
| 789202 | choice | 10,075 | 29,743 | 77,042 | 0.7515 | 0.8909 | 0.7362 | 0.8307 |
| 794491 | choice | 3,848 | 1,343,936 | 12,771,435 | 0.9176 | 0.9548 | 0.5854 | 0.6206 |
| 794493 | choice | 4,008 | 510,914 | 3,263,270 | 0.9281 | 0.9581 | 0.5724 | 0.6155 |
| 841260 | choice | 6,406 | 571,197 | 2,454,245 | 0.8333 | 0.9184 | 0.5822 | 0.6055 |
| 794495 | test | 7,736 | 302,077 | 1,653,731 | 0.8460 | 0.9448 | 0.5669 | 0.6225 |

On the nine brains together the chosen rule reaches 54,269 of the capsule's 58,551 splits, the
rule of `split_trial01` 54,048, that of `split_trial02` 54,822 and the declared rule 48,242. Its
precision with N kept is higher than the declared rule's on eight brains (by 2.3 to 9.5 points)
and lower on 754610 (0.663 against 0.702), and 70% to 72% of the candidates it keeps are also the
declared rule's. It generates 2.6 to 9.5 times N on a brain (26.3 M candidates on the nine brains
for the 3.88 M that are kept), all of which reach 0.9625, 0.9651 and 0.9712 (search brains, brains
that choose, test brain), and it has the declared rule's mean recall with 57%, 61% and 43% of N.

### The rule

`results/runs/split_trial03/chosen_rule.py`, 190 lines. Each fragment tip gets a direction from up
to 16 nodes back along its fragment, and a tip whose walk meets a branch point within 8 nodes
counts as the end of a side twig. Partners come from two sources: the four nearest other segments
within 80 um of the tip, and other tips up to 550 um away, kept when the two tips lie ahead of
each other (within 250 um with a cosine above 0.5 on both sides or a gap under 80 um, beyond that
with both cosines above 0.85). A partner's cost is the gap times 1 + half its misalignment, on
both sides for a pair of tips, discounted by up to 85% when the two tips face each other, and
times 1.5 for a twig's tip. Each tip's partners are ranked by cost, and the list is ordered by
cost × (1 + 1.8 × rank) + 10 × rank; pairs closer than 5 um come first in order of their gap, and
the other partners of a tip that touches a segment that closely are set back by a factor of 1.6.
It is the family of `split_trial01` (a direction per tip, a gap weighted by alignment, a penalty
by a partner's rank) with tip-to-tip pairs in place of a cone of balls, and it takes less time:
28 to 140 s on a search brain against 45 to 209 s, though measured beside four other solutions
where the earlier rule ran alone, and 57 s on the test brain against 109 s.

### What it leaves, and where that stands in its list

On the search brains the report of the chosen solution reads, for the errors without a candidate
among the first N (in brackets: in the list after N / not in the list): edges between two
fragments 62 of 6,899 (55 / 7); unlabeled stretches up to 50 um 92 of 10,460 (80 / 12); 50 to
100 um 176 of 3,430 (146 / 30); 100 to 200 um 479 of 3,104 (251 / 228); over 200 um 1,082 of
2,585 (441 / 641). So 973 of the 1,891 errors it misses there stand in its list after N and 918
are not in it; on the nine brains 2,133 of 4,282 and 2,149. The rule of `split_trial01` misses
more with N kept (4,503) and has more of them further down its list (2,896, with 1,607 not in
it): this search ordered a shorter reach better. Its recall along the list on the search brains:
0.5930, 0.8142, 0.9292, 0.9562 and 0.9623 with 0.25, 0.5, 1, 2 and 4 N.

### How the search went

Forty solutions in 1 h 48 min, none of which failed (`results/runs/split_trial03.log`). The five
drafts scored 0.875, 0.869, 0.891, 0.890 and 0.892, lower than those of `split_trial01` (three at
0.913), and the best score was 0.8985 after ten solutions, 0.9194 after twenty, 0.9289 after
thirty and 0.9292 at solution 39; 18 solutions set a new best. Each solution's report says what
its list holds, so the course can be read from the outputs the journal keeps:

* **Solutions 6 to 15 changed the order of one list.** The errors that no candidate of the list
  reaches stayed at 1,213 to 1,241 while those reached after N fell from 1,700 to 995
  (0.896 to 0.918). The plan of solution 6 names the lever: "Most remaining misses are already
  in the list but ranked after the first N, so ordering is the lever."
* **Solutions 16 and 17 lengthened the list**, tip-to-tip pairs to 400 and then 550 um, and say
  why in the report's terms: "the largest class that no pair in the list reaches (947 errors)",
  then "The last widening, from 300 to 400 um, cut that count from 947 to 767". The errors not in
  the list fell to 918 in all, the whole list rose from 0.952 to 0.9625.
* **From solution 18 on the list stayed as it was** and its order was worked on: the errors after
  N fell from 1,231 to 973 (0.9194 to 0.9292). One solution, 32, reached farther instead, with
  probes along a tip's direction for pieces that are met at an inner node and not at a tip: 570
  errors not in its list and 0.9757 for the whole of it, but 0.9187 with N kept, a point below
  the best. AIDE goes on from its best solution, so nothing was built on it.

One solution scored exactly as an earlier one (18 as 17), against nine in `split_trial01`. Of the
40 plans, 14 speak of the order of the list or of what stands after N, against one plan of
`split_trial01` (a reading by a list of phrases; two plans in each run ask for more reach). The
review of the last best solution states both halves: about 970 errors with the right pair further
down the list, and about 640 stretches over 200 um not in the list at all. No solution printed an
analysis of the truth tables, as in `split_trial01`.

`choose_and_test.py` scored the ten best recorded solutions again, five at a time, and all ten
scores equal the recorded ones. The five best went to the brains that choose: 0.93054, 0.93023,
0.92954, 0.92988 and 0.92946 (solutions 39, 38, 28, 36 and 37), 0.0011 apart; solution 39, also
the best on the search brains, was chosen and run once on 794495.

The search made 80 requests to Claude Opus 5.5: 1.40 M input and 0.22 M output tokens, about
10.0 USD at the rates of the other runs' figures (`split_trial01`: 1.24 M and 0.23 M, 9.6 USD).
The reviews are longer, 1,092 to 1,696 characters against 790 to 1,306, and the memory every
later request holds had 87,500 characters at the end against 74,300. A step's evaluation took
80 to 166 s. The scoring again, the choice and the test took 26 minutes after the search.

### What the trial does not show

* **Whether the report helps.** `split_trial03` and `split_trial01` are one run each. Their rules
  score alike on every group of brains, and this run's drafts began lower, so neither an effect of
  the report on the score nor its absence can be read from them. What the records show is the way
  of the search: its plans name the order from the sixth solution, where `split_trial01` reached
  that at step 29, and one solution in 40 repeats a score.
* **A rule with more reach and its order kept.** The search saw the 918 errors missing from its
  list and tried once to reach them; the attempt lost a point at N and was dropped. Whether a
  farther reach can be had without that loss was not found in 40 steps.
* The rest as for `split_trial01`: one model, reaching is not repairing, no search for another
  number of candidates, merge not searched.

## The runs side by side

`compare_runs.py <run> <run>` sets two runs side by side, counted from the stored outputs of
their chosen rules; no rule is run for it. Its outputs are kept in the later run's folder:
`results/runs/split_trial02/against_split_trial01.md`, and `against_split_trial01.md` and
`against_split_trial02.md` of `results/runs/split_trial03/`.

| Recall with N candidates, mean of the brains | search brains | brains that choose | test brain |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| `split_trial01` (AIDE, solution 40 of 40) | 0.9286 | 0.9292 | 0.9442 |
| `split_trial02` (ShinkaEvolve, program 39 of 40) | 0.9323 | 0.9368 | 0.9563 |
| `split_trial03` (AIDE with the extended report, solution 39 of 40) | 0.9292 | 0.9305 | 0.9448 |
| `split_trial02` minus `split_trial01` | +0.0037 (-0.0020 to +0.0096) | +0.0077 (+0.0047 to +0.0107) | +0.0122 (+0.0061 to +0.0177) |
| `split_trial03` minus `split_trial01` | +0.0006 (-0.0050 to +0.0061) | +0.0014 (-0.0020 to +0.0047) | +0.0006 (-0.0044 to +0.0054) |
| `split_trial03` minus `split_trial02` | -0.0031 (-0.0065 to +0.0003) | -0.0063 (-0.0083 to -0.0044) | -0.0115 (-0.0163 to -0.0064) |

The interval is over resampled ground-truth neurons, with the draws that give each run's
difference to the declared rule as its summary has it. The rules of the two AIDE runs are alike
on every group of brains, and the rule of the ShinkaEvolve run is ahead of both on the brains
outside the search.

**`split_trial02` beside `split_trial01`.**

| Brain | role | `split_trial01` | `split_trial02` | difference | whole output, `split_trial01` (times N) | whole output, `split_trial02` (times N) | seconds, `split_trial01` | seconds, `split_trial02` |
|---|---|---|---|---|---|---|---|---|
| 754610 | search | 0.9440 | 0.9437 | -0.0003 | 0.9754 (3.81) | 0.9909 (10.96) | 188 | 405 |
| 754612 | search | 0.9060 | 0.9016 | -0.0044 | 0.9568 (4.00) | 0.9826 (11.16) | 50 | 100 |
| 754613 | search | 0.9478 | 0.9417 | -0.0061 | 0.9852 (3.86) | 0.9964 (10.44) | 45 | 84 |
| 802449 | search | 0.9166 | 0.9422 | +0.0255 | 0.9769 (4.16) | 0.9944 (12.72) | 209 | 444 |
| 789202 | choice | 0.8969 | 0.9074 | +0.0105 | 0.9516 (3.90) | 0.9924 (9.53) | 9 | 14 |
| 794491 | choice | 0.9511 | 0.9550 | +0.0039 | 0.9844 (3.55) | 0.9938 (12.38) | 937 | 2,005 |
| 794493 | choice | 0.9631 | 0.9618 | -0.0012 | 0.9865 (3.34) | 0.9945 (11.20) | 224 | 491 |
| 841260 | choice | 0.9056 | 0.9230 | +0.0175 | 0.9721 (3.87) | 0.9922 (11.10) | 279 | 608 |
| 794495 | test | 0.9442 | 0.9563 | +0.0122 | 0.9780 (3.78) | 0.9942 (11.50) | 109 | 232 |

* **Ahead on the brains neither search saw.** The rule of `split_trial02` reaches 0.8 points
  more on the brains that choose and 1.2 more on the test brain, and both intervals lie above
  zero. On the search brains the difference is 0.4 points with an interval that includes zero.
* **The difference is four brains.** 802449, 841260, 794495 and 789202 gain 1.1 to 2.6 points;
  the other five lie between -0.6 and +0.4. In splits reached: 789 more on those four, 15 fewer
  on the other five. The four are the brains whose segmentation is the denoised `segment_09`
  model (`configs/segmentation_paths.json`), and the search saw one of them, 802449. Why the two
  rules differ on these brains was not looked into.
* **A longer list, and more of what is missed is a matter of order.** With N kept the two rules
  leave 4,503 (`split_trial01`) and 3,729 (`split_trial02`) of the 58,551 splits without a
  candidate. Their whole outputs leave 1,607 and 405. So 2,896 and 3,324 splits have a candidate
  that the rule places after N: 64% and 89% of what each misses. Of the 405 that the rule of
  `split_trial02` never generates, 326 are stretches over 200 um.
* **The two lists share three quarters and add little to each other.** 73% to 88% of a brain's N
  candidates are kept by both rules. The two kept lists together are 1.24 to 1.26 N candidates
  and reach 0.950, 0.949 and 0.965 (search brains, brains that choose, test brain); the rule of
  `split_trial02` alone with as many candidates reaches 0.944, 0.948 and 0.964. On the brains
  outside the search a second rule's list is worth about as much as the same number of further
  candidates of the first.
* **Lower precision.** At the same N the rule of `split_trial02` has the lower precision on every
  brain (by 1.7 to 10.2 points): of its kept candidates the capsule can judge 78,432 on the nine
  brains, of which 49,725 are at a split; for the rule of `split_trial01` 71,834 and 48,570, for
  the declared rule 72,888 and 42,669.
* **Twice the computing.** 14 to 2,005 s a brain against 9 to 937 s.

**`split_trial03` beside the two.**

| Brain | role | `split_trial01` | `split_trial02` | `split_trial03` | whole output, `split_trial03` (times N) | seconds, `split_trial03` |
|---|---|---|---|---|---|---|
| 754610 | search | 0.9440 | 0.9437 | 0.9401 | 0.9628 (4.56) | 117 |
| 754612 | search | 0.9060 | 0.9016 | 0.9009 | 0.9434 (4.34) | 34 |
| 754613 | search | 0.9478 | 0.9417 | 0.9468 | 0.9760 (3.48) | 28 |
| 802449 | search | 0.9166 | 0.9422 | 0.9288 | 0.9679 (6.92) | 140 |
| 789202 | choice | 0.8969 | 0.9074 | 0.8909 | 0.9383 (2.59) | 5 |
| 794491 | choice | 0.9511 | 0.9550 | 0.9548 | 0.9782 (9.50) | 642 |
| 794493 | choice | 0.9631 | 0.9618 | 0.9581 | 0.9765 (6.39) | 168 |
| 841260 | choice | 0.9056 | 0.9230 | 0.9184 | 0.9675 (4.30) | 171 |
| 794495 | test | 0.9442 | 0.9563 | 0.9448 | 0.9712 (5.47) | 57 |

* **As the first AIDE run, brain by brain differently.** The means differ from those of
  `split_trial01` by 0.06 to 0.14 points with every interval across zero; single brains differ by
  -0.6 to +1.3 points, 802449 and 841260 gaining most (1.2 and 1.3) and 789202, 754612 and 794493
  losing half a point each.
* **Behind the rule of `split_trial02` outside the search**, by 0.6 points on the brains that
  choose and 1.2 on the test brain, both intervals below zero, as the rule of `split_trial01` is
  (0.8 and 1.2); on the search brains by 0.3 with an interval that reaches zero.
* **A shorter reach, better ordered.** With N kept it leaves 4,282 of the 58,551 splits without a
  candidate, between the 4,503 of `split_trial01` and the 3,729 of `split_trial02`; its whole
  output leaves 2,149 (1,607 and 405). Half of what it misses stands in its list after N, against
  64% and 89%.
* **Nearer to the list of `split_trial02` than the first AIDE rule is.** 80% to 82% of a group's
  N candidates are kept by both rules (75% to 76% with `split_trial01`). The two kept lists
  together are 1.18 to 1.20 N and reach 0.943, 0.945 and 0.961; the rule of `split_trial02` alone
  with as many candidates reaches 0.942, 0.946 and 0.962, so again a second rule's list adds no
  more than further candidates of the first.
* **Less computing.** 5 to 642 s a brain, measured beside four other solutions, against 9 to 937 s
  and 14 to 2,005 s measured alone; on the test brain, where every run makes one evaluation at a
  time, 57 s against 109 and 232.

![The split searches step by step](figures/split_search_progress.png)

**The searches step by step** (`plot_trial.py --progress split_trial01 split_trial02 split_trial03`,
from each engine's own record of its search). A dot is a solution at the score the search was
given for it, the mean recall of the search brains with N candidates kept, and a line is the best
so far. After ten solutions `split_trial01` had 0.9152, `split_trial02` 0.9214 and `split_trial03`
0.8985, against the declared rule's 0.8448. The thirty that followed added 1.35, 1.10 and 3.07
points, 0.69 of ShinkaEvolve's in one step (program 26), and the last ten 0.1 point or less in
every run. A ring is a solution that scored exactly as an earlier one: nine, nine and one. These
are the searches' own scores, which only rise along a line. The middle and right panels are the
test brain on the same scale. A run has one solution there, its chosen one, because the test brain
is used once per run, so each of the two holds a star a run and no line. In the middle the first N
of a list are kept, as at the left: 0.9442, 0.9563 and 0.9448 against the declared rule's 0.8460.
At the right everything a rule generates is kept: 0.9780, 0.9942 and 0.9712, from lists 3.8, 11.5
and 5.5 times N long; the declared rule generates N, so its line stays where it is. A longer list
always reaches more, and no search was scored on it. How the solutions before the chosen one do on
a brain outside the search is not known; it would take running each of them there.

**What the comparison cannot say.** One run was made with each setting: AIDE, ShinkaEvolve, and
AIDE with the extended report. The first two differ in more than the engine: where the search
starts (the declared rule as the first program, or as an example in the task text), the requests
(91 against 80), their cost (12.8 against 9.6 USD) and the time (4 h 5 min against 2 h 46 min).
The two AIDE runs differ in the report and ended 0.06 to 0.14 points apart, which is either a
small spread between runs of this engine or two larger things that cancel; one pair cannot tell,
and no setting has two runs. So the difference to the rule of ShinkaEvolve cannot be given to the
engine, nor the likeness of the two AIDE rules to the report. 794495 has now been the test brain
of three runs. Setting the runs side by side on it describes them; choosing between runs by it
would make it a brain that chooses.

## What the trials do not show

What is listed for `split_trial01` holds for all three: one run of each setting, reaching is not
repairing, no search for another number of candidates, merge not searched. `split_trial03` adds
what its own section lists. `split_trial02` adds:

* **The search has become a search for an order.** Its rule generates twelve times N, and nine of
  ten splits it misses with N kept have a candidate further down its list (3,324 of 3,729 on the
  nine brains; 2,615 of them are stretches over 100 um). After program 26 the one further gain
  was a change of the order, the exponent of the fusion; deeper cones and wider lists did not
  raise the best score. The rule orders by the graph's geometry alone, without labels or images,
  which is the kind of work the policies of the evolution runs do with both. The user kept the
  form of the task (a ranked list cut at N) on 2026-11-30. Since that day the evaluator's report
  tells a search which of its misses are a matter of order (section "What a search is told after
  an evaluation"); this trial was made before that.
* **Nothing about the engine's parts.** Islands, migration, the three kinds of change and the
  summaries were used with one setting each. That the largest step after the first joined the
  two islands' orders through a migrated program is one observation, not a measurement of what
  migration is worth.
* **How much depends on which brains the search sees.** The gain over `split_trial01` lies on
  the brains of one segmentation model, of which the search had one. The score is the mean of
  the brains, so that brain weighs a quarter; no search with other weights or other brains was
  run.
