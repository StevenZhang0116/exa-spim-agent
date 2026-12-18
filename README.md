# exa-spim-agent

Agentic discovery-to-evolution workflow for ExaSPIM neuron proofreading. Starting
from labeled skeleton caches, the repository

1. turns AutoDiscovery experiment exports into reproduced, audited discovery reports,
2. compiles the surviving findings into frozen split- and merge-error detectors, and
3. evolves a scorer on fixed candidate pools behind a development-validation
   promotion gate. Raw mode withholds detector scores and discovered features.

![Discovery-to-evolution workflow](end_to_end_workflow_diagram.png)

## Workflow at a glance

| Stage | Driver | Consumes | Produces |
|---|---|---|---|
| 1. Discover | `agentic/run_discovery_workflow.py`, `agentic/run_consolidation_workflow.py` | one AutoDiscovery run export `autodiscovery/<RUN>.json` plus the origin `_add.pkl` cache | `autodiscovery/<RUN>.summary.md` with per-hypothesis verdicts, `<RUN>.json.predictive.verdicts.json`, re-runnable hypothesis scripts, a split feature-applicability manifest |
| 2. Build | `agentic/run_detector_build_workflow.py`, `agentic/detector_build/` | the finished report and its scripts, the declared candidate rule (`proofreader_evolve/candidate_pools.json`, `candidate_rules.py`) | `autodiscovery-application/<RUN>/`: frozen candidate policy, feature inventory, model configuration and detector script; after a compute-node run, out-of-fold scores, a fitted model and its provenance |
| 3. Evolve | `proofreader_evolve/` | one frozen merge-junction detector, one frozen split-site detector, labeled caches for every brain | `proofreader_evolve/runs/precision_*/best_scorer.py` with ledger, traces and `report.html` |

Three rules hold in every stage:

- **GT-blind predictors.** Ground truth supplies labels, audits and evaluation; it
  never enters a feature, a candidate rule or a scorer.
- **Driver-owned compute.** Agents read artifacts on disk and write judgments,
  code or prose; the drivers run every long computation and check what the
  agents produced.
- **Hash-bound handoffs.** Each stage consumes the previous stage's outputs by
  exact path and SHA-256; stale or mismatched inputs fail instead of being
  substituted silently.

## Quick start

Brain **794495 has no role inside an evolution run**: exclude it from training,
selection/OOF, tuning and development validation / promotion. Since 2026-11-14 it is
used only for post-analysis, where the final policy of a finished run is applied to it
once ([record](proofreader_evolve/evaluation/README.md)). The CLI still has legacy
defaults that do not enforce this; pass the explicit
[current split](docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run).
Historical uses of 794495 remain part of the project's provenance.

Every command runs in the `panda` conda environment; steps that load a dataset
cache need a compute node with more than 20 GB of RAM, and agent steps need
`ANTHROPIC_API_KEY` (see [docs/prerequisites.md](docs/prerequisites.md)).

```bash
conda activate panda

# Stage 1: validate one AutoDiscovery run (optional transfer test on another brain)
python agentic/run_discovery_workflow.py autodiscovery/<RUN>.json \
    --pkl cache/dataset_cache_<brain>_mcl<N>_add.pkl --direction predictive \
    --extra-pkl cache/dataset_cache_<other-brain>_mcl<N>_add.pkl \
    --companion markdowns/rerank_companion_<brain>_<kind>.npz

# Stage 2: compile the report into a frozen detector, then run it on a compute node
python agentic/run_detector_build_workflow.py autodiscovery/<RUN>.json
python autodiscovery-application/<RUN>/merge_junction_detector.py cache/dataset_cache_<brain>_mcl<N>_add.pkl

# Stage 3: current raw run, five generations (see Stage 3 for the Slurm launcher)
python -m proofreader_evolve.cli.run_evolution \
    --detector-prior raw \
    --train-brains 802449,747807,750318,754610,754612,754613 \
    --selection-brains all --selection-holdout-brains all \
    --validation-brains 789202,794493,794491,751473,841260 \
    --generations 5 --objective average_precision --precision-margin 0.002 \
    --selection-noise-gate \
    --aggregation positive-weighted --min-positives 10 \
    --classifier-memory-mb 98304 --classifier-time-budget 3600 --policy-time-budget 2400 \
    --classifier-threads 32 --classifier-search-seconds 7200 \
    --descriptor-workers auto --reviser-max-turns 80
```

`--objective average_precision --precision-margin 0.002 --selection-noise-gate` with the default
`--promotion-gate rule` is the documented configuration since 2026-11-12: a candidate is promoted when no
rank statistic is significantly worse and its average-precision gain is beyond resampling noise and above
the margin, and a submission that TRAIN cannot tell from the accepted scorer is not measured
([details](docs/stage3_evolution.md#the-promotion-gate---promotion-gate-rule-default-since-2026-11-12)).
The LLM judge that decided the runs of 2026-11-10 to 2026-11-12 and the earlier bootstrap gate with its
head guard were removed on 2026-11-12; the other command-line defaults are AUROC and no noise check.
`--objective merge=NAME,split=NAME` gives each kind its own objective (2026-11-13), and every run keeps the
held-out scores of its submissions host-side (`validation_scores/`) so that a gate can be replayed offline.
`--gpu` (2026-11-17, off by default) lets the fit and predict workers of agent models use the allocation's GPU,
at the price of a wider model sandbox ([details](docs/stage3_evolution.md#gpu-mode---gpu-2026-11-17)).
The last two option lines size the run to a dedicated 40-CPU / 600 GB allocation. The driver does not
size itself to the node and its defaults are hard limits inside the agent's tools, so always pass the
resource options explicitly and run one evolution run per allocation
([details](docs/stage3_evolution.md#give-the-run-the-allocations-resources)).

## Documentation

| Document | Covers |
|---|---|
| [docs/prerequisites.md](docs/prerequisites.md) | the `panda` environment, compute-node jobs, credentials, the labeled `_add.pkl` caches |
| [docs/stage1_discovery.md](docs/stage1_discovery.md) | AutoDiscovery runs, the discovery workflow phases and artifacts, consolidation and ranking |
| [docs/stage2_detector_build.md](docs/stage2_detector_build.md) | candidate rules and sweeps, the detector build steps, running a detector, detectors in use |
| [docs/stage3_evolution.md](docs/stage3_evolution.md) | table preparation, the evolution run, scorer contract and promotion gate, the reviser session, exploration tools, archive and scheduling, run artifacts and reports |
| [docs/labeled_caches.md](docs/labeled_caches.md) | building and verifying the labeled caches, checking that a brain's fragments and segmentation are one run, comparing brains and MCLs |
| [docs/gt_merge_site_tools.md](docs/gt_merge_site_tools.md) | inspecting cached GT merge sites against detector positives |
| [docs/dataset_artifact_dependencies.md](docs/dataset_artifact_dependencies.md) | what to rebuild, in which order, after a cache changes |
| [markdowns/README.md](markdowns/README.md) | the task specifications given to AutoDiscovery and the cache schema |
| [proofreader_evolve/WORKFLOW_REVISION.md](proofreader_evolve/WORKFLOW_REVISION.md) | the maintained design record of Stage 3, with literature provenance |
| [CodeOcean capsule 6960813](external/codeocean/capsule_6960813/README.md) | imported Arborist evaluation source, original attribution, data paths and known limitations; separate from the evolution workflow |
| [evaluation/README.md](evaluation/README.md) | The CodeOcean capsule on our data: sampled comparison of GT/image sources of 794495, the capsule's skeleton metrics of its unproofread segmentation, and the first steps toward judging a policy's edits with those metrics (on 841260: upper bounds, and the merge cuts and joins of one finished run's policy; the same edits on 794495 as an exploratory look; status and open problems inside); not a validation of any policy |
| [candidate/README.md](candidate/README.md) | The candidate stage as it is, measured on eight brains (2026-11-26): how many candidates the declared rules produce, how many are labeled 1, and how they stand against the merges and splits the CodeOcean capsule counts, which is the folder's standard since 2026-11-28 (a candidate is at 84% of the capsule's merge sites, counted since 2026-12-01 by where a cut removes the merge, and pairs the sides of 83% of its splits, with the 100 traced neurons 841260 has since 2026-12-15; 80% and 82% with the 13 it had; recall and precision per brain in [one figure](candidate/figures/precision_recall.png), the capsule's errors and the traced neurons per brain with the brain's role in the rule search in [another](candidate/figures/capsule_errors.png)); beside it the merge sites and the split count of the reference metric, which the labels follow; recomputed from the caches, independent of the pool tables |
| [candidate/discovery/README.md](candidate/discovery/README.md) | Candidate rules found by a search (2026-11-29): an off-the-shelf search engine with Claude Opus 5.5 writes rules (AIDE or ShinkaEvolve), an evaluator scores them by the capsule (at the declared rule's number of candidates for the split trials and the first merge trials, by all a rule returns at a price since); four brains for the search, four that choose, 794495 as the test. Thirty-six trials are kept, thirteen for split and twenty-three for merge. Split: AIDE, ShinkaEvolve, AIDE again after the evaluator's report to the search was extended (2026-11-30), and two ShinkaEvolve searches of 100 programs with that report and identical settings (2026-12-01). AIDE: the rule found reaches 94.4% of the capsule's splits on the test brain against the declared rule's 84.6% ([figure](candidate/discovery/figures/split_trial01.png)), and the declared rule's recall with 46% of its candidates there, about 60% on the other brains ([figure](candidate/discovery/figures/split_trial01_budget.png)). ShinkaEvolve: 95.6% on the test brain ([figure](candidate/discovery/figures/split_trial02.png)), and the declared rule's recall with 35% of its candidates there, 53% to 59% on the others ([figure](candidate/discovery/figures/split_trial02_budget.png)). The second AIDE trial: 94.5% on the test brain, as the first ([figure](candidate/discovery/figures/split_trial03.png)). The two ShinkaEvolve searches of 100 programs: 96.0% and 95.6% on the test brain ([figure](candidate/discovery/figures/split_trial04.png), [figure](candidate/discovery/figures/split_trial05.png)); the five searches step by step are in [one figure](candidate/discovery/figures/split_search_progress.png). Those two runs of one setting differ by 0.2 to 0.5 points and the other settings have one run each, so no difference of that size between runs can be given to the engine, the report or the length of a search; every rule orders a longer list than is kept. Merge: sixteen ShinkaEvolve searches of 2026-12-06 to 12-10 and seven of 2026-12-16 to 12-18, below; eleven earlier ones (2026-12-01 to 12-05, by three merge scores no longer in use) were deleted on 2026-12-08 with all they wrote, with a brief record in that README, as a first merge search by the 20 um radius had been on 2026-12-01. Since 2026-12-01 the report a search is given also says what each class of errors costs of the score and what a rule won and lost against the rule it was made from (the split searches of 2026-12-08 were the first split searches with it); measured on the four search brains on 2026-12-01: where the found rules' candidates lie, what the labels of the evolution runs say of them (they name a sixth of the gain) and what joining them does; for merge, cuts beside the capsule's sites judged by the capsule there, from which the merge score was made (a candidate counts where a cut removes the merge); since 2026-12-02 a run's rule must be better than the declared rule on the brains that choose before it is tested; since 2026-12-03 a merge rule is scored by the recall of all it returns less a price for the length of its list; on 2026-12-04 and 12-05 an exploration of the four search brains with AutoDiscovery was built, made with 30 experiments and audited, as an optional stage in front of a merge search whose findings the engine's model may use or not (the same was made for split on 2026-12-07); since 2026-12-06 the price is one value for all brains, 0.04 for every 1% of a brain's nodes (N, the declared rule's number of candidates on a brain, is 0.4% to 1.7% of them); four searches with the findings were made with it on 2026-12-06, two of 40 programs and two of 80, each chosen and tested by itself: all found a rule (0.81 to 0.86 by that score on the four brains that choose against the declared rule's 0.72), and on the test brain they score 0.8441 to 0.8780 against 0.8166 with 89.0% to 92.7% of its sites, three of them with an interval that includes zero ([figure](candidate/discovery/figures/merge_search_progress_nodes.png)); three searches of 40 programs with the same settings and without the findings followed on 2026-12-07, each chosen and tested by itself: all found a rule, under the four on the search brains (0.81 to 0.82 by the score against 0.88 to 0.90) and on the brains that choose (0.76 to 0.77 against 0.81 to 0.86), and on the test brain 0.8709 to 0.8888 with 90.2% to 91.5% of its sites from lists 1.0 to 1.3 times the declared rule's length, above three of the four (the same figure); six more of 80 programs (2026-12-07 and 12-08), three without the findings and three with them, all found a rule: of the eight searches of that length the five with the findings score 0.88 to 0.90 on the search brains and 0.80 to 0.86 on the brains that choose, in every run above the three without (0.83 to 0.85 and 0.78), and are not apart from them on the test brain (0.8355 to 0.8780 for 0.8393 to 0.8850; [figure](candidate/discovery/figures/merge_search_progress_nodes_80.png)); three more of 200 programs with the findings (2026-12-09 and 12-10; one ended by the engine's cost limit after 180), all found a rule: the three searches end highest of the sixteen on the search brains (0.91 to 0.92), and their rules score 0.81 to 0.87 on the brains that choose, where one is the highest of the sixteen and the three lie as far apart as runs of 80 programs did, and 0.8666 to 0.8856 on the test brain with 92.7% to 93.9% of its sites, each interval against the declared rule including zero by the score ([figure](candidate/discovery/figures/merge_search_progress_nodes_200.png)); seven more on 2026-12-16 to 12-18, the first by the newer version of the capsule's metric package and by the present ground truth of 841260 and 794495, with the findings of that version's exploration, two of 40 programs and five of 100: all found a rule, 0.72 to 0.80 by the score on the brains that choose against the declared rule's 0.65 and 0.7472 to 0.8103 on the test brain against 0.6704 with 80.5% to 90.6% of its sites for 69.5%, every interval against the declared rule above zero; the version counts other sites, so these numbers do not compare with the sixteen before ([figure](candidate/discovery/figures/merge_search_progress_nodes_4d3b20a.png)); since 2026-12-08 a split rule is scored in the same form, by the recall of all the pairs it returns less 0.02 for every pair per 100 nodes of a brain (the declared rule 0.7874 on the search brains; the five split trials above were searched with the declared rule's number kept); four split searches of 40 programs with it on 2026-12-08, two with the findings of the split exploration and two without, each chosen and tested by itself: all found a rule, level on every group of brains (0.865 to 0.867 on the search brains, 0.863 to 0.870 on the brains that choose against the declared rule's 0.796, and 0.866 to 0.873 on the test brain against 0.780, with 95.6% to 96.5% of its splits from lists 1.3 to 1.5 times the declared rule's length), and no difference shows between those with the findings and those without; four more of 100 programs on 2026-12-09, two with the findings and two without, all found a rule: three score 0.870 to 0.874 on the brains that choose and 0.874 to 0.882 on the test brain, and one without the findings 0.891 and 0.897, with 94.7% and 95.3% of the splits from fewer pairs than the declared rule returns, while another search of its setting ended 1.5 to 1.9 points below it (the eight searches: [figure](candidate/discovery/figures/split_search_progress_nodes.png)); the workflow as a picture: [figure](candidate/figures/search_workflow.png); since 2026-12-15 841260 is judged against 100 traced neurons where it had 13 and one tracing of 794495 was edited in the bucket, and none of the twenty-nine trials kept then was chosen or tested again: every figure of theirs in this row on the brains that choose and on the test brain is of the truth before that day (the head of that README); no pool, label or evolution run changed |
| [proofreader_evolve/evaluation/README.md](proofreader_evolve/evaluation/README.md) | post-analysis: the final policy of a finished evolution run on 794495, latest result and history |

Per-stage figures: [`agentic/discovery_workflow_diagram.png`](agentic/discovery_workflow_diagram.png),
[`agentic/detector_build_workflow_diagram.png`](agentic/detector_build_workflow_diagram.png),
[`agentic/split_merge_detection_pipeline.png`](agentic/split_merge_detection_pipeline.png),
[`proofreader_evolve/workflow_diagram.png`](proofreader_evolve/workflow_diagram.png),
[`proofreader_evolve/workflow_overview.png`](proofreader_evolve/workflow_overview.png),
[`proofreader_evolve/data_overview.png`](proofreader_evolve/data_overview.png),
[`proofreader_evolve/promotion_gate_overview.png`](proofreader_evolve/promotion_gate_overview.png) and
[`proofreader_evolve/validation_feedback_overview.png`](proofreader_evolve/validation_feedback_overview.png).
The evolution figures were revised on 2026-11-12; the current dataset roles
and launch settings are maintained in [Stage 3](docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run).

## Repository layout

```text
exa-spim-agent/
├── agentic/                    # Stage 1 and 2 drivers, helpers, figures, tests
│   ├── detector_build/         # inventory, model policy, assembly and verification modules
│   └── plans/                  # design records of the discovery workflow
├── autodiscovery/              # AutoDiscovery exports (*.json) plus generated reports and scripts
├── autodiscovery-application/  # Stage 2 deliverables, one folder per originating run
├── proofreader_evolve/         # Stage 3: cli/, harness/, artifacts/, plotting/, tests/, feature_tables/,
│                               #          descriptor_bank/, runs/, evaluation/ (794495 post-analysis), TODO.md
├── markdowns/                  # task specifications and the cache schema for agents
├── cache/                      # dataset_cache_<brain>_mcl<N>[_add].pkl (gitignored, large)
├── notebooks/                  # cache building, verification, candidate-pool sweeps
├── labeled_cache/              # python -m labeled_cache: build and relabel the _add.pkl caches
├── scripts/                    # one-off tools; diagrams/ renders the figures
├── docs/                       # the documents listed above, feature-scope contracts, literature notes
├── external/codeocean/         # attributed upstream source snapshots; see each capsule's README
├── evaluation/                # 794495 and the capsule: source audit, capsule metrics of the unproofread segmentation
├── candidate/                  # the candidate rules measured: counts, labels, and the capsule's merges and splits;
│                               #          discovery/: candidate rules found by a search, judged by the capsule
├── metrics_out/                # official reference metrics per brain
├── figs/                       # generated figures
├── .claude/agents/             # subagent definitions used by the drivers
└── configs/                    # credentials (gitignored) and image-alignment receipts
```

## Main outputs

```text
autodiscovery/<RUN>.summary.md                validated discovery report (Stage 1)
autodiscovery-application/<RUN>/              frozen detector deliverables and runs (Stage 2)
proofreader_evolve/feature_tables/<brain>/    candidate pool tables: raw pools (raw runs) or detector-native tables (Stage 3 input)
proofreader_evolve/runs/precision_*/          evolution runs: best_scorer.py, ledger, report.html
cache/                                        base and labeled pickle files
metrics_out/                                  official reference metrics
notebooks/verify_stats/                       cache-versus-reference comparisons
```

## Tests

```bash
conda activate panda
python -m unittest discover -s agentic/tests
python -m unittest discover -s proofreader_evolve/tests -t .
```

Both suites use small fixtures: no brain cache is loaded and no API is called.
