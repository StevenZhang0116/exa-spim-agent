# Fixed-pool scorer evolution

`proofreader_evolve` has one workflow: improve a rank objective over GT-labeled rows
(three-valued labels, since 2026-10-09; Precision@K until 2026-11-02, AUROC by default
since, with every statistic recorded, see "Configurable rank objective") on the
exact candidate pools of selected frozen AutoDiscovery detectors. It does not
edit graphs, expand candidates, retrain detectors or deploy scorers automatically.

## Pipeline

Current dataset roles and run setup (user decisions, 2026-11-04 and 2026-11-14): **794495
has no role inside an evolution run**. Exclude it from TRAIN/auxiliary fitting,
selection/OOF, tuning and evolution promotion. It was reserved on 2026-11-04 for an
independent validation whose protocol was never designed; since 2026-11-14 it is the
post-analysis brain: the final policy of a finished run is applied to it once
([evaluation/README.md](evaluation/README.md)), and nothing from it is fed back.
Current raw TRAIN/selection is
802449,747807,750318,754610,754612,754613, with every brain held out whole;
development validation is 789202,794493,794491,751473,841260 (841260 since 2026-11-07). The executable recipe is in
[Stage 3](../docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run).
Legacy CLI defaults still name 794495 and no general guard exists;
explicit brain lists are required. Earlier eleven-brain partitions and results
below remain historical. None of this erases prior use in discovery
or detector fitting. CodeOcean source is imported under `external/codeocean/`;
the root `evaluation/` holds a user-requested source audit of 794495 and, since 2026-11-18, the
capsule's skeleton metrics of its unproofread segmentation and edit experiments on 841260
judged by those metrics (upper bounds; since 2026-11-21 the merge cuts and joins of one finished run's
policy, from its stored validation scores, and the same edits on 794495 as an exploratory look that the
user asked for, with the depths tried on that brain); none is a validation or feeds a run.

Segmentation source update (user decision, 2026-11-05): the Google "denoised" segmentations
replace the sources of 789202 and 802449 (explicit entries in `configs/segmentation_paths.json`)
and 841260 is registered as a new brain with GT (development validation since 2026-11-07); 820994
was not added (absent folder, no GT). Their caches, raw pools, companions and alignment receipts
were rebuilt on 2026-11-06/07; earlier runs on 802449 and 789202 stay historical and the next run
sets a new seed baseline. No code path, objective, gate or schedule changed.

Detector-free raw pools (2026-11-06): `--detector-prior raw` runs load raw pools
(`harness/raw_pool.py`, built by `cli/precompute_raw_pools.py` through
`prepare_feature_tables.py --detector-prior raw`) instead of the detector-native tables: the
same candidate rows, labels and `pool_sha256` from the shared enumeration, with the raw
candidate attributes as the only feature frame. The driver, preflight and the sidecar writer
resolve, hash and run no frozen detector under raw; a run records no frozen baseline, and
`--merge-dir` / `--split-dir` are refused. Detector-native tables, the frozen detectors and the
`frozen` / `no-score` priors are unchanged. Objective, gate, selection and schedule are
unchanged; raw runs before and after the switch rank the same rows.

Raw-prior selection capability (2026-11-04): under `--detector-prior raw` the
frozen score and discovered feature columns are withheld, so the generic driver
allows a detector-fitted TRAIN brain to supply out-of-fold selection scores. The
exclusion above takes precedence for 794495. Explicit `--selection-brains all
--selection-holdout-brains all` scores every configured TRAIN brain whole (two per
fold for six brains), without auxiliary or within-brain roles; `holdout_objective`
equals the selection objective. Frozen/no-score modes still disallow detector-fitted
selection brains. The final candidate is fitted on every configured TRAIN brain. Motivation: across the five AUROC runs the whole-brain holdouts tracked validation
better than the 802449 within-brain folds, which carried 78% of the merge weight.

Prompt and artifact simplification (2026-11-04): the system contract contains stable
rules; the generation prompt retains actual research assignments, completion and
snapshot conditions, TRAIN isolation and run-specific evaluation/descriptor limits.
Interfaces live in their guides, resource values in `model_environment.json`, and
`rules.md` starts as short research notes. Formula and image tools remain registered.
`thinking_tokens` status updates are omitted; other SDK events and final usage/cost
remain. The ignored evolution/preflight `--context-cache` option is removed.
New fit/attempt selection NPZs share an immutable hardlink; replacing a snapshot uses
an atomic new file, so it cannot truncate a linked source. TRAIN snapshots contain
only the target kind; restore merges in the current accepted parent's other kind.
Search OOF and paired-ablation fold models are discarded only after their complete
predictions are persisted. Final model artifacts, fold metadata, source and logs
remain. Historical runs are untouched. Metrics, gates, aggregation, scheduling and
execution budgets are unchanged. Next official run: inspect generation 1 for guide
reading and required research completion; synthetic tests cannot verify LLM behavior.

Search correctness, fairness and cost controls (2026-11-04): classifier fit and extracted-frame
reuse now include the current target-kind TRAIN feature schemas and descriptor identities;
adding descriptor columns forces a refit of unchanged training code and parameters. Old
measured snapshots remain restorable. Adaptive scheduling puts the active-kind rotation floor
before pending follow-ups, which remain pending until scheduled. Plans reuse sufficient
preview-free uniform probe timings or earlier plan timings for identical code/input/implementation,
while refreshing memory admission, scope counts, bank hits and remaining allowances. Only timing
metadata is retained; no image/context cache is restored. Uniform IO timings can be conservative.
`--classifier-search-seconds` defaults to 3600 per generation for preparation, OOF/full fitting
and evaluation in `train_classifier`, including failed work. This is a configuration-boundary
budget: the current candidate finishes under existing worker limits, and further uncached fits
stop; cached models and restore remain available. Descriptors and paired ablations retain their
own budgets. The default per-kind aggregation remains **positive-weighted**, consistently for TRAIN
selection, ablation, validation, bootstrap and scheduling; AUROC remains the default objective
(the point-estimate head guard was removed on 2026-11-12, see the change entry of that day). Rank statistics use each eligible brain's positive count as its weight; precision
pools hits over effective K. Pools below the positive floor remain excluded. The temporary
equal-brain default was reverted on user request on 2026-11-04 because small merge pools would
receive much more influence; `--aggregation equal-brain` remains an explicit option.
The figures below predate the resource and scheduling changes;
this text and the runtime manifest specify the current defaults.

TRAIN research feedback and cost controls (2026-11-03): new image hypotheses start
with 2-4 matched cross-brain cases and numerical 3D controls, then uniform probes;
sample expansion answers a specific uncertainty. Single-seed feature comparisons
precede optional ensembles, with two evaluation units reserved by guidance for a
paired ablation. Candidate tool rows, feedback and experiment records expose
`selection_comparison` (accepted-parent overall/whole-brain/per-brain deltas) and
stage `timings`. These diagnostics do not change the objective or promotion gate.
`check_descriptor` validates the static contract and name registry before IO;
probe/plan/compute process the resident TRAIN graph first, retaining only one graph.
Optional `threads` keywords in fit/predict receive the affinity-capped worker budget.

Resource admission and lifecycle (2026-11-01): descriptor workers have an independent
`--descriptor-memory-mb` cap (16384 MiB by default). CPU affinity and current Slurm
cgroup memory bound batch admission before input preparation; the first batch runs
alone to expose the host graph footprint before admitting more work. Admission
reserves max(8 GiB, 10% of the limit), plus a worker cap and 512 MiB preparation
allowance per batch, and rechecks before staging. Plans include serial startup and
observed memory-limited concurrency. This is conservative admission, not a hard
host memory limit or an OOM guarantee. `cli.launch_evolution` runs evolution in a
separate Slurm step and reconciles exit status; `cli.check_run_status` handles later
checks if the parent also exits. Only exact-step Slurm OUT_OF_MEMORY confirms OOM.
Execution identity and reconciliation stay host-side. See
[`docs/stage3_evolution.md`](../docs/stage3_evolution.md) for launch instructions.

Image descriptor workflow (2026-10-29): `probe_descriptor` executes the current
`describe(context)` on explicit TRAIN handles or reproducible uniform samples
from each TRAIN brain. Optional previews use those exact inputs and share the
configurable image allowance (default 32 per generation since 2026-11-03,
`--image-previews-per-generation`). The optional `DESCRIPTOR.image` selects radius
and native pyramid level; legacy tiers remain supported. Probe, full TRAIN and
frozen inference share input assembly and isolated execution. Descriptor probes and full
computations stage crops temporarily; numeric descriptor results persist for reuse.
Diagnostics now include finite/missing/nonzero counts, min/max/std and example
handles. Planning includes every TRAIN brain and reports the frozen-inference cost of
every allowed scope, extrapolated from the other brains' row counts and TRAIN timings
without reading heldout images (frozen inference reuses the scope a descriptor was
computed with; since 2026-10-31, before that only one `judgeable` figure was given).
Probe/planning time counts against descriptor wall budgets;
probes do not register features or spend scoring units. Image-consuming descriptor
ablations are recorded as group effects without assuming isolated pixel benefit.
The current contract and examples are in [descriptor_guide.md](artifacts/descriptor_guide.md).
The follow-up consistency audit aligns runtime prompts, tool schemas and environment
metadata with the active production scopes, records probe charges separately from
cumulative evaluation use, and makes budget-fit checks account for valid cached
numeric outputs. The human report now displays descriptor probes, previews, plans,
registered image descriptors and their group ablations separately from image-only
comparisons. Shared execution deadlines include input identity preparation and do
not grant additional time to later TRAIN brains after the call budget expires.

On-demand descriptor contexts (2026-10-29, commit 93fcb42): `harness/descriptor_context.py`
reads geometry through the host `FragmentStore` and image crops through
`CandidateImageStore.patch(persist=False)` for any native candidate; the precomputed
context cache, its detector band and labeled extension are no longer required
(descriptors are on by default, `--no-descriptors` disables them; the temporary
ignored `--context-cache` compatibility flag was removed on 2026-11-04) and `proofreader_evolve/context_cache/` was deleted. Production scope `judgeable`
(2026-10-29 evening): `compute_descriptors` defaults to the GT-labeled rows used for supervised
fitting and metric ranking, because the full pools (2.3 M merge / 4.8 M split TRAIN rows) do not
fit the per-call budget on demand; `all_candidates` stays an explicit option. Whole-column
operations in a formula or `predict`, and `X_unlabeled` in `training.py`, can observe NaN outside
the computed rows and change evaluated results indirectly. Equivalence requires row-wise
formulas, or classifiers fitted only on labeled rows with frozen TRAIN-fitted preprocessing
and row-wise independent predictions; the arbitrary Python interface does not enforce these
conditions (2026-10-31 clarification). The sections
below that describe the context cache, its band, the labeled extension and the `all_cached`
scope record the design as it stood until 2026-10-29; see the evidence log.

Current scoring contract (2026-10-29, scoring v6): merge and split have independent
objectives. Selection, feature ablation and promotion share the configured
per-kind aggregation and positive floor, while selection and outer validation
use separate data. The current rules are summarized below and in
[`docs/stage3_evolution.md`](../docs/stage3_evolution.md). The three figures below show the
contract as refreshed on 2026-11-03 (commit d91e0e6); they predate the 2026-11-04
scheduling, resource controls and dataset reservation described above; use the
current Stage 3 text for dataset roles and launch settings. Dated historical sections retain the design and observations
at the time they were written; their older metric fields and version numbers do not specify
the current contract.

![Fixed-pool scorer evolution with TRAIN search and development-validation selection](workflow_diagram.png)

A one-page visual overview (fixed inputs, the generation loop, outputs and the
data-access boundary) is in [workflow_overview.png](workflow_overview.png). The data model
is in [data_overview.png](data_overview.png): fixed candidate rows, mode-dependent predictors,
on-demand geometry and configurable image crops, three-valued labels, and the `judgeable`
descriptor scope. The promotion gate is in [promotion_gate_overview.png](promotion_gate_overview.png)
and what the agent learns from validation in
[validation_feedback_overview.png](validation_feedback_overview.png). Every row is scored; only labeled rows enter metric ranking, while
uncomputed rows can still affect cross-row operations or unlabeled-data training.
Merge and split have separate objectives, with positive-count weighting across counted brains
within each kind by default (precision uses pooled hits / effective K).

```mermaid
flowchart TD
    K["Allocate the kind: initial exploration › floor › pending follow-up › recent point gain › headroom"] --> A
    A[TRAIN branches + matched failures + observed evidence] --> S[Priority follow-up or regular branch; assign required research]
    S --> B[Write formula or fit/predict program + parameters]
    S --> V["Investigate TRAIN: probe exact inputs or uniform full-pool samples; optional previews and local 3D analysis"]
    V --> W["Optional plan: all TRAIN brains plus validation cost per allowed descriptor scope"]
    V --> Z["Compute descriptors on demand: judgeable by default; numerical bank persists; temporary image crops"]
    W --> Z
    Z -->|Use measured descriptor columns| B
    V -->|Revise investigation within its separate budget| V
    V -->|Implement useful observations| B
    B --> C["Classifier: host-owned grouped OOF / configured whole-brain holdout refits; then frozen full TRAIN fit. Formula: same selection brains and partitioned K"]
    B --> X[Paired feature removal on TRAIN only]
    X --> Y[Grouped OOF refits or descriptive formula comparison]
    Y --> B
    C --> D["Selection objective on detector-naive brains (AUROC default), positive coverage and geometry-slice hits; in-sample TRAIN is a diagnostic"]
    D -->|Within compute budget| B
    P -->|Continue or force exploration| A
    P -->|All kinds paused| Q[Stop; export accepted scorer]
    D --> E[Submit an exactly measured snapshot]
    E --> F{Measured submission and required research complete?}
    F -->|Yes| U{Already measured component or TRAIN score vectors?}
    U -->|No| G["Frozen validation: compute referenced descriptors with their registered scope on each brain, then predict; inputs and descriptor logs stay private"]
    U -->|Yes, repeated| H[Retain parent]
    F -->|No| H[Retain parent]
    G --> I{No guarded rank statistic significantly worse, and the target-kind objective gain exceeds the margin with its paired-bootstrap lower bound above zero?}
    I -->|Yes| J[Promote candidate]
    I -->|No| H
    J --> R[Update parent; queue next same-kind follow-up]
    R --> P[Retain champion and specialists; update evidence and separate stall counters]
    H --> P
```

1. Select one frozen merge-junction detector and one split-site detector from
   `autodiscovery-application/`, with their matching fitted joblibs.
2. Prepare tables from matching `cache/dataset_cache_<brain>_mcl<N>_add.pkl`
   caches. Enumerate rows with `candidate_rules.py` under `candidate_pools.json`,
   then apply the selected detector's feature extractor; preserve candidate identity
   and split occurrences without extra enumeration caps.
   Enable only the native analysis groups owning columns in that fitted model's
   `feature_order` (including definedness columns). Shared groups remain intact;
   unknown or ambiguous feature ownership fails instead of enabling all groups.
3. Store predictor features plus `detector_score` separately from candidate
   identities and evaluator labels. Validate table, source and model provenance.
4. Evaluate the seed scorer and retain a separate frozen-detector baseline.
5. In each generation, choose a retained TRAIN branch and an `explore` or `tune`
   mode. A fresh LLM session edits one kind's `scorer.py`, `training.py`, `rules.md`,
   and `proposal.json`, plus `analysis.py` and `analysis_request.json` for direct
   TRAIN 3D investigation; the other kind stays at its accepted version. The kind
   is chosen per generation by the adaptive allocator (one initial opportunity per active kind, then a floor
   of one revision per `--kind-floor-every` generations, pending follow-up, recent validation point gain
   (accepted or not since 2026-11-01), then remaining headroom; `--kind-schedule alternate` restores strict rotation)
   unless `--target-kind` is specified. Stratified TRAIN diagnostics
   and memory guide formula design. A literal numeric `PARAMS` dictionary separates
   constants from the formula. `evaluate_train({})` measures one candidate;
   `search_parameters({})` measures the proposed grid and restores its best
   successful candidate by the official selection objective; explicit candidate IDs
   remain selectable. Under
   `grouped_oof`, selection uses out-of-fold scores on the selection brains.
   With `--context-cache`, `compute_descriptors` runs agent-written
   `describe(context)` over the cached candidate band and registers `bank_agent_*`
   predictors (v14 section below). Tune mode enforces an unchanged formula AST. The default budget is 8 evaluation units,
   shared by new configurations and optional feature-diagnostic fold fits,
   plus one repair after the first execution error. Proposal-format errors and
   cache hits spend no scoring budget (but still use SDK turns).
   Every attempt saves code, proposal, parameters, metrics, Top-K changes and
   counterexamples. `restore_candidate` recovers measured code by short ID;
   the final submission must exactly match a successful measurement.
6. Once required research/follow-up work is complete, evaluate the final measured
   candidate on every selected development-validation
   brain; a candidate byte-identical to the accepted combined scorer skips this step
   and the generation ends as `unchanged` (2026-10-12). Compute the objective separately
   for each kind over its counted brains (since 2026-11-02 the configured rank statistic,
   AUROC by default, weighted by GT positives; Precision@K as sum(TP) / sum(effective K)
   before, and still reported beside it; equal-brain weighting when configured). Promote
   only if the target kind's score exceeds its accepted parent's score
   by more than `--precision-margin` and, in the default `--promotion-gate rule`
   mode (`harness/promotion_gate.py`, 2026-11-12), the lower bound of the paired
   bootstrap interval of that gain (fragment groups resampled) is above zero and no guarded
   rank statistic is significantly worse (`--bootstrap-draws`, `--bootstrap-alpha`). Individual brain/kind
   regressions and TRAIN regressions are allowed. Reject invalid, nondeterministic or timed-out scorers;
   a failure on any selected brain rejects the candidate, not that brain.
7. Independently retain up to 5 TRAIN branches per kind. Keep the overall TRAIN
   champion first. Prefer specialists that lead fixed geometry slices or recover
   positive candidates missed by already retained branches, even if their target-kind
   selection objective is more than the near-best tolerance below the champion (0.02
   for Precision@K, 0.005 for AUROC; `POOL_TOLERANCES`). Fill remaining slots with
   near-best distinct Top-K alternatives, preferring different formula structures.
   Compare all successful trials in a generation together. A validation rejection
   does not remove an exploratory branch. Separately pin one reference per kind
   from the initial seed/current accepted component. It cannot be evicted by TRAIN
   selection and consumes no TRAIN archive slot. A new promoted component takes
   priority in the next same-kind generation, with at most one retry to produce
   fresh evidence from that workspace branch. Seeds and unchanged references do
   not enqueue this follow-up. Otherwise, every third scheduled generation
   per kind explores that reference, with independent merge/split counters.
   Cache-only and failed generations advance this cadence, not plateau measurements.
   Other rounds use the TRAIN champion/alternative scheduler; `--explore-every`
   counts newly measured non-reference rounds so specialist turns are not displaced.
   Two measured rounds without progress force exploration from an alternative
   branch when available. Progress means cumulative selection-objective improvement
   since the last checkpoint: 0.0005 for AUROC, any positive gain for other objectives.
   Coverage and slice improvements retain specialists without resetting performance counters.
   Two unsuccessful forced explorations can pause that kind after a generation
   assigned to its current reference produces a new successful TRAIN measurement.
   Promotion replaces the reference and resets that kind's stagnation counters.
   All kinds paused ends the run. Cache-only rounds and failed measurements do
   not advance measured-progress counters or satisfy the reference requirement.
   Independently, two completed same-kind rounds without fresh measurements force
   an investigation. Performance plateaus also require a new measured comparison.
   Repeated observations and cached restores do not fulfill it; execution blocks
   are counted separately. Incomplete work skips validation and retains the policy.
   Default pauses also apply after two incomplete investigations or two consecutive
   execution-blocked rounds, with explicit reasons; these are not scientific rejection.

Feature-discovery rounds can additionally use matched failures, direct 3D analysis,
paired feature ablations and hypothesis-aware scheduling as described below.
Ablation evaluations share the scoring budget; geometry inspection, 3D analysis
and optional 2D previews each have separate allowances. Exploration tools do not
change the outer promotion gate.

The exploration parent and the accepted parent are distinct roles. TRAIN archive
selection reads TRAIN only; the reference identity comes from the host's promotion
decision and therefore carries indirect development-validation feedback. Only
TRAIN measurements and diagnostics are exposed in pool/plan files; no heldout
data, scores or decision texts enter them (since 2026-11-10 a rejected candidate also carries a
host-derived category word, `outer_measurement.rejection`, one of three since 2026-11-12, when the prompt began to quote the kind's latest outcomes). The promotion gate compares against the
accepted parent's full-precision measurements. TRAIN feedback's `parent_train` and
`parent_selection` also refer to that accepted parent, while its examples,
`ranking_delta` and `failure_cases.json` describe the exploration branch (v17);
`search_plan.json` identifies the branch.

### Raw-candidate ablation `--detector-prior raw` (2026-10-27)

**Question.** How much of the final validation precision comes from the whole AutoDiscovery
plus detector pipeline? `no-score` (2026-10-12) withholds only the fitted ranking and keeps the
293 `h*` feature columns that the AutoDiscovery runs discovered and the detector build computed
(the 802449 merge table holds 294 columns: 293 `h*` plus `detector_score`; the label-blind
candidate attributes are not in the frame at all). `raw` withholds the `h*` columns too. Plan and
decisions: `plans/raw_prior_ablation.md`.

**What the agent gets per arm.**

| | frozen | no-score | raw |
|---|---|---|---|
| `detector_score` | predictor and seed | no | no |
| 293 `h*` columns | yes | yes | no |
| raw candidate columns | implicit in `h*` | implicit in `h*` | the only base columns |
| seed | `artifacts/scorer.py` | `artifacts/scorer_no_score.py` (constant) | the same constant |
| `bank_context_available` / `row_in_band` | yes | no | no |
| descriptor scopes | pilot, boundary, all_cached | all_cached | all_cached |
| descriptor bank | `descriptor_bank/` | `descriptor_bank_no_score/` | `descriptor_bank_raw/` |

**Mechanism.** `detector_prior.strip_to_raw` replaces every loaded table's frame (TRAIN and
validation alike, in memory; files and digests untouched) by `raw_columns(kind, candidates)`,
built from the label-blind rows of `candidate_rules.GEOMETRY_FIELDS` / `OCCURRENCE_FIELDS`:
merge `raw_degree`, `raw_candidate_family` (junction 0 / tip_to_shaft 1), `raw_tip_gap_um` (NaN
on junction rows); split `raw_gap_um`, `raw_partner_rank`, `raw_anchor_side` (a 0 / b 1),
`raw_node_role_a/b` (tip 1 / non_tip 0), `raw_occurrence_count`, `raw_occurrence_gap_min_um`,
`raw_occurrence_gap_max_um`. Coordinates and identifiers are never exposed. The score and the
dropped frame stay on the table as host-only copies. Descriptor contexts carry the raw columns
(`context_cache.contexts` adds `raw_*` columns to the manifest's base columns);
`check_source` refuses `h<digits>_` names as well as the hidden names for the seed and for
restored descriptor programs; the contract appends `NOTICE_RAW`; each mode has its own
descriptor bank and refuses the other modes' banks. Everything `no-score` withholds stays
withheld (band hidden, `all_cached` only, every GT-labeled row must be cached).

**Baselines.** Before the strip the host measures the frozen detector (as `no-score`); after
it, two raw heuristics on the raw columns (`raw_heuristic_source`: split by the smallest gap,
merge by junction arity with the tip gap as tie-breaker), recorded under
`baseline.json["raw_heuristics"]` as paper references, never the seed and never shown to the
agent. The seed is the constant scorer, so its Precision@K is near the labeled base rate.

**Comparison.** Identical pools, K rule, partition, aggregation, gate and budgets in the three
arms; raw runs pass `--descriptor-generation-wall-seconds 7200`. Starting points differ a lot
(frozen split seed about 0.85, raw split seed near 0.41 on 802449), so the arms are compared on
final values, not per-generation gains: raw to no-score is the discovered features'
contribution, no-score to frozen the fitted detector's, frozen to the evolved scorer
evolution's. Runs are sequential, one setup per run (frozen, then no-score, then raw), each
preceded by its `--generations 0` seed baseline. Neither ablation has completed a real run.

**Seed baselines (2026-10-27, n280, eleven-brain partition, positive-weighted mean; runs
`precision_20261027_153633_9hc964vy` / `160342_qpogj01c` / `162954_dtuukq54`).** Validation
mean, merge, split: frozen 0.4878 / 0.1260 / 0.8497 (merge hits 4/74, 2/41, 12/125, 28/144,
20/140); no-score and raw (constant seed, candidate-id order) 0.2515 / 0.0248 / 0.4783; the raw
heuristics 0.4417 / 0.0534 / 0.8299, so on split the frozen detector is only 0.02 above the
smallest-gap ranking at K = positives while on merge it is 0.126 against 0.053 for junction
arity. The seed training template fitted under the selection protocol (auxiliary ablation,
selection-only arm; within-fold mean / whole-brain holdouts): merge frozen 0.2405 / 0.1837,
no-score 0.2447 / 0.1837, raw 0.0869 / 0.0952; split frozen 0.8333 / 0.8386, no-score
0.8281 / 0.8364, raw 0.8257 / 0.8199. The discovered columns carry the merge model
(0.24 against 0.09 with raw columns only) but add little to split under this template
(0.833 against 0.826); the merge holdout cells sit well below the within-802449 folds in every
arm. The eleven-brain load peaked at the 200 GiB job limit (page-cache reclaim, no OOM kill),
which set the new thread and worker defaults.
Not in scope: the pool definition (benchmark), table or cache rebuilds, a cache-free arm, the
preflight (it does not know the mode).

### Uniform K = GT positives (2026-10-27, objective v5)

**Motivation.** The first two v4 runs, `precision_20261026_210812_yqeacq5s` (n280, 13
generations) and `precision_20261027_000457_5d0_pbkb` (n242, 14 generations; both stopped on
2026-10-27), each accepted two merge generations early (0.4714 to 0.4948 and 0.4714 to 0.4909)
and then rejected every later candidate: point deltas between -0.004 and +0.005 against
bootstrap lower bounds of -0.001 to -0.009, and six split generations whose selection gain
(0.846 to 0.861-0.866 on 802449) reversed on four of the five validation brains. The merge
cap of 300 bound on exactly one pool, the selection brain 802449 (1,038 merge positives among
27,934 labeled rows), so the agent's selection score was Precision@300, the head of the
ranking at recall 0.13, while the validation merge pools (41 to 144 positives) were scored at
K = 2 x positives, a depth where recall was 0.24 to 0.40. Re-ranking every measured
candidate's stored `selection_state.npz` (`notebooks/k_rule_check/selection_k_variants.py`)
shows the mismatch directly: over the 20 validated merge candidates of both runs, the Spearman
correlation between the submitted candidate's selection score and its validation merge mean
was 0.67 at K = 300, 0.88 at K = positives, 0.85 at 1.5 x, 0.75 at 2 x and 0.73 at 3 x
(per run 0.63 / 0.76 / 0.80 / 0.78 / 0.75 and 0.43 / 0.70 / 0.73 / 0.55 / 0.55). Within one
generation the attempts' Precision@300 spread over 0.35 to 0.45 while one hit is 0.0033 and
the binomial standard deviation at 134 hits of 300 is 0.029, so the agent treated 0.447
against 0.46 as a result. The validation side of the same check
(`notebooks/k_rule_check/validation_k_variants.py`, merge tables of the five validation brains
re-scored from the runs' model artifacts) is recorded in the evidence log row below.

**Rule.** Defaults are now uniform: no cap for either kind and ratio 1.0 for both
(`--merge-k none`, `--k-positive-ratio 1`), so every pool in TRAIN, selection and validation
ranks exactly its GT positives and Precision@K equals Recall@K (R-precision) for merge as it
already did for split. The selection brain is scored at the same operating point as the
validation brains (802449 merge K = 1,038; validation merge K = 74 / 41 / 125 / 144 / 140),
the attainable ceiling is 1 for both kinds (merge headroom in `kind_schedule` was capped at
0.5 under ratio 2), and `--merge-k 300 --k-positive-ratio merge=2,split=1` restores v4.
`Budgets` itself is unchanged. Versions: `SCORING_VERSION`, both gate versions,
`BOOTSTRAP_VERSION` and `PROTOCOL_VERSION` are `*-v5-uniform-k`; `run_records` reads v1 to
v5 (`PRECISION_V4` added). Agent-facing `budgets` is the largest TRAIN pool K per kind
(merge 1,038 from 802449, split 6,535), as it already was for the capless split.

**Whole-brain holdout selection brains (same day).** `grouped_folds` / `SelectionProtocol`
take `holdout_brains` (`--selection-holdout-brains`, a subset of the selection brains,
grouped_oof only): every row of such a brain forms one group assigned to a single fold
(round-robin over the three folds in brain order, outside the load balance of the grouped
brains), so its out-of-fold scores come from a model that never saw the brain, while the
brain joins the fitting rows of the other two folds. The fold count and cost are unchanged.
The selection report lists `holdout_cells` and `holdout_precision` (hits / K pooled over the
counted holdout cells of the kind), which reach the agent through the TRAIN feedback as the
cross-brain transfer signal; fold details carry the role `selection_holdout` and the
partition identity includes it. Motivation: the within-brain grouped folds of 802449 could
not see cross-brain shift (both v4 runs' split re-rankers gained 0.015 to 0.020 on 802449 and
lost on four of five validation brains), and the rebuild finished the same day with four
detector-naive brains (747807, 754610, 754612, 754613) whose GT positives are 125 / 19 / 22 / 9
merge and 1,509 / 1,707 / 1,245 / 1,048 split. Holding 802449 out whole was rejected: it
holds 55% of all merge positives across the eleven brains (1,038 of 1,883), so a model fitted
without it (321 merge positives) is not the model that ships.

**Feedback budget fallback (same day, evening).** The first frozen run on this partition
(`precision_20261027_200932_hzqw_vi7`) lost every training experiment: five selection merge
cells x about 290 frozen `h<id>_` feature columns need 155 KB for one example per group of a
candidate (gained / lost / newly selected groups on top of the seed's five), above the 128 KB
`MAX_FEEDBACK_BYTES`, so `evaluate_train` raised on each attempt and the agent resubmitted the
parent (`unchanged`). The byte budget cannot grow: the feedback tokenises at 1.75 to 1.9 bytes per
token, so 128 KB is already about 70,000 of the 100,000-token MCP-output and file-read caps.
`write_train_feedback` therefore drops whole cells' examples as a last resort, fewest GT positives
first (754613 with 9 positives, then 754610 with 19, before 802449), keeps their metrics and
`ranking_delta`, lists them in
`examples_omitted_cells` (report and `feedback_ready` event, explained in the reading guide), and
raises only when a single cell at one example per group still exceeds the budget. The raw arm
(three raw columns, 26 KB) never hit the limit. Both runs were stopped the same evening to restart
on this code. The restarted frozen run (`precision_20261027_220207_3zf4mz8t`) exercised the fallback in
generation 1: candidate feedbacks of 101 to 104 KB at one example per group with 754613 and 754610
omitted, and all six training experiments evaluated.

**Positive-weighted aggregation (same day).** `Budgets` carries `aggregation`
(`--aggregation positive-weighted`, the default since 2026-10-27;
`equal-brain` remains an explicit option): within each kind the counted pools are pooled by GT positives (hits summed over
pools / K summed over pools, the pooled recall at K = positives), then the kinds are
averaged. It applies to `aggregate_precision` (selection, TRAIN and validation reports, which
record the rule in `aggregation`), `acceptance` (which refuses reports with different rules),
`paired_bootstrap` (the per-draw kind delta is pooled the same way) and
`kind_schedule.headroom`. Motivation: under the equal-brain mean 794493's 41 merge positives
weighed as much as 750318's 144, one hit on 794493 moved its cell by 0.024, and in the
selection set a 22-positive holdout cell would have had the weight of 802449's 1,038.

**Partition (2026-10-27).** TRAIN 794495 (auxiliary, detector-fitted), 802449 (grouped
folds), 747807, 754610, 754612, 754613 (whole-brain holdouts); validation unchanged (789202,
794493, 794491, 750318, 751473). **Raw-prior partition (2026-11-04):** the same six TRAIN
brains, all whole-brain holdouts (`--selection-brains all --selection-holdout-brains all`;
folds {747807, 754613}, {754610, 794495}, {754612, 802449} by round-robin in brain order);
no auxiliary brain and no within-brain folds. The fold that holds out 802449 and 754612 fits merge on
299 positives (1,359 minus 1,038 and 22), a deliberately pessimistic cross-brain measurement of the final full fit. Fitting positives: merge 1,359, split 14,541; selection
positives: merge 1,038 + 125 + 22 (754610 and 754613 below the 20 floor), split 12,044;
validation merge 524, split 12,581.

**What follows.** Numbers are not comparable with v4: merge precision roughly doubles at
K = positives, the split half is unchanged, the positive-weighted mean reweights the brains,
and the next run's seed is the v5 reference. Merge remains data-limited outside 802449 (the
four new brains add 175 merge positives, three of them below or at the floor), so the merge
cross-brain cells are a transfer check rather than a second selection signal. The validation
merge pools remain small (524 labeled slots at K = positives), so the gate's resolving power
is unchanged by these rules; making 794495 a selection cell through the detector's own
out-of-fold probabilities (kept per candidate in the detector run CSVs) is a candidate
follow-up, as is an untouched final test brain.

### Repeated submissions and earlier-generation access (2026-10-26)

**Motivation (run `precision_20261025_193120_5to8nx13`, 20 generations).** Nine generations
re-measured a candidate the outer evaluator had already seen. Generations 8 and 10 submitted
cached repeats (same bytes) of the candidates validated in generations 4 and 9; generations 13,
14 and 18 restored the accepted split component (caught as `unchanged`); generation 15 submitted
a rewritten merge program whose scores were identical to generation 11's on every TRAIN and
selection cell; generations 16 and 19 submitted cached repeats of the same champion, which the
agent had included as the control arm of a tuning grid and which tied for best on the
selection score. Each repeat returned the validation hits already on record (17 / 4 / 44 for
the champion, four times). Two causes: the host compared a submission only with the accepted
component and only by bytes, and nothing told the agent that its search parent had already
been validated and not promoted (`search_plan.search_parent` carried `status: evaluated` and the
selection score; the training tool reported `cached_from` but not the outer outcome). A third:
`tool_audit.jsonl` holds six denied reads of earlier generations' `training.py` /
`descriptor.py`, after which the agent rebuilt the same program from the hypothesis memory's
prose. Plan: `plans/repeated_submissions.md`.

**Changes.**
- **Identity.** Every measured entry carries `scores_sha256` next to `component_sha256`:
  `candidate_pool.scores_digest` hashes the kind's exact score vectors over the TRAIN
  in-sample state and the selection state (`('train', state)`, `('selection', state)`), so a
  program that reproduces a measured ranking with other bytes is the same candidate. Top-K
  membership (`top_k_sha256`) is not an identity: a scaled variant with the same ranking stays a
  fresh measurement (the promotion follow-up in `test_kind_schedule` relies on that).
- **Repeat detection.** `CandidatePool.validated[kind]` records every outer measurement
  (`mark_validated`: generation, experiment, both digests, promoted; the accepted component is
  registered at generation 0 and every validated submission after its gate decision, ledger
  `submission_validated`). After the `unchanged` check the driver asks
  `pool.validation_of(kind, entry)`; a match by component or by scores ends the generation at
  stage `repeated_submission`: no descriptor inference on validation brains, no validation
  evaluation, ledger `submission_repeat = {generation, experiment, promoted, by}`,
  `validation_gate.skipped = "repeated_submission"`, reason `VALIDATION: Repeated submission:
  ... has the same component | <kind> scores as ... (validated in generation N, promoted | not
  promoted)`, trajectory event `repeated_submission`, decision line `repeated`, report status
  `repeated` (`evolution_report.generation_status`), handoff host status `repeated_submission`.
  Stall accounting is unchanged: fresh TRAIN attempts still count the round, and a repeated
  submission improves nothing, so `stalled_rounds` grows as it did for the duplicates.
- **What the agent sees (status only, never a validation number or the word).**
  `search_plan.search_parent.outer_measurement`, `complementary_candidates[].outer_measurement`
  and `candidate_pool.json` `candidates[].outer_measurement` are `{generation, experiment,
  promoted, by}` or null. A training-tool result for a candidate the outer evaluator already
  measured (cached repeat or a fresh measurement with identical scores) carries
  `outer_measurement` with a note that submitting it again ends the generation as repeated
  (trajectory `outer_measurement_known`). `restore_candidate("best")`, which the submission
  fallback also uses, prefers the best measured candidate the outer evaluator has not seen and
  says so in a `note`; the agent's own explicit submission is never replaced. The generation
  prompt and `artifacts/scorer_rules.md` state the rule and that a tuning round's control arm is
  for comparison, not for submission. The existing guard that no agent-visible plan or pool file
  contains the word "validation" is kept (`test_kind_schedule`), hence the field name.
- **Earlier generations readable.** `earlier_generation_readables(run_dir, gen_dir)` adds, for
  every earlier `genNNN/` of the run, the TRAIN artefact trees `experiments/`,
  `classifier_fits/`, `descriptor_runs/` and the files `scorer.py`, `training.py`,
  `descriptor.py`, `analysis.py`, `rules.md`, `proposal.json`, `search_plan.json`,
  `hypothesis_memory.json`, `train_feedback.json`, `feature_statistics.json`,
  `failure_cases.json` to the reviser's read allowlist (`bind_session_options`
  `readable_paths` / `readable_dirs`; writes stay confined to the current generation).
  `evaluation.json`, `reviser_result.json`, `reviser_prompt.txt`, trajectories and
  `image_evidence.json` of other generations stay closed: they carry validation measurements.
  The file guard also denies `validation_descriptor_runs/` and the legacy
  `descriptor_runs/inference/` subtree in every generation, even under an explicit
  allowlist or a path alias (2026-10-29 fix).
- Not changed: the planner (`next_plan`) and its tuning / exploration cadence, the selection
  protocol, the promotion gate, and the `unchanged` path for a byte-identical accepted component.

**Expected effect.** On `5to8nx13` generations 8, 10, 15, 16 and 19 would have ended as
`repeated` (13, 14 and 18 remain `unchanged`), and in generations 15, 16 and 19 the agent would
have been told before submitting that the champion was already measured and not promoted. The
change creates no better candidates; it stops spending generations and validation evaluations
on known results. No evolution run under it yet.

### Split K = GT positives (2026-10-26, objective v4)

**Motivation.** Run `precision_20261025_193120_5to8nx13` (2026-10-25/26, 20 generations, the
first on the 2026-10 detectors and the rebuilt tables; final validation mean 0.5190 from a seed
of 0.4996) ended with the validation split cells at Precision@1000 of 0.982 / 0.929 / 0.917
(789202 / 794493 / 794491) against a seed of 0.965 / 0.918 / 0.917, while those pools hold
2,783 / 1,759 / 1,820 GT positives (Recall@1000 0.35 to 0.53). Six of twenty generations went
to split: generations 4 and 8 produced the same validation ranking, generation 12 was accepted
(+17 / +11 / 0 hits) and generations 13, 14 and 18 were unchanged resubmissions. The frozen
split detector's own labeled ranking (`notebooks/split_rank_curves.py`, n13, 2026-10-26) shows
where the remaining errors are: precision by labeled rank band on 794491 is 0.917 (ranks 1 to
1000), 0.790 (1000 to 1500), 0.558 (1500 to 2000) and 0.288 (2000 to 2500); at K = positives the
detector scores 0.881 / 0.847 / 0.830 on the validation pools and 0.859 / 0.847 on 794495 /
802449, with recall at precision >= 0.9 of 0.84 / 0.60 / 0.62. A fixed cap of 1000 measured a
window the detector had already solved and hid the band where ranking still matters.

**Rule.** `Budgets` takes a per-kind positive ratio and allows a kind without a cap:
`K = ceil(positive_ratio[kind] x GT positives)`, limited to the cap when the kind has one; a zero
ratio keeps the cap (fixed K), so a capless kind needs a positive ratio. Defaults: merge
unchanged (ratio 2.0, cap 300); split ratio 1.0 with no cap (`--split-k none`), so every split
pool ranks exactly its GT positives and Precision@K equals Recall@K there (R-precision; Manning,
Raghavan and Schütze, *Introduction to Information Retrieval*, 2008, section 8.4).
`--k-positive-ratio` accepts one number for every kind or `merge=R,split=R`; `--merge-k` /
`--split-k` accept an integer or `none`. K = 2 x positives was rejected for split because on
789202 it exceeds the labeled rows (5,566 > 4,975) and the metric collapses to the labeled base
rate of 0.559; K = 1.5 x positives would cap that pool at 0.667. Recall at a precision floor was
considered and kept as a diagnostic idea only: the top of the curve is flat, so the crossing
depth jumps (794493: recall 0.08 at precision >= 0.95 versus 0.60 at >= 0.90).

**What follows.** Agent-facing `budgets` stays one integer per kind: the cap, or for a capless
kind the largest K resolved on a TRAIN pool (`Budgets.kind_budget` / `kind_budgets`), which
`plan_image_scoring` and the feedback reading guide use for the image `selection_k`.
`kind_schedule.mean_k` falls back to the uncounted cells' mean K (infinity with no cells) for a
capless kind, and the fixed-K crowding warning applies per kind with a zero ratio. Versions:
`SCORING_VERSION`, both gate versions, `BOOTSTRAP_VERSION` and `PROTOCOL_VERSION` are
`*-v4-per-kind-k`; `run_records` reads v1 to v4 (`PRECISION_V3` added). Numbers are not
comparable with v3 runs: the split half of the mean falls from about 0.93 to about 0.85 at the
seed, and the next run's seed is the v4 reference. Not changed: unlabeled rows are still never
ranked, and the detector places 3,275 / 39,965 / 92,064 unlabeled rows above the 1000th labeled
row on the three validation pools (same script); a one-sided availability rule for split (one
segment on a GT neuron, the other on none, label 0) is a candidate for extending the labels and
is not implemented.

### Detector-prior ablation `--detector-prior no-score` (2026-10-12)

**Question.** How much of the final development-validation Precision@K comes from the
frozen detector model? Every run so far started from `detector_score` and kept it as a
predictor, so the evolved gains cannot be separated from the frozen ranking. Plan:
[plans/no_detector_score_ablation.md](plans/no_detector_score_ablation.md).

**Rule.** `--detector-prior no-score` keeps the detector-native pools, the detector's
feature columns (computed quantities, not fitted), labels, K, brain roles, budgets and the
promotion gate, and withholds the frozen ranking from everything the reviser, its
scorers, training programs and descriptors see. Replacing only the seed (`--start-from`)
is not this ablation: the column would stay available and the contract invites its use.
The frozen score reached the agent through more than the column:

| Path | Treatment |
|---|---|
| `detector_score` in `table.features` | Dropped in memory after the host measures the frozen baseline (`detector_prior.strip`; table files, digests and `native_pool.py` unchanged); a host-only copy stays on `table.host_detector_score`. Raw pools (2026-11-06) never hold it, so a raw run on raw pools has no frozen baseline |
| `bank_context_available` (1 inside the detector band) | Not registered |
| `row_in_band` in descriptor contexts | Omitted (`ContextCache(expose_band=False)`) |
| Descriptor scopes `pilot` / `boundary` (detector-rank windows) | Refused; `all_cached` only (`DescriptorRuns.allowed_scopes`) |
| Descriptor coverage = band without a labeled extension | `--context-cache` requires every entry to cache all GT-labeled rows, else the run stops before any LLM call |
| Local / image `selection_feature` default `detector_score` | Fails with a message to name another base column |
| Preflight all-missing row sets `detector_score=0` | Only when the column exists |
| Descriptor bank values computed with the score | Separate default bank `descriptor_bank_no_score/`; the frozen default bank is refused |
| Contract and guides mention the score | `detector_prior.NOTICE` appended to the system prompt and seed rules |
| Starting scorer / restored descriptors | Default seed `artifacts/scorer_no_score.py` (constant); sources naming a withheld column, and restored descriptors from a detector-rank scope, are refused |

The constant seed ranks GT-labeled rows by candidate identity, a label-independent
order. The frozen baseline is still measured (first, on the unstripped tables) and
reported as the host-only comparator; `manifest.json` (`detector_prior`),
`dataset_split.json` and the report header record the mode. `frozen` (default) is
unchanged.

**Interpretation.** Compare absolute final validation Precision@K and the per-generation
trajectory against a reference run with the same brains, K and budgets; promotion counts
are not comparable (early promotions over a constant seed are easy). 794495 stays in TRAIN
so the only difference is the prior. Project-specific design; no literature source.

### Labeled extension of the context cache (2026-10-12)

**Motivation (TODO.md "Context cache misses many GT-labeled rows", measured 2026-10-11).**
The context cache holds the top 50,000 detector-ranked rows per brain and kind; rows outside
that band have NaN in every `bank_agent_*` column. Precision@K, however, ranks GT-labeled
rows only, and many of them lie outside the band: 55% of the labeled split rows (34% of the
positives) on the selection brain 802449, 71% of the labeled split rows on 794491, 37% of the
labeled merge rows on 802449. Agent descriptors therefore could not act on exactly the rows
where re-ranking has the most to gain (low detector rank, positive by GT), and the selection
brain measured descriptor gains on a subset of its labeled rows.

**Rule.** `precompute_context_cache --labeled-extension` appends, after the band, the
GT-labeled rows outside it (`segment_on_gt`, the widest availability definition of both
kinds, so the cached rows do not depend on the definition a run selects; sidecars required).
The band block stays first in detector-rank order, the extension follows in ascending row
order. `pilot` and `boundary` scopes read the band block only; `all_cached` reads both.
`bank_context_available` is 1 on band rows only and remains a function of detector rank;
`row_in_band` in the worker context is False on extension rows. Rows the metric ranks all
have a context; unlabeled rows outside the band stay NaN. Nothing about labels enters the
cache: the extension records which rows are GT-labeled (`extension.source`, counts, row
digest), not their labels, and the contexts are the same label-free inputs. A scorer cannot
gain Precision@K from descriptor missingness because every ranked row now has values.

**Implementation.** `ContextCacheBuilder._grow(table, provider, image_reader, rows, tiers,
...)` replaces an entry's row list in place: every full chunk inside the common prefix of the
old and new row lists is kept byte-for-byte (geometry and each image tier), the first chunk
after the prefix is rebuilt, the rest appended, directories swapped atomically, then
`rows.npy`, then the manifest (`extended.common_prefix`, `extended.reason`). `extend_band`
is now a thin caller: it keeps extension rows the larger band does not absorb, so a band
growth after the extension re-reads the extension rows (a few thousand) and nothing else.
`extend_labeled(table, provider, image_reader, labeled_rows, source=...)` is the second
caller; repeating it with the same rows only refreshes the manifest record. Manifest fields:
`band_rows` (unchanged meaning), `extension_rows`, `extension` (`source`, `labeled_rows`,
`rows`, `rows_sha256`). `ContextEntry.band`, `band_rows`, `extension_rows`; `summary()`
adds `extension_rows` / `extension_definition` (shown in `model_environment.json`);
`preflight` reports `extension_rows`. `ContextCache.identity_key` adds the extension row
digest only when an extension exists, so entries without one keep their digest and their
descriptor-bank results; extended entries recompute bank results once (the `all_cached` rows
changed anyway). Cache version unchanged (`candidate-context-cache-v1`; new fields are
optional, old entries read as `extension_rows` 0).

**Cost.** Only the extension rows are read: about 7,000 each for 802449 merge and split,
900 to 2,600 for the other measured cells, the six older-microscope brains not yet
measured (their split pools reach 1.9M rows). At the measured rate (about 18 min per 24k
rows per tier with 16 readers) each cell costs minutes, the eleven brains one to a few hours
serially. Frozen inference (`all_cached`) grows by the same rows, about 15% per brain.

**Build and verification.** One launcher call, one brain per subprocess:

```bash
python -u -m proofreader_evolve.cli.precompute_context_cache --brains 794495 802449 789202 794493 794491 \
  --mcl 100 --readers 16 --band-rows 50000 --labeled-extension
# then 747807 750318 751473 754610 754612 754613 the same way; preflight then shows extension_rows per cell
```

Built 2026-10-13 by the user on n268 (`log_archive/context_cache_labeled_extension_20261012.log`): 22 cells in
8,291 s, 18 entries extended by 40 to 11,649 rows (802449 merge: 11,649, because `segment_on_gt` labels
29,200 merge rows there; 794495 was rebuilt from the current GT the same evening, extensions 52 merge / 1,428 split), the four whole-pool entries unchanged, common prefix = band everywhere, 0 new
image failures, cache 117 GB. Verified the same day (see the evidence log): every GT-labeled row of every
cell is cached, sampled contexts load at both tiers with the right `row_in_band`, preflight reports
`extension_rows` per cell, and two registered descriptors recomputed on 802449 are byte-identical to the
band-only results on all 50,000 band rows. Split numbers after the extension are not comparable with
earlier runs (descriptors reach rows they never saw), so the seed baseline of the next run is the
reference.

### Split cap raised to 1000 (2026-10-12)

**Motivation (run `precision_20261011_235340_phg8xri5`, final state).** With `--split-k 500`
the accepted split scorer saturated the ranked window on every brain. On the selection brain
802449 the champion's out-of-fold Precision@500 was 0.980 and the generation-20 candidate's
0.978 (490 and 489 hits of 500), yet the candidate was accepted on the validation brains
(+30 hits over seven of nine pools); generation 13 passed selection and lost on the
validation brains. The nine validation split pools scored 0.916 to 0.984 at K = 500 while
recalling 10 to 46% of their GT positives. A window that is already 98% positive on the
selection brain separates split candidates by a handful of hits, so selection carried little
signal in the second half of the run.

**Change.** The `--split-k` default is 1000 (500 from 2026-10-09, 100 before). Nothing else
changes: under objective v3 every pool still ranks `K = min(cap, ceil(2 x GT positives))`,
and the merge cap stays 300. Every split pool of the eleven brains in use had at least 1,020 GT
positives (754613; 802449 had 6,393; with the 2026-11-07 raw pools the minimum is 1,048, still
754613), so each ranks exactly 1,000 rows and the attainable
ceiling stays 1.0. The frozen-baseline sweep in `TODO.md` measured lower Precision@1000 than
Precision@500 for the seed (0.86 / 0.74 / 0.71 / 0.89 against 0.88 / 0.81 / 0.76 / 0.89 on
789202 / 794493 / 794491 / 802449); that drop is the headroom the evolved scorer is now
measured on, and the per-pool standard error of a 1,000-row window is smaller. Split numbers
at K = 1000 are not comparable with the K = 500 runs; the next run's seed baseline is the
reference. Runs that want the old window pass `--split-k 500` explicitly.

### Unchanged submissions and descriptor chunk loading (2026-10-12)

**Motivation (run `precision_20261011_235340_phg8xri5`, 20 generations, v2 objective).**
Two generations (14 and 18) ended with the agent restoring the accepted reference and
submitting it byte-for-byte unchanged (`candidate_restored ... no new evaluation`). The host
still ran frozen descriptor inference and the full validation evaluation (about six minutes
each, both already cached) and rejected them as "No sufficient mean Precision@K gain:
0.508852 -> 0.508852", so the ledger, report and hypothesis memory recorded them like any
other rejected candidate. Separately, every generation that submitted a new descriptor paid
about seven minutes per validation brain of frozen inference, serially over nine brains
(generation 16: 7982 s wall, generation 20: 5884 s). A measurement of one brain's inference
(747807 split, the generation-20 image descriptor `838d3ccb5ff9`, 42 batches of 256 rows,
14 sandboxed workers on n268) showed the host, not the workers, as the limit: 944.5
worker-seconds over 114.1 s wall is 8.3 effective workers out of 14; the host thread used
101.8 CPU-seconds, and 105 chunk loads served about 22 distinct chunks because
`ContextEntry._chunk` had no lock (up to four threads decompressed the same 50 MB level-0
chunk at once) and its window of eight chunks was smaller than the span of 14 in-flight
batches. The same path serves the agent's `compute_descriptors` on TRAIN.

**Changes.**
- **Unchanged submission.** After the research check, the driver compares the submitted
  component with the accepted component of the same kind (the other kind always comes from
  the accepted parent). If they are byte-identical it skips descriptor inference
  and the validation evaluation, records `submission_unchanged: true`, a `validation_gate`
  with `skipped: "unchanged_submission"` and equal parent/candidate means, the reason
  `VALIDATION: Unchanged submission: <experiment> is the accepted <kind> component ...`,
  trajectory event `unchanged_submission`, decision outcome `unchanged`, report status
  `unchanged` ("No change submitted (not evaluated)"), search-digest outcome `unchanged`
  (`plotting/plot_search_dynamics.py`) and handoff host status `unchanged_submission`. The parent is retained; `validation` stays `null`, so record readers
  that pair TRAIN with validation measurements skip the generation. A trained-model manifest
  pins its artifacts by digest, so byte equality of the component is equality of the model. A
  changed submission follows the previous path unchanged.
- **Chunk loading.** `ContextEntry._chunk` loads under a per-entry lock with a double check, keeps
  a window of `CHUNK_WINDOW = 12` decompressed chunks (14 workers x 256 rows span at most five
  1024-row chunks in two groups), counts `chunk_loads`, and `release()` clears the window;
  `DescriptorRuns.compute` releases the entry after every run and records `chunk_loads` in the
  run manifest. Before this, each of the 18 validation cache entries kept up to nine decompressed
  chunks (about 250 MB each for level 0) for the rest of the run.
- **Agent guide.** `scorer_rules.md` states that an unchanged reference submission ends the
  generation as `unchanged` with no outer evaluation.

**Measured effect** (same 42-batch slice, n268, 14 workers; before: 114.1 s wall, 101.8 host
CPU-seconds, 105 chunk loads, 8.3 effective workers; after, two repeats: 89.9 / 87.3 s wall,
51.7 / 56.8 host CPU-seconds, 22 chunk loads, 9.3 / 8.9 effective workers; worker-seconds
fell from 944.5 to 839.5 / 776.9 because the workers compete less for CPU). About 23 %
less wall time per brain and half the host CPU; the window is empty after `release()`.
The pool is still host-bound (about 9 of 14 workers in flight): the remaining host work per
batch is serialising 256 contexts and writing their patches (about 49 MB), which holds the
interpreter lock. Logs: `claude_scratch/ab_chunk_lock.out` (before) and `measure_locked.out`
(after) beside the repository, not committed.

**Not changed.** Brain-level parallelism of frozen inference was not added. Scaled to the
run, the fix takes the nine-brain inference of the generation-20 descriptor from about 67 to
about 52 minutes; running brains in separate interpreter processes (threads share the lock)
could at best use all 14 workers, about 40 minutes, because the descriptor itself costs about
3,600 worker-seconds per brain. That residual gain would require forking the multi-GB host
or reloading tables in a subprocess, so it is deferred. Reducing inference to the GT-labeled
rows that the metric uses is recorded in `TODO.md` as an open item (it changes pool-relative
formulas and ties row selection to GT availability). The promotion gate, selection protocol,
candidate pools and descriptor contract are unchanged.

### Per-pool Top-K from GT positives (2026-10-12, objective v3)

**Motivation (evidence from runs `precision_20261011_230334_62sb04xi` and
`precision_20261011_234710_sssj3jpw`, 10 generations each, identical settings).**
Both runs reached the same final mean (0.5039 / 0.5050 from the seed 0.4229), and the
third concurrent run (`precision_20261011_235340_phg8xri5`, 20 generations) sat at 0.509
after 16. At one fixed K = 300 the nine validation merge pools had hard ceilings
`min(positives, K) / K` of 0.030 to 0.293 and three of them (754610, 754612, 754613 with
9, 17 and 9 GT positives) were already at that ceiling, yet carried one third of the
merge weight. The merge mean could therefore not exceed about 0.17, and the late
generations of both runs were rejected with gains of one or two hits "within
resampling noise" (gen 7, 8, 9 of `sssj3jpw`; gen 10 of `62sb04xi`). The 2026-10-09
`label_availability_warning` already flagged 754613 (K above half of its 449 labeled
rows). TODO.md items "K for three-valued runs" and "Merge validation cells" asked for
K scaled to positives.

**Rule.** `--merge-k` / `--split-k` become per-kind caps. Every pool (brain x kind)
ranks its own `K = min(cap, ceil(--k-positive-ratio x GT positives in that pool))`
(default ratio 2.0; 0 restores one fixed K per kind), so every counted pool has the same
attainable ceiling `1 / ratio` when the ratio binds. Pools with fewer than
`--min-positives` GT positives (default 20 then; 10 since 2026-11-08, see the change log) are
still scored, traced and reported, with
`in_mean: false`, but are excluded from the promotion mean, the paired bootstrap and the
kind headroom used by the adaptive schedule. The mean is taken per kind over the counted
brains and then over kinds; with every pool counted this is algebraically the former
equal-brain mean of per-brain kind means, so fixed-K runs (`--k-positive-ratio 0
--min-positives 0`) reproduce the v2 numbers. Both inputs are label counts, so every K is
fixed for the run and the "fixed benchmark" identity check (`requested_k`, `effective_k`,
`positives`, now also `in_mean`) still applies between parent and candidate. With the
current tables: validation merge K becomes 162 / 152 / 172 / 124 / 176 / 58 on
747807 / 750318 / 751473 / 789202 / 794491 / 794493 (all ceiling 0.5), the three small
merge pools (K 18 / 34 / 18) are excluded, every split pool keeps the split cap (500 then,
1,000 since the same day's cap change; 1,020 to 6,393 positives), the selection brain
802449 merge keeps K = 300 (825 positives) and the
auxiliary TRAIN brain 794495 merge drops to 228 (114 positives; scored only under
`--selection-protocol in_sample`).

**Implementation.** `fixed_pool_scoring.Budgets` (a `Mapping`: `budgets[kind]` is the cap,
`k_for(kind, truth)`, `in_mean(truth)`, `describe()`, `resolve(banks)`; plain `{kind: K}`
dicts coerce to fixed-K budgets that count every pool). `rank_metrics` and
`selection_protocol.partitioned_rank_metrics` take the resolved K and an `in_mean` flag
and record it; `evaluate`, `paired_bootstrap`, `SelectionProtocol` (fold budgets and
`score_report`), `feature_ablation.measure_ablation`, `TrainingExperiments._k` (descriptor
plan/compute/cache keys, inference and the ablation identity's `k_rule`) and the driver's
`_restore_descriptors` resolve K per table; the research-evidence and ablation identities
record the `Budgets` description instead of one K per kind, and `plan_image_scoring` compares
the literal `selection_k` with the kind's K budget (reported as `k_budget`, formerly `scoring_k`). `aggregate_precision` returns
`per_kind_precision`, `per_brain_precision` (over counted cells), `excluded_cells` and
`macro_precision`; `paired_bootstrap` returns `excluded_cells` and averages kind-first over
counted cells. `kind_schedule.headroom` skips excluded cells and saturation uses the mean
resolved K of the counted cells (`kind_schedule.mean_k`). The driver emits `pool_budgets`
(every pool's positives, cap, K, membership) and `pool_budgets_excluded`, refuses to start
when every TRAIN or evaluation pool of a kind is below the floor, keeps the crowding
warning only in fixed-K mode, and records `budgets` (`caps`, `positive_ratio`,
`min_positives`, `k_rule`, `mean_rule`) and `pool_budgets` in `manifest.json`. Agent-facing
TRAIN feedback keeps `budgets` as the per-kind caps (the `selection_k` literal for image
scoring), adds `k_rule`, exposes `in_mean` per cell and explains `requested_k` in the
reading guide. Versions: `SCORING_VERSION`, the gate versions, `BOOTSTRAP_VERSION` and
`selection_protocol.PROTOCOL_VERSION` are `*-v3-positive-scaled-k` (`*-v4-per-kind-k` since
2026-10-26, see "Split K = GT positives"); `run_records` reads v1, v2
and v3 (`PRECISION_V2` added) and the
report shows `in_mean` per cell and the K rule. Numbers are not comparable across
versions; the two 2026-10-11 runs remain v2 records.

**Not changed.** Candidate pools, labels, the scorer contract, classifier training, fold
construction, the bootstrap draw procedure, the point gate's margin, kind scheduling rules
other than the headroom inputs, and all agent tools. Per-cell `requested_k` was already the
quantity every consumer read, so no agent-visible file format changed shape.

### Three-valued labels throughout (2026-10-09, supersedes the report-only step below)

Every table's label is now three-valued: 1 = error, 0 = no error confirmed by GT,
NaN = not judgeable by GT (the availability sidecar marks the row unavailable).
`label_availability.apply` loads the required sidecar of every TRAIN, selection and
validation table right after loading and replaces `table.truth` with the float
1 / 0 / NaN array (`three_valued`); a missing or mismatched sidecar stops the run and
blocks `cli.preflight`. Definitions are fixed: split `segment_on_gt`, merge
`near_gt_150`. The `--label-availability` and `--availability-merge-definition`
flags, `availability_metrics`, `report_availability` and the `*_available` report
fields are removed; there is no binary mode.

- Scoring (`fixed_pool_scoring`): scorers still return one finite score per row, but
  `rank_metrics` ranks GT-labeled rows only (same key tie-break) and reports
  `n_labeled` / `n_unlabeled`; effective K = min(K, labeled rows). `paired_bootstrap`
  draws Poisson weights over labeled rows only. `labels_sha256` hashes NaN as -1
  (identical to the old digest for 0/1 arrays); `acceptance` also pins `n_labeled`.
- Selection (`selection_protocol.partitioned_rank_metrics`): ranks labeled rows per
  fold; fold budgets are proportional to labeled held rows. Internal folds require both
  classes among labeled fitting rows.
- Training (`classifier_training`, `classifier_train_worker`): `X`/`y`/`groups` hold
  labeled rows only; `y` stays 0/1. A `fit` that explicitly declares `X_unlabeled`
  also receives predictors (no labels, no images) of a deterministic sample of up to
  100,000 NaN rows per TRAIN brain (`UNLABELED_ROWS_PER_BRAIN`); `predict` is
  unchanged and scores every row.
- Diagnostics: training examples, the boundary panel, failure-case pairs, branch
  comparisons, coverage, ablation and image coverage use labeled rows only;
  whole-pool feature statistics and descriptor summaries add `unlabeled_count`.
  TRAIN feedback shows `n_labeled` / `n_unlabeled` and explains the labels; the
  classifier guide, scorer rules, feature-discovery and descriptor guides were updated.
- The mask itself is not attached to tables; only NaN in `truth` carries it, and
  `truth` never reaches scorers, `predict`, feature frames or descriptors. Because
  every ranked row is GT-available, a feature that only proxies GT coverage cannot
  raise Precision@K.
- Versions: `native-precision-at-k-v2-three-valued`,
  `mean-validation-{precision,bootstrap}-v2-three-valued`,
  `paired-poisson-bootstrap-v2-three-valued`, `grouped-cv-precision-v2-three-valued`.
  Older runs are not comparable and cannot be resumed under the new contract; they
  were not re-evaluated.
- K: labeled rows per cell are small (e.g. 794493 merge 2,363; 754613 merge 449), so
  the run emits `label_availability_warning` when K exceeds half the labeled rows of a
  cell. Defaults changed to `--merge-k 300 --split-k 500` (from 100 / 100) after a
  frozen-baseline K sweep (TODO.md, log `notebooks/log/three_valued_k_sweep.log`); the
  split cap was raised to 1000 on 2026-10-12 ("Split cap raised to 1000" above).

Tests: `tests/test_label_availability.py` (apply converts, requires and verifies the
sidecar; NaN-safe digest; NaN rows never ranked and do not change metrics; effective K
capped by labeled rows; bootstrap over labeled rows; per-fold labeled ranking; scorer
inputs; diagnostic examples labeled), `test_classifier_training` (fit gets labeled rows
and optional `X_unlabeled`), `test_preflight` (missing sidecar blocks). Driver tests
use `tests/label_fixture.py`, which marks mocked tables fully labeled.

### Label availability sidecars, report-only (2026-10-09, superseded the same day)

The native labels are binary, but GT covers only the traced neurons of each brain, so
most label-0 rows mean "no GT here", not "no error" (positive-unlabeled data). Measured
with `scripts/evaluable_precision_test.py` on the five current brains: only 0.4-11% of
split candidates and 1-12% of merge candidates touch GT; every positive does. The
frozen detector's split Precision@2000 is 0.025-0.43 over all rows but 0.66-0.85 over
GT-available rows, and the difference tracks the share of available rows in the Top-K
(794491: 3.3%), so the native metric partly measures GT proximity. See also
`notebooks/merge_label_shadow_findings.md` (merge labels are conservative).

- `harness/label_availability.py` defines availability (`gt-available-v1`): split =
  both segments carry a GT node label; merge `segment_on_gt` = the candidate segment
  does, `near_gt_150` = and the junction lies within 150 um (the frozen policy's claim
  radius) of a GT node. Labels plus availability give a three-valued label
  (1 / 0 / unavailable = NaN).
- `cli/precompute_availability.py` writes one sidecar per table BESIDE the table
  directory (`<table_digest>.availability/`), so table digests, tables and context
  caches stay valid. Write and load both check row count, candidate keys,
  `pool_sha256`, `labels_sha256`, the table's source-cache identity, a file checksum,
  and that every positive row is available; a mismatch raises, a missing sidecar is
  simply absent.
- `run_precision_evolution --label-availability report` (default; `off` disables)
  attaches sidecars to the VALIDATION tables only and `fixed_pool_scoring.evaluate(...,
  report_availability=True)` adds `precision_available` (Top-K after restricting the
  ranking to available rows, same tie-break), `available_in_top_k`, `n_available` and
  `available_fraction` per cell, plus `macro_precision_available` when every cell has
  them. `--availability-merge-definition` selects the merge definition
  (default `near_gt_150`). The manifest records mode, version, definitions and
  sidecars; `report.html` shows the extra columns.
- Not changed: native Precision@K, `acceptance`, `paired_bootstrap`, the promotion
  gate, TRAIN/selection evaluation and everything the reviser sees. The mask never
  reaches a scorer, a fitted model, feature frames or descriptors. Past runs were not
  re-evaluated.

Tests: `tests/test_label_availability.py` (definitions; sidecar beside an untouched
table; missing sidecar; rejected positive-unavailable write; changed labels, reordered
keys, other source cache and tampered arrays rejected on load; native fields
unchanged when annotated; available-only ranking; fewer available rows than K;
aggregate omitted for partial annotation; scorer inputs unchanged).

### Reliability fixes after run `precision_20261008_001127_bqp8vmtv` (2026-10-08)

Three ways a generation could lose work it had already measured, each seen once in that
run, are closed. None changes measurement, selection or promotion.

- **Research declaration is bounded, not validated fail-closed.**
  `hypothesis_memory.sanitize_research` replaces `validate_research`: unknown fields are
  dropped, identifiers normalised to letters, digits, `_` and `-`, texts clipped to 1,500
  characters, feature columns deduplicated and cut to 64; a declaration without a usable
  `hypothesis_id` is simply absent. `read_proposal` never raises on it. Generation 16 had
  finished with a measured, restored merge candidate and failed on an extra `outcome` key.
- **Submission fallback.** If the final `scorer.py` does not match a measured snapshot
  (an untested last edit, or a session the SDK ended with `error_max_turns`), the driver
  restores the generation's best measured candidate and submits that, recording
  `submission_fallback` in the ledger and trace; with nothing measured the generation
  fails as before. `error_max_turns` is no longer an error in `revise`; other SDK error
  subtypes still are. Default `--reviser-max-turns` 40 → 60. Generation 15 had measured
  six candidates of a new information source and was discarded at its 41st tool call.
- **Grids stop at the first execution error of their program**, in `train_classifier` and
  `search_parameters`; the reply carries `stopped_early` (the failing experiment, its error,
  how many configurations were skipped and not charged). The worker-kill message now says
  that signal 9 almost always means the address-space cap. Default
  `--classifier-memory-mb` 8192 → 16384 and the same cap now applies to fixed-pool scoring
  (`fixed_pool_scoring.evaluate(memory_mb=...)`, previously a hard-coded 8192 for
  prediction); every worker signature defaults to `model_execution.DEFAULT_MEMORY_MB`. Generation 17 had run four grid cells into the same kill, 2 h 10 min.

Tests: `tests/test_research_handoff.py::ResearchSanitizerTests`,
`tests/test_submission_fallback.py` (fallback after the turn cap; failure preserved when
nothing was measured), `tests/test_classifier_training.py::test_grid_stops_after_the_first_failed_fit`
(one fit, one skipped configuration, kill message).

### Context cache band growth and older-microscope brains (2026-10-08)

The cached band was 20,000 detector-ranked rows per brain and kind. Measured on the
two completed runs: 44% of 802449's split positives, 23% of 794491's and 53% of
794493's sit inside that band; the evolved scorer's Top-2000 on 802449/split drew
only 24 of 2,000 rows from outside it (detector rank max 33,049) and still missed
60% of the in-band positives, so the band was not the binding constraint. A moderate
growth to 50,000 rows (about 2.4× the rows after per-pool caps, about 40 GB on disk,
descriptor runs about 2.5× longer and within the 1,800 s per-call budget) was chosen
over 200,000 (about 120 GB, 30–50 min per descriptor run).

- `ContextCacheBuilder.extend_band(table, provider, image_reader, band, tiers)`
  grows a complete entry in place: the band order is a deterministic prefix order,
  so leading full chunks of the geometry and of every cached image tier are kept
  byte-for-byte, the trailing partial chunk is rebuilt and new chunks are appended;
  only the new rows are read from the fragment graph and the image source.
  Directories are swapped atomically, then `rows.npy`, then the manifest
  (`extended.from_rows`, per-tier `extended_from_rows`). Readers holding the previous
  manifest keep working. A changed band selection, chunk size or band order, or a
  missing image reader for an entry with image tiers, raise and ask for `--force`.
- `ContextCacheBuilder.build` routes to `extend_band` when a complete entry has fewer
  rows than `min(--band-rows, pool)`; bands never shrink. `precompute_context_cache
  --band-rows 50000` therefore upgrades existing entries and builds new brains alike.
- `ContextCache.identity_key` already includes `band_rows`, so descriptor bank entries
  computed on the 20,000-row band are recomputed once (minutes) and never mixed with
  the larger band.
- Older-microscope brains: feature tables exist for 747807, 750318, 754610, 754612
  and 754613 (751473 has a dataset cache but no tables yet; 754611 has no GT), and
  `configs/image_alignment.json` carries their image sources, so the same command
  caches them. They are 5–12 M fragments each, so one brain at a time.

Tests: `tests/test_descriptor_compute.py::ExtendBandTests` (grow 6 → 12 rows with
4-row chunks: kept, rebuilt and appended chunks for geometry and both tiers, reader
view, identity change, reuse at equal or smaller band, rejected selection change and
missing reader; CLI pass-through of `--band-rows`).

### Limit increases after two completed runs (2026-10-07)

Policy: where an agent-facing bound was observed to clip, park or reject work in the
completed runs `precision_20261005_114814_zxsbw5pj` and `precision_20261007_112554_t33clknu`,
raise it within a range the context budget tolerates; leave protocol constants (K, margin,
gate, validation access) and budgets that were nowhere near use alone.

| Bound | Evidence | Change |
|---|---|---|
| SDK file-read cap (25,000 tokens) | 13 of 34 `train_classifier` results (above about 50 KB) were parked on disk by the CLI; 4 reads of parked files failed at the cap | `CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS=100000` in `reviser_session.anthropic_api_env` (equal to the MCP cap) |
| Feedback budget 96 KB | 6 of 10 generations pruned to 1–2 examples per group with columns dropped; files 84–95 KB | `MAX_FEEDBACK_BYTES = 128_000` |
| Hypothesis snapshot 20 KB / 5 records | 1–5 records omitted per generation from generation 5 on | `SNAPSHOT_BYTES = 40_000`, `SNAPSHOT_RECORDS = 8` |
| Handoff 300 characters / 3 items | 5–8 clips per generation; 4–5 items written in most sessions | `HANDOFF_TEXT = 600`, `HANDOFF_LIMIT = 5` |
| Descriptor `feature_names` ≤ 16 | programs reached 14–15 names | `MAX_NAMES = 32` |
| Read access | 5 denied reads of the generation's own `experiments/attempt*/` files and `classifier_fits/*/worker.log` (TRAIN-only host output; checked for validation content) | `readable_dirs` in `make_guard` / `bind_session_options`: `experiments/`, `classifier_fits/`, `descriptor_runs/` of the current generation, regular files only, never writable |
| `research.failure_mode` / `prediction` ≤ 600 | same submission-time hard check that failed two generations for `strategy` | `RESEARCH_TEXT = 1500` |
| Reviser turns default 24 | every run passed 40; sessions used 20–46 | `DEFAULT_REVISER_MAX_TURNS = 40`, then 60 on 2026-10-08 after an exploration round needed 44 tool calls |

Also: the prompt now says to Read a file before Edit/Write (7 and 11 rejected edits per
run) and names the readable directories; the analysis worker's size message reports the
real limit. Not changed: inspections (8), 3D analyses (8), evaluation units (8), descriptor
wall budgets, classifier and policy time budgets (usage far below), and all protocol
constants. The CLI's ~50 KB parking threshold is internal and not configurable.

### Branch-aligned feedback and research handoff (2026-10-06 / v17)

Version `branch-feedback-handoff-v17` changes what the reviser is shown, not how
candidates are measured, selected or promoted.

- **Branch-aligned feedback.** The driver previously built `train_feedback.json`
  examples and `failure_cases.json` from the accepted parent's selection
  measurement even when the generation's search parent was another archived
  branch, so the agent edited branch B while studying A's errors. Now the driver
  loads the assigned branch's stored selection state (`selection_state.npz` in its
  snapshot; the accepted state when the branch is the reference or has no stored
  measurement) and builds both files from it. `train_feedback.json` gains
  `search_branch` (experiment, `same_as_accepted`, selection metrics), its
  `ranking_delta` is branch minus accepted and its format is `stratified-train-v5`
  (per-attempt `feedback.json` stays `stratified-train-v4`); `failure_cases.json` gains `branch`
  and `branch_vs_accepted` (`failure_cases.branch_comparison`): per-cell counts
  and up to eight `candidate_ref`s each of positives the branch newly finds,
  loses, or misses together with the accepted scorer; when the branch is the
  accepted scorer the block only says so, since the matched pairs already
  describe its misses. TRAIN only; no new budget.
- **Research handoff.** `proposal.json` accepts an optional `handoff`
  (`hypothesis_memory.sanitize_handoff`): up to five `open_questions`, up to
  five `evidence` items with a `supports` / `contradicts` / `mixed` verdict and
  conditions, and a `next_experiment` with `what`, `discriminates` and `units`;
  600 characters per text (three items and 300 characters until 2026-10-07).
  Bounds are enforced leniently (2026-10-07): unknown
  fields are dropped, lists cut to the limit, texts clipped, verdict variants mapped by
  stem (`supported`, `refuted`) and other verdicts recorded as `mixed`, extra
  evidence fields folded into `conditions`; the adjustments are
  noted in the trace and ledger (`research_handoff.adjustments`) and a malformed
  handoff never fails the generation. The handoff is not part of the experiment:
  `read_proposal` accepts and discards the key, so attempt entries, the candidate
  pool and the ledger never carry it; the driver reads it from the file once per
  generation. After each generation the driver stores the handoff
  of the final `proposal.json` in the hypothesis record next to host facts
  (submitted experiment, selection score, promoted) and marks it promoted when
  the submission replaces the reference. The next session's
  `hypothesis_memory.json` starts with `handoff`: at most three records, the
  assigned branch's lineage first. Agent text is never rewritten by the host.
- **Not done.** Deferring the full-TRAIN fit to submission (compute saving with a
  snapshot-identity change) and host-planned descriptor scopes were reviewed and
  left as they are; the scope guidance stays in the guide.

Tests: `tests/test_research_handoff.py` (handoff validation and proposal
parsing; memory storage, cap and lineage ranking; a two-generation driver run
where the first session's handoff reaches the second with `promoted: true`) and
the extended rejected-branch test in `tests/test_train_search.py` (feedback and
failure cases of an unaccepted branch, `branch_vs_accepted` counts, no heldout
wording).

### Adaptive kind allocation (2026-10-05 / v16)

Version `adaptive-kind-allocation-v16` changes which kind a generation revises;
scoring, selection, the promotion gate and the per-kind exploration logic are
unchanged. Motivation: in `precision_20261005_114814_zxsbw5pj` strict rotation
spent five of ten generations on merge for a total validation gain of 0.0065
while five split generations gained 0.048. Merge had almost no room: on the
accepted scorer the equal-brain mean of `min(positives, K) / K - precision` was
0.017 for merge (789202 has 62 merge positives, a cap of 0.031 at K = 2000)
against 0.66 for split.

- **Inputs (`harness/kind_schedule.py`, host-side).** Per kind: headroom, the
  equal-brain mean remaining precision on the accepted parent's development-
  validation cells (since 2026-10-12 over the counted cells only, each at its own
  resolved K; see "Per-pool Top-K from GT positives"); momentum, the mean validation point gain over the
  kind's last two scheduled generations (since 2026-11-01 whether or not the gate accepted the
  candidate; before, rejected generations counted as zero; a failed generation without a
  measurement counts as zero); generations since the kind was last scheduled; pause and pending state
  from the candidate pool.
- **Rules, in order (updated 2026-11-05).** (0) initial exploration: each active kind
  gets one generation before any kind repeats; failed generations count as an opportunity,
  and headroom breaks ties among untried kinds. (1) floor: an active kind not revised in the last
  `floor_every - 1` generations (`--kind-floor-every`, default 4); (2) a kind with a pending
  promotion follow-up or investigation (deferred intact during initial exploration or a floor allocation); (3) momentum: the largest
  momentum among unsaturated kinds; (4) headroom: the largest headroom. A kind
  whose headroom is below half a Top-K hit is saturated and only reaches a
  generation through rules 0, 1 and 2.
- **Wiring.** `CandidatePool.next_plan(order=...)` takes the ordered kinds and
  plans the first non-paused one; with `--kind-schedule alternate` (or a single
  kind) the previous rotation is used. The default `--generations` is now 15; the
  recommended run uses 20 with early stopping unchanged.
- **Records and blindness.** The ledger row and run trajectory carry
  `kind_allocation` (rule, chosen kind, per-kind headroom, momentum, generations
  since, saturation); the manifest records `kind_schedule`. The agent-visible
  `search_plan.json` gains only `allocation_rule`, a rule name; no headroom or
  gain number reaches an agent-visible file, and the TRAIN-archive guard tests
  still apply.
- **Caveat.** Momentum feeds development-validation outcomes back into
  scheduling, as promotion follow-ups already did; it does not make development
  validation an untouched test. The allocation is faithful to the equal-kind
  mean objective: when merge cannot move the mean by more than 0.017, more merge
  generations cannot raise the score; a run that values merge quality for its
  own sake can lower `--kind-floor-every` or use `--target-kind merge`.

Tests: `tests/test_kind_schedule.py`: rule-level cases (headroom, momentum with
rejections as zero until 2026-11-01 and from point gains since, floor, pending follow-up, saturation, pauses) and driver runs
on a two-kind fixture where merge is saturated at the seed: adaptive scheduling
yields split, merge, split, split with rules initial_exploration, initial_exploration,
pending_followup, momentum; strict rotation alternates; agent-visible files contain no
allocation numbers.

Since 2026-11-05, performance stagnation is separate from coverage diversity:
new positive hits and improved slices still retain specialists, but do not alone reset
stall counters. AUROC improvement accumulates from the last progress checkpoint until
it reaches 0.0005; other objectives retain the positive-gain rule. The checkpoint and
tolerance are saved in `candidate_pool.json`. This is a scheduling heuristic, not a
significance estimate or an added promotion gate. New accepted references still reopen
their kind for the existing bounded follow-up.
`--start-from` seeds a new run rather than restoring the prior ledger or pool state;
initial opportunities and the cumulative-progress checkpoint restart in that run.

### Bootstrap promotion gate (2026-10-05 / v15)

Version `bootstrap-promotion-gate-v15` changes only the outer promotion decision.
Motivation: in run `precision_20261005_114814_zxsbw5pj` generations 1, 7 and 9
were promoted on mean validation gains of +0.0003, +0.00008 and +0.00008 whose
95% paired-bootstrap intervals contained zero; generation 7 also carried a
negative TRAIN ablation (-0.004) and still replaced the parent, and every
promotion scheduled a same-kind follow-up generation.

- **Rule (`fixed_pool_scoring.bootstrap_acceptance`).** The candidate must beat
  the accepted parent's mean Precision@K (the equal-brain mean at the time; since
  2026-10-12 the kind-first mean over counted pools, see "Per-pool Top-K from GT
  positives") by more than
  `--precision-margin` (the unchanged point test with its benchmark identity
  checks) AND the lower bound of the two-sided (1 - alpha) paired
  Poisson-bootstrap interval of that mean delta must exceed zero
  (`--bootstrap-alpha`, default 0.05; `--bootstrap-draws`, default 1000; seed =
  generation). A missing or failed interval never promotes.
- **Modes.** `--promotion-gate bootstrap` (default) or `margin`, the previous
  point-estimate rule with the interval logged only. Tiny-fixture tests use
  `margin`, because a resampled 3-row pool cannot separate any gain from zero.
- **Records.** `validation_gate` carries `mode`, `version`
  (`mean-validation-bootstrap-v1` or `mean-validation-precision-v1`),
  `point_gate`, `bootstrap_gate` (`alpha`, `lower_bound`, `upper_bound`,
  `passed`, `binding`) and the full `paired_bootstrap`, which now reports
  `alpha`, `macro_delta_ci` and per-cell `delta_ci` next to the legacy
  `macro_delta_ci95`. The manifest's `promotion_gate.mode` and
  `promotion_gate.bootstrap.affects_decision` state the rule in force;
  `search_version` is `bootstrap-promotion-gate-v15`.
- **Consequences.** A candidate rejected by the interval keeps the existing
  rejection semantics: it stays in the TRAIN archive when its TRAIN score
  qualifies, never becomes the accepted parent, and schedules no promotion
  follow-up. The interval measures row-resampling noise on the fixed pools only;
  it does not turn development validation into an untouched test, and it does
  not model neuron-level dependence or scorer nondeterminism.
- **Cost.** 1,000 draws over six synthetic cells totalling 425,142 rows took
  21 s on n257 (Python loop over draws; rank orders are precomputed once).

Tests: `tests/test_bootstrap_gate.py`: on a 4,000-row synthetic pool one extra
Top-K hit (+1/K) passes the margin gate and fails the bootstrap gate, a clear
gain passes, missing or mismatched intervals fail closed, and driver runs in
both modes record the new fields and schedule no follow-up after a bootstrap
rejection.

### Agent descriptors over a cached candidate band (2026-10-04 / v14)

Version `agent-descriptor-compute-v14` changes how the agent reaches fragment
geometry and pixels, not how candidates are selected or promoted. Two measured
facts motivate it: in `precision_20261003_190054_96ng6ehh` the agent ran 3D
analysis three times on twelve sites and never scored an image quantity, and
every descriptor it wrote (about 56 across two runs) was computed on at most
16,000 rows under a per-evaluation time budget and then discarded. The cause is
structural: image and local-geometry features could only enter through
`LOCAL_IMAGE`/`LOCAL_CONTEXT` declarations extracted inside each evaluation,
with cold cloud reads, per-call byte and time budgets, caches keyed by the whole
program hash, and no step that shows a quantity's distribution before it is
committed to a scorer.

- **Context cache (`harness/context_cache.py`, `cli/precompute_context_cache.py`).**
  Once per brain and kind, the host stores the raw context of the top
  detector-ranked band (default 20,000 rows, ties by candidate key): the
  fragment neighbourhood at 50 um / 256 nodes with the existing whitelisted
  fields, and image patches at level 1 / 30 um and level 0 / 16 um, both for the
  whole band (level 0 covered only the first 4,000 rows until 2026-10-05; see the
  level-0 extension entry in the evidence log). Entries live under
  `proofreader_evolve/context_cache/<brain>/<kind>/<pool_sha256>/`, outside the
  hashed feature-table directories, and bind to the pool, `features.pkl`,
  source-cache and image identities. No labels, GT, absolute coordinates or
  persistent IDs are stored; failed patch reads are recorded as unavailable
  rows. Nothing in the cache is a feature. `precompute_context_cache --extend-tier
  level0` grows a tier of complete entries in place (`ContextCacheBuilder.extend_tier`):
  leading full chunks are kept, the trailing partial chunk is rebuilt, new chunks are
  appended, the tier directory is swapped atomically and the manifest rewritten last;
  fragment node positions come from the cached neighbourhoods and the reader's
  anchor midpoint. Descriptor-bank identities include only the tier a descriptor
  reads, so extending level 0 leaves cached level-1 and geometry results valid.
  `--band-rows 50000` grows the band in place (2026-10-08) and `--labeled-extension`
  appends the GT-labeled rows outside the band after it (2026-10-12,
  `ContextCacheBuilder._grow` / `extend_labeled`; see "Labeled extension of the
  context cache"), so an entry is the detector band followed by that extension.
- **Descriptor contract (`harness/descriptor_contract.py`).** The agent edits
  `descriptor.py`: a literal `DESCRIPTOR = {kind, inputs, image_tier,
  feature_names}` and `describe(context)` receiving the same context schema as
  `analyze(context)`. At most 16 names per submission (32 since 2026-10-07); results register as
  `bank_agent_<name>` columns.
- **Pool-scale compute (`harness/descriptor_runs.py`, worker mode `describe`).**
  `compute_descriptors({"scope"})` runs describe over `pilot` (512 rows),
  `boundary` (2,000 rows each side of K) or `all_cached` for every TRAIN brain in
  up to `--descriptor-workers` (default: available CPUs minus 2) single-threaded
  sandboxed workers, 256 rows per batch, under one wall deadline
  (`--descriptor-wall-seconds`, default 1800; `--descriptor-generation-wall-seconds`,
  default 5400). Each row is evaluated twice and must agree; infinities fail the
  call; a failure in any batch registers nothing. Results are cached in
  `descriptor_bank/` by descriptor code hash, cache-entry identity and scope, so repeats
  cost nothing across generations and runs. The reply carries label-conditional
  TRAIN quartiles, finite fractions and coverage; `plan_descriptor_run({})` times
  64 rows first and extrapolates. One uncached call costs one evaluation unit.
- **Registration and use.** Registered columns join the in-memory predictor
  frame of every TRAIN table, so `feature_statistics.json` (recomputed when the
  registry changes), formulas, `training.py` programs and
  `evaluate_feature_ablation` see them without any declaration.
  `bank_context_available` marks the detector band; rows outside the cache are NaN.
  Frozen model manifests now record their exact input `columns`, prediction
  reindexes to them, and a candidate that references unregistered descriptor
  columns is rejected before validation.
- **Inference on other brains.** At submission the host computes every
  referenced descriptor on the validation brains' cached contexts (cached by
  code hash) before the outer evaluation; those values never enter feedback.
  Since 2026-10-12 the chunk window of each cache entry is loaded under a lock and
  released after each run (see "Unchanged submissions and descriptor chunk loading").
  Accepted scorers that reference descriptors save `descriptors.json` (code and
  specs) beside `best_scorer.py`; a resumed run restores and recomputes them
  before the seed evaluation and refuses to start without `--context-cache`.
- **Agent surface.** `descriptor.py`, `descriptor_guide.md` and
  `artifacts/descriptors/` (readable examples ported from earlier agent code,
  with the outcome each one measured; not precomputed columns) are added to each
  generation when a context cache is attached. `model_environment.json` lists
  workers, wall budgets, cached rows and tiers. Feedback prunes all-missing
  columns before shrinking examples and allows 128 KB (48 KB before 2026-10-05, 96 KB
  until 2026-10-07).

Without `--context-cache` the tools are not offered and the run behaves as v13,
which is the attribution control. The selection protocol, promotion gate, K,
candidate pool and sandbox boundaries are unchanged. Pool-scale label-conditional
statistics make descriptor search against TRAIN labels cheap; the grouped
out-of-fold selection and the outer gate remain the guards.

### Grouped out-of-fold selection on detector-naive brains (2026-10-03 / v13)

Version `grouped-oof-selection-v13` changes how TRAIN branches are ranked, not
how candidates are promoted. It responds to two measured failure modes in
`precision_20261003_004137_sogl3h0d`: the split champion the scheduler kept
returning to reached 0.711 in-sample TRAIN precision and the worst validation of
the run, and TRAIN brain 794495 is the brain both frozen detectors were fitted
on, so every in-sample TRAIN measurement inherits the detector's own optimism.
That run motivates the revision; it does not validate it.

- **Brain roles.** `--train-brains` may list several brains. Selection brains
  (`--selection-brains`, default: every TRAIN brain the frozen detectors were
  not fitted on) provide the official selection score. Remaining TRAIN brains
  are auxiliary: their rows join every fitting set, they are never held out, and
  their in-sample scores are diagnostics only. Validation brains are unchanged
  and still include every eligible non-TRAIN brain (794491 stays in the gate).
  A selection brain that appears in the detectors' training provenance, or TRAIN
  tables without provenance, abort the run; `--selection-protocol in_sample`
  restores the historical full-pool in-sample ranking for attribution runs.
  Roles are recorded in `dataset_split.json`, `manifest.json` and preflight.
- **Fold protocol.** `internal_validation.grouped_folds(selection_brains=...)`
  partitions only selection-brain groups (merge: fragment; split: 500 um blocks
  with fragment purging) into three fixed, label-independent folds. Each
  classifier configuration is refit by the host once per fold on fitting rows
  plus all auxiliary rows (`fit_rows`, `random_seed=fold`), predicts its held
  rows, and only then is fit on all permitted TRAIN rows to produce the frozen
  candidate. Fold models stay under `classifier_fits/fitNNN/selection_folds/`
  and never enter `model_artifacts/`. The fit worker receives an optional
  label-free `groups` keyword (source brain per training row) when `fit`
  declares it.
- **Official score.** `selection_protocol.partitioned_rank_metrics` ranks
  out-of-fold scores inside each fold with largest-remainder fold budgets that
  sum to K and reports summed TP over K as `grouped_cv_precision`; fold scores
  are never pooled into one global ranking because fold models can differ in
  scale. Formulas are scored once under the same partition and budgets and are
  labelled descriptive. The score becomes the entry's `target_precision`, so the
  candidate pool, tune/grid winners (`_best`), specialist coverage
  (`TrainingCoverage` on selection brains), hypothesis evidence and stall
  counters all use it (since 2026-11-02 the entry's `target_objective`, the configured
  statistic, with `target_precision` kept beside it). Every selection cell also carries
  every rank statistic (`harness/rank_statistics.py`, 2026-11-01 as diagnostics, 2026-11-02 as
  the configurable objective: precision at ceil(K/2) and at 2K under the same fold budgets,
  their mean with precision at K, tie-aware average precision, AUROC and partial AUROC, each
  weighted by fold positives) and the report a per-kind `per_kind_statistics` summary under
  the objective's aggregation; they reach the feedback, tool results and ledger, and only
  the one named `objective` decides ranking, ablation and the gate.
  `in_sample_precision`, `train` and `train_gate` remain as
  diagnostics; a `selection_gate` records the selection delta against the
  accepted parent (never required for promotion). Each snapshot saves
  `selection_evaluation.json` and `selection_state.npz`; cached restores reuse
  them and spend no fit.
- **Feedback.** `train_feedback.json` (`stratified-train-v4`) takes examples,
  `ranking_delta` and matched failure cases from the accepted parent's selection
  measurement on selection brains (since v17, 2026-10-06: from the assigned
  branch's selection measurement, format `stratified-train-v5`), and shows `parent_train` in-sample metrics
  for all TRAIN brains as diagnostics only. `selection_protocol` in the feedback
  describes the partition, fold budgets and brain roles.
- **Charging.** One classifier configuration costs one evaluation unit, fold
  refits plus the full fit included. A paired feature ablation costs one unit per
  arm (two per comparison, previously six); classifier ablations share the
  selection partition and score only selection brains with the same partitioned
  budgets. Exhausted budgets stop new attempts; nothing falls back to in-sample
  scoring.
- **Baseline diagnostic.** With auxiliary brains present, the host refits
  `artifacts/training.py` per fold on selection rows only and on selection plus
  auxiliary rows and records both official scores in `auxiliary_ablation.json`
  and `baseline.json` (`--skip-auxiliary-ablation` disables it). It informs
  whether auxiliary rows help the seed template; it ranks no branch.
- **Promotion logging.** The gate formula, K and margin are unchanged. Each
  promotion decision additionally records a paired Poisson-bootstrap interval of
  the equal-weight validation delta (`validation_gate.paired_bootstrap`,
  `--bootstrap-draws`, default 200; logging only) so a later revision can set a
  margin from data. Validation score vectors stay in host memory; only intervals
  are written. Superseded on 2026-10-05: the interval is binding by default (see
  the bootstrap promotion gate section); `--promotion-gate margin` restores this
  logging-only behaviour.

Deviation from the written plan: the full-TRAIN fit runs for every classifier
configuration rather than only at submission, because the snapshot/restore
machinery, immutable measured components and `scorer.py` binding all identify a
candidate by its frozen source. The extra cost is one full fit per non-submitted
configuration; selection never reads the full-fit model. The selection score is
repeatedly queried by the reviser and is therefore a development signal, not an
unbiased generalization estimate; outer validation remains the only promotion
authority.

### Measured investigations and immediate follow-ups (2026-10-03)

Version `measured-investigation-followup-v12` addresses two observed behaviors in
`precision_20261002_181737_h5b9t20l`: generations repeatedly deferred image
investigation, and the next split generation did not start from the component
promoted in generation 8. That historical run motivates the change; it does not
validate the revised workflow.

- `ResearchEvidence` records actual TRAIN tool executions, source category,
  candidate/input identity, method fingerprint, observed workspace checkpoint,
  cached/reused status, result artifact and outcome. Geometry and image previews
  are observations. Scores, numerical 3D analyses and paired ablations are
  measurements. Comments, docstrings and formatting are removed from method
  fingerprints; identical recorded input/method identities are reused. Negative
  results count as evidence. Execution verification does not prove semantic
  novelty, useful information gain or improved ranking.
- Two same-kind rounds without fresh measurements trigger a required comparison;
  performance/hypothesis plateaus do so as well. If registered TRAIN images are
  available and have not been compared, require image evidence. The reviser chooses
  a numerical 3D analysis on at least two distinct candidate handles with valid
  pixels, or a paired ablation removing all image inputs. Otherwise any fresh
  paired feature ablation or 3D comparison can complete the assignment. Empty
  outputs, previews, repeated inspections, cached restores, prose and score-only
  parameter tuning cannot complete a comparison. A joint input ablation is a
  measurement but is not evidence of an isolated image contribution.
- A new promoted reference gets the next same-kind explore slot before all other
  branch choices. One fresh measurement from the assigned workspace lineage
  completes it. Cached restores follow their actual source when tracing lineage;
  restoring an unrelated candidate cannot fake descent. Seeds and unchanged
  references do not enqueue follow-ups. There are at most two reserved slots
  (initial attempt plus one retry). If a required investigation coincides, the
  comparison must be measured on that branch. Afterwards the existing three-round
  reference cadence and TRAIN champion/specialist scheduler continue.
- `research_status.json` and compact tool receipts expose live completion status.
  Incomplete required work retains the accepted policy and skips outer validation.
  The default `--exploration-patience 2` separately bounds incomplete investigations
  and consecutive execution-blocked rounds. Their pause reasons differ from
  measured stagnation. `--no-early-stop` disables these pauses, while generation,
  tool and follow-up limits still apply. Successful negative investigations can
  advance measured stagnation; IO/worker failures cannot.

The registry is `research_evidence.jsonl`; per-generation status is saved in the
ledger and human report. It does not expose validation examples, labels or scores
to the agent. The outer mean validation gate, K, candidate pools, model flexibility and
the compact report layout were unchanged by this revision (the mean and the K rule
changed on 2026-10-12; see "Per-pool Top-K from GT positives"). Source declarations
in hypothesis memory remain claims; `observed_sources` records actual tool evidence.

### Failure-driven feature discovery and hypothesis memory (2026-10-02)

Each generation now saves `failure_cases.json`: at most four TRAIN pairs matching
an accepted-parent missed positive with a selected label-0 candidate. Matching uses
detector score and native gap/degree, scaled by whole-pool interquartile ranges.
Near-boundary and farther missed cases are represented; the match distance is
reported. These are diagnostic examples, not balanced substitutes for the full
candidate pool. `inspect_failure_cases({})` fetches their bounded fragment
neighborhoods in one call, sharing the eight-query allowance with individual
inspection. No GT graph or external-brain inspection is added.

`proposal.json.research` optionally declares a stable `hypothesis_id`,
`failure_mode`, `information_source`, falsifiable `prediction` and
`feature_columns`. New prompts request this evidence structure while legacy
proposals remain valid. Models and feature algorithms are still agent-written.
See [the agent guide](artifacts/feature_discovery_guide.md) for the complete schema.

`evaluate_feature_ablation({})` measures full inputs against the same input schema
with the specified columns set to zero, including missing entries. The default
group is all declared local and image features plus their availability columns.
Removing `image_available` also withholds raw patches from both arms. This is
information removal, not literal column deletion. The exact same classifier
program and parameters are refit in both arms. Features constructed only inside
the learner are not automatically exposed as ablatable input columns.

Classifiers use the selection protocol's three fixed TRAIN-internal folds
(auxiliary brains join every fitting set): fragment grouping for merge,
500-um spatial blocks at native representative split anchor midpoints for split.
Any fitting row sharing a fragment with a held row is purged in each fold.
Assignment is label-independent. If grouping/purging leaves insufficient groups
or an unusable fitting class, the comparison is unavailable; there is no random
row fallback. Fit workers receive only fitting rows/labels, and prediction workers
receive held predictors, declared held-row patches and frozen artifacts.
Python/NumPy seeds match between arms;
agent overrides or other RNGs can still affect reproducibility. All original rows
receive one OOF prediction before full-pool Top-K evaluation; fold-model calibration
can differ. These adaptively reused TRAIN folds are not an independent final test.
The original detector/base features remain frozen and may already incorporate
fitting on this TRAIN brain; the OOF protocol applies to the new agent model and
its learned preprocessing, not to refitting the original detector.

Each classifier fold/arm costs one evaluation unit (six per comparison), including
prediction; formulas cost two units and report a descriptive full-TRAIN comparison,
not cross-validation of formula design. Reserve another unit to fit/score the
final full-TRAIN candidate. Successful exact repeats are cached. Failures spend
only started units and do not create a feature conclusion or extra repair allowance.
Fold models stay in diagnostic directories and cannot be submitted as candidates.
The tool leaves the current scorer untouched. No new feature-based promotion veto
is imposed: the existing outer mean-validation gate remains authoritative.

`hypothesis_memory.json` stores agent declarations separately from host evidence:
fresh configurations, repeated rankings, execution failures, exact-code feature
ablations and measured stagnation. Each generation gets a bounded relevant view;
`search_memory` also includes related hypothesis evidence. Successful feature
evidence attaches to candidates only when program and parameter hashes match.
`feature_ablations/ablationNNN/` preserves programs, proposals, identity, predictions,
fold artifacts, logs and results. The run ledger includes `feature_diagnostics`.

Two measured generations without improving a hypothesis's historical TRAIN best,
or two recent successful grouped ablations with no positive increment, lower its
scheduling priority. A stagnant champion triggers exploration; alternative-parent
selection prefers less-stagnant hypotheses before recency and score. Reference
rounds remain reserved and existing positive-coverage/slice retention remains in
place. Failures and cache-only repeats are not negative scientific observations.
The scheduler does not forbid a direction or infer universal failure from one
configuration. Distinct code/family names alone do not establish new information.

### Search controls and proposal example

Defaults: `--train-evaluations-per-generation 8 --candidate-pool-size 5
--candidate-score-tolerance <per objective> --plateau-patience 2 --exploration-patience 2
--explore-every 3`. `--no-early-stop` continues searching until the generation limit.
The tolerance is an absolute difference of the selection objective for near-best
fallback branches only (0.02 for Precision@K, 0.005 for AUROC, 0.01 for partial AUROC and
average precision unless overridden); complementary-positive and slice specialists are exempt.

### TRAIN specialist coverage

`train_coverage.py` matches positive identities using only the loaded TRAIN
tables and measured Top-K indices. It keeps row identities in host memory and
publishes aggregate counts, never IDs or outer evaluation data. The fixed
geometry slices are split representative gap <=25/>25 microns and merge node
degree 3/>=4, plus the whole pool for each brain/kind. Missing geometry remains
in the whole-pool slice; zero-positive slices do not select specialists.
Slice recall is positive hits within the **same global Top K** divided by the
slice's pool-positive count. It is not precision under a separate per-slice K.

After keeping the champion, greedily prefer candidates improving more slice
hit counts, then candidates adding greater equal-brain mean positive recall
relative to the retained union; the selection objective, formula diversity and experiment
order break ties. A candidate finding different positives can qualify even
when its slice scores tie. Lower-scoring candidates with no complementary
positive evidence remain subject to the existing near-best tolerance.
The size limit bounds the archive; it does not guarantee keeping every specialist.

`candidate_pool.json` records `specialist_profile`, retention reasons and
positive-count comparisons with the champion and other retained branches.
`search_plan.json` names complementary candidates with restore IDs. The reviser
can inspect these methods through TRAIN restore/search tools during exploration.
Combining methods is agent-authored and must be evaluated; retaining branches
does not automatically ensemble them. Historical positive coverage and slice
maxima prevent rediscovered cases from repeatedly resetting plateau counters.
The detector-native candidate universe, original K, fitted-detector weights and
validation-mean promotion rule stay fixed.

For a scorer using `PARAMS = {'weight': 1.0}` and referencing `PARAMS['weight']`:

```json
{
  "hypothesis": "Geometry improves the ordering near K",
  "strategy": "Blend the detector score with a normalized geometry feature",
  "family": "geometry-blend",
  "parameter_grid": {"weight": [0.5, 1.0, 2.0]}
}
```

Write this to `proposal.json`, then call `search_parameters({})`. Each distinct
uncached configuration consumes one evaluation. Unknown keys, nonfinite values,
duplicate JSON fields and grids exceeding the remaining budget fail before any
scorer execution. Grid search accepts at most 64 combinations. Restore using
`restore_candidate({"candidate_id":"gen002/attempt001"})`, `"parent"`, or `"best"`.
In tune mode restoration must preserve the assigned formula.

### Agent-authored model training

The agent edits `training.py` with `fit(X_train, y_train, artifact_dir, params)`
and `predict(X, artifact_dir, params)`, chooses any model and preprocessing
supported by CPU libraries, and supplies arbitrary JSON settings in
`proposal.json.classifier.parameters`. There is no model whitelist, algorithm-
specific hyperparameter bound or mandatory NumPy conversion. Custom classes,
ensembles, neural models and TRAIN-only internal CV can live in the same program.
See [classifier_guide.md](artifacts/classifier_guide.md) for the full interface.

`train_classifier({})` invokes fit in a fresh isolated worker with all TRAIN
predictors/labels. The host records source, parameters, provenance, logs and
hashes of the opaque model files. Prediction runs in another isolated process
with the same source/parameters, read-only model files and label-free inputs:
predictor columns and, when requested, row-aligned raw image patches.
No validation labels enter either worker. All generated Python, dependency
imports and model deserialization run after Landlock filesystem restrictions
and a seccomp syscall allowlist. Missing kernel/library support fails closed.
This enforces data access, not the mathematical semantics of arbitrary code;
applying frozen preprocessing is part of the predict contract.

One fit plus TRAIN scoring consumes one of the eight shared configurations;
failed fits cost one and get no metric. The cache includes the complete program,
parameters and current TRAIN feature identity (schemas and target-kind descriptors,
since 2026-11-04). In tune mode the program AST and
nonnumeric parameters stay fixed; numeric parameters are refitted. Explore mode
permits any new program or a return to formulas. Default limits are 300 seconds,
16384 MiB (8192 until 2026-10-08) and eight numerical threads (one until 2026-10-27), configured by `--classifier-time-budget`,
`--classifier-memory-mb`, `--classifier-threads`. Model files are bounded to
128 MiB / 256 regular files. Model workers have no GPU, network, installation or child processes.
The separate host tool `install_packages({"packages": ["package-name"]})` can add
dependencies to the current Python environment (normally panda), holding existing
package versions fixed. Installations persist across generations and runs, consume
no evaluation units, and save pip output under `package_installs/`. The installed
package list is environment information, not a restriction on method selection.
`model_environment.json` refreshes its package inventory after installation and at
each generation. New packages clear in-memory fit/frame and feature-ablation reuse.
The agent chooses
seeds and can print diagnostic/CV metrics; the last 8 KB of worker output is
returned, and the full bounded log is preserved.

In-sample TRAIN metrics remain **resubstitution diagnostics**; branch selection uses
the selection protocol (v13). Every valid, measured final candidate with completed
research assignments receives one outer evaluation across the fixed validation
brains; TRAIN gain is not a prerequisite. TRAIN archive selection and progress use
the official selection score; promotion also replaces a protected reference and
resets stagnation.
Promotion uses the target-kind validation objective under the rule gate (`harness/promotion_gate.py`). Final submission and
cache reuse check the code/configuration and artifact hashes. Resume requires
`best_scorer.py` plus `model_artifacts/`, or `--start-from-artifacts` pointing to
that store; no refit occurs. Models fitted on requested validation brains are
rejected. Legacy NumPy exports remain readable for resume.

## Commands

The canonical preparation, preflight and five-generation raw launch commands are
in [Stage 3](../docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run).
Run Python, tests and analyses in panda on allocated compute nodes. Use explicit
TRAIN and development-validation lists: legacy parser defaults still name the
reserved 794495 and do not enforce its exclusion.

Preparation can scan whole graphs; it is not a smoke test. It loads one brain per
subprocess, reuses matching tables and stops at the first failure. Evolution
requires prepared tables and never builds them. `prepare_feature_tables.py
--threads all` controls numerical-library threads within CPU affinity; it does
not parallelize serial Python feature loops. For other detector directories,
pass consistent `--merge-dir`/`--split-dir` selections to preparation, preflight
and evolution.

Image and geometry contexts are read on demand. Do not precompute context caches
for new evolution runs; the removed `--context-cache` flag is not accepted by
evolution or preflight. `--no-descriptors` disables agent descriptor tools.
The separate numeric descriptor bank reuses results only when their identities
match; it is not a preloaded catalogue of features.

`--generations 0` evaluates the seed/baseline without calling an LLM. Preflight
does not test API access unless explicitly given `--check-api`; that probe sends
one tool-free turn through the reviser's SDK path, not the full tool workflow.
Live evolution requires `ANTHROPIC_API_KEY`. Automatic validation discovery still
exists, but the current recipe uses an explicit four-brain list; missing requested
inputs fail rather than silently changing that split. Resolved roles and budgets
are recorded before seed evaluation and remain fixed for the run.

## Scorer contract

`score_candidates(features, ctx)` receives a copied feature-only DataFrame;
`ctx` contains only `kind`. Return one finite, deterministic score per row in
the original order. No candidate IDs, GT labels or brain identifiers are supplied
to the scorer. TRAIN feedback may contain bounded labeled examples with TRAIN-only inspection handles;
validation examples and measurements are not provided to the reviser.

Metrics rank GT-judgeable rows only. Precision takes exactly
`min(K, judgeable rows)` per brain/kind with candidate-ID tie breaking; the default
K is that pool's positive count. Merge and split are scored separately, with no
combined metric. The default objective is AUROC; positive-weighted aggregation
weights each eligible brain by its positive count, while precision uses
`sum(TP) / sum(effective K)`. Pools below the positive floor are reported but
excluded. TRAIN selection, ablation and validation use the same configured
objective and aggregation on their separate partitions. Promotion requires a
target-kind gain above the margin, a positive paired-bootstrap lower bound and no guarded
rank statistic significantly worse under the default gate. Ties do not pass.

Pool identity, labels, budgets, frozen detector weights and base feature
definitions cannot change within a run. Under `no-score`, `detector_score` is
withheld and the seed is constant; under `raw`, detector-derived predictors are
also withheld, leaving raw geometry and registered agent descriptors. Unscored
rows do not enter metric ranking directly but can affect arbitrary scorer code
through whole-column operations; partial descriptor coverage is not universally
equivalent to full-pool computation.

## Local fragment context

Each generation exposes `inspect_candidate` for up to eight TRAIN-only geometry
queries. Feedback example handles resolve only against TRAIN; inspection returns
xyz-micron candidate locations and bounded local nodes, edges, radii and degrees.
Split candidates retain their native occurrence list. The matching `_add.pkl`
is loaded by the host lazily; GT and graph attributes are excluded by an explicit
geometry whitelist. Only one brain graph is retained at a time.

An optional literal `LOCAL_CONTEXT` and `extract_local_features(context)` in
scorer.py or training.py allow agent-authored geometry features. Extraction runs
after Landlock/seccomp isolation with relative geometry and base predictors;
no labels, persistent IDs, absolute coordinates, raw cache paths, artifacts or
cloud credentials are supplied. TRAIN fit gets the resulting features and labels.
Validation executes the same frozen extraction and inference, outside the agent.

By default, local extraction covers 5000 rows selected by descending detector
score per brain/kind. The agent can configure radius, node/occurrence limits,
selection predictor/direction and row budget within documented resource bounds.
All pool rows remain; missing local values and `local_context_available` identify
unselected rows. The complete source/configuration participates in candidate
identity, restoration and mode checks. Tune retains the extractor; explore may
redesign it. Run-local feature caches also bind pool, base features, original cache
identity and harness implementation. Native table preparation code is unchanged.

Inspection snapshots, feature counts/truncation/cache/timing events and worker
logs make context use auditable. The human report includes local feature metadata;
inspection snapshots remain in the run directory. See `artifacts/local_context_guide.md`.
Raw fluorescence cutouts use the separate image interface below; segmentation
label volumes and GT overlays remain excluded.

## Candidate images and registration (2026-10-02)

`inspect_candidate_image` and `inspect_failure_images` return actual MCP image
content for TRAIN candidates, sharing the configurable `--image-previews-per-generation`
allowance with descriptor probe previews (default 32 since 2026-11-03; formerly eight).
The configured value is exposed in `model_environment.json` and the run manifest.
Each generation records charged slots as `image_preview_usage` alongside existing
saved-preview counts, paired feature diagnostics and elapsed time. Agent guidance
compares TRAIN TP/FN/FP/TN groups across brains and expands promising uniform probes
from 128 to 512 or 1024 within wall time; these are optional investigation choices,
not new scoring objectives or gates. Since 2026-11-03 previews default to native slice sheets, with
unannotated raw and depth-clipped fragment rows. A `preview` object selects plane,
endpoint anchor, relative depth range and slice count; physical depths, display
limits and skipped planes are recorded. Default split sheets span separated endpoint
depths; explicit anchors request consecutive local slices. XY/XZ/YZ MIPs and thin-slab
overlays remain available through `preview: {"view": "overview"}` and for alignment
audits. These projections and sparse slice sheets do not establish connectivity;
the agent is guided to test hypotheses on full 3D pixels. Images are
inspected by the reviser; neither GT overlays nor validation inspection is allowed.
Inline previews use one static per-image bound: min(2 MiB, 64 MiB / configured
preview count) of base64 data, plus a 3000-pixel edge limit. The configured count
bounds host-tool images without a cumulative byte ledger. The SDK line buffer
remains 256 MiB because CLI results can appear twice in a stream line. Oversized
PNGs stay unchanged on disk and each preview record reports `preview_inlined`;
request fewer slices or a smaller view for an inline result. Current/earlier
`image_inspections/*.png` are readable, while neighboring audit JSON and validation
logs remain host-only. These bounds do not cover arbitrary extra file reads or
all conversation text. `image_preview_usage` records request counts only.

The host reads OME-Zarr v2 through TensorStore. `image_coordinates.py` explicitly
composes dataset then multiscale transforms, converts spatial units to microns,
and maps graph xyz microns to image zyx voxel centers. Channel/timepoint are
explicit. Crops include both split anchors and padding with a validity mask;
pixels are transposed from declared storage axes exactly once. Unsupported or
ambiguous metadata fails. No path-name axis heuristic or silent re-registration
is used. Display percentiles do not alter the model's pixels.

`check_image_alignment` samples spatially separated native candidates without
using their labels, saves three-plane overlays and skeleton-versus-shifted-signal
diagnostics, and records a host review only after visual inspection. Reviews bind
the source metadata and matching fragment cache. `--image-uri` records an explicit
replacement source; a different fusion/registration cannot silently replace a
deleted image. Review receipts are host-owned, excluded from reviser file access,
and copied into the run manifest. A sampled review is evidence against gross axis
or offset mistakes, not proof of whole-volume registration or biological truth.

An optional literal `LOCAL_IMAGE` provides two scoring paths:

- `extract_image_features(context)` computes deterministic, label-free `image_*`
  columns in an isolated worker from base predictors and local pixels.
- `raw_patches: True` passes an `images` keyword argument to arbitrary fit/predict
  programs. The framework controls data transport; the agent chooses its model,
  image preprocessing, encoder and loss. Only fit may learn state, using TRAIN.

Selection is deterministic from a base predictor: legacy `top` defaults to 32 rows
per brain/kind, configurable to 4096. The opt-in `top_k_boundary` selector divides
the budget around a literal K, then backfills small pools. `plan_image_scoring`
reports TRAIN coverage without image reads or labels. Unselected rows have missing numeric image features,
`image_available=0` and empty raw patch lists. Every original candidate is still
scored. Defaults use radius 40 um, level/channel/timepoint zero, one occurrence.
Limits are a 256 um cube per patch (256 voxels per axis until 2026-11-03), 1 GiB staged input per worker, 20 GiB run patch
cache, and existing worker CPU/time/memory limits. Numeric extraction uses bounded
row/byte batches under one shared preparation/extraction deadline (default 32 rows,
256 MiB per batch, 4096 MiB total per brain/kind). Arbitrary raw-patch fitting and
prediction retain the 1 GiB aggregate transport limit. Cloud reads have bounded waits;
preparation checks its time budget between reads. Missing metadata/read errors
reject the image-dependent measurement; no brain is removed from the mean gate.
Zarr fill values in absent sparse chunks remain a source-data property, not an
independent guarantee that every chunk contains acquired signal.

Only the selected fitting rows' patch files enter a fold worker. Prediction and
preflight remap patch row indices with the feature subset; preflight also includes
image-bearing and missing-input rows. Frozen validation inference receives pixels
without labels; the reviser sees neither. Raw patch contents participate in the
training fingerprint. Patch/feature caches bind code, transforms, source metadata,
pool/cache identities and checksums. Credentials, global coordinates and cloud
paths stay in the host. A raw image model can still misuse information inside its
permitted inputs; OS isolation does not prove its mathematical behavior.

Feature ablation supports image columns. Removing `image_available` also removes
all raw patches in the control arm, with both arms otherwise using the same
program, parameters and grouped TRAIN folds. Image gains remain unmeasured until
a new evolution/diagnostic run. The fixed candidate pool, Top K and outer gate
are unchanged. Preview PNG/JSON files and image IO/cache timings are durable;
text traces keep image hashes instead of base64. Existing reports are untouched.

Implementation: `harness/image_contract.py`, `image_coordinates.py`,
`image_context.py`, `image_features.py`, `image_preview.py`, the model workers and
training tools; operator command `cli/check_image_alignment.py`; agent guide
`artifacts/image_context_guide.md`; regression cases `tests/test_image_context.py`.

## Direct 3D exploration (2026-10-02, v10)

Image exploration now starts with agent-written computation on real 3D arrays.
The reviser edits `analysis.py` with `analyze(context)` and selects 1..16 TRAIN
candidate occurrences in `analysis_request.json` (4 until 2026-10-06), then calls
`run_volume_analysis({})`. A new generation receives a descriptive example and
one matched failure pair when available. The agent chooses its algorithm and may
revise it between calls. No fitting, feature declaration or 2D preview is required.
Optional MIP/slab tools remain available for visual checks; a projection by itself
does not establish 3D continuity or connectivity.

The isolated worker receives original `image_zyx` values, `valid_zyx`, physical
`spacing_zyx_um`, floating `anchors_zyx`, base predictors and bounded fragment
geometry. `fragment.nodes_zyx` uses the same patch voxel-center frame, after the
reviewed source's complete xyz-to-zyx transform. The host explicitly checks its
anchor nodes against the patch anchors. The context reports local edges, radii,
degree, segment numbering and truncation. Global IDs/coordinates, GT, brain IDs,
source paths and credentials are excluded from the worker. TRAIN labels already
in reviser feedback remain available for interpreting results. All requested
handles resolve against TRAIN before any graph or cloud read.

Eight executions per generation are independent of scoring and optional preview
budgets. Invalid requests spend no execution; accepted requests spend one even
when IO or computation fails. Computation uses the policy time budget and
classifier memory/thread limits in the existing filesystem/syscall sandbox.
Initial graph loading and cloud preparation precede that timer and retain their
existing IO timeouts. Return dictionaries totaling at most 24 KiB of finite JSON
values, with null for undefined measurements. No volume is converted to text for
the LLM, and this tool does not render or return a PNG. Cross-case program state
is allowed within a call; exploratory computations need not satisfy the frozen
scoring extractor's statelessness contract.

Each execution saves its code, normalized request, input manifest, results and
worker log under `genNNN/volume_analyses/analysisNNN/`; trace events record hashes,
outcomes, timing and remaining allowances. Patch identities and checksums bind
the inputs to the reviewed source and cache. Useful findings should be recorded
in `rules.md` for later generations. Direct analyses do not register candidates,
change scores or affect promotion. To make a result influence ranking, the agent
implements an image/local extractor or a TRAIN-only model and measures it through
the existing tools. Investigation selections are independent of `LOCAL_IMAGE`
scoring coverage; analyzing a missed positive does not automatically make its
image available to the policy. Validation stays outside exploration, with frozen
inference and the unchanged mean-precision gate.

Implementation: [volume_analysis.py](harness/volume_analysis.py), the
`analyze_volume` worker mode, TRAIN MCP tool, reviser file/tool allowlists and
generation setup. Agent instructions and a runnable example are in
[volume_analysis_guide.md](artifacts/volume_analysis_guide.md) and
[analysis.py](artifacts/analysis.py). Verification evidence and the limited
CodeAct relationship are recorded below; discovery benefit is still unmeasured.

## Modules and artifacts

- `cli/run_evolution.py`: lightweight entrypoint to `run_precision_evolution.py`.
- `cli/precompute_error_scores.py`, `harness/native_pool.py`: native tables,
  frozen detector inference and provenance.
- `cli/precompute_raw_pools.py`, `harness/raw_pool.py` (2026-11-06): detector-free raw
  pools for `--detector-prior raw` (shared enumeration, raw columns, no detector).
- `harness/dataset.py`: trusted cache loading and brain/MCL checks only.
- `harness/fixed_pool_scoring.py`: ranking evaluation and acceptance.
- `harness/promotion_gate.py` (2026-11-12; `promotion_judge.py` from 2026-11-10): the gate `--promotion-gate rule`:
  joint paired-bootstrap table of every rank statistic over fragment groups, guard rail, the rule on the
  objective (`rule_check`: interval above zero and gain above `--precision-margin`), fail-closed decision and
  the rejection category passed to later reviser sessions. `fixed_pool_scoring.resampling_groups` defines the
  resampled unit. `SelectionProtocol.paired_noise` and the driver's `selection_within_noise` branch implement
  `--selection-noise-gate`; `CandidatePool.outer_history` and `outer_history_text` put the latest outcomes
  into the prompt.
- `dataset_split.json`, manifest `promotion_gate`: resolved datasets, exclusions,
  configured per-kind aggregation (positive-weighted by default), rank objective,
  gate mode (`rule` or `margin`), margin, bootstrap draws/alpha and the resampled unit.
- `harness/isolated_scoring.py`: dispatch to isolated formula or model inference,
  preserving declared raw image inputs. `scorer_worker.py` runs numeric formulas
  behind seccomp with bounded resources.
- `harness/scorer_components.py`: host-owned component dispatch and scorer export.
- `harness/train_experiments.py`: budgeted TRAIN tools, snapshots, deduplication
  and searchable experiment archive across all generations in the current run.
- `harness/search_proposals.py`: proposal validation, formula fingerprints and
  AST-based numeric substitution without executing generated code.
- `harness/candidate_pool.py`: diverse TRAIN branch retention and per-kind plateau
  scheduling, independent of the validation ledger.
- `harness/train_coverage.py`: host-only positive identities and fixed geometry
  slices for TRAIN specialists; exposes only aggregate coverage diagnostics.
- `harness/failure_cases.py`: bounded matched TRAIN missed-positive/selected-label0
  pairs for batch local inspection.
- `harness/volume_analysis.py`: TRAIN-only agent-written 3D investigations, aligned
  local fragments, isolated execution and auditable code/input/result snapshots.
- `harness/internal_validation.py`, `feature_ablation.py`: host-owned grouped,
  fragment-purged TRAIN folds with selection/auxiliary brain roles, and paired
  constant-removal feature diagnostics scored on selection brains.
- `harness/descriptor_context.py`: on-demand fragment geometry and raw image
  crops. `harness/context_cache.py` and `cli/precompute_context_cache.py` remain
  offline compatibility utilities, not prerequisites or inputs to current evolution.
- `harness/detector_prior.py`, `artifacts/scorer_no_score.py`: frozen/no-score/raw
  predictor contracts and constant ablation seeds. No-score withholds the frozen
  score; raw additionally withholds discovered predictors. Descriptor production
  defaults to `judgeable`, with `all_candidates` available explicitly; no saved
  context-cache coverage is required.
- `harness/descriptor_contract.py`, `harness/descriptor_runs.py`: the `descriptor.py`
  contract, parallel sandboxed pool-scale computation, code-hash result caching,
  column registration and host-only label summaries.
- `harness/selection_protocol.py`: the official TRAIN selection score
  (`grouped_oof` partitioned out-of-fold rank objective or historical `in_sample`),
  fold budgets, fold refits with out-of-fold prediction, snapshot persistence
  and the protocol description exposed to the reviser.
- `harness/hypothesis_memory.py`: bounded hypothesis evidence retrieval, exact
  feature-result binding, and soft stagnation preferences for branch scheduling.
- `harness/research_evidence.py`: host-observed input/method identities, measured
  comparison receipts, reuse detection and observed workspace ancestry checks.
- `harness/classifier_contract.py`: program/configuration validation and hashed
  artifact manifests; no model deserialization in the host.
- `harness/classifier_training.py`: TRAIN transport, fit snapshots and provenance.
- `harness/classifier_train_worker.py`, `model_execution.py`, `model_sandbox.py`:
  isolated fit/predict, feature extraction and direct 3D analysis, file transport
  and resource controls.
- `harness/legacy_classifier.py`, `frozen_classifier_runtime.py`: read compatibility
  for earlier self-contained numeric model exports; not the new fitting path.
  The runtime template is deliberately byte-preserved, including its original
  comments/docstring, because historical source validation compares exact exports.
- `harness/training_diagnostics.py`, `train_feedback.py`: stratified examples,
  whole-pool statistics, parent-relative ranking changes and bounded feedback.
- `harness/reviser_session.py`, `reviser_access.py`: SDK configuration, exact
  file-tool allowlists and explicit TRAIN tool permissions.
- `harness/run_records.py`, `collect_run.py`, `plotting/`: fixed-pool ranking
  records, summaries and plots using the recorded objective, including older
  Precision@K runs and current AUROC runs.

Runs save `manifest.json`, `baseline.json`, `seed.json`, `final.json`,
`best_scorer.py`, `ledger.jsonl`, `tool_audit.jsonl`, `candidate_pool.json`,
`search_summary.json`, `auxiliary_ablation.json` (when auxiliary TRAIN brains
exist), `descriptors.json` (when the accepted scorer references agent descriptors),
and per-generation `scorer.py`, `rules.md`, `proposal.json`,
`search_plan.json`, `candidate_pool.json`, `train_feedback.json`, `evaluation.json`.
`train_experiments.jsonl` archives all TRAIN attempts. Each generation's
`experiments/attemptNNN/` keeps the proposal, component and combined source,
diff, numeric parameters, result, successful evaluation diagnostics and the
selection measurement (`selection_evaluation.json`, `selection_state.npz`). Each
`parameter_searches/batchNNN/` saves the fixed formula, grid and results table.
`classifier_searches/batchNNN/` records model configurations and outcomes;
`classifier_fits/fitNNN/` keeps requests, TRAIN fingerprints, worker logs, model.json,
training.py, scorer manifest and training_summary.json, or a failed-fit result,
plus `selection_folds/foldN/` metadata under `grouped_oof`. Search fold models
are removed after complete OOF predictions are persisted; final fitted model
artifacts remain. Fit and experiment selection-state files share immutable
hardlinks rather than duplicate arrays.
`descriptor_plans/planNNN.json` and `descriptor_runs/runNNN/` keep each descriptor
timing and computation (code, spec, per-brain worker logs, result); computed values
live in the shared, code-hash-keyed `descriptor_bank/` outside the run directory
(`descriptor_bank_no_score/` for no-score, `descriptor_bank_raw/` for raw).
The identity also binds inputs, scope, labels where relevant, crop configuration
and harness implementation; matching the source hash alone is insufficient.
Frozen validation descriptor workers write stdout/stderr to
`validation_descriptor_runs/<brain>/<code>/batchNNNN.log`, outside the TRAIN tree.
The file guard reserves both this directory and legacy `descriptor_runs/inference/`
logs for the host across all generations; TRAIN descriptor logs remain readable.
Run-level `model_artifacts/<digest>/` stores the model files referenced by those
manifests. Every generation also saves training.py, model_environment.json,
analysis.py and analysis_request.json. Direct analyses save immutable per-call
code/request snapshots and results under `volume_analyses/`. Successful
experiment snapshots include training_summary.json. The raw TRAIN matrices are
temporary and inaccessible through the reviser's read allowlist.
`parent_scorer.py` is the chosen exploration branch; `accepted_scorer.py` and
`parent_combined_scorer.py` snapshot the accepted comparator. The reviser restores
immutable component snapshots by ID through a TRAIN tool and cannot overwrite
them or read validation-containing ledgers/trajectories. Full observable SDK actions, tool
results and summaries are saved in `trajectory.txt` and `trajectory.jsonl`.
Costs are summed per fresh session; missing amounts remain unknown. Missing
evaluations are never converted into zero or retained-parent measurements.

The human-only offline `report.html` ties these records together: independent
TRAIN/validation curves for submissions versus accepted policies, per-brain
positive counts, a clickable observed-workspace ancestry graph with attempt
details, specialist retention, and code diffs. The page has three sections:
Run Overview, Exploration Branches, and Current TRAIN Candidate Pool. Complete
generation details and SDK/tool/error records remain in the run directory.
The HTML does not embed hidden event payloads, generation file previews or
inspection snapshots for those removed sections. Bounded trajectory tails are
read only to recover completion/interruption status, independently of the source
preview budget; measured-attempt code previews remain available in the branch view.
It is generated automatically at initialization, seed evaluation, generation
boundaries and normal/caught-error shutdown. Rendering is best-effort and cannot
reject a scorer. `run_status.json` records the last known state, not a heartbeat.
Interrupted runs retain whatever artifacts were already flushed.

New attempts record `lineage.edit_base_experiment` (last measured/restored
workspace), `lineage.restored_from`, `cached_from`, and `*.from_edit_base.diff`.
This is observable workspace provenance, not inferred model reasoning. Variants
inside a grid share their pre-grid checkpoint; restoring a winner updates it.
`candidate_pool_after.json` freezes each generation's retention decisions separately
from its validation outcome. Older records show unknown lineage/snapshots.

The renderer reads saved JSON and allowlisted text only; it never unpickles,
executes policies, trains or contacts an LLM. HTML contains embedded assets and
escaped plain-text agent output. Embedded previews are bounded; original files
stay complete. The report and run status remain outside the reviser allowlist.
Regenerate old precision runs with
`python -m proofreader_evolve.cli.build_evolution_report <RUN_OR_PATH>`.

## Removed workflow and retained data

The `--objective structural_repair` workflow and its compatibility exports,
graph-edit scoring, repair-site enumeration, detector query adapter, image repair
helpers, seeds, priors, structural tests and analysis notebooks were removed.
The current `--objective` selects a rank statistic (AUROC by default), not
structural repair. The CLI no longer accepts `--candidate-mode`, repair
enumeration flags or the old `--test-brains` alias. Use `--validation-brains`.

The unused `prepared_cache/` directory and its three historical graph-edit
pickles have been deleted. The unreferenced `harness/policy_runtime.py` timeout
helper, its dedicated tests and bytecode for removed modules were also deleted.
Current scoring and model workers retain their own timeout enforcement.

Historical `runs/`, current feature tables and labeled source caches are retained.
Surviving completed console/test logs moved from `log/` to `log_archive/` on
2026-10-31; `log/` holds active output. Current summaries and plots support
fixed-pool ranking runs; old graph-edit analysis requires its original code version. Six orphaned notebook
checkpoints under `notebooks/.ipynb_checkpoints/` are retained as historical
backups, not current workflow entrypoints.

## Image investigation to scoring coverage (2026-10-02 / v11)

Run `precision_20261002_181737_h5b9t20l` used K=2000 but never called a 3D analysis
or preview tool and never fitted an image-using model. Its sole promotion was a
tabular monotone-constrained split classifier. This motivates making the path from
small image investigations to useful scoring coverage explicit; it is not evidence
that images improve this benchmark.

- `image_selection.py` adds frozen, label-free `top_k_boundary` selection. For
  K=2000, a 256-row pilot covers ranks 1873..2128; a 4000-row selection covers the
  Top 2000 plus the next 2000. Keys break ties, nonfinite predictors rank last,
  and small pools backfill unused slots. The reference ordering is a declared
  base predictor, not the evolving scorer. Identical rules apply to validation.
- `plan_image_scoring({})` previews the active contract against TRAIN predictors,
  returns coverage and budget warnings, and saves image_scoring_plan.json. No
  image read, evaluation charge, candidate-ID override or label-based selection.
- `image_features.py` batches stateless extraction by row and staged-byte limits.
  Code/input-bound numeric caches survive later batch failures. One shared timeout
  covers preparation and extraction; a failure never publishes partial features.
  Raw-patch model transport remains bounded by 1 GiB. The run cache remains 20 GiB.
- Scoring records planned selection coverage and actual final Top-K image coverage
  separately. `feature_ablation.py` identifies image-only controls versus partial
  or joint feature removals. Every coverage change requires fresh matching evidence;
  a small pilot or positive TRAIN diagnostic is not a validation attribution.
- `image_evidence.json` and future human reports distinguish successful access,
  image-scored attempts and paired diagnostic outcomes. Old artifacts are untouched.
  Agent prompts/guides connect analysis, selection planning, pilot measurement,
  expanded scoring and ablation. No image call is mandated by this revision.

This revision does not change candidate pools, K, TRAIN/validation isolation,
promotion rules, model choice, reference scheduling or TRAIN ranking of branches.
Existing native feature tables do not need rebuilding. This is a project-specific
coverage/transport design extending the existing CodeAct-style analysis and
FAMOSE/Crafter-inspired diagnostic interfaces, not a reproduction of a new paper.
Verification is recorded in the literature evidence log below.

## Maintenance audit (2026-10-02)

Reviewed the active harness, CLIs, editable templates, guides, report assets,
plots and tests after the v10 direct-volume revision. Updated workflow summaries,
worker/docstring descriptions, fold/image-ablation inputs, CLI resource help and
the model-environment record to reflect 3D analysis and optional raw patches.
Removed the unused v1 classifier grid builder, obsolete available-feature
arguments, unused imports/locals and report code left behind by the removal of
Generation Details and Run Events. Source/diff previews for measured attempts
remain; hidden generation/inspection previews and full event payloads are no
longer copied into HTML. Status recovery reads bounded trajectory tails without
consuming the source-preview allowance.

Compatibility is intentional: v1 model validation and its exact embedded NumPy
runtime remain, along with old-record readers and guards rejecting removed
graph-edit interfaces. The runtime template's bytes are checked by a regression
test; changing its comments would invalidate historical model source comparisons.
NumPy submodule imports in the formula worker preload code before seccomp blocks
file access. The `pc.ds` namespace is used by native-table preparation and its
tests. These are live dependencies, not unused imports.

The fingerprinted native-preparation modules and detector files were not changed,
so this cleanup does not require rebuilding prepared tables. Historical runs,
image audits and generated reports were not rewritten. Algorithm choice,
candidate pools, data split and promotion rules are unchanged. This maintenance
is project-specific; it adds no new literature-derived search mechanism or
performance claim. The source relationships in the literature table still apply.

Verification on n257: the full 194-test run (`log/workflow_audit_20261002.log`)
passed 192 cases and exposed two stale test expectations. Updated the accepted
scorer assertion to inspect the exported component bundle, and allowed a denied
socket import to fail before reaching the syscall. A separate probe now checks
that an actual socket syscall is denied with EPERM. The
23-test follow-up (`log/workflow_audit_20261002_recheck.log`) passed, covering both
corrected cases, the new syscall probe and report/plot regressions. The full suite
was not repeated after these fixes. Tests use synthetic data and mocked agents;
small fixture models are fitted, but no real-brain preparation, real evolution or
paid LLM request was run. Static checks (`log/workflow_audit_20261002_static.json`)
record Python parsing, CLI help, local documentation links and SVG verification.
These three historical log files were absent from the checkout during the v11
documentation check; the entries above preserve the previously recorded results.

## Integrity and interpretation limits

Source fingerprints are strict: changes to fingerprinted preparation modules can
invalidate native tables even when the candidate pool is unchanged. Rebuild if preflight
requests it; do not rename table directories or bypass provenance checks.
Source caches, detector scripts and joblibs are never rewritten by preparation.

The default detectors were historically fitted on 794495. Since 2026-11-04,
794495 is excluded from all new fitting, selection, tuning and evolution promotion
(since 2026-11-14 it is used only for post-analysis of a finished run's final policy).
This user restriction is stronger than the generic driver's mode rules and
is not yet enforced by a general code guard. Frozen/no-score selection excludes
detector-fitted brains; raw permits them generically because detector-derived
predictors are withheld. Neither capability overrides the exclusion.
Training and development-validation brains must be disjoint. Repeated
development validation guides promotion; it is not an untouched final test. Sparse native
annotations are not exhaustive biological truth, and ranking gains do not prove
safe graph repair. The SDK file guard controls revision tools; generated Python
executes in a separate Linux worker. The formula worker receives numeric features and kind only,
with no inherited credentials or parent file descriptors. After loading NumPy,
pandas and the input, a seccomp allowlist denies file opens, network operations,
process creation and filesystem mutation. Wall time, CPU time, address space
(16 GiB since 2026-10-08, 8 GiB before) and output size are bounded. Missing `libseccomp.so.2` or failed filter
installation fails closed. Arbitrary third-party imports after filtering are
unsupported for hand-written formulas. The model-program path instead uses
Landlock to permit installed-library reads, stage-specific inputs and artifact
access, plus seccomp to permit CPU threads while denying network/child processes.
Its fit worker sees TRAIN labels; its prediction worker sees no labels and cannot
write model files. Image models additionally receive declared row-aligned raw
patches. Feature extraction and direct 3D analysis use the same sandbox with
their own label-free input allowlists. This does not establish biological validity or prevent overfitting
the visible TRAIN diagnostics.

## Literature basis and implementation provenance

Maintain this section whenever the evolution workflow changes. For each mechanism,
record a primary source, its implementation location, the adaptation and limits,
and the verification status. Add a dated entry below; link measured run artifacts
only after they exist. Keep agent claims, framework measurements, and literature
results separate. A related paper is not evidence that our implementation improves
accuracy, speed, cost, or biological validity.

Relationship labels: **adapted idea** means a paper motivates a mechanism with
substantive local changes; **project-specific** means our own engineering choice;
**deferred** means discussed but not implemented. None of the rows below claims a
direct reproduction of a paper's algorithm or reported results. Bibliographic
records are in [the shared BibTeX file](../docs/evolution_discovery_references.bib);
the [2026-10-02 literature note](../docs/evolution_discovery_literature_20261002.md)
records the motivating run and the original proposals.

| Source / relationship | Mechanism and implementation | Differences and claim boundary | Evidence status |
|---|---|---|---|
| Question taken from Au et al., "Recovering Wasted Compute in Autoresearch Agents" (arXiv 2608.10424: agents that do not act on the analysis they are given); **project-specific measurement and fix**, 2026-11-13 (use of the information handed to a session; compact tool replies) | `notebooks/feedback_use_audit.py` counts, from each generation's `trajectory.jsonl`, which host-written files a session opened, how much of each tool reply it received and which topics its own prose mentions. `harness/tool_replies.py` shapes the replies of `train_classifier`, `evaluate_train`, `search_parameters`, `restore_candidate`, `compute_descriptors`, `probe_descriptor` and `search_memory` to `REPLY_BUDGET_CHARS` (30,000): conclusions inline, the detail in the files the harness already wrote. `TrainingExperiments._check_reply_size` emits `tool_reply_over_budget`. | Only the paper's question was taken; none of its interventions (a shared debug registry, enforced hyperparameter tuning, Thompson sampling with backtracking) is implemented, and its injection experiment was not repeated. The paper was read through its HTML version; its Appendix C was not read. The audit is a count of log facts plus a term search; a mention does not show that information changed a submitted program. | Measured on three finished runs and tested on synthetic records and by replaying the transformation on those runs' records. Not yet verified: that a session of a new run receives the compact replies whole, and any effect on what sessions do or on a run's result. |
| No claimed paper algorithm; **project-specific design**, 2026-11-13 (objective per kind; stored validation scores) | `rank_statistics.objective_of` / `objective_record` / `parse_objective`; `Budgets.objectives`, `objective_for(kind)`, `objective_record()`; every reader of the objective (`fixed_pool_scoring`, `promotion_gate`, `selection_protocol`, `feature_ablation`, `kind_schedule`, `candidate_pool`, `train_feedback`, `trajectory`, the driver) looks it up for the kind it works on. `promotion_gate.save_scores` / `load_scores` write and read the GT-labeled rows' validation scores per measured submission. | No literature source. The objective a kind is selected on and the statistic it is promoted on remain the same one; only the two kinds may differ. | Unit and driver tests (`tests/test_mixed_objectives.py`, `tests/test_promotion_gate.py`) and a three-generation run on the real pools with a stub reviser (2026-11-13); no evolution run with an LLM reviser has used either yet. |
| No claimed paper algorithm; **project-specific simplification and correction**, 2026-11-12 (one promotion gate; fragment-group bootstrap) | `harness/promotion_gate.py` (renamed from `promotion_judge.py`): the table, the guard rail and the rule; the LLM votes, the junction-only second table, the `bootstrap` gate mode and the point-estimate head guard are removed. `fixed_pool_scoring.resampling_groups` / `labeled_groups`: `paired_bootstrap` and the gate's table draw one Poisson(1) weight per fragment segment (merge: the candidate's segment; split: the segment of the pair's anchor-side fragment) instead of per row. | Resampling clusters instead of rows is the standard cluster (block) bootstrap for dependent observations; no specific paper's procedure is reproduced, and the choice of the fragment as the cluster is this project's. Brains are not resampled. | Tests (`tests/test_promotion_gate.py`, `tests/test_bootstrap_gate.py`) and a TRAIN-side comparison of row and fragment intervals on two finished runs; validation intervals of earlier runs were not recomputed; no run has used the gate yet. |
| No claimed paper algorithm; **project-specific design**, 2026-11-12 (rule gate on the declared objective; TRAIN selection-noise check; outcome history in the prompt) | `harness/promotion_gate.py`: `rule_check` and `gate` promote when no guarded statistic is significantly worse, the paired-bootstrap interval of the objective's gain lies above zero and the gain exceeds `--precision-margin`. `harness/selection_protocol.py`: `paired_noise`, the same bootstrap on the TRAIN selection scores; the driver skips the outer evaluation when its (1 - alpha) lower bound is not above zero (`--selection-noise-gate`). `harness/candidate_pool.py`: `mark_unmeasured`, `outer_history`; `cli/run_precision_evolution.py`: `outer_history_text`. Rejection categories: `significantly_worse`, `within_noise`, `gain_too_small`. (As first written that day the rule was a binding of the judge module with shadow votes; the row above records the simplification.) | The paired bootstrap is standard; requiring an effect above a fixed margin as well as significance is the usual distinction between statistical and practical significance, not a method from a cited paper. Screening on TRAIN before a held-out query reduces the number of times the validation pools are queried; no literature source was used for it and no reuse budget is accounted. | Unit and driver tests (`tests/test_promotion_judge.py`, `tests/test_selection_noise.py`) and an offline replay on two finished runs (`notebooks/promotion_rule_replay.py`); no run has used the new gate or the check yet. |
| No claimed paper algorithm; **project-specific design**, 2026-11-10 (LLM judge for promotion; **removed 2026-11-12**, the code is in the repository history at commit 17473f7) | `harness/promotion_judge.py`: a model votes on a numbers-only table of rank statistics with paired-bootstrap intervals; the host applies a guard rail and a strict majority of the requested votes, and fails closed. Gate mode `--promotion-gate judge` in `cli/run_precision_evolution.py`. | Not an LLM-as-judge method from the literature and not validated beyond the offline replay: the judge sees statistics, never candidates or code, and cannot promote a candidate whose guarded statistics are significantly worse. Its agreement with an average-precision gate is an observation on 15 pairs of two runs. | Offline replay only (`notebooks/acceptance_rule_replay.py`, 2026-11-10); unit and driver tests; no run evidence yet. |
| Review of model input selection and paired diagnostics, 2026-11-05; **project-specific correction** | `feature_ablation.py` checks requested removals against existing full-arm fold manifests, including separately transported raw patches. Ineffective groups skip the control and return `not_applicable`; partial groups expose effective/ignored columns. `train_experiments.py` records an ineffective check as an observation; `image_evidence.py` excludes ignored image descriptors from comparison evidence. | No paper algorithm, extra fit, host execution of agent selectors, or new promotion rule. Input presence does not prove internal learner use, and a measured ablation remains an adaptively inspected TRAIN diagnostic. | Synthetic worker, research-accounting and image-evidence regressions are recorded in the dated entry below. No new evolution run or real-image benchmark. |
| Local audit of [4gtri727](runs/precision_20261105_010715_4gtri727/ledger.jsonl) and [cv7t20if](runs/precision_20261105_010742_cv7t20if/ledger.jsonl), 2026-11-05; **project-specific engineering** | `classifier_train_worker.py` and `classifier_training.py` freeze optional input selection for inference dependencies; `image_context.py` retries one timed-out patch within the remaining deadline. Scheduling initializes both kinds and tracks cumulative objective progress; restoration prefers the existing selection head guard. | Execution and selection bookkeeping corrections, not evidence of improved transfer. Selectors run only in isolated workers; programs without selectors retain all columns. Transient retry cannot guarantee recovery, and selection-head agreement cannot guarantee validation-head agreement. | The two earlier revision batches have separate dated entries and preserved 42-test / 121-test logs below. Historical runs motivated these changes and do not validate the revised behavior. |
| User dataset reservation and documentation audit, 2026-11-04; **project-specific protocol choice** | Current launch guides exclude 794495, use six whole-brain TRAIN holdouts and four development-validation brains, and link the imported CodeOcean snapshot and separate source audit. | Documentation alignment only; legacy parser defaults remain and no reserved-brain guard or independent model-validation protocol has been implemented. AUROC, positive weighting, bootstrap and the head guard are unchanged. Historical runs and upstream capsule files are preserved. | Current commands and claims checked against parser/selection/scheduler source; source-audit measurements and limits are in [evaluation/README.md](../evaluation/README.md). No new evolution trial. |
| Raw-prior selection roles, 2026-11-04; **project-specific engineering** | `run_precision_evolution.py` and `preflight.py` allow detector-fitted selection brains only when raw withholds detector-derived predictors. Explicit `--selection-holdout-brains all` uses the existing whole-brain folds. Current examples in `plans/raw_prior_ablation.md` separate raw roles from frozen/no-score roles and document the defaults. | No new fold algorithm, aggregation or promotion rule. Mode-specific partitions change more than the input prior; a controlled prior-only comparison must use identical explicit selection roles across arms. The remaining plan text is a marked historical record. | [Four targeted regressions](../../codex_scratch/review_raw_roles_20261104.log) passed on n06, covering parsing, raw driver roles, whole-brain folds and preflight. Documentation alignment does not establish an evolutionary benefit; see the dated raw-role entry below. |
| Workflow simplification, 2026-11-04; **project-specific engineering** | Short contract/task prompt with mandatory research and measured-submission rules; static per-image caps and PNG-only read access; thinking-status filtering; no-op CLI removal; hardlinked selection arrays, target-only TRAIN snapshots and post-persistence search OOF/ablation model cleanup. Code: `run_precision_evolution.py`, `reviser_access.py`, `image_preview.py`, `trajectory.py`, `selection_protocol.py`, `train_experiments.py`, `feature_ablation.py`. | No paper algorithm or scientific objective change; no merged execution clock, new cache manager or historical artifact migration. Byte caps bound host previews, not arbitrary file reads. | Compute-node regression evidence is recorded in the dated entry below; LLM behavior and end-to-end savings require a new run. |
| Earlier post-revision consistency audit, 2026-11-04; **project-specific correction**, byte accounting superseded by simplification above | `train_experiments.py` applies the remaining reply allowance before inlining a matched-case preview; returned image blocks alone spend generation bytes, and saved/tool metadata agree. Guides name base64 bytes and the conservative eight-reader planning cap; scheduling and fit-cache descriptions match the implementation. | Positive-weighted aggregation remains the default. Transport allowances bound TRAIN-tool image payloads, not arbitrary later file reads or all conversation text. No metric or gate change. | Synthetic preview and descriptor regressions on compute nodes; see the dated audit entry below. |
| Twin runs `precision_20261103_221618_o4qvj3ru` and `precision_20261103_221646_lru62oga`; **project-specific engineering**, 2026-11-04 | `train_experiments.py` keys fit/frame reuse by current TRAIN feature identity and bounds new classifier search time; `kind_schedule.py` prioritizes the rotation floor; `descriptor_runs.py` reuses valid timing samples. The temporary equal-brain default was reverted on user request; positive-weighted aggregation remains consistent throughout the objective pipeline. | No new objective, model whitelist or image cache. Timings are estimates; classifier time is checked between configurations, not a hard generation deadline. Default weighting retains greater influence for brains with more positives; equal-brain remains an explicit alternative, not an established improvement. | Synthetic worker and scheduler regressions on n13; full-pool speed and evolutionary benefit require new runs. See dated evidence below, including the same-day aggregation rollback. |
| [Run precision_20261103_111826_65xqh07d](runs/precision_20261103_111826_65xqh07d/ledger.jsonl); **project-specific engineering**, 2026-11-03 | The reviser prompt and artifact guides prescribe small matched image investigations and single-seed controls before optional ensembles. `train_feedback.selection_comparison`, `train_experiments` and `selection_protocol` expose transfer deltas and stage costs. `check_descriptor` validates syntax/signature/names before IO; `local_context.resident_first` reuses the one resident graph; model workers offer an optional affinity-capped `threads` keyword. | Local workflow improvements motivated by zero previews, small image probes, a transfer regression, repeated graph loading and expensive ensembles in that run. No paper algorithm is reproduced, no added metric or promotion gate, no persistent context cache or multi-graph cache. Thread controls remain cooperative for arbitrary model code. | Synthetic regression coverage is recorded below. Feature quality and end-to-end speed after these changes require a new run; the motivating run predates this implementation. |
| Repository resource controls and the ancestor-cgroup headroom approach in [agentic/rerun_experiments.py](../agentic/rerun_experiments.py); **project-specific engineering**, 2026-11-01 | [memory_budget.py](harness/memory_budget.py) and [descriptor_runs.py](harness/descriptor_runs.py) admit batches before host preparation using cgroup v2 headroom, independent descriptor caps, serial first-batch graph loading, and bounded concurrency. [run_lifecycle.py](harness/run_lifecycle.py), [launch_evolution.py](cli/launch_evolution.py) and [check_run_status.py](cli/check_run_status.py) record execution identity and reconcile terminal Slurm evidence. | Adapted local cgroup traversal, not the AD runner or a literature scheduling algorithm. Unlike that runner, no assumed page-cache reclaim or automatic retry. Host loading and arbitrary allocation spikes remain unbounded; completed states are preserved and SIGKILL is not classified as OOM without Slurm confirmation. No ranking or throughput improvement claim. | Synthetic and real-image verification recorded in the dated entry below. |
| Per-kind objective consistency (2026-10-29); **project-specific correction**, primary source: this repository's scoring contract and implementation | `fixed_pool_scoring.precision_for_kind` and `aggregate_precision` define independent kind scores; candidate ranking, feature ablation, selection feedback and promotion share aggregation and eligibility. Bootstrap and scheduling gains use `target_kind`. Report and plotting code expose separate kind scores. | No new literature algorithm or claim of reproduced improvement. Grouped selection and outer validation retain separate data. Existing paired Poisson row resampling is scoped to the target kind; it does not estimate cross-brain or repeated-selection uncertainty. | Synthetic regression tests cover weighting, exclusions, candidate selection, ablation sign and kind-isolated gates; no new scientific trial results yet. |
| R-precision, precision at the depth equal to the number of relevant items (Manning, Raghavan and Schütze, *Introduction to Information Retrieval*, Cambridge University Press, 2008, section 8.4), `manning2008`; **engineering reference** with **project-specific** per-kind budgets in objective v4 (2026-10-26) and uniform budgets in v5 (2026-10-27) | Every pool of either kind ranks K = its GT positives (`--merge-k none --split-k none --k-positive-ratio 1`, the v5 defaults), so Precision@K equals Recall@K in TRAIN, selection and validation alike; v4 had applied this to split only, with merge at K = min(300, 2 x positives). [fixed_pool_scoring.py](harness/fixed_pool_scoring.py) `Budgets`, [run_precision_evolution.py](cli/run_precision_evolution.py), [kind_schedule.py](harness/kind_schedule.py). | Defined over the GT-labeled rows of a fixed detector pool, not over all split errors of a brain: unlabeled rows are never ranked and the pool reaches about 95% of canonical splits. The per-kind ratio and the capless kind are our design; no claim that the metric change improves proofreading outcomes. | Detector-only curves measured on 2026-10-26 (`notebooks/split_rank_curves.py`); the next evolution run supplies the v4 seed and baseline. |
| [OME-NGFF 0.4 coordinate specification](https://ngff.openmicroscopy.org/0.4/) and [TensorStore Zarr driver](https://google.github.io/tensorstore/driver/zarr/index.html); **engineering standard** | Explicit image axes, spatial units, composed scale/translation, voxel-center mapping and read-only chunk access. [image_coordinates.py](harness/image_coordinates.py), [image_context.py](harness/image_context.py). | Standards specify representation/IO, not biological registration. We additionally require a source/cache-bound sampled overlay review. This is not a new literature-derived discovery algorithm. | Coordinate/transport tests on n257; real level-0 image/fragment review across five brains. See the v9 evidence entry. |
| FAMOSE/Crafter conceptual motivation above; **adapted idea**, with **project-specific** image access | Extend failure-driven information acquisition and paired feature diagnostics to raw fluorescence. [image_features.py](harness/image_features.py), [image_preview.py](harness/image_preview.py), [feature_ablation.py](harness/feature_ablation.py). | Arbitrary image encoders are allowed, not a prescribed pretrained vision model. Our raw-patch removal control, image request budgets and registration receipts are local design choices. No claim that these papers implement this microscopy interface or that viewing images improves our ranking. | Pixel access, isolation and ablation transport checked; no image-model fitting, live LLM image session or measured image-ranking gain yet. |
| [FAMOSE, February 2026 preprint](https://arxiv.org/abs/2602.17641), `burghardt2026`; **adapted idea** | Measure proposed features conditional on existing predictors. [feature_ablation.py](harness/feature_ablation.py), [internal_validation.py](harness/internal_validation.py), and `evaluate_feature_ablation` in [train_experiments.py](harness/train_experiments.py). | Our two arms use one agent-written program with full inputs versus a constant-masked feature group, with refitting for classifiers. We use grouped TRAIN OOF Precision@K; this is not FAMOSE's feature-selection implementation or its ROC-AUC/RMSE protocol. Formula comparisons are descriptive. | Synthetic regression checks passed in v9/v10, including paired refit/transport accounting with fitting mocked. No measured incremental ranking gain on real brains yet. |
| [Crafter, August 2026 preprint](https://arxiv.org/abs/2608.05207), `wang2026`; **adapted idea** | Start feature investigations from remaining errors and judge them with common measured evidence. [failure_cases.py](harness/failure_cases.py), [feature_discovery_guide.md](artifacts/feature_discovery_guide.md), [feature_ablation.py](harness/feature_ablation.py). | Our missed-positive/selected-label0 pairs concern native skeleton error labels. We do not implement forecasting residual correction, Crafter's compositional MCTS, or its feature admission algorithm. The feature diagnostic is advisory; the outer promotion gate is unchanged. | Implemented 2026-10-02; no demonstrated skeleton feature benefit yet. |
| [GEPA, ICLR 2026](https://arxiv.org/abs/2507.19457), `agrawal2026`; **adapted idea** | Preserve complementary measured behavior and use execution evidence to guide future changes. Existing [train_coverage.py](harness/train_coverage.py) / [candidate_pool.py](harness/candidate_pool.py), extended by [hypothesis_memory.py](harness/hypothesis_memory.py). | Our fixed Top-K positive coverage and geometry-slice specialists are not GEPA's exact per-instance Pareto selection. We evolve formulas/model programs rather than prompts. Stable hypothesis IDs and scoped feature records are our design, not a GEPA reproduction. | Specialist retention predates this revision. Hypothesis memory/scheduling added 2026-10-02; comparative benefit unmeasured. |
| [AlphaEvolve, June 2025 white paper](https://arxiv.org/abs/2506.13131), `novikov2025`; **adapted idea** | Evolve executable candidates with automatic evaluation and a diverse retained population. [candidate_pool.py](harness/candidate_pool.py), [train_experiments.py](harness/train_experiments.py). | Our bounded specialist archive and protected accepted reference are not its island/MAP-Elites database or asynchronous model-mixture system. Multiple branches already existed; this revision adds evidence-based scheduling hints. | Conceptual correspondence; no reproduction or relative-throughput claim. |
| Standard grouped cross-validation practice; [scikit-learn `cross_val_predict` note on not treating concatenated out-of-fold predictions as a single scored set](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_predict.html); **engineering reference** with **project-specific** design in v13 | Official branch selection by grouped out-of-fold precision on detector-naive selection brains with auxiliary fitting-only brains, per-fold ranking under largest-remainder fold budgets summing to K, one evaluation unit per configuration, selection-sourced feedback and failure cases, baseline auxiliary ablation, and paired Poisson-bootstrap logging of the promotion delta. [selection_protocol.py](harness/selection_protocol.py), [internal_validation.py](harness/internal_validation.py), [train_experiments.py](harness/train_experiments.py), [fixed_pool_scoring.py](harness/fixed_pool_scoring.py), [run_precision_evolution.py](cli/run_precision_evolution.py). | The fold partition is fixed and repeatedly inspected by the reviser, so the score is a development signal rather than an unbiased estimate; fragment purging and spatial blocks do not prove neuron independence; the bootstrap reflects row resampling only and, in v13, changed no decision (binding by default since v15; next row). The outer gate, K and margin were unchanged in v13. No paper is reproduced. | Implemented 2026-10-03; synthetic regression tests only (see the evidence log). Whether out-of-fold selection improves development-validation gain over in-sample selection is unmeasured; the `in_sample` flag exists for that comparison. |
| Paired bootstrap of a model-comparison statistic (Efron and Tibshirani, *An Introduction to the Bootstrap*, 1993) with Poisson(1) weights as the large-sample approximation to multinomial resampling (Chamandy, Muralidharan, Najmi and Naidu, *Estimating uncertainty for massive data streams*, Google technical report, 2012); **engineering reference** with **project-specific** design in v15 | Promotion requires the paired Poisson-bootstrap lower bound of the equal-brain mean Precision@K delta to exceed zero in addition to the point gain over the margin ([fixed_pool_scoring.py](harness/fixed_pool_scoring.py) `bootstrap_acceptance`, [run_precision_evolution.py](cli/run_precision_evolution.py) `--promotion-gate`). | Resampling rows of the fixed pools measures row-sampling noise only; it ignores neuron-level dependence, the repeated use of the same development-validation brains and scorer nondeterminism, so it filters noise-level promotions rather than testing generalisation. Alpha and the draw count are conventions, not tuned. | Implemented 2026-10-05; synthetic tests only. Whether the stricter gate raises final development-validation precision or only reduces the number of promotions is unmeasured. |
| Resource allocation between arms by observed progress and remaining room, in the spirit of successive-halving / bandit schedulers for configuration search (Jamieson and Talwalkar, AISTATS 2016; Li et al., Hyperband, JMLR 2018); **adapted idea**, deterministic rules with a floor rather than a probabilistic policy | Each active kind gets an initial generation; the host then prioritizes the rotation floor, pending follow-ups, recent validation point gain and remaining configured objective ([kind_schedule.py](harness/kind_schedule.py), `CandidatePool.next_plan(order=...)`, `--kind-schedule`). Deferred follow-ups remain pending. | Two arms, no confidence bounds, no elimination: a heuristic allocation, not a regret-bounded algorithm. Headroom is not a prediction of achievable gain; momentum uses development-validation outcomes, so scheduling carries indirect validation feedback. | Implemented 2026-10-05, revised through 2026-11-05; synthetic scheduler and driver regressions. Whether adaptive allocation beats strict rotation on final development-validation performance is unmeasured; `--kind-schedule alternate` is the control. |
| GEPA-style reflective lineage memory (Agrawal et al., ICLR 2026) above; **project-specific extension** in v17 | Feedback and failure cases follow the assigned search branch with an explicit branch-versus-accepted comparison; sessions leave a bounded structured handoff (open questions, evidence verdicts, next experiment) that the host stores next to measured facts and surfaces to the next session of that kind ([failure_cases.py](harness/failure_cases.py), [hypothesis_memory.py](harness/hypothesis_memory.py), [run_precision_evolution.py](cli/run_precision_evolution.py)). | The handoff is an agent claim; only the adjacent host fields are measurements. Relevance ranking is lineage and recency, not learned. No promotion or selection rule changes. | Implemented 2026-10-06; synthetic tests only. Whether branch-aligned feedback or handoffs shorten the path to accepted gains is unmeasured. |
| Existing CodeAct-style executed analysis above; **project-specific extension** in v14 | Agent-written `describe(context)` executed by the host over the cached candidates (the detector band, plus the GT-labeled extension since 2026-10-12) in parallel isolated workers, with code-hash result caching, wall-clock budgets, label-free context transport and registration as predictors. [context_cache.py](harness/context_cache.py), [descriptor_contract.py](harness/descriptor_contract.py), [descriptor_runs.py](harness/descriptor_runs.py), [precompute_context_cache.py](cli/precompute_context_cache.py). | Not a feature-selection algorithm from the literature: the host predefines no quantity; it moves the raw inputs next to the computation. Pool-scale label-conditional summaries increase adaptive use of TRAIN labels; the out-of-fold selection and outer gate are the guards. Coverage is bounded by the cache: the detector band (20,000 rows at first, 50,000 since 2026-10-08) plus, since 2026-10-12, the GT-labeled rows outside it. | Implemented 2026-10-04; synthetic regression tests with real sandboxed workers (see the evidence log). Real-brain cache throughput and any ranking benefit from agent descriptors are unmeasured. |
| Positive-unlabeled evaluation setting (Elkan and Noto, *Learning classifiers from only positive and unlabeled data*, KDD 2008) as motivation; **project-specific** design | Labels become 1 / 0 / NaN from GT-availability sidecars; ranking, Precision@K, bootstrap, selection and fitting use GT-labeled rows only; `fit` may opt into unlabeled-row predictors (`X_unlabeled`). [label_availability.py](harness/label_availability.py), [fixed_pool_scoring.py](harness/fixed_pool_scoring.py), [selection_protocol.py](harness/selection_protocol.py), [classifier_training.py](harness/classifier_training.py). | Availability is a geometric GT-coverage rule, not a measured labeling propensity; no PU estimator or class-prior correction is implemented, and `X_unlabeled` only enables agent-written semi-supervised programs. Precision then describes candidates near traced neurons, not the whole brain. | Implemented 2026-10-09; synthetic tests only. Effect on promotion decisions and final precision is unmeasured. |
| No claimed paper algorithm; **project-specific** | Three label-independent folds, fragment purging, 500-um split blocks, diagnostic constant masking, matched-case sampling, exact-code evidence binding, and hypothesis stagnation penalties. [internal_validation.py](harness/internal_validation.py), [failure_cases.py](harness/failure_cases.py), [hypothesis_memory.py](harness/hypothesis_memory.py). | Internal folds are repeatedly inspected TRAIN data. Spatial blocks plus fragment purging do not prove neuron independence. Two nonpositive ablations lower priority rather than refute a hypothesis. Protected-reference cadence and the mean development-validation gate remain separate. | Implemented 2026-10-02; assumptions and thresholds require future evaluation. |
| [CodeAct, ICML 2024](https://proceedings.mlr.press/v235/wang24h.html), `wang2024`; **adapted idea** in v10 | The agent writes executable analysis actions, observes results, then revises its investigation. [volume_analysis.py](harness/volume_analysis.py) and [volume_analysis_guide.md](artifacts/volume_analysis_guide.md) apply this pattern to TRAIN 3D pixels and aligned fragments. | A bounded microscopy analysis interface, not a general shell/interpreter agent or reproduction of CodeAct training. Our context schema, four-case batch, eight-execution allowance, sandbox and provenance are project-specific. Optional 2D previews are not required. | 37 scoped tests and real merge/split data-access checks passed on n257. No live LLM comparison, discovery gain or latency reduction has been measured. |
| [LLMCompiler, ICML 2024](https://proceedings.mlr.press/v235/kim24y.html), `kim2024`; **deferred** broader orchestration | Dependency-aware execution and complete experiment packets remain proposals in the literature note. Existing grid, inspection, ablation and volume tools combine operations within a call. | No dependency compiler, parallel generation scheduler or general experiment-packet interface is implemented. Volume cases execute sequentially in one worker; batching alone does not reproduce the paper's system or establish its speedups. | No orchestration speedup claim. |
| Existing CodeAct-style executed analysis, FAMOSE/Crafter-inspired paired diagnostics and GEPA/AlphaEvolve-inspired branch retention above; **project-specific extension** in v12 | Host-observed evidence registry, required measured comparisons after stalls, separate execution/incompletion counters, and next-kind follow-ups from promoted references. [research_evidence.py](harness/research_evidence.py), [candidate_pool.py](harness/candidate_pool.py), [train_experiments.py](harness/train_experiments.py). | These thresholds, mandatory receipts and immediate scheduling rules are our design, not algorithms attributed to those papers. Observed execution and workspace lineage do not prove scientific novelty or conceptual ancestry. No MCTS or new validation-selection rule is introduced. | Synthetic verification only; no claim of discovery speedup or ranking gain. A future matched-budget ablation must compare useful feature hypotheses, novel measurements, interaction cost, completion failures and development-validation gain. |

### Workflow revision evidence log

Log paths refer to local, Git-ignored evidence. On 2026-10-31 the surviving
completed logs were moved to `log_archive/`; active output remains in `log/`.
Earlier `log/...` references below that have no corresponding archived file
were already absent before this move. They preserve historical provenance and
previously recorded results, rather than evidence reverified in this audit.

| Date / version | Change and motivation | Verification / future evidence |
|---|---|---|
| 2026-12-04 / `model_sandbox.restrict_filesystem(..., execute_paths=())` | **No change of the evolution workflow.** An optional fourth argument names programs the closed process may also start (Landlock's execute right on those files). No model worker and no rule search passes it, so nothing can be executed inside their boundaries, as before. It was added for `candidate/discovery/run_autodiscovery.py` (a plan the user approved that day), which lets AutoDiscovery start its own interpreter for analysis code inside the filesystem boundary of a rule search. | `proofreader_evolve/tests/test_model_sandbox.py` (8 passed, n05): the access masks of the path rules with and without the argument, and in a forked child under the real boundary an interpreter starts only when both it and the program loader are named. The four task texts of the rule search are the same bytes as before and the self-tests of both engines pass for both kinds (`candidate/discovery/README.md`, "An exploration before a search"). |
| 2026-11-27 / one segmentation model on the four brains with a denoised Google segmentation: 789202, 841260 and 794495 change source | **Data source change at the user's request; no rule change; three graph reloads.** 789202 and 841260 (development validation) moved from `..._segment_09_it2` to `denoised.unet_tri_denoised_2370000_move_09_segment_09`, and the post-analysis brain 794495 from its raw segmentation (`raw.unet_449_792_202_splits_and_merges_831600`) to the folder of that name; 802449 (TRAIN) already used `denoised_v2.unet_tri_denoised_2370000_move_09_segment_09`, so no TRAIN brain changed. That the four folders hold one model rests on their names. Caches, raw pool tables and sidecars, the 794495 companions, alignment receipts and reference metrics of the three brains were rebuilt; the candidate rules and `candidate_pools.json` rule fields are untouched (its evidence blocks were refreshed from the reruns). Two defects were handled on the way. A fragments entry is listed by prefix, so `.../swcs` on 794495 also read the sibling folder `swcs_unfiltered/` and loaded every long fragment twice: `labeled_cache.source_check` now refuses an entry whose prefix reaches more than one folder, and the entry names `swcs_unfiltered`. 789202's new folder has the `info` defect of its predecessor, so the builder's label stage, `notebooks/evaluate_skeleton_metrics.py` and `notebooks/split_canonical_gap.py` install `scripts/gzip_info_fallback.py` as well. Effect on the labels the runs are measured on (merge / split positives of the pools): 789202 15 / 5,260 to 14 / 5,504, 841260 131 / 3,322 to 145 / 4,051, 794495 173 / 2,497 to 64 / 5,138. Validation figures of runs before this date do not compare on 789202 and 841260, nor post-analysis figures on 794495; the next run sets its own seed baseline. The user's decisions of 2026-11-28 on what this left open: `swcs_unfiltered` stays the fragments folder of 794495; the merge rule keeps `gap=20`, although `gap=40` now meets the 0.90 site-recall target on every brain (worst 794493 0.920, 6.0 M candidates against 3.9 M); the results and figures made on the replaced segmentations were deleted (`evaluation/results/` folders of 2026-11-18 to 23, the 794495 figures in `figs/`, the earlier alignment overlays of the three brains); and the two feature specifications in `markdowns/` were brought to the 794495 companions of 2026-11-27 (counts and baselines only; rules and code unchanged). | Source receipts 100% (794495), 98.8% (789202) and 99.2% (841260) in `docs/fragment_segmentation_match.md`; the rebuilt caches agree with the reference metrics as the earlier ones did; alignment receipts from six overlays per brain; eleven-brain raw preflight passed (`proofreader_evolve/log/preflight_segment09_20261127.log`); unit tests `agentic/tests/test_labeled_cache.py` (22 passed, n08). No evolution run has been made on the new pools. The final policy of `precision_20261115_234249_byxx989h` was loaded with zero generations instead (no language model): run `precision_20261127_174232_ptucfcr7` reproduces the original run's figures on the six TRAIN brains and on the three unchanged validation brains exactly, and gives pooled validation merge average precision 0.1696 (0.1520 on the earlier pools) and split 0.9081 (0.8694), against raw heuristics 0.0427 and 0.8767. The same policy on 794495 (`proofreader_evolve/evaluation/precision_20261127_204409_z5d4t1_n`): merge 0.0838, 10 of 64 in the top K (raw heuristics 0.0199, 2 of 64), split 0.9154, 4,302 of 5,138 (0.8846, 4,180). Details: `docs/dataset_artifact_dependencies.md`, `docs/labeled_caches.md`, `docs/stage3_evolution.md`, `proofreader_evolve/evaluation/README.md`; the edit experiments of both brains were made again (`evaluation/README.md`). Feature specifications (2026-11-28): every figure recomputed with `agentic/canonical_stats.py` from the companions of 2026-11-27 (794495 merge 6,852 labeled rows with 64 positives, degree baseline average precision 0.0199; split 11,047 with 5,138, gap baseline 0.8846, the raw-heuristics figures of the post-analysis), and `scripts/check_rerank_spec_code.py` passed for both kinds on the new files (specification code against the evolution readers: 200 neighbourhoods and 20 image patches each, no mismatch) after two faults of the checker itself were fixed (the manifest's `graph_to_world` text, the padded anchor row of merge candidates). |
| 2026-11-26 / segmentation folder of 789202 renamed on the bucket; the configuration entry follows | **Data source path change at the user's request; no rule change, no graph reload.** The folder adopted on 2026-11-05 (`whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09_it2`) holds no object any more and cannot be restored (seven-day soft delete, no versioning; last read 2026-11-06). `denoised.unet_tri_denoised_2370000_move_09_segment_09_it2`, written 2026-11-09, is the same segmentation under a new name, and the entry of `configs/segmentation_paths.json` now points at it. The cache of 2026-11-06, its pool tables and labels are untouched; evolution runs never read the segmentation. The new folder's `info` object is stored as gzip bytes without `Content-Encoding`, which TensorStore readers reject; the repository's credential is read-only, so `scripts/gzip_info_fallback.py` decodes the object on our side for `evaluation/run_capsule_original.py` and `labeled_cache.source_check`. The builder's label stage and `notebooks/evaluate_skeleton_metrics.py` do not have it: a rebuild of the 789202 cache waits for the object to be repaired or needs the same call. | Checked before the change, against the cache: the fragment's id at 1,500 of 1,500 sampled fragment nodes, the stored label at 2,945 of 3,000 labeled GT nodes (none another id), 18 of 18 long SWCs on the cache's fragments; the other folder of that date and the pre-2026-11-05 source give no match (`notebooks/log/segmentation_source_789202_20261126.log`). `source_check` receipt with the counts of 2026-11-05 in `docs/fragment_segmentation_match.md`; details in `docs/dataset_artifact_dependencies.md`. Unit tests `agentic/tests/test_labeled_cache.py` (21 passed, n08). The capsule ran on 789202 through the fallback that night (four runs, 12 neurons, `candidate/README.md`). |
| 2026-11-18 / documents: one statement of the role of 794495 (post-analysis since 2026-11-14) | **Documentation only; no workflow change.** On 2026-11-14 the user decided to use 794495 for post-analysis: after a run has ended, its final policy is applied to the brain once, without a formal protocol, and the brain keeps having no role inside a run. That decision and the two evaluations made since (the final policies of jkc36yxa on 2026-11-15 and of byxx989h on 2026-11-17) were recorded only in [evaluation/README.md](evaluation/README.md) of this package. The root README, Stage 3, the prerequisites, cache and artifact documents, the capsule import note, `markdowns/README.md`, TODO and the head of this file still said "reserved for a future independent validation process" and listed testing among the excluded uses. They now give one short statement and link to its home, [Stage 3, current dataset roles](../docs/stage3_evolution.md#32-prepare-tables-and-launch-a-run). The root `evaluation/README.md` was rewritten as what it is: a source audit of repository versus capsule GT and image for 794495. In this table the three GPU rows were put in date order and given their third cell. | Text check: the old wording remains only in dated history rows and plan documents. Figures on 794495 so far: merge average precision 0.1285 and 0.1173, split 0.8438 and 0.8419, against raw heuristics 0.0301 and 0.8255; point estimates, and two policies have now been scored on the brain, so a further figure is not a first look. |
| 2026-11-18 / First agent run with `--gpu`; the worker's CPU-time limit; larger GPU budgets | **The run.** `precision_20261118_000444_8gpg1yd6` (n01, four generations, 9 h 25 min) answered the question left open on 2026-11-17: sessions do take the patch path on their own. Generations 1 (merge) and 2 (split) used descriptors and tree models and were promoted (0.0164 to 0.0816; 0.4259 to 0.8610). The two follow-up generations trained 3D CNNs on the patches of every labeled row and stacked the output into the tree model: merge out-of-fold 0.1051 / 0.1057 against the parent's 0.1060 (`not_measured`), split 0.8826 with one seed and 0.8799 with another against 0.8809 (rejected on validation, +0.0008). No reliable gain at this network size; no sandbox or determinism failure; 45 to 55 minutes per CNN attempt. **A defect it exposed.** Two fits with larger crops were killed by SIGKILL two minutes after their start; the message said `cause unconfirmed (worker address-space cap ...)`, and the session spent two attempts reducing memory. The cause was `RLIMIT_CPU`, set to the timeout plus one second in `classifier_train_worker.py`: CPU time adds up over threads, so with 32 threads a busy worker had about 113 s of its 3600 s. Reproduced on n243 with the real worker (32 threads, timeout 3600 s, 150 s of work: killed after 119 s; one thread: fine). The limit is now the timeout times the worker's threads, and the kill message names the CPU-time limit with its value and says that the address-space limit raises `MemoryError` instead of killing. The limit was correct when workers had one thread (before 2026-10-27); the same message appears once in jkc36yxa and three times in byxx989h, minutes into fits of large tree ensembles, which fits this cause (not examined one by one). The scorer worker is single-threaded and unchanged. **Also.** `image_context_guide.md` says that `predict` receives every candidate of a pool and only selected rows carry a patch (one `predict` of the run allocated 228 GiB for 2.2 million rows). A GPU worker records its peak GPU memory (`gpu_peak_mb` in `status.json` and the fit record), because in this run GPU use could only be inferred from the programs. The GPU launch in the docs now uses `--classifier-time-budget 14400 --classifier-search-seconds 57600`, four times the values of this run, at the user's request; the standard launch and the code defaults are unchanged. **Figure.** `data_overview.png` redrawn the same day for two boxes of "Five ways the agent turns x and c into a score": `training.py` no longer says "any CPU learner" (CPU, or GPU with `--gpu`), and `LOCAL_IMAGE` names both row selections (Top-K boundary or every labeled row). The other figures state nothing the GPU work changed. | `tests/test_memory_budget.py` runs four busy threads for 10 s under a 20 s timeout through the real worker: killed on the old limit, passes on the new one; the run-scale case (32 threads, 3600 s, 150 s of work) completes; the GPU test asserts a positive `gpu_peak_mb`. Not done: a run under the new budgets; the wasted re-fit after a failed proposal write (once, a session's slip) and the 20 minutes of evaluation steps per attempt are left as they are. |
| 2026-11-17 (evening) / GPU mode: patch cache on local disk, limits enforced while reading, start-up check in a real worker | **Three gaps of the first version, found by its own fixed-network run and by review.** (1) The patch cache was `image_cache/` in the run directory on the network file system; the merge generation of the fixed-network run spent 21 of 64 minutes writing patches there and 28 in evaluation steps that read and copy them again. New `--image-cache-dir`: unset keeps the run directory, `local` uses the step's temporary directory on the node's local disk (`image_cache_<run name>/`, removed with the job), a path names another parent; the driver checks write access and free space of at least `--image-cache-gb` at start (`image_cache_directory`). Worker directories were on local disk already (the step's `TMPDIR`), so nothing changed there; a worker call still gets a copy of exactly its rows (fold isolation unchanged), and image-extraction worker logs stay in the run directory (`CandidateImageStore.log_directory`). (2) My concurrent prefetch read every selected row before the byte limit was compared, so an oversized request downloaded a whole pool before failing; the readers now add each patch to a shared count as it arrives and none starts a further read once over `max_total_mb` or the transport limit or after a failure (my first form of this counted in the collecting thread, which receives results in input order: with one slow read at the front all 256 of 256 reads still happened in a reviewer's reproduction; the count moved into the readers the same evening, and a test with two readers and a held first read fails on the first form with nine reads and passes with five). `stage_images` sums a call's files before copying any. The cache's budget check, rename and count are under one lock and count the stored file (`_commit`); the old check read the count outside the lock and compared uncompressed bytes. (3) The start-up check looked at `CUDA_VISIBLE_DEVICES` and `nvidia-smi` only; `model_execution.gpu_worker_check` now runs a small CUDA product in a real sandboxed fit worker with the run's limits before any brain is loaded (25 s on n01) and takes the device name and memory from it. | 622 tests OK on n243 (4 GPU tests skipped; run before the reader-count correction; after it the 32 test files that touch the driver or the image store were rerun on n01, 370 tests OK with the GPU tests included), the 24 tests of `tests/test_gpu_mode.py` OK on n01; new among them: 24 threads committing to a cache with room for ten keep exactly ten, an oversized request stops after at most five of nine reads, nothing is copied when a worker call is over the limit, the three cache locations, the check's failure message. Timing on n01, 754612 merge, 2,348 rows, level 1 / 16 um, two passes each (`log/image_cache_timing_20261117.log.txt`): cold read 138 / 122 s on the network file system against 52 / 40 s on local disk, cache hit 28 / 39 s against 2.1 s, copy to a worker directory 29 / 17.5 s against 0.3 s. The guide's network through the real driver, no LLM: a small merge run (three TRAIN brains, validation 794493, 20 min, `log/gpu_fixed_network_20261117.log.txt`) passed every stage and was rejected by the rule (0.0067 to 0.0064); the full six-brain merge generation repeated with the cache on local disk (`log/gpu_fixed_network_full_merge_20261117.log.txt`) took 33 minutes against 64 (patch read 11.3 against 21 min, four trainings 2.7 against 10, fold predictions 2.4 against 4, evaluation steps 16.5 against 28), same out-of-fold average precision 0.0278, `not_measured` again. **Not as large as I had predicted** (I had said an hour would become ten-odd minutes): copying is gone, but the remote read remains, and the three evaluation steps start eighteen frozen-model workers that each import torch, initialise CUDA, decode every patch and predict twice. Access without a copy was therefore not built. Not yet verified: that a session chooses the patch-network path after the prompt change (the short agent run is the next step), split at full scale on local disk, larger crops. |
| 2026-11-17 / GPU mode (`--gpu`): agents may train on the allocation's GPU; patches for every GT-labeled row | **A capability, at the user's request, with a known price.** The user allocated a node with an NVIDIA L40S and asked that agents decide how to use it. Until now `run_worker` blanked `CUDA_VISIBLE_DEVICES`, the sandbox listed no NVIDIA device and no `ioctl`, and the guides said no GPU exists; the raw-patch path (`LOCAL_IMAGE` `raw_patches: True`, fit and predict with `images`) existed for pilot selections only (at most 4096 rows chosen by a predictor, 1 GiB per worker call, one reader). Changes: `--gpu` (off by default; the run fails at start without a visible device) sets one switch in `model_execution` so that fit and predict workers, and only those, receive the GPU; `model_sandbox.isolate(..., gpu=True)` admits the `/dev/nvidia*` devices with device ioctls, the driver's information files, writes to `/proc/self/task`, and the calls `ioctl`, `eventfd2`, `setsockopt`, `bind`, `listen`, `socket` (AF_UNIX only), with `connect` made to fail; each addition was found by tracing a CUDA start-up inside the sandbox. `LOCAL_IMAGE` gains `selection_mode: 'judgeable'` (every GT-labeled row, chosen by the host); missing patches are read by eight concurrent readers; the transport limit and the cache budget become `--image-transport-gb` (default 1) and `--image-cache-gb` (default 20). The per-call copy of a worker's own rows is kept, so fold isolation is unchanged. The check that `predict` returns identical scores twice is unchanged; the guides tell agents how to make GPU inference deterministic. Accepted by the user: agent-written code can reach the NVIDIA driver's ioctl interface, which the CPU sandbox does not expose. Agent-facing text changed in `classifier_guide.md` (three passages), `image_context_guide.md` (three), `scorer_rules.md` (one) and `model_environment.json` (`gpu`, `image_transport_bytes`, `image_cache_bytes`). A first version on purpose: no shared cache, no capacity estimate before reading, no tolerance for non-reproducible inference (the limits are listed in `docs/stage3_evolution.md`, GPU mode). | `tests/test_gpu_mode.py`, 12 tests: the switch (GPU hidden unless enabled; fit and predict only; the scheduler's `CUDA_VISIBLE_DEVICES` passed unchanged; a requested but absent GPU fails), the selection and the transport limit on synthetic fixtures, and on n01 a fixed small 3D network through the real sandboxed workers: trained on the GPU, saved, reloaded by two fresh workers with identical scores, and no GPU inside the same worker without the switch (those two tests are skipped where no GPU is allocated). 90 tests of the image, classifier, sandbox and driver modules pass on a CPU node. Real store, 754612 merge, 2,348 labeled rows: 20 s cold at level 1 / 32 um (174 KiB per row), 2 s from the cache, 1 s to copy. A two-generation run with `--gpu` alone (`precision_20261117_142839_hz3978xb`, stopped by the user in generation 2; generation 1 promoted merge to 0.1584) used descriptors and tree models only and never the GPU. Added after it: one prompt paragraph present only with `--gpu` (`gpu_prompt_text`: the option, where its example is, not a requirement) and a complete small 3D network in `image_context_guide.md`, which the GPU tests now extract and run (15 tests on n01, among them CPU inference of the frozen network within 1e-3 of the GPU's). The guide's example then ran in place of an agent through the real driver (six TRAIN, five validation brains, no LLM, 3 h 25 min): merge 27,403 rows, out-of-fold average precision 0.0278 against the seed's 0.0260, not measured; split 39,984 rows, 0.6528 against 0.4444, measured on validation and promoted (0.4259 to 0.6293); no prediction rejected for irreproducibility; fit workers seen on the GPU at up to 730 MiB and 93%, predict workers at 598 MiB. Time of the merge generation's 64 worker minutes: 21 reading patches into the cache on the network file system, 10 for four trainings, 28 for evaluation steps that copy every patch file again. Not yet verified: that a session chooses this path after the prompt change, larger crops, and any effect on results; the example's figures are those of an interface demonstration. |
| 2026-11-15 / remote image reads: longer wait, batch retry, traceback of a failed generation | **A generation lost to a stalled read.** Run `precision_20261114_133715_jkc36yxa` (ten generations, the first with compact tool replies; final validation average precision merge 0.1608, split 0.8661) lost generation 5: the submitted split candidate was beyond TRAIN noise (selection gain +0.0027, 80% interval [+0.0018, +0.0037]) and failed at `validation_descriptors` with `Descriptor batch 2 failed: TimeoutError:` about three minutes into brain 794491, far inside the 7200 s budget. The bare `TimeoutError` is what a tensorstore `Future.result(timeout=...)` raises; no traceback was recorded, so the read that stalled (store open, metadata or patch) is not known. The same failure ended generation 5 of run `precision_20261031_175627_2okbyg6b`. Three changes: the wait for one remote read is `image_context.READ_TIMEOUT_SECONDS` = 120 s instead of 45 s (the slowest ordinary patch read measured was 33 s); `DescriptorRuns.compute` runs a batch that fails with `TimeoutError` again up to `BATCH_TIMEOUT_RETRIES` = 2 times while wall budget remains, and fails at once on any other error; the driver stores the chained traceback with `generation_error`. Whether the read was slow or hung is unknown, so the longer wait and the retry address both. Also recorded from that run: `candidate_pool.json` (435 KB) exceeds the 256 KB file-read limit although the prompt names it; four split generations after the first promotion moved validation average precision by +0.005. | `tests/test_descriptor_compute.py` (a batch that times out twice succeeds on the third attempt with `batch_retries` 2 and two retry events; three timeouts fail with the same message as before; a program error is tried once; no retry once the wall budget is spent) and `tests/test_fixed_pool_scoring.py` (the traceback of a failed revision names the failing function). Not yet verified: the behaviour on a real stalled S3 read, which cannot be provoked; the next occurrence will show a `descriptor_batch_retry` event or a traceback. |
| 2026-11-13 (later) / compact tool replies, after an audit of what reaches a session | **A measured delivery problem.** `notebooks/feedback_use_audit.py` on the thirty generations of runs `bfg7kacp`, `tuap47i8` and `cie_rbwq`: the CLI handed 177 tool replies to the session as a 2 KB preview plus a file path (replies from about 55 KB; one of 52 KB arrived whole), among them 105 of the 111 replies of the training tools, and the sessions read the file for 38 of those. The objective, `selection_gate` and (in `cie_rbwq`) its resampling interval lie in the first 2 KB and were received in 104 of 111 replies; `per_kind_by_family`, `per_kind_statistics`, `ranking_delta` and the example rows were received in 35 to 37. All 34 `restore_candidate` replies were cut and none of their files read. Of the files the prompt names, sessions opened `search_plan.json` in 30 of 30 generations, `hypothesis_memory.json` in 20, `classifier_guide.md` in 18, `train_feedback.json` in 13, `failure_cases.json` in 11 and `candidate_pool.json` in 1. Raising `MAX_MCP_OUTPUT_TOKENS` (2026-10-05) had not moved the size at which replies are parked. Since this change a reply carries the conclusions and names the file with the detail (`harness/tool_replies.py`, budget 30,000 characters): an attempt's reply keeps its record, the gates, the per-brain comparison and, under `feedback`, the per-kind and per-family statistics and ranking changes, while the example rows, per-brain cells, `reading_guide`, `k_rule` and `selection_protocol` stay in the attempt's `feedback.json`; a grid lists short rows and the restored best; descriptor runs and probes report one digest per column (`column_summary`) and name their `result.json`; `search_memory` returns what an experiment was, its gates and its diff. Agent-facing text changed in `classifier_guide.md` (two passages), `descriptor_guide.md` (two) and `local_context_guide.md` (one). `train_feedback.json` and the prompt are unchanged. | `tests/test_tool_replies.py` (15 tests on records of the runs' shape and size: every reply inside the budget, the conclusions present, the caller's record unchanged, an oversized reply recorded in the trajectory, the named files inside readable trees); `tests/test_descriptor_compute.py` reads the moved detail from the named files. The transformation replayed on the three runs' own records (159 attempts, 104 grids, 24 descriptor runs, 25 probes, the five largest memory entries of each run): replies of 51 to 205 KB (medians) become 11 to 27 KB, the largest 29.2 KB, none above the budget, and no attempt reply lacks a conclusion field. The whole suite on n269: 596 of 598 tests passed; the two that did not were a test that read a grid row's per-brain comparison (now read from `best`) and a tool handler given a mock without a name (the size check now tolerates it), and their modules pass after the corrections (44 tests); the suite was not rerun as a whole after them. Delivery measured on run `precision_20261114_133715_jkc36yxa` (2026-11-15, the same audit): 0 of 36 training replies cut to a preview, the per-family statistics, other rank statistics and ranking changes present in all 33 replies of successful fits; one `inspect_failure_cases` reply (51 KB, not a compacted tool) was parked and recorded as `tool_reply_over_budget`; no session read an attempt's `feedback.json`. Not yet verified: any effect on results (one run). Runs from here on give sessions more information per reply than the runs before, so session behaviour is not strictly comparable across this change. |
| 2026-11-13 / an objective per kind (`--objective merge=NAME,split=NAME`); validation scores stored for replays | **Project-specific design at the user's request.** Merge pools hold 1 to 9% positives and split pools about 40%, and in the runs of 2026-11-12 the average-precision and pAUC criteria disagreed on two of ten split submissions, so one objective for both kinds is a constraint, not a choice. `--objective` accepts one name (as before, every record unchanged) or `merge=NAME,split=NAME`; each kind's TRAIN selection, feature ablation, TRAIN noise check, bootstrap, rule and scheduling figures use that kind's objective, and a kind's TRAIN objective and promotion statistic remain the same. `Budgets.objective` raises when the kinds differ, so a reader that ignores the kind fails instead of using the wrong statistic. Separately, the driver now writes `validation_scores/seed.npz` and `validation_scores/gen<NNN>.npz` (the labeled rows' scores of every measured submission, host-only, a few hundred kilobytes each): until now a question such as "what would another objective, margin or resampling unit have decided" could not be answered for a finished run without scoring its candidates again. `notebooks/promotion_rule_replay.py --objective ...` recomputes the table from these files. Not changed: the documented launch (average precision for both kinds), the scheduler's comparison of the two kinds (their gains and headroom are in different units when the objectives differ, as their value ranges already were), and what the reviser may read. Agent-facing: the feedback's objective name follows the kind; no guide text changed. | Tests as in the provenance row. A three-generation run on the real pools with a stub in place of the reviser and `--objective merge=average_precision,split=pauc` (2026-11-13, the documented launch otherwise; the stub submits the host's raw heuristics): merge promoted on average precision 0.0164 -> 0.0387, split promoted on pAUC 0.0500 -> 0.4637 (both equal the recorded raw-heuristic baselines), the third generation ended `not_measured`; selection metric, gate statistic, ledger and scheduler headroom followed each kind's objective; `validation_scores/` held `seed.npz`, `gen001.npz`, `gen002.npz` (139 to 326 KB), and `notebooks/promotion_rule_replay.py --objective average_precision pauc` recomputed from them the recorded intervals exactly and the decisions under the other objective. The run directory was a scratch directory and is not kept. The whole suite (582 tests) passed on n269 the same day. A follow-up sweep that day found three readers that still assumed one name per report: the offline report dropped a per-kind objective (`evolution_report._metrics`) and its page printed the manifest's joined string as one kind's selection statistic (`report_assets/report.js`), and the `classifier_fold_fits` trace line printed the mapping; all three now name the kind's objective (`tests/test_evolution_report.py`, `node --check` on the script, 52 tests of the four affected modules). Not yet verified: an LLM-reviser run with different objectives per kind, and the report page of such a run in a browser. |
| 2026-11-12 (later) / one promotion gate; judge, bootstrap mode and head guard removed; bootstrap over fragment groups | **Simplification at the user's decision, with one correction.** After the rule gate existed, four gate modes (`bootstrap`, `margin`, `judge`, `rule`), two head protections (the point-estimate head guard and the guard rail) and a second judge table did overlapping work. Removed: `--promotion-gate judge` with `--judge-votes` / `--judge-model` / `--judge-effort` / `--judge-shadow`, the LLM prompt and vote code, the junction-only second table (it changed none of eight merge decisions), `--promotion-gate bootstrap` and `fixed_pool_scoring.bootstrap_acceptance` (covered by the rule), and the head guard everywhere (`--head-guard-statistic`, `--head-guard-tolerance`, `Budgets.head_guard`, the selection gate's field and the preference when the best TRAIN candidate is restored, which is now the highest selection objective). `--promotion-gate rule` is the default; `margin` stays as the point-estimate gate of the tiny-fixture tests. The module is `harness/promotion_gate.py`; new ledgers carry the table under `validation_gate.gate_table` (ledgers of 2026-11-10 to 2026-11-12 keep `validation_gate.judge`); the words `head_not_improved` and `not_convincing`, which only the votes produced, are gone, leaving three. Correction: the paired bootstrap resampled candidate rows although candidates on one fragment share its geometry, image and tracing; it now resamples fragment segments, for the gate's table and for the TRAIN selection-noise check alike. Not changed: the selection protocols (the in-sample protocol is the tests' path and the within-brain folds serve the frozen / no-score arms), the per-family merge statistics in reports, and the TRAIN selection-noise check. Agent-facing text changed: the tool descriptions of `search_parameters`, `train_classifier` and `restore_candidate`, the feedback note on the objective, `artifacts/classifier_guide.md` and `artifacts/scorer_rules.md` (no head guard, three rejection words). `notebooks/acceptance_rule_replay.py` lost its `judge` stage; its recorded votes are kept and still summarised. The seven workflow figures were redrawn; `promotion_judge_overview.png` is now `promotion_gate_overview.png`. | On the TRAIN selection scores of the twenty generations of runs `precision_20261112_010152_bfg7kacp` and `precision_20261112_010306_tuap47i8`, resampling fragments instead of rows makes the 80% interval of the selection gain 1.08 times as wide for merge (median; 0.90 to 1.32) and 1.02 times for split (0.98 to 1.10), and changes no beyond-noise verdict (`notebooks/promotion_rule_replay.py` run before and after the change). The validation-side effect was not measured: validation scores of submitted candidates are not stored. Tests: the whole suite of `proofreader_evolve/tests`. Not yet verified: any run under the simplified gate; the effect of dropping the head-guard preference on which TRAIN candidate is submitted. |
| 2026-11-12 / promotion by a rule on the declared objective (`--promotion-gate rule`); TRAIN selection-noise check; corrected rejection categories; outcomes quoted in the prompt | **Project-specific design at the user's decision ("do 1-4"), changing the documented launch.** Findings on runs `precision_20261112_010152_bfg7kacp` and `precision_20261112_010306_tuap47i8`: the judge's fourteen voted decisions (thirteen unanimous) all equalled "pAUC interval above zero" while the declared objective was average precision; two split candidates better beyond noise in average precision, AUROC and precision at K were rejected and reported to the reviser as `not_convincing`; the rejection word was in the pool and plan files only and two later `rules.md` files mention it; six merge submissions with selection gains between -0.006 and +0.003 were sent to validation and none was promoted. Changes: (1) gate mode `rule`: the judge's table and guard rail, then the interval of the objective's gain above zero and the gain above `--precision-margin` (0.002 in the documented launch), no model call, `--judge-shadow` for recorded votes; (2) the objective therefore decides promotion as well as TRAIN selection; (3) `HEAD` for the votes' category is pAUC, precision at K/2 and the depth mean, the rule adds `gain_too_small`, and the prompt lists the kind's latest outcomes; (4) `--selection-noise-gate` (`--selection-noise-alpha`, default 0.2): the TRAIN interval of every candidate's selection gain is shown in `selection_gate.resampling`, and a submission whose lower bound is not above zero ends as `not_measured`. Agent-facing text changed: the prompt lines of `outer_history_text` and one paragraph of `artifacts/classifier_guide.md`. The CLI defaults (AUROC, bootstrap gate, no check) are unchanged. `promotion_judge_overview.png` and `validation_feedback_overview.png` were redrawn for the two gates, the five words and the TRAIN check. | Replay (`notebooks/promotion_rule_replay.py`, both runs, each decision with the run's own parents): of eighteen submissions that reached the table the rule agrees with the judge on sixteen at margin 0 (it accepts the two split candidates) and on sixteen at margin 0.002 (it accepts one of them and rejects one candidate promoted on +0.0009 as `gain_too_small`); the noise check at 80% would have kept eight of twenty submissions from validation (two already skipped as repeated or unchanged, five rejected by the votes, one by the guard rail) and none of the seven promoted ones; one interval took 4 to 11 s. Tests: `tests/test_promotion_judge.py`, `tests/test_selection_noise.py`. Not yet verified: any run with the new configuration; whether the reviser acts on the interval and the quoted outcomes; the margin's value beyond these two runs. |
| 2026-11-12 / workflow figures revised for the judge gate; two figures added | **Project-specific documentation update.** `workflow_overview.png`, `workflow_diagram.png`, `data_overview.png`, `end_to_end_workflow_diagram.png` and `workflow_story.png` (last drawn 2026-11-03) now show the promotion gate as the LLM judge or the bootstrap rule (the CLI default) with average precision or AUROC as the objective, the GT-positive floor of 10, the kind order floor, follow-up, gain, headroom, raw mode loading no detector and starting from a constant seed, whole-brain holdouts in raw runs, and the split rule's worst-brain candidate recall of 0.80 on twelve brains; they state that the agent learns the promotion status and, after a judge rejection, one fixed word. Two overflowing text bands in `end_to_end_workflow_diagram.png` were fixed. New: `promotion_judge_overview.png` (table, guard rail, five votes, host decision; example table from run `precision_20261112_010152_bfg7kacp`, generation 10) and `validation_feedback_overview.png` (what stays with the host, `outer_measurement`, the four rejection categories and their guidance). | Each PNG was rendered with `scripts/diagrams/render_svgs.py` and inspected for overflow and overlap. The figures describe the implementation; they are not run evidence. SVG sources are kept outside the repository. |
| 2026-11-11 / merge labels follow the metric's walk (`length_v2`); twelve caches relabeled | **Correction of the label source.** Positives come from sites recomputed on the cache by a port of `MergeCountMetric`; the port used one KD-tree of all GT neurons in a single pass and kept the node where a walk stopped, while the metric works one GT neuron at a time and moves a site to a branching node. On the six TRAIN brains 90 of 537 canonical sites had candidates within 20 um that were all labeled 0 (`notebooks/merge_junction_study/`). agentic-neuron-proofreader: `geometric_merge_sites(walk="per_neuron")` (default) with `"pooled"` kept for existing caches; `labeled_cache`: policy `length_v2` (default), `gt_label_policy.walk`, `--check-reproduce` against the recorded thresholds and walk. Computed in memory with the package's functions: junction positives 370 to 426 (58 gained, 2 lost), `tip_to_shaft` 53 to 51, canonical sites with a positive candidate 358 to 406, 41 still with candidates and no positive. **Relabeled 2026-11-11** (twelve caches, `--check-reproduce` passed on each: the pooled walk returned the stored labels and sites): cache sites 1,181 to 1,309; raw pools and sidecars rebuilt for the eleven development brains with every `pool_sha256` unchanged, split labels unchanged, merge positives 862 to 956 (802449 104 to 128, 754613 still 9 and below the floor); 802449 and 794495 companions regenerated (`--pool-only`); twelve alignment receipts re-recorded (overlays pixel-identical to the reviewed sets on ten brains, inspected again on 794491 and 794495); eleven-brain raw preflight passed; cache labels hold 0.888 of the 1,299 canonical sites within 50 um (0.813 before). The canonical sites are not a label source (user decision). Runs after the relabel are not comparable with earlier ones. **2026-11-12:** every notebook result that reads the cache's merge sites was redone on the relabeled caches (label counts and `label_availability_distribution.svg`, site counts, site census, `merge_shaft_reach`, `merge_site_gt_tip`, blind-site figures, pool sweep, `verify_add_cache_metrics`, `errors_per_neuron`) and the merge feature specification's counts and degree baseline were recomputed from the 794495 companion (173 positives, AP 0.030); their order is in `docs/dataset_artifact_dependencies.md`. The seed baselines are measured by the two runs started on 2026-11-12. | `labeled_cache/policy.py`, `labeled_cache/build.py`, `markdowns/labeled_dataset_cache.md`, `TODO.md` section 7 |
| 2026-11-11 / per-family merge statistics and a second judge table (reporting only) | The pooled merge statistics are raised by ranking junctions above `tip_to_shaft` rows; inside the junction family the accepted scorers reached a holdout AUROC of 0.63 to 0.84 (`TODO.md` section 7). Every merge cell now carries `by_family` and every report `per_kind_by_family` (`rank_statistics.family_statistics`, `aggregate_families`, statistics version `rank-statistics-v3-by-family`); TRAIN feedback shows them with a note; for merge the judge's prompt carries a second table restricted to junction candidates (`promotion-judge-v2-family-table`, gate version `target-kind-validation-judge-v2`). The objective, the head guard, the guard rail and the rejection category are unchanged. | `docs/stage3_evolution.md`, `tests/test_family_statistics.py` |
| 2026-11-10 / promotion by an LLM judge (`--promotion-gate judge`); documented launch uses average precision | **Project-specific design at the user's decision; changes the standing rule that no LLM takes part in promotion.** New gate mode `judge` (`harness/promotion_judge.py`, options `--judge-votes 5`, `--judge-model claude-opus-5-5`, `--judge-effort medium`): at a submission the host computes one joint paired bootstrap of AUROC, pAUC, average precision, precision at K/2, K, 2K and their mean (same Poisson(1) draws and seed as the bootstrap gate), rejects without a model call when a guarded statistic is significantly worse, and otherwise promotes on a strict majority of the requested votes of a model that reads the table only (no run id, code or reviser summary). Failed calls, refusals and unparseable answers count against the candidate; a failure to build the table rejects. The objective's bootstrap, the point gate and the head guard are still recorded and are not binding in this mode; kind scheduling reads the objective's point gain as before. The documented launch now passes `--objective average_precision --promotion-gate judge`; the command-line defaults (AUROC, bootstrap gate) are unchanged, so earlier commands and tests behave as before. `notebooks/acceptance_rule_replay.py` imports the module's prompt, statistics and guard rail, so the replayed judge is the deployed one. `artifacts/classifier_guide.md` (agent-facing) no longer says that only the validation objective with its noise bound and head guard controls promotion: it now names both gates and says that a promotion judge reviews every rank statistic with the top of the ranking mattering most. **Rejection category (same day, user decision).** A candidate the judge rejected is marked for later reviser sessions with one of four words (`significantly_worse`, `within_noise`, `head_not_improved`, `not_convincing`) that `promotion_judge.rejection_category` derives from the table's intervals alone; `CandidatePool.mark_validated` stores it and `outer_measurement.rejection` shows it in the pool, plan and training-tool results, and `classifier_guide.md` explains the four words. No heldout number, ballot or model text is passed on, and no category is given when no vote was cast. This adds about two bits per rejected submission to what flows from validation back into the search (one bit, promoted or not, before); it was added because rejected candidates were resubmitted in near-identical form in the 2026-11-09 runs (e7y6ie3_ generations 4 and 7). Motivation and evidence: the row below (AUROC insensitive to the merge head; the judge with intervals agreed with an average-precision gate on 14 of 15 non-seed pairs and accepted 1 of 60 null pairs; without intervals it was more conservative and its votes split more often, hence the intervals are always shown). Known costs: the decision is not exactly reproducible (ballots, reasons and request ids are recorded), the judge selects on development-validation data like any gate, and runs under this gate are not comparable with earlier runs. | `tests/test_promotion_judge.py` (11 tests at first: the objective's interval equals `paired_bootstrap`'s to 1e-12 for four objectives and both aggregations, point statistics equal the reports', floor cells drawn but not counted, strict majority of requested votes, guard rail over unanimous votes, numbers-only prompt, fail-closed paths, driver integration with accepting and rejecting ballots; with the rejection category 13 tests: the category as a function of the intervals, recorded only for a rejection with votes, present in the pool file a later session reads and absent from it everything else of the judge). The module reproduces the 2026-11-10 replay (13,790 values, maximum difference 3e-16) and the recorded AUROC bounds of all 19 pairs; one live three-vote call succeeded. **No evolution run has used the gate yet.** |
| 2026-11-10 / raw runs `uxuqkoag` and `e7y6ie3_` on the 2026-11-09 sources; offline replay of promotion rules | **Run evidence and an offline analysis, no workflow change.** Two ten-generation raw runs with identical arguments (documented resource options; first runs to register image descriptors on the denoised sources): `precision_20261109_230748_uxuqkoag` (n266, 12.0 h, 7 accepted) ended at validation merge AUROC 0.8813 (P@K 0.182) and split 0.9104 (P@K 0.802); `precision_20261109_225436_e7y6ie3_` (n267, 14.8 h, 5 accepted) at merge 0.8794 (P@K 0.128) and split 0.9064 (P@K 0.795); raw-heuristic baseline 0.762 / 0.886. The two accepted merge scorers have nearly the same AUROC and different heads (average precision 0.128 vs 0.100). `notebooks/acceptance_rule_replay.py` (new) rescored the 19 validated candidates on the validation pools through the driver's code path, measured every statistic's paired-bootstrap interval jointly, replayed four fixed rules and an LLM judge (`claude-opus-5-5`, numbers only, five votes), and measured false acceptance on null pairs built by swapping the rank-normalized scores of a real pair row by row. Findings and limits are in `TODO.md` section 3; the standing decision that no LLM judge takes part in promotion is unchanged. | Rescoring reproduced every ledger statistic exactly (maximum difference 0 over 18 candidates, descriptor values from the bank, nothing recomputed) and the joint bootstrap reproduced the gate's AUROC bounds on all 19 pairs. Logs `notebooks/log/acceptance_rule_replay_*_20261110.log`; outputs under `notebooks/acceptance_rule_replay/` (gitignored: `replay.json`, `judge_votes.jsonl`, `summary.md`). Judge cost about 6.6 USD for 750 calls. The replay holds each run's parent sequence fixed and the validation brains are development data. |
| 2026-11-09 / TODO.md reduced to open items; complexity question and simplified control arm recorded | **Housekeeping and an open research question, no workflow change.** `TODO.md` went from 861 lines to its open items: completed items, proposals superseded by the 2026-11-04 roles and the 2026-11-06 raw pools, everything about the context cache deleted on 2026-10-29, and the dated measurement tables were removed (they remain in `git show efcd2be:proofreader_evolve/TODO.md`; older rows of this log that cite a TODO table refer to that version). Each remaining item was compared with the code on 2026-11-09 (plateau counting, host-fault handling, heartbeat, reserved-brain guard: not implemented; image read retry, per-generation classifier search budget, GT check before cache reuse: implemented, items removed). New section 1 records the question whether the search-control machinery (branch pool, hypothesis memory, handoff, adaptive kind allocation, stagnation and plateau rules) earns its size, with the size figures and the proposal of a simplified control arm that keeps the TRAIN / validation separation, the bootstrap gate, whole-brain holdouts and three-valued labels and replaces only the inner loop by a single keep-or-discard line of work in the manner of Karpathy's `autoresearch` ([repository](https://github.com/karpathy/autoresearch); **deferred**, cited as the pattern of the proposal, nothing implemented). Section 2 lists design defects met during the 2026-11-08 / 09 image switches (file-identity cache binding, receipt precedence, resources not sized to the allocation, reserved default brain, duplicated documentation, three meanings of "raw"). | Size figures measured on the repository on 2026-11-09 (59 harness files, 54 driver options, 550 tests, 71 generations in the ten most recent runs with at least three generations, 42 accepted). The complexity assessment is a judgement: no mechanism has been removed in a run. The control arm needs a baseline run and a replicate on the 2026-11-09 sources first. |
| 2026-11-09 / launch recipe sized to a dedicated allocation; resource guidance documented | **Project-specific operating guidance, no mechanism or default changed.** The driver's resource defaults (`--classifier-threads` 8, `--classifier-memory-mb` 16384, `--classifier-time-budget` 300, `--descriptor-workers` 24, `--classifier-search-seconds` 3600, `--reviser-max-turns` 60) are conservative values for a small shared job and act as hard limits inside the reviser's tools; nothing sizes them to the allocation, and a run that keeps them on a large node is restricted without a visible failure because the agent adapts to cut fits and refused plans. The documented launch (`docs/stage3_evolution.md`, `README.md`) now adds `--classifier-threads 32 --classifier-search-seconds 7200 --descriptor-workers auto --reviser-max-turns 80` to the memory and time options it already carried, for a dedicated 40-CPU / 600 GB allocation with one run per allocation, and a new subsection ("Give the run the allocation's resources") gives the table, the scaling rule and what was left at its default on purpose (descriptor wall budgets, preview allowance, `--train-evaluations-per-generation` as a search-protocol choice, the eight-reader image IO constant). The launcher's docstring and a comment above the driver's resource options carry the same warning. Basis: maxima over the 2026-11-05 raw runs `yfo69cxi` (6 generations) and `cv7t20if` (8) and the first generation of `uzamp3ig`: classifier search 3131 s of 3600, descriptors 3021 s of 14400, reviser turns 50 of 60, TRAIN evaluations 8 of 8 in two generations, previews 4 of 32; no out-of-memory event. | The option set parses (`parse_args`, n252, 2026-11-09). **Not yet exercised by a run:** no generation has run with 32 threads, `auto` workers or the 7200 s search budget; check the first run's `model_environment.json` (workers admitted) and its ledger usage fields against the limits. CLI defaults are unchanged, so tests and earlier commands behave as before. |
| 2026-11-09 (evening) / image sources of 754612 and 794493 switched to the denoised volumes | **Data source change at the user's request, no rule change.** The raw `fused.zarr` of 754612 (TRAIN) and 794493 (validation) were still present, but five raw volumes of the same kind had been deleted in two days and a deletion during a run makes every image descriptor request that reaches the brain fail (the 2026-11-08 twin runs registered no image descriptor for this reason). Both brains have complete `fused-denoised.zarr` siblings (794493's held only level 0 on 2026-11-08 22:30 PST and was complete on 2026-11-09 12:40 PST). Checked before any configuration change: fragment/segmentation agreement 99.6% / 100.0%; raw, denoised and segmentation on one grid; raw and denoised patches coincide at integer shift (0, 0, 0) on 6/6 patches per brain; on the denoised volume the segmentation's labelled voxels are brighter than unlabelled ones on 12/12 patches with the mask/intensity correlation peaking at zero shift (within 0.002 on one patch), and the skeleton median signal exceeds all six 12-um shifted controls on 12/12 patches. Then the same procedure as in the row below (prefixes, cache `img_path`, raw pools and sidecars with unchanged `pool_sha256`, receipts from `figs/candidate_image_alignment_20261109`, twelve overlays inspected). Image pixels by brain are now: denoised on 747807, 750318, 754610, 754612, 754613 (TRAIN), 794493, 751473, 841260 (validation) and the reserved 794495; unprocessed fusion on 802449 (TRAIN), 789202 and 794491 (validation), which have no denoised volume on their grid. This supersedes the list in the row below. | Refresh log `notebooks/log/refresh_image_path_denoised_20261109b.log` (183 s); raw-pool log `proofreader_evolve/log/prepare_raw_pools_denoised_image_20261109b.log.txt` (620 s); alignment logs `notebooks/log/image_alignment_denoised_20261109b*.log`; eleven-brain raw preflight `checks_passed` (`proofreader_evolve/log/preflight_denoised_image_20261109b.log`); per-patch table in `cache/dataset_source_status_20261108.md` section 13. No evolution run has used these sources yet. |
| 2026-11-09 / image sources of 747807, 750318 and 754610 switched to the denoised volumes; image guide states that denoising differs between brains | **Data source change at the user's request, plus a short paragraph of agent-facing guidance (approved by the user on 2026-11-09); no rule change.** A re-check of every `aind-open-data` prefix of the twelve brains on 2026-11-09 found the raw `fused.zarr` of 747807, 750318 and 754610 (all TRAIN) deleted (read on 2026-11-08 22:11 PST, absent at 12:59 PST); their prefixes, caches and receipts named unreadable volumes. Before switching, the `fused-denoised.zarr` siblings were checked without changing any configuration: same level-0 shape as the deleted raw volume and as the dense segmentation, fragment/segmentation agreement 100% on the three brains (`labeled_cache.source_check`), and on the six alignment patches per brain the segmentation's labelled voxels are brighter than unlabelled ones (18/18) with the mask/intensity correlation peaking at zero shift or within 0.006 of it. Then the 2026-11-08 procedure was repeated: `configs/exaspim_image_prefixes.json`, cache `img_path` (`--refresh-image-path`, six pkl files), raw pools and sidecars (unchanged `pool_sha256`, new table directory digests), alignment receipts (`figs/candidate_image_alignment_20261109`, same six fragment nodes as 2026-10-18, all eighteen overlays inspected). Image pixels by brain are now: denoised on 747807, 750318, 754610, 754613 (TRAIN), 751473, 841260 (validation) and the reserved 794495; unprocessed fusion on 802449, 754612 (TRAIN), 789202, 794493, 794491 (validation). `artifacts/image_context_guide.md` no longer calls every volume "raw fused" and tells the reviser that voxel-noise statistics can differ between brains for this reason while background level, upper percentiles and bright structures are similar (measured: background high-pass noise ratio 0.15-0.22, peak contrast ratio 0.88-0.98, `notebooks/raw_vs_denoised_image.py`); it names no brain. Corrections to the 2026-11-08 row: the other fusions of the older brains are separate runs on a grid about eight times coarser, not downsampled copies (a control on 754612 gives r about 0 against level 3 of the full-resolution volume), and the "other eight development brains read raw pixels" of that row held for one day. | Bucket audit and registration log `notebooks/log/image_source_audit_20261109.log` (best integer shift (0, 0, 0) between raw and denoised on 6/6 patches of 754612 and 794493, the two brains where both exist); refresh log `notebooks/log/refresh_image_path_denoised_20261109.log` (911 s); raw-pool log `proofreader_evolve/log/prepare_raw_pools_denoised_image_20261109.log.txt` (3646 s); overlays, `alignment.json` and `review_notes.json` under `figs/candidate_image_alignment_20261109/` (skeleton median signal above all six 12-um shifted controls in 17/18 patches; the exception, 754610 node 7032208 inside a saturated mass, fails the same control on the raw volume); eleven-brain raw preflight `checks_passed` (`proofreader_evolve/log/preflight_denoised_image_20261109.log`); status note `cache/dataset_source_status_20261108.md` sections 10-12. No evolution run has used these sources yet. |
| 2026-11-08 / image sources of 754613 and 751473 switched to the denoised volumes | **Data source change at the user's request, no rule change.** AIND deleted the raw `fused.zarr` of 754613 (TRAIN) and 751473 (validation) from `aind-open-data` on 2026-11-08 (root metadata and level 0 gone by 18:13 PST, the 754613 directory removed level by level until 20:02 PST); the only full-resolution images left for these brains are the `fused-denoised.zarr` siblings (same shape, spacing and chunking; the other fusions of both brains are 8x downsampled). Their entries in `configs/exaspim_image_prefixes.json`, the cache `img_path` (`python -m labeled_cache --refresh-image-path`, both pkl files rewritten), the raw pools and sidecars (the rewrite changed the cache identity the table provenance pins) and the alignment receipts (`figs/candidate_image_alignment_20261108`, same six fragment nodes as 2026-10-18) were redone the same day. Consequence for image descriptors: these two brains deliver denoised pixels, as 841260 (and the reserved 794495) already did (AIND's denoise-net ran on their tiles before flat-field correction and fusion; recorded in their `processing.json` files), while the other eight development brains deliver raw pixels, so an image feature measured across brains mixes the two kinds; the receipts and `cache/dataset_source_status_20261108.md` record which brains are which. The twin runs `uzamp3ig` / `d75yvt82` started on 2026-11-08 17:53 / 17:55 (ten generations, the first on the 2026-11-07 raw pools) registered no image descriptor because the 754613 probe failed on the missing metadata; both were stopped at generation 2 at 19:53 PST (gen 1 merge accepted on both: validation AUROC 0.847 / 0.863). | S3 listings and pixel reads from n252 (anonymous `s3fs`, `zarr`); refresh log `notebooks/log/refresh_image_path_denoised_20261108.log` (522 s); overlays and `alignment.json` under `figs/candidate_image_alignment_20261108/<brain>/` (skeleton median signal above all six 12-um shifted controls in 12/12 patches); raw-pool log `proofreader_evolve/log/prepare_raw_pools_denoised_image_20261108.log.txt`; eleven-brain raw preflight after the rebuild, `checks_passed` (see the status note). |
| 2026-11-08 / frozen detector deliverables restored | **Housekeeping, no rule change.** The two default detector run directories (`autodiscovery-application/new-merge-1_2026-10-19` and `new-split-1_2026-10-20`; `DEFAULT_MERGE_DIR` / `DEFAULT_SPLIT_DIR` point into their `runs/794495-with-figures/`) had been empty since `autodiscovery-application/` was deleted on 2026-11-06. They were copied back with `cp -a` from the filesystem snapshot `.snapshot/mindscope_daily_2026-11-05_19:00`, the last snapshot that still held them (the 2026-11-06 and 2026-11-07 snapshots hold the empty directories). Nothing in the raw path reads them; `--detector-prior frozen` / `no-score` runs need them and in addition must re-prepare the detector-native tables deleted on 2026-11-07. | `diff -rq` against the snapshot: identical trees, 58 files (merge 1.2 GB, split 4.0 GB by `du` on the snapshot). SHA-256 of `merge_junction_detector.py` and `split_site_detector.py` equal the `detector_sha256` recorded in the two `*.csv.provenance.json` files, so the resolver binds the run directories to the scripts as before. `tests/test_native_pool.py` on n252: 8 tests OK in 7.5 s, the real-detector parity test runs again instead of skipping (`log/test_native_pool_restored_20261108.log`, untracked). |
| 2026-11-08 / GT-positive floor 20 -> 10 (`--min-positives`) | **Project-specific parameter change, no new mechanism.** The CLI floor below which a pool is scored and reported but excluded from the objective, the paired bootstrap and kind headroom drops from 20 to 10 (`DEFAULT_MIN_POSITIVES` in `harness/fixed_pool_scoring.py`, shared by `cli/run_precision_evolution.py` and `cli/preflight.py`; the library default of `Budgets` stays 0). Motivation: the 20 of 2026-10-12 was chosen under equal-brain aggregation, where merge pools of 9 to 17 positives held a third of the merge weight at fixed K; since 2026-10-27 the positive-weighted aggregation gives a pool near the floor a few percent of its kind's weight, so the floor only has to drop pools whose rank statistics are degenerate. With the 2026-11-07 raw pools the old floor sat between 754610 (19) and 754612 (22) and hid the denoised 789202 (15) from the merge promotion gate; at 10 only 754613/merge (9) stays out, so TRAIN counts 414 of 423 merge positives over five pools and validation all 439 over five (split pools are unaffected, every one >= 1,048 positives). `cli/preflight.py` gains `--min-positives` and a `positive_floor` report section (positives per pool, pools below the floor, a warning line) and blocks when every TRAIN pool of a kind is below the floor, which the driver would refuse; `rebuild_brains.sh` passes `--min-positives 0` to its closing table/role check. The launch commands in README, CLAUDE.md, `docs/stage3_evolution.md` and `plans/raw_prior_ablation.md` now carry `--min-positives 10` explicitly. The next raw run (the new seed baseline after the 2026-11-05 source change) is the first under this floor; earlier runs excluded 754610/merge and 789202/merge. | `tests/test_positive_scaled_k.py` asserts the new default; new `tests/test_preflight.py` floor test (small pool listed, TRAIN kind without a counted pool blocks, `min_positives=0` opt-out), the two fixture-based role tests opt out of the floor. Raw preflight with the final roles and `--min-positives 10` on n267: `checks_passed`, `below_floor` = {754613/merge: 9} (`log/preflight_floor_20261108.log`, untracked). Targeted modules (test_preflight, test_positive_scaled_k, test_validation_mean, test_per_kind_objective, test_bootstrap_gate): 56 tests OK on n252 after the fixture opt-out. Full suite on n266 (`log/tests_min_positives_20261108.log`, untracked): 550 tests in 3,053 s, two failures and one error: `test_raw_pool.test_preflight_under_raw_resolves_no_detector` (one-positive fixture under the new floor; now opts out with `min_positives=0`), `test_candidate_pools.test_shipped_declaration_names_both_rules` (stale since the 2026-11-07 evidence refresh: `evidence.datasets` is 12, the test asserted 11; corrected), and the known `test_native_pool` real-detector parity test, which errors while the 2026-10 detector deliverables are absent from `autodiscovery-application/` (empty run directories from 2026-11-06 until the restore later on 2026-11-08, row above); its guard now checks the directories exist and skips with that reason. The four modules rerun on n252 after the fixes: 30 tests OK, 1 skipped; the full suite was not rerun after these test-only edits. |
| 2026-11-07 / twelve-brain evidence refresh after the 2026-11-05 source change | **Housekeeping and evidence update, no rule change.** The merge and split candidate-pool sweeps and every cache- or metrics-dependent notebook analysis were rerun on 2026-11-06 on the twelve current caches (789202/802449 denoised sources, 841260 added); 841260 raw pool tables were built on 2026-11-07 and the eleven-brain preflight passed with 841260 listed without a role. The `candidate_pools.json` evidence blocks now cite the reruns: split worst-brain candidate recall 0.80 (802449), merge worst-brain site recall at 150 um 0.88 (789202) and 0.89 (841260); the floor-based merge selection would pick gap=40, the user kept gap=20 (rule fields unchanged, so `policy_digest` and every table digest are unchanged). Superseded artifacts were deleted rather than archived (the old `metrics_out` runs of the two brains and the 794495 2026-06 snapshot, orphan `mcl10` verification outputs, 789202/802449 overlays of 2026-10-18, stale raw descriptor-bank entries, old blind-site figures). | Logs `notebooks/log/*denoised_20261106*` and `followup_841260_20261107.*`; bundles `notebooks/{merge,split}_candidate_pool_sweep_outputs_with_oldscope`. On 2026-11-07 the alignment receipts of the three brains were re-recorded from the `figs/candidate_image_alignment_20261106` overlays, the detector-native tables of every brain (32.6 GiB, nine brains), the 789202/802449 error-context figures and the two brains' old `segmentation_datasets.rtf` lines were deleted, and the raw preflight passed with 841260 listed in TRAIN as a trial. The same day the user placed 841260 in the development validation set (its 118 merge positives give the merge promotion gate a denoised brain, which 789202 no longer can with 15; TRAIN and its folds unchanged). `notebooks/plot_errors_per_neuron.py` (new) plots the canonical error load per GT neuron and how much of it the fixed candidate pools reach: pooled over the twelve brains, 85% of canonical split pairs involve a segment below the MCL and 13.6% are in the split pool (91% of the pairs whose segments are both in the fragments graph); 83% of canonical merge sites have a merge candidate within 20 um, 91% within 150 um. Earlier run baselines on 789202/802449 are not comparable. |
| 2026-11-05 / effective ablation inputs and evidence accounting | **Project-specific correction**, `paired-train-feature-ablation-v4-effective-inputs`. Reuse existing full-arm fold manifests to report effective/ignored removal columns, with actual raw-patch transport handled separately. If all requested inputs were excluded, save the full predictions, skip the control, charge one unit and return `not_applicable`; record an observation that cannot complete research/follow-up and is not an execution failure. Partial groups remain measurable, but ignored image inputs cannot supply image-comparison evidence. Preserve these diagnostics in hypothesis/image records. Clarify new-run `--start-from` semantics, the scheduling-only 0.0005 tolerance, and between-configuration classifier time checks. | On n266, activated panda: [73 tests across six modules, 161.337 s](../../codex_scratch/ablation_inputs_regression_20261105.log); [two image-evidence compatibility tests, 6.618 s](../../codex_scratch/ablation_inputs_image_evidence_20261105.log); after the direct-image attribution refinement, [three targeted checks, 35.144 s](../../codex_scratch/ablation_inputs_image_control_20261105.log). The raw-patch case overlaps the main sweep; these are 77 distinct tests, not 78. Coverage includes real isolated selectors/fits, all-unused and partly used groups, later-fold selection, empty/actual patches, research completion, accounting and artifact persistence. [Final pyflakes](../../codex_scratch/ablation_inputs_pyflakes_final_20261105.log) and diff whitespace checks passed. No new evolution run, package installation or real-brain/cloud-image read. |
| 2026-11-05 / initial opportunities, cumulative progress and default restoration | **Project-specific scheduling and selection corrections** in `kind_schedule.py`, `candidate_pool.py` and `train_experiments.py`. Give each active kind one initial generation, retaining deferred follow-ups. Accumulate AUROC gains to 0.0005 before resetting performance stalls; coverage/slice diversity still retains specialists. Default restoration prefers the existing selection head guard, with highest-objective fallback and explicit-ID overrides. Expose `selection_gate` in grid replies and remove the fixed small-model/seed/ablation-before-ensemble recipe from guides. No new objective, promotion gate, experiment quota or CLI option. | Earlier session: [121 tests in 496.799 s](../../codex_scratch/proofreader_evolve_scheduling_20261105.log), covering eight modules including scheduler/driver, candidate pool, research completion, per-kind objective, feedback and classifiers; pyflakes and diff checks passed. This is a separate test set from other audit runs. The five merge head-guard rejections in [4gtri727](runs/precision_20261105_010715_4gtri727/ledger.jsonl) and [cv7t20if](runs/precision_20261105_010742_cv7t20if/ledger.jsonl) motivated the review; four submitted candidates already passed the selection head guard, so this correction does not establish improved transfer. No new evolution trial. |
| 2026-11-05 / explicit model inputs, bounded image retry and tool names | **Project-specific execution fixes.** Optional `select_columns(columns, params)` runs inside the isolated fit worker; `classifier_training.py` freezes its returned input list for prediction and descriptor dependencies. `ImageSource.read` retries a timeout once within the caller's remaining wall budget. The reviser prompt names the full MCP search/restore tools. Existing programs without a selector retain all input dependencies. | Earlier session: [42 tests in 184.055 s](../../codex_scratch/proofreader_evolve_initial_repairs_20261105.log) across classifier training, image context and workflow simplification; pyflakes and diff checks passed. Synthetic isolated-worker tests and mocked image timeouts, with no real package installation or cloud-image retry benchmark. Motivated by unnecessary validation descriptors and the failed descriptor generation in the two runs above; optional selectors require agent adoption and retry cannot guarantee recovery from persistent IO failure. |
| 2026-11-06 / detector-free raw pools for `--detector-prior raw` | **Project-specific engineering.** Raw runs no longer depend on the frozen detectors: `harness/raw_pool.py` builds and loads raw pools (the shared enumeration `native_pool.build_native_universe` with no detector module, `detector_prior.raw_columns` as the only feature frame, same `feature_tables/<brain>/<digest>/` layout; digest = cache identity + declared rule + `RAW_COLUMNS_VERSION` + hashes of `native_pool.py`, `detector_metadata.py`, `candidate_rules.py`); `cli/precompute_raw_pools.py` prepares one brain; `prepare_feature_tables.py --detector-prior raw` runs it per brain, then `precompute_availability --detector-prior raw` and a raw preflight; `rebuild_brains.sh` defaults to `DETECTOR_PRIOR=raw`. The driver resolves no detector under raw (`selected=None`, raw pools loaded, provenance checks skipped, no frozen baseline: `baseline.json` train/validation null with a note, manifest `candidate_pools`), and refuses `--merge-dir` / `--split-dir`; preflight reports `detectors: null` and no longer demands training provenance under raw. Motivation: deleting `autodiscovery-application/` on 2026-11-06 stopped every raw run, preflight and table build at detector resolution although raw withholds every detector-derived column. `native_pool.py` and `precompute_error_scores.py` are untouched because the digests of the existing detector-native tables hash them. `test_raw_prior`'s rules.md notice assertion, stale since the 2026-11-04 simplification, now checks the system contract like `test_detector_prior`. No objective, gate, selection or schedule change; frozen / no-score paths unchanged. | On n266, panda: 70 tests passed in 603 s (scratch logs deleted the same day, see the housekeeping row) across `test_raw_pool` (new: build and reload without any detector, mismatch refusal, sidecars beside raw pools, raw preparation plan, raw preflight without detectors, a raw driver run on raw pools with no frozen baseline, refused detector directories), `test_preflight`, `test_raw_prior`, `test_detector_prior`, `test_prepare_tables_script`, `test_companion_pool_only`, `test_selection_protocol` and `test_holdout_and_weighted_mean`; pyflakes clean on the changed modules. The first runs exposed two real gaps fixed before this row: the driver and preflight demanded detector training provenance that raw pools do not carry. Real-brain check on 794493 into a scratch directory (log deleted with it): raw pools in 5 min 04 s wall (merge 198,751 rows in 41 s, split 510,914 rows in 3 min 08 s, 10.9 GB peak RSS), sidecars in 1 min, raw preflight `checks_passed`; `pool_sha256` identical to the detector-native tables of the same cache for both kinds, table size 18 + 107 MiB against 460 + 1452 MiB. `test_native_pool`'s real-detector parity test errors while the restored `autodiscovery-application/` run directories are empty (they stayed empty until 2026-11-08, when the deliverables were copied back from the 2026-11-05 snapshot); raw pools for the ten evolution brains are not built yet, so no evolution run used them. |
| 2026-11-06 / scratch directories removed | **Housekeeping at the user's request.** The untracked `claude_scratch/` and `codex_scratch/` directories beside the repository (test scripts, logs, backups, figure sources) were deleted; from now on test code and logs are kept outside the project tree. The SVG sources of the five workflow figures were moved out of the project tree (the repository keeps PNGs only, user decision 2026-11-03). | Paths under `claude_scratch/` or `codex_scratch/` cited in earlier rows no longer exist; their recorded figures stand as historical provenance, not as re-verifiable evidence. |
| 2026-11-05 / segmentation source update: 789202 and 802449 replaced, 841260 added | **User-provided data update.** Explicit `configs/segmentation_paths.json` entries point 789202 and 802449 at the Google denoised segmentations (`whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09_it2` and `whole_brain_denoised/denoised_v2.unet_tri_denoised_2370000_move_09_segment_09`, fragments in `<id>/swcs`) and add 841260 (`whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09_it2`, 13 GT neurons, image prefix `exaSPIM_841260_2026-07-07_15-13-51_processed_2026-07-26_09-25-11`). `rebuild_brains.sh` lists 841260 last and its comments name the cache and companion rebuild for the replaced brains; the docstrings of `dataset_config.py`, `labeled_cache` and `prepare_feature_tables.py` record the change. 820994 was not added: the shared folder did not exist and the brain has no GT tracings. Formats are unchanged (748 nm sharded precomputed, zip-sharded voxel SWCs), so no reader changed; dataset roles are unchanged and 841260 has none yet. | Read-only checks on n266 (2026-11-05): the three folders exist and the 820994 folder does not; fragment/segmentation agreement 99.2% (789202), 99.2% (802449) and 97.4% (841260) by the `source_check` logic, then recorded with `python -m labeled_cache.source_check --record` after the entries were added; the segmentation sizes equal the level-0 fused images on S3. Caches, tables, companions, alignment receipts and preflight are the user's rebuild (section 3 of [dataset_artifact_dependencies.md](../docs/dataset_artifact_dependencies.md)); no run launched, so no new baseline exists yet. Caches rebuilt on 2026-11-06 (n252, `notebooks/log/labeled_cache_20261106_*.log`, both `# OK`): GT graphs unchanged; the denoised segmentations carry far fewer merges and more omissions (merged GT edges 802449 36.7% -> 2.3%, 789202 17.7% -> 0.3%; omitted 2.8% -> 17.3% and 3.2% -> 11.9%; merge sites 1143 -> 121 and 84 -> 17; 841260 136 merge sites), see docs/labeled_caches.md; tables, companions, receipts and the seed baseline still pending. |
| 2026-11-04 / dataset reservation and current-document consistency | Align CLAUDE.md, README, Stage 3, preparation docs and the raw launch recipe with the user-reserved 794495 and the new six-TRAIN/four-validation split. Clarify unchanged legacy defaults, mode-dependent predictors, whole-brain fold assignment, objective-dependent scheduling, and the separate CodeOcean/source-audit directories. Replace obsolete undated commands, combined-metric/equal-weight rules and module descriptions with the current contract. Mark conflicting TODO ideas, old partitions and figure snapshots as historical. | Documentation-only revision. [Checks on n06](../../codex_scratch/docs_workflow_audit_20261104.json) passed: four launch examples parsed by the real CLI, shell syntax, preflight argument parsing with readiness mocked, documented defaults, new relative links and diff whitespace. All 16 upstream capsule hashes unchanged. No model run, dataset rebuild, metric/gate change or automatic reservation enforcement. |
| 2026-11-04 / raw-prior selection roles: every TRAIN brain a whole-brain holdout | **Project-specific engineering.** Under `--detector-prior raw` the frozen score and every discovered column are withheld on every brain, so the detector-fitted brain 794495 carries no detector-derived input; the driver and preflight now accept detector-fitted selection brains only under that prior (`dataset_split.detector_fitted_selection_rule`), `--selection-brains all` and `--selection-holdout-brains all` name every TRAIN / selection brain, and the recorded launch commands for raw runs use them: six whole-brain holdouts in three folds of two brains, no auxiliary brain, no within-brain folds, `holdout_objective` equal to the selection objective. Evidence from the ledgers of the five AUROC runs (3f9z8t3v, 5apxf4f5, 65xqh07d, o4qvj3ru, lru62oga; 20 merge and 13 split candidates): Spearman correlation with the validation objective was 0.85 (merge) / 0.51 (split) for `holdout_objective`, 0.54 / 0.43 for the weighted selection objective and 0.48 / 0.27 for the 802449 within-brain cells alone; candidate-vs-parent deltas tracked validation deltas similarly for all three (85-89% sign agreement, n = 13 / 9). No protocol, fold or aggregation code changed; frozen and no-score runs keep the 2026-10-27 roles. The fold holding out 802449 and 754612 fits merge on 299 of the 1,359 TRAIN merge positives, so merge selection levels will be lower than before and not comparable with earlier runs. | On n06, panda: `test_holdout_and_weighted_mean`, `test_preflight`, `test_selection_protocol` and `test_descriptor_compute` passed together with `test_detector_prior` (66 passed, 19 subtests, 879 s; the new raw driver test first failed because the borrowed fixture rows lacked `candidate_family`, which the raw prior needs to rebuild the frame; after adding it `test_detector_prior` passed alone, 10 passed, 13 subtests, 174 s). New cases: six fixture brains all held out whole (two per fold, no auxiliary role, `holdout_objective` equal to the objective), the `all` keyword at parse time, a raw driver run whose dataset_split lists the detector-fitted brain as a whole-brain holdout while the frozen prior still refuses it, and preflight readiness under both priors. pyflakes and `git diff --check` clean. No run launched; the first raw run with this partition sets the new merge selection baseline. |
| 2026-11-04 / prompt, transport and artifact simplification | Keep mandatory research/completion, TRAIN isolation and measured-submission rules in the prompt; move interface details to guides and resource values to the environment, with short initial research notes. Replace cumulative image-byte accounting with static per-image bounds and a 3000-pixel edge limit (an unreadable preview file is omitted on its own instead of failing the reply); return absolute PNG paths, allow only inspection PNGs, retain the 256 MiB SDK buffer. Drop `thinking_tokens` noise and ignored context-cache CLI arguments. Share immutable fit/attempt selection arrays by hardlink, save target-kind TRAIN state only, and discard search OOF/paired-ablation fold models after prediction persistence. Preserve final model artifacts, failure diagnostics, all scientific rules and historical runs. | On n06/panda, **179 distinct scoped tests** ([inventory](../../codex_scratch/simplify_test_inventory_20261104.json)): [79-test sweep](../../codex_scratch/simplify_tests_first_20261104.log), [71-test integration](../../codex_scratch/simplify_integration_20261104.log), [20-test final checks](../../codex_scratch/simplify_final_20261104.log), [23 objective/weighting tests](../../codex_scratch/simplify_metrics_final_20261104.log), [preview paths](../../codex_scratch/simplify_preview_paths_20261104.log) and [no-score recheck](../../codex_scratch/simplify_no_score_final_20261104.log). The initial sweeps exposed two obsolete test expectations (byte ledger and contract copied into rules); both were updated and passed their rechecks. [Pyflakes](../../codex_scratch/simplify_pyflakes_final_20261104.log) and diff checks pass. [Shared-filesystem replay](../../codex_scratch/simplify_storage_shared_20261104.json) preserves arrays exactly: one gen011 split TRAIN state shrinks 54.6 to 37.0 MiB; two selection copies share 31.7 MiB. The system contract shrinks 16,743 to 3,289 bytes. A [read-only count](../../codex_scratch/simplify_fold_storage_20261104.json) finds 678.2 MiB of temporary fold models in that historical generation; this is storage evidence, not a new-run benchmark. No live trial; inspect guide use and research completion in the next official run's first generation. |
| 2026-11-04 / post-revision consistency audit | Keep the restored positive-weighted default. Fix matched-case preview accounting: apply the remaining reply allowance before inlining, charge only returned image blocks and report the same `preview_inlined` / `preview_payload` in tool output and saved metadata. Update the remaining follow-up-first statement, feature-cache description and active selection-objective diagram; clarify base64 byte budgets and the conservative eight-reader planning cap. Correct the figure refresh date and duplicated evidence text. The ignored local `CLAUDE.md` also receives the row-independent prediction condition and current scheduling/budget notes. | On n06, panda: [53 tests passed in 278.7 s](../../codex_scratch/revision_consistency_n06_20261104.log) across image context, preview rendering, descriptor probes and reviser limits. Regression checks both reply and generation ceilings, correct saved metadata, and reuse of bytes not sent. The initial [n13 attempt](../../codex_scratch/revision_consistency_20261104.log) was blocked by live memory admission (4.6 GiB headroom below the 10 GiB reserve); n06 had about 176 GiB headroom. Production admission remains unchanged. All modified Python files passed [pyflakes on n06](../../codex_scratch/revision_consistency_pyflakes_20261104.log); `git diff --check` passed. No evolution trial was launched. |
| 2026-11-04 / restore positive-weighted default | User-requested rollback of only the aggregation change in the entry below. Restore `--aggregation positive-weighted`: eligible brain AUROC/AP/pAUC values are weighted by GT-positive counts, while precision pools hits over effective K. TRAIN selection, ablation, validation, bootstrap and scheduling continue to share the configured rule. Equal-brain remains explicitly selectable. Motivation: merge selection has 1038, 125 and 22 positives across its three eligible brains; strict equal weighting would sharply increase the smallest pool's influence. Feature-aware fit reuse, floor-first scheduling and cost controls remain in place. | On compute node n13, panda: [23 tests passed in 44.6 s](../../codex_scratch/restore_positive_weighting_20261104.log) across `test_holdout_and_weighted_mean` and `test_per_kind_objective`, covering defaults, explicit overrides, selection/promotion consistency and weighted bootstrap. Changed Python files passed [pyflakes](../../codex_scratch/restore_positive_weighting_pyflakes_20261104.log); `git diff --check` passed. No new evolution run. |
| 2026-11-04 / feature-aware fit reuse, rotation floor, timing reuse and equal-brain selection | Fix the stale same-program fit after new descriptors observed in `lru62oga` gen005; prevent pending follow-ups from monopolizing a kind; reuse valid preview-free uniform-probe/plan timings without graph reloads; add a 3600 s per-generation classifier search budget checked between configurations, retaining completed candidates. Default each eligible brain to equal weight in both TRAIN selection and validation, replacing the observed 87.6% merge weight of 802449. Explicit positive-weighted mode remains available. | Compute node n13, panda: final coverage **200 tests across 13 modules**. The [198-test regression](../../codex_scratch/evolution_constraints_regression_20261104.log) exposed two fixture issues: a missing `cells` field in the new aggregation counterexample and a synthetic descriptor driver using the production 16 GiB worker cap despite only 18.3 GiB shared headroom. Both were corrected (the tiny driver now explicitly requests 1 GiB, without changing production admission). The [23-test follow-up](../../codex_scratch/evolution_constraints_final_20261104.log) passed, including the new uniform-probe-to-plan integration and pre-load admission check; the [2 driver tests](../../codex_scratch/evolution_constraints_driver_check_20261104.log) passed through registration, frozen validation and resume. All modified Python files passed [pyflakes](../../codex_scratch/evolution_constraints_pyflakes_20261104.log); `git diff --check` passed. No new evolution run or real-brain throughput benchmark was launched; transfer benefit and speedup remain unmeasured. |
| 2026-11-04 / inline preview payload and SDK line limit | **Project-specific bug fix.** Runs [precision_20261103_221618_o4qvj3ru](runs/precision_20261103_221618_o4qvj3ru/ledger.jsonl) (n266) and [precision_20261103_221646_lru62oga](runs/precision_20261103_221646_lru62oga/ledger.jsonl) (n267), twin raw-prior 15-generation launches on commit 8fe4151, were stopped at generations 9 and 11 (validation AUROC merge 0.884 / 0.870, split 0.935 / 0.931; merge Top-K hits 89 / 109 of 524 against the frozen detector's 66; about $28 of reviser calls each). lru62oga lost generations 1 and 8 to `CLIJSONDecodeError: JSON message exceeded maximum buffer size of 1048576 bytes`, each right after `probe_descriptor` with `previews=true` (four 87-101 KB and six 159-176 KB PNGs): every preview was inlined as base64, and the Claude Code CLI returns a tool result to the SDK as one stream line holding it twice (`message.content` and `tool_use_result`), so the matched-image guidance of 2026-11-03 ended the session whenever the agent followed it (o4qvj3ru never requested a preview). `reviser_session.build_options` now sets `max_buffer_size=MESSAGE_BUFFER_BYTES` (256 MiB); `image_preview.inline_images` and `TrainingExperiments.inline_previews` bound one reply to `TOOL_IMAGE_BYTES` (64 MiB of base64 PNG data) and one generation to `GENERATION_IMAGE_BYTES` (96 MiB, under the first-party API's 128 MB request limit with 10 MB per image, [API overview](https://platform.claude.com/docs/en/api/overview)), so 16 explicit level-0 probe previews fit in one reply and the 32-request allowance is the practical ceiling; later previews stay under `descriptor_probes/` and are listed in `preview_payload` with the remaining generation bytes; `inspect_candidate_image` names its saved file, `inspect_failure_images` applies the per-reply bound, and `image_preview_usage` records the inlined bytes. Also observed, not changed: lru62oga generations 10-11 spent 20-24 min per `train_classifier` on 5-seed LightGBM/ExtraTrees blends with a large-gap specialist (TRAIN OOF AUROC 0.962 to 0.985 against a validation gain of 0.0006); the single-seed-first guidance is advisory. No objective, gate or budget change. | 96 tests and 15 subtests pass across seven modules on n06 (`test_reviser_limits`, `test_image_preview`, `test_image_context`, `test_descriptor_probe`, `test_image_scoring`, `test_volume_analysis`, `test_research_evidence`), including the new cases: the line buffer holds two copies of the per-reply image payload plus text and the generation ceiling stays under the API request limit; `build_options` passes `max_buffer_size`; in-order omission past the limit with a later smaller file also left out; a probe with the per-reply limit patched to 1 byte keeps both PNGs on disk, reports `preview_payload` and still counts the previews as evidence and allowance, a default probe inlines both and charges the generation bytes, and a generation ceiling patched to the bytes already used omits the next previews; `inspect_candidate_image` charges the inlined bytes; failure pairs replace images past the per-reply limit with a note. The grouped-OOF driver test in `test_selection_protocol` passes with `inlined_bytes` in `image_preview_usage`. Changed Python files pass pyflakes; `git diff --check` passes. No run was relaunched. |
| 2026-11-03 / scalar holdout comparison correction | **Project-specific bug fix** to the evidence/cost controls below. `selection_comparison` incorrectly treated `holdout_objective` and `holdout_precision` as kind-keyed dictionaries; the actual `SelectionProtocol` emits scalars, causing diagnostics to fail after scoring in sessions with whole-brain holdouts. The helper now handles scalar, mapped and absent fields, preserves zero/None, and falls back to legacy precision only when the objective field is absent. The original fixture had the wrong shape and the previous session tests omitted holdout brains; the earlier 163-test coverage did not establish this configuration's readiness. | Reproduced on n13 using actual gen004/gen005 selection reports from 65xqh07d. After the fix, real gen002/gen003 merge and gen004/gen005 split comparisons pass ([outputs](../../codex_scratch/holdout_comparison_real_reports_20261103.json)). All 18 targeted tests pass on n13 in 67 s ([log](../../codex_scratch/holdout_comparison_regression_20261103.log)), including scalar/zero/None/legacy cases and actual `SelectionProtocol` output through both formula evaluation and sandboxed classifier fitting with a whole-brain holdout; feedback and experiment records are checked too. Changed Python files pass pyflakes; `git diff --check` passes. No historical run data or objective/gate changes. |
| 2026-11-03 / TRAIN evidence and cost controls after 65xqh07d | Four scoped changes: explicit matched image-check guidance; compact accepted-parent transfer comparisons in candidate rows, feedback and experiment records; single-seed-first guidance with paired-comparison budget advice, stage timings and optional host-granted fit/predict threads; a free `check_descriptor` tool, early plan conflict rejection, and resident-first TRAIN descriptor processing with only one graph retained. Cold-load measurements remain available for planning even when the graph is warm. New fields are diagnostic; selection/promotion rules and historical artifacts are unchanged. | 163 unique synthetic tests across 12 modules on n13: the [61-test group](../../codex_scratch/workflow_four_changes_tests.log) and [102-test group](../../codex_scratch/workflow_four_changes_boundaries.log) initially exposed three assertions tied to feedback v7; all three passed after updating them to the shared v8 constant ([recheck](../../codex_scratch/workflow_four_changes_schema_recheck.log)). Two additional MCP/OOF assertion checks also passed ([log](../../codex_scratch/workflow_four_changes_tool_checks.log)). Coverage includes real sandbox workers, old and optional-thread model signatures, affinity caps, cache reuse/timing provenance, graph identity checks, descriptor checks before IO, transfer-loss diagnostics, and unchanged selection objectives. Changed Python files pass pyflakes on n13; `git diff --check` passes. No new evolution run or accuracy/speed improvement is claimed. |
| 2026-11-03 / workflow figures refreshed for the AUROC objective, budgets and patch limit | **Project-specific documentation update.** `workflow_overview.png`, `workflow_diagram.png` and `data_overview.png` (last drawn 2026-10-31 for Precision@K), plus the repository-level `end_to_end_workflow_diagram.png` and `workflow_story.png` (last drawn 2026-10-05 / 2026-10-11: context cache, K = 2000, the 50 um split rule, junction-only merge rule, RESULT_ANALYSIS.md), now state the configurable rank objective (AUROC by default) with the head guard on precision at K/2, K and 2K, the descriptor budgets of 7200 s per call / validation brain-program and 14400 s per generation, planning that times the graph load apart and credits 8 image readers, image crops of radius 4..128 um (at most a 256 um cube), native slice previews with the 32-per-generation allowance, and the judgeable default scope; the two repository-level figures also show the declared candidate rules (split tip-to-any-node 80 um k = 2; merge junction + tip-to-shaft, NMS 20 um), K = GT positives, benchmark folds and IMPORTANCE_REPORT.md in the detector build, and the grouped OOF / holdout selection; captions and dates updated. The repository keeps only the PNG outputs; the SVG sources were rebuilt from the last committed sources (commit `017b789^`; the two repository-level figures render byte-identically from them) and are kept outside the repository (`claude_scratch/diagrams_20261103/`). | Rendered with `resvg-py` (`scripts/diagrams/render_svgs.py`, DejaVu fonts) in `panda` on the login node and visually checked for overflow and layout. Documentation and figure changes only; no new evolution run or performance claim. |
| 2026-11-03 / configurable preview allowance and staged comparisons | **Project-specific configuration and agent guidance**, not a reproduced research mechanism. `--image-previews-per-generation` defaults to 32 (formerly eight), shared by individual inspections, failure-pair inspections and descriptor probe previews; 0 disables previews while numerical probes and volume analysis remain available. The manifest, agent environment and tool descriptions expose the configured allowance. Guides compare TRAIN TP/FN/FP/TN feedback groups across brains and expand useful uniform probes from 128 to 512 or 1024 per brain within wall time, without a new quota or gate. `image_preview_usage` records limit/used/remaining, including charged failures, and the existing image-evidence report exposes it next to saved previews, paired diagnostics and generation duration. | 79 targeted tests passed on n13: 64 preview/context/probe/volume/report tests and CLI/driver integration checks (8 CPUs, 163 s), plus 15 image-scoring tests (2 CPUs, 9 s). Coverage includes custom/zero allowance, shared inspection/probe limits, charged IO failures, independent volume-analysis budget, CLI-to-session propagation and usage preservation in ledger/report. Report JavaScript syntax also passed on n13. Synthetic fixtures and a mocked reviser; no new evolution run. The next runs should compare actual preview usage, paired image-feature ablation results and per-generation wall time; increased feature quality is not yet established. |
| 2026-11-03 / selectable native slice previews | **Project-specific design**, using the native slicing / orthogonal-view convention described in the [ImageJ user guide](https://imagej.net/ij/docs/guide/146-28.html); not a reproduced learning result. `harness/image_preview.py` renders original planes without maximum projection or pixel interpolation, with an unannotated raw row and a separate fragment overlay clipped to each one-voxel slice. `inspect_candidate_image` and descriptor probe previews share `preview` controls for plane, endpoint anchor, relative depth range and 1..9 slices. Default split sheets span endpoint depths; explicit anchors browse consecutive planes. Every sheet reports actual depths, spacing, skipped planes, validity and one patch-wide display range. Projection overviews remain explicit; alignment audits retain their overview. Guides prompt full-3D signal/background and threshold checks before treating visual overlap as connectivity. Image pixels, descriptor computation and TRAIN/validation boundaries are unchanged; the preview allowance became configurable the same day (row "configurable preview allowance and staged comparisons", default 32). | 36 targeted tests passed on n13 (8 CPUs, 2026-11-03, 72 s): `test_image_preview`, `test_image_context`, `test_descriptor_probe`. Coverage includes native-plane identity, depth-separated structures that overlap in a MIP, physical spacing/range and endpoint selection, clipped overlays, masked padding, MCP parameter transport and exact-input probe previews. Synthetic single-plane and multi-plane PNGs were rendered on n13 and visually checked. No new evolution run or feature-quality improvement claimed. |
| 2026-11-03 / descriptor budget defaults 7200 / 14400 | **Project-specific configuration change.** `--descriptor-wall-seconds` defaults to 7200 s (3600 since 2026-10-31, 1800 before) and `--descriptor-generation-wall-seconds` to 14400 s (5400 before) in `cli/run_precision_evolution.py`, with the same fallback in `TrainingExperiments.descriptor_budget`. The documentation had recommended these values for image-capable runs while the code kept the old defaults, so a run launched with the documented command used 3600 / 5400 and `plan_descriptor_run` compared image descriptors with the smaller budget. The per-call budget also bounds each validation brain's frozen computation at submission. Explicit CLI overrides remain supported; `probe_descriptor` still samples the complete candidate pool uniformly and production descriptors still default to scope `judgeable`. | CLI parsing and help checked in `panda`; no throughput or ranking result claimed. With the 2026-11-03 planner calibration a whole-TRAIN level-1 image call is about 16 min, so both budgets hold a plan plus two calls per generation. |
| 2026-11-03 / image patches up to a 256 um cube | **Project-specific limit change.** `ImageGeometry.crop` bounded a patch at 256 voxels per axis, which capped level 0 (0.748 um xy) at a 95 um radius and made the limit depend on the level; the descriptor contract, `LOCAL_IMAGE`, `run_volume_analysis` and `inspect_candidate` all allowed radius 4..100. The bound is now physical and shared: `image_coordinates.MAX_PATCH_EXTENT_UM` = 256 (a 256 um cube per patch, radius `MAX_RADIUS_UM` = 128 at any level), imported by `descriptor_contract`, `image_contract`, `volume_analysis`, `train_experiments.inspect_candidate_image` and the `model_environment.json` hint. Motivation: measured on n266 (2026-11-03, `claude_scratch/time_image_reads_20261103.py`, 802449 merge, 8 reader threads) the read time is flat in the patch size (0.14-0.25 s per read from a 7 KB level-1 12 um patch to a 3.4 MB level-1 100 um patch; the zarr chunks are 128x256x256 voxels, so every allowed patch touches a few chunks), so the voxel cap bought nothing; what grows is bytes (a 256 um cube is 0.9 MB at level 2, 7 MB at level 1, 60 MB at level 0) against the unchanged 128 MiB descriptor batch limit, which the planner measures. The alignment-review CLIs keep their own 4..100 parser bound. | Unit tests: `crop` accepts radius 128 and rejects 129 and far-apart anchors with the physical message; the descriptor contract accepts 128 and rejects 129; the volume-analysis contract rejects 129. Read timing of 256 um cubes at levels 0-2 recorded in `plans/on_demand_contexts.md`. |
| 2026-11-03 / descriptor plan calibration and shared image context | **Project-specific engineering** after the first AUROC raw runs (`precision_20261102_140641_3f9z8t3v` Opus, `precision_20261102_160012_5apxf4f5` Fable; stopped by the user at gens 9 and 6) used no image feature: in gen 3 the Opus agent wrote a 12-column level-1 (12 um) intensity descriptor, probed it successfully and dropped it because `plan_descriptor_run` estimated 42,376 s of TRAIN work against a 3,600 s per-call budget and 95,569 s of frozen inference. Two causes. (1) The plan timed 64 uniform rows per brain in one thread and charged the brain's fragment graph load (100-160 s) inside the per-row rate (747807 read as 2.5 s per row), and on the 200 GB job the driver's 80-93 GB residency left one admitted descriptor worker. `DescriptorRuns.plan` now times the graph load apart (`graph_load_seconds`, memoized per brain and charged once), samples a contiguous block of labeled rows (`plan_rows`, what compute batches) and credits image descriptors with at most `IMAGE_IO_PARALLELISM` = 8 readers; `descriptor_probe.plan` extrapolates frozen inference from the mean TRAIN rate and load instead of the slowest brain (review fix the same day: `plan` checks its allowance before the load and passes `deadline - now` to the probe, so the load no longer runs on an exhausted budget or extends the probe's deadline; test `test_plan_deadline_covers_the_graph_load`). (2) `ImageSource` opened every array with its own 128 MiB chunk cache and decode concurrency 2, the reason 24 threads read no faster than 8 on 2026-10-30; `image_context.tensorstore_context()` now shares one context (1 GiB cache, decode concurrency min(16, CPUs), 64 S3/GCS requests). Memory admission is unchanged: a 600 GB job admits the full 24 workers. `descriptor_runs.py` is an implementation file, so descriptor-bank entries written before this change are recomputed (geometry: minutes). Image-capable runs pass `--descriptor-wall-seconds 7200 --descriptor-generation-wall-seconds 14400` (docs/stage3_evolution.md; the defaults since later the same day, see the row "descriptor budget defaults 7200 / 14400"). | Measured on n266 (600 GB job, 24 workers, `claude_scratch/time_image_descriptor_20261103.py`) with the gen 3 descriptor on 802449 merge (27,934 judgeable rows): old code 3,432 s estimated / 727 s measured; new plan with the old TensorStore settings 861 s / 736 s (the plan fix alone); new plan and shared context 843 s / 299 s (image thread-seconds 14,113 to 4,098, 0.51 to 0.15 s per read). The residual 2.8x is the worker start-up amortized over a 64-row sample (TODO P3). Unit tests: image plans credit 8 readers and charge the load while geometry plans keep the admitted workers, frozen inference uses the mean rate and load, the TensorStore context is shared with the declared limits; full suite 480 OK on n06 (68 min, 2026-11-03). The interrupted runs keep their accepted scorers for the TODO P2 comparison (Opus: merge AUROC 0.879 / P@K 0.218 after gen 8, split 0.928 / 0.844 after gen 4; Fable: merge 0.867 / 0.214 after gen 4). |
| 2026-11-02 / launcher exports the caller's environment | **Operational fix.** `launch_evolution` starts its `srun` step with `--export=ALL`. Open OnDemand JupyterLab terminals carry `SLURM_EXPORT_ENV=NONE`; under it `srun` gave the evolution step an empty environment (no `PATH`, no `ANTHROPIC_API_KEY`). In `precision_20261102_133644_rst004og` the driver spent 20 minutes on the baseline evaluation, then four generations failed with `ANTHROPIC_API_KEY is not set` before any agent call; each counted as a research execution failure, both kinds paused as `execution_blocked` at patience 2, and the run ended as `completed` with `stop_reason all_kinds_paused`. `preflight --check-api` runs in the calling shell and could not see it. The host-fault-as-plateau behaviour is recorded in TODO P3 (fail fast on a missing key; retry then `failed` instead of `completed`). | Reproduced on n242: a nested `srun` from a shell with `SLURM_EXPORT_ENV=NONE` finds no `bash` on `PATH` and no key; with `--export=ALL` (or the variable unset) the key is present. The launcher test asserts `--export=ALL` in the srun command. The raw run was relaunched by hand with the environment exported (`precision_20261102_140641_3f9z8t3v`, n221, 15 generations). |
| 2026-11-02 / review fixes to objective v7 (merged TRAIN summary, weighted AP, fold-wise diagnostics, report manifest) | **Project-specific corrections** after a review of commits 8e0276e and 83b4282 (four reproduced defects, two design reservations). (1) `TrainingExperiments._merge_measurement` re-aggregated only precision after replacing the target kind's cells, so a candidate's `train` summary in the ledger, feedback and logs kept the parent's `per_kind_objective` / `per_kind_statistics` (selection ranking, the TRAIN gate and promotion recompute from cells and were unaffected); it now calls `aggregate_objective` with the run's budgets. (2) Weighted average precision divided 0 by 0 when a Poisson draw left the leading tie groups without weight, so an AP bootstrap had NaN draws (about a third on a 4,000-row pool) and `p_delta_le_0` / `p_delta_ge_0`, computed as `nanmean` of a boolean array, counted those draws as false; zero-weight groups are no threshold now, and the probabilities and mean use the defined draws (`undefined_draws` is still reported). AUROC, pAUC and precision were unaffected. (3) The `deep_positive` and boundary example groups of the selection feedback ranked the pooled out-of-fold scores, so a fold whose model used a smaller score scale filled the "deep" half with its best positives; `training_diagnostics.describe` takes `fold_ids` and the selection feedback ranks inside each fold (the boundary panel had pooled the folds since grouped OOF v13); a second review found the driver's per-generation `train_feedback.json` entry still pooling, so both entries (driver and candidate evaluation) now go through `training_diagnostics.selection_examples`, which asks the protocol for the folds. (4) The offline report's manifest export lacked `objective_statistic`, so the candidate cards' objective label never rendered; `objective_statistic`, `objective_label` and `head_guard` are exported. The two design reservations are recorded, not changed: the three-depth head guard lets depths compensate (P@K can fall while the mean holds; `--head-guard-statistic precision_at_k` guards the single cut, and TODO P2 counts such cases in the next run before the default moves), and the simulation's bootstrap recomputed K from each resample while production keeps K fixed. [`notebooks/metric_signal_sim.py`](../notebooks/metric_signal_sim.py) now keeps K fixed; the merge-validation z values of the broad change become P@K 3.2, three-depth mean 4.8 (5.2 before), AP 6.0, pAUC 10% 8.2, AUROC 12.1, head-only 8.8 / 10.2 / 8.1 / 9.5 / 9.5, tail-only and jitter unchanged; the selection pool gives P@K 4.7 against AUROC 15.3; split pools agree (broad change 10.8 / 12.3 / 24.1 / 17.0 / 28.0). The ordering of the statistics and the factor between P@K and AUROC do not depend on the K rule. TODO P2's revert condition now reads: revert when validation P@K falls over the run or the head guard vetoes most AUROC-accepted candidates; AUROC rising with P@K flat is the expected low-power case. | Unit tests: zero-weight tie groups give the AP of the remaining rows; an AP bootstrap on the 4,000-row pool has no undefined draw; a three-row pool with one positive has undefined AUROC draws and probabilities that sum to one over the defined ones; the merged TRAIN measurement carries the candidate's objective, statistics and head guard; fold-wise panels on two perfectly ranked folds of different scales hold no deep or boundary positive; the report manifest round-trips the objective fields. Full suite on n221 (8 CPUs, 2026-11-02): 477 tests OK in 27 min after the first round and again (29 min) after the shared feedback entry. |
| 2026-11-02 / configurable rank objective (objective v7, AUROC default) | **Project-specific design** with AUROC (Hanley and McNeil, *Radiology* 1982; the Mann-Whitney statistic) and the paired Poisson bootstrap already in use. `Budgets.objective` names the statistic that selection ranking, `restore_candidate("best")`, the candidate pool, feature ablation, the kind scheduler's headroom and momentum, the paired bootstrap and the promotion gate all compare: `precision_at_k` (every run before), `auroc` (driver default, `--objective`), `pauc` (partial AUROC up to `--pauc-fpr`, 0.1) or `average_precision`. `harness/rank_statistics.py` (replacing `rank_diagnostics.py`) defines each statistic once as a weighted, tie-aware function of a ranking, so the point estimate (unit weights) and the bootstrap (Poisson weights) share one implementation; every cell and report carries all of them (`per_kind_statistics`, `precision_depth_mean` = mean precision at ceil(K/2), K and 2K) and `per_kind_precision` stays for comparison with earlier runs. A head guard (`--head-guard-statistic precision_depth_mean --head-guard-tolerance 0.01`) vetoes a candidate whose head statistic falls more than the tolerance below the accepted scorer's: a point-estimate constraint, not a bound. Candidate-pool near-best tolerance is per objective (`POOL_TOLERANCES`: 0.02 for precision, 0.005 for AUROC). Feedback adds a `deep_positive` example group (positives in the lower half of the labeled ranking). Motivation: a single cut at K = positives is a step function with the least information per generation; in `precision_20261031_175627_2okbyg6b` four merge generations with point gains of +0.010 to +0.027 were rejected because the merge gate needs about +0.035 over 524 validation positives, and the selection pool could not order candidates within 0.02. A paired-bootstrap simulation on pools shaped like the five validation merge cells (Gaussian scores, AUROC 0.8, [`notebooks/metric_signal_sim.py`](../notebooks/metric_signal_sim.py)) gave these z = delta / paired SE values: a broad new feature P@K 3.2, three-depth mean 5.2, AP 6.0, pAUC 10% 8.2, AUROC 12.1; a head-only re-ranking (top 3K) 8.7 / 10.6 / 8.1 / 9.5 / 9.5; a tail-only re-ranking (below 10K) 0 / 0 / 14.2 / 0 / 18.3; label-independent jitter -1.3 / -1.2 / -2.0 / -1.1 / -3.4. So AUROC detects head changes as well as P@K in paired form, broad improvements about four times better and degradations two to three times better; what it adds is credit for deep re-orderings, which the head guard bounds. On the 802449 OOF selection pool (1,038 positives) the broad-change z was P@K 4.5 against AUROC 15.3. On split pools (56% positives) every statistic agrees. Versions: `native-rank-objective-v7-configurable-statistic`, `grouped-cv-objective-v7-rank-statistics`, `paired-poisson-bootstrap-v7-rank-objective`, `target-kind-validation-*-v7`, `stratified-train-v7-rank-objective`, `adaptive-kind-allocation-v5-objective-headroom`. Library defaults stay `precision_at_k` so earlier fixtures and ledgers read unchanged; only the driver default changed. | Unit tests (`tests/test_rank_statistics.py`): hand-checked AUROC / AP / pAUC values, ties as one threshold, weights equal to duplicated rows, undefined without both classes, NaN labels ignored, fold statistics never pooled, aggregation rules, head guard veto and gate details, pre-v7 reports read as precision, evaluation and bootstrap under AUROC on the synthetic 4,000-row pool (signal scorer promoted beyond noise; identical scorers give a zero-width interval; one swapped hit moves AUROC by less than 1/K), selection report objective, scheduler headroom / saturation / momentum under AUROC, pool tolerance and legacy entries, CLI defaults and validation. Zero-generation real-data pass on n221 (2026-11-01 evening, `--detector-prior raw --generations 0`, run `precision_20261101_221041_zh678zjw` under `claude_scratch/runs_smoke_20261102`, 23 min, no agent calls): manifest and seed carry the objective fields; constant seed AUROC 0.5 / pAUC 0.05 on every cell as expected; validation AUROC of the raw heuristics merge 0.7376 / split 0.9143 (P@K 0.0534 / 0.8299, matching the 2026-10-27 baselines) and of the frozen detector merge 0.8259 / split 0.9271 (P@K 0.1260 / 0.8497). Not yet measured: whether AUROC-driven runs reach higher validation Precision@K than P@K-driven ones; the next raw run under the default records every statistic, so the comparison needs no further code. |
| 2026-11-01 / rank diagnostics beside Precision@K | **Project-specific feedback enrichment**, no objective change. `harness/rank_diagnostics.py` adds precision at ceil(K/2), precision at 2K (both with the protocol's largest-remainder fold budgets, capped by the labeled rows; the actual depths are reported as `half_k` / `double_k`) and tie-aware average precision (fold-wise, weighted by fold positives; the tie rule is sklearn's, unlike the id tie-break of Precision@K) to every selection cell, plus a per-kind `diagnostics` summary under the objective's aggregation. They are computed on the same GT-labeled rows and partition as the official score, reach `train_feedback.json`, the `evaluate_train` result and the ledger's `experiments[*].selection`, and are marked `not recorded` on older artifacts. Motivation (`precision_20261031_175627_2okbyg6b`): a single operating point at K = positives could not tell the agent whether a change improved the head or the tail of the list, and merge candidates within 0.02 of each other were indistinguishable; the diagnostics are the evidence base for deciding later whether a whole-ranking statistic should rank candidates. Candidate ranking, feature ablation and the bootstrap gate still use Precision@K. | Unit tests: ties (constant scorer gives the positive rate; Precision@K/2 still breaks ties by id), NaN labels neither ranked nor counted, small pools cap 2K and round K/2 up, no positives gives no AP, fold scores never pooled, positive-weighted and equal-brain summaries, and two crafted score vectors where the higher-AP candidate keeps the lower official score. No new evolution trial; the next raw run will show whether AP or the three-depth mean tracks validation better than Precision@K. |
| 2026-11-01 / trajectory and worker-log housekeeping | **Project-specific housekeeping** after `precision_20261031_175627_2okbyg6b`. The on-demand image path emitted one `candidate_image_ready` event per patch into the host trajectory (185,524 events, 75 MB of `trajectory.txt`, no reader; the generation 5 failure line sat behind 14,766 of them). `CandidateImageStore.patch(trace=...)` now emits per-patch events only for single-candidate callers (inspection, 3D analysis, alignment check); descriptor probes and descriptor computation pass `trace=False`, and `DescriptorRuns` records one `descriptor_images_read` event and three manifest fields per call (reads, seconds, slowest read) so a stalled S3 read stays visible. `run_worker` deletes a worker log that is empty after a successful run (the sandboxed `describe` worker prints nothing: 109 to 165 empty files per generation under `validation_descriptor_runs/` plus the TRAIN trees); failed workers keep their log, where even an empty file shows the batch reached the worker. Data boundaries, budgets and metrics are unchanged. | Tests: batch probe/compute emit exactly one aggregate event each with counts only, a single-candidate `patch` still emits its event; a silent successful extraction worker leaves no log and a failing one keeps it; the existing host-only log assertions (synthetic workers that print) still hold. |
| 2026-11-01 / kind allocation v4: point-gain momentum | **Project-specific correction** of the adaptive kind scheduler (`harness/kind_schedule.py`, `adaptive-kind-allocation-v4-point-gain-momentum`). Momentum is now the mean validation point gain (candidate minus parent, clipped at zero) of the kind's last two scheduled generations whether or not the bootstrap gate accepted the candidate; only a failed generation without a measurement counts as zero. Motivation from `precision_20261031_175627_2okbyg6b`: the gate's resolution differs tenfold between kinds (merge needs about +0.035 over 524 validation positives to pass, split about +0.003 over 12,581), so merge's rejected +0.025 / +0.025 / +0.010 gains counted as nothing while split's accepted +0.006 kept a momentum of 0.0031 and won generation 9 although its last two attempts had gained +0.0005; split's saturation threshold (half a hit, 0.00004) never trips. The promotion gate, the floor, the pending rule and the saturation rule are unchanged. | Replaying the run's ledger with the new rule changes exactly one decision: generation 9 goes to merge (momentum 0.017 against 0.003); generations 1 to 8 and 10 are unchanged. Unit tests: rejected point gains count, losses clip at zero, failed generations count zero, and a rejected merge +0.025 outranks an accepted split +0.006; the two-kind driver fixture still follows headroom, pending follow-up, momentum, floor. No new evolution trial yet. |
| 2026-11-01 / raw run `precision_20261031_175627_2okbyg6b` (first trial with on-demand judgeable descriptors) | **Run evidence, no workflow change.** `--detector-prior raw`, 10 generations, 18 descriptor workers, per-call budget 3600 s, code at `d2475d2`; n242 job 27500007 step 52, 9.3 h, 32 USD of reviser cost. | Validation (per-kind positive-weighted): merge 0.0248 (constant seed) to 0.1813 (gen 1, bootstrap lower bound +0.124); split 0.4783 to 0.8432 (gen 4) to 0.8493 (gen 6, lower bound +0.003). The frozen detector measures 0.1260 / 0.8497 and the raw heuristics 0.0534 / 0.8299 on the same cells, so the raw arm exceeds the detector on merge and equals it on split; the interrupted 19-generation raw arm of 2026-10-29 had reached 0.2137 / 0.8579. Merge candidates of gens 2, 3, 8 and 10 scored 0.19 to 0.21 with lower bounds -0.002 to -0.017 (524 validation merge positives, one TP = 0.0019). Four descriptor programs (26 merge geometry, 12 split geometry, 7 split level-0 image, 7 split level-1 image columns, all judgeable) with TRAIN image calls of 1,414 / 1,369 s and frozen inference of 30 to 390 s per brain; both image descriptors are in the final split model. Generation 5 failed at frozen inference: one 45 s tensorstore read timeout on 789202 among 185,524 patch reads (TODO.md P3); the same descriptor was recomputed in gen 6. The second raw run launched at 19:22 into the same 200 GB allocation (`precision_20261031_192206_jmjfaybe`, step 58) was OOM-killed at 02:36 while this run was in gen 9 (this run's peak step RSS 169 GiB); its stale running status was reconciled on 2026-11-01 with `check_run_status` from the step's `OUT_OF_MEMORY` record after writing a reconstructed `execution.json`. |
| 2026-11-01 / descriptor memory admission and Slurm lifecycle | Separate the descriptor worker cap (default 16384 MiB) from classifier memory. Bound CPU concurrency and reserve job memory before preparing batches; load the first batch alone and recheck before worker staging. Planning uses observed capacity and serial startup. Add execution identity, a separate-step launcher and explicit terminal-status reconciliation; distinguish confirmed OOM from unknown SIGKILL. Align prompts, environment metadata and operator/descriptor guides. | Compute-node verification covers 98 distinct scoped tests: [descriptor/resource suite](log_archive/memory_admission_tests_20261101.log) (one old parallel-estimate assertion corrected and [rechecked with frozen parity](log_archive/memory_admission_recheck_20261101.log)), [50 raw/no-score, report, sandbox and lifecycle tests](log_archive/memory_lifecycle_integration_20261101.log), and [14 final resource/lifecycle tests](log_archive/memory_admission_final_20261101.log). [Real-image evidence on n06](log_archive/memory_admission_real_20261101.json): 512 uniform split candidates each from 754612 and 751473, all image values finite, probe/compute equality, zero persistent crop bytes; computation 95.5/175.9 s, process high-water RSS 4.58/48.55 GiB. Each pilot has two 256-row batches, so these real checks are serial; synthetic tests cover concurrent admission and tight-memory cases. [Independent real Slurm step reconciliation](log_archive/lifecycle_smoke_20261101/check.json) identified FAILED/7:0 and finalized stale running status; OOM classification is tested synthetically, without inducing a real OOM. No new evolution trial or full-pool throughput claim. Admission measured on idle 200 GB allocations (n242, n221, 2026-11-01): 10 concurrent batches at the default 16384 MiB cap, 19 to 21 at 8192 MiB, 24 at 4096 MiB. |
| 2026-10-31 / completed log archive | **Project-specific housekeeping**. Move completed console/test logs and companion diagnostics from `log/` to the local, Git-ignored `log_archive/`, preserving names and relative paths; update documentation references. Active output continues to use `log/`; archiving is manual. | Checked open log descriptors on n06, n13, n242, n277, n282 and n283. Archived 130 files (214,838,184 bytes) on n277 and verified every SHA-256; retained the open `raw_10gen_20261031_175303.log` on n242 with its inode unchanged. A follow-up audit on n277 checked all tracked text, including notebooks; fixed relative and grouped-path references; resolved all 57 archive references after expanding grouped names; reverified all 130 hashes and Git ignore rules; and executed the documented read-only status lookup successfully. Earlier missing logs are identified as unavailable historical evidence above. No runtime code, metrics or run artifacts were modified. |
| 2026-10-31 / current workflow figures | **Project-specific documentation update**, based on `native_pool.py`, `descriptor_context.py`, `descriptor_runs.py`, `fixed_pool_scoring.py` and the evolution driver. Revise `data_overview.png`, `workflow_diagram.png` and `workflow_overview.png` for fixed candidate rules, on-demand geometry and configurable images, default judgeable coverage, three-valued labels and indirect missing-row effects, per-scope planning, 3600-second calls, separate per-kind objectives, and private validation inputs/logs. Replace the old trial curves with current objective and budget rules; synchronize adjacent captions and Mermaid. Keep only the PNG outputs in the repository. | Rendered from temporary SVG sources with `resvg-py` in `panda` on n277 (allocation 27512210); visually checked labels, fonts, layout and arrows, including a shorter-label pass. Illustrative table values and source tiles are explicitly schematic. Documentation and figure changes only; no new evolution run or performance claim. |
| 2026-10-31 / judgeable equivalence conditions | **Project-specific documentation correction**, based on `fixed_pool_scoring.evaluate`, `classifier_training.fit_classifier` and `model_execution.predict_model`, not a paper-derived mechanism. Uncomputed rows do not directly participate in metric ranking but can indirectly change scores through whole-column operations or unlabeled-data training. Classifier equivalence requires labeled-only fitting, frozen TRAIN-fitted preprocessing and row-wise independent predictions; arbitrary Python prediction does not enforce these conditions. Synchronize the descriptor guide, on-demand plan and repeated workflow descriptions. | Documentation-only revision. The preceding n277 review passed four targeted regressions and reproduced Precision@1 of 1 for `all_candidates` versus 0 for `judgeable` with the same percentile-combination formula through the real scorer worker. This is a synthetic counterexample, not an evolution-run result. |
| 2026-10-31 / judgeable scope: scope-dependent paths and per-scope inference estimate | **Project-specific correction** (review of the 2026-10-29 judgeable entry). (1) The claim that the judgeable scope measures identically to a full computation was too strong: `fixed_pool_scoring.evaluate` hands the whole table to `score_candidates`, whose whole-column statistics (ranks, quantiles, means) over a `bank_agent_*` column are taken over the computed rows only, and `classifier_training.fit_classifier` stages up to 100,000 NaN-label rows per brain as `X_unlabeled`, which carry NaN in those columns; one historical best scorer (`precision_20261011_234710_sssj3jpw`) uses `np.quantile`/`nanstd`, and `precision_20261025_193120_5to8nx13` generations 11/15/16/19/20 declared `X_unlabeled`. The measurement stays self-consistent (one scope on TRAIN, selection and validation); `descriptor_guide.md`, `classifier_guide.md`, `plans/on_demand_contexts.md` and this log now say so. (2) `plan_descriptor_run` reported one frozen-inference estimate labelled `judgeable` while `ensure_descriptors` reuses the scope of the registered descriptor, so an `all_candidates` computation was under-estimated by the pool-to-labeled ratio (validation 2.13 M / 5.14 M against 37 k / 27 k) and would then fail the per-brain budget at submission. `DescriptorRuns.inference_rows` counts every allowed scope on the validation tables (host-side), the driver passes the dict as `frozen_inference_rows`, and the plan returns `frozen_inference[scope]` with rows, total and largest-brain seconds and `fits_per_brain_budget` against the per-call budget. | `tests/test_descriptor_context.py::test_judgeable_rows_are_visible_to_whole_column_statistics_and_unlabeled_fits` (a z-scored formula gives different labeled-row scores from the judgeable and the full registration through the real scorer worker; a `fit` declaring `X_unlabeled` receives finite descriptor values on `X_train` and NaN on every unlabeled row), `test_descriptor_probe.py` (per-scope inference estimate, an `all_candidates` case flagged against the per-call budget), `test_descriptor_compute.py` (the driver passes every allowed scope). Module runs recorded in the commit message. No evolution run yet. |
| 2026-10-31 / descriptor call budget | **Project-specific configuration change**, motivated by the on-demand timings in `plans/on_demand_contexts.md`, not a paper-derived mechanism. Raise the default per-call descriptor wall budget from 1800 to 3600 seconds in `cli/run_precision_evolution.py` and the `harness/train_experiments.py` fallback. This covers the complete TRAIN call and each frozen validation-brain descriptor computation; the generation default remains 5400 seconds and explicit CLI overrides remain supported. | Verified on n277 in `panda`: CLI parsing and help, session fallback expression, and explicit overrides; the generation default remains 5400 seconds. No new throughput or ranking result claimed. |
| 2026-10-29 / judgeable production scope | **Project-specific design** (engineering). With on-demand contexts, `all_candidates` means every native candidate: 2.31 M merge / 4.83 M split rows over the six TRAIN brains and 2.13 M / 5.14 M over the five validation brains, against about 354 k / 326 k in the former band plus labeled extension. Measured on n283 (754612): geometry 1.1 ms/row with no gain from threads (host assembly under the GIL), level-1 image 0.03 s/row at 8 threads, 23 s per graph load; a geometry-only full-pool call needs 42 to 89 min against the 1800 s per-call budget, image calls hours, and frozen inference on 751473 split (1.99 M rows) alone exceeds its per-brain budget. New scope `judgeable` = `label_availability.labeled_rows(table.truth)`: the GT-labeled rows, the rows used for metric ranking, bootstrap and supervised fitting, so every ranked row is selected for descriptor computation while unlabeled rows keep NaN (49 k merge / 34 k split rows over the TRAIN brains, 37 k / 27 k over validation); equivalence requires row-wise formulas, or labeled-only classifier fitting with frozen TRAIN-fitted preprocessing and row-wise independent predictions (not enforced by the arbitrary Python interface); see the 2026-10-31 corrections. It is the default; no-score/raw accept `judgeable` or `all_candidates`; `pilot`, `boundary` and the probes are unchanged. Which rows carry a value is label-availability-derived (as the 2026-10-12 labeled extension already was); the values are not. Rows outside the scope are excluded from metric ranking but can affect it indirectly through whole-column operations or unlabeled-data training. Deployment requires full descriptor computation and reevaluation for models with cross-row dependencies. | `tests/test_descriptor_context.py` (judgeable rows equal the labeled rows, probe/full parity, NaN outside, `rank_metrics` identical to the full computation, bank invalidated when the labeled set changes, heldout frozen inference computes its own labeled rows), `test_detector_prior.py` (no-score default and allowed scopes), `test_descriptor_compute.py` (`frozen_inference_rows` from labeled counts). Real data on n283, 24 workers, 802449 merge (27,934 judgeable of 553,193 rows): geometry descriptor 177 s wall including the 4.7 GB graph load, level-1 image descriptor 854 s wall (host-side S3 reads about 0.03 s/row, no faster than with 8 threads), both finite on every row; a whole-TRAIN level-1 call is about 25 min (merge) / 17 min (split) plus graph loads, close to the 1800 s budget (`plans/on_demand_contexts.md`). |
| 2026-10-29 / on-demand descriptor contexts (commit 93fcb42) | **Project-specific design** (engineering). `harness/descriptor_context.py` reads geometry through the host `FragmentStore` and image crops through `CandidateImageStore.patch(persist=False)` for any native candidate; the precomputed context cache, its detector band and labeled extension are no longer required (`--context-cache` ignored, descriptors on by default, `--no-descriptors` disables them); `all_cached` became `all_candidates` (alias kept), `pilot` a uniform 512-row sample, `boundary` unchanged; preflight, `rebuild_brains.sh`, the error-context plot, the image-offset scripts and the specification checker read live sources; `proofreader_evolve/context_cache/` (3,707 files, 97.06 GiB) was deleted. Legacy `harness/context_cache.py` and `cli/precompute_context_cache.py` remain offline utilities. | Synthetic regressions on n277 (`log_archive/on_demand_context_*`, `log_archive/on_demand_cleanup_*`: 112 and 71 unique cases after targeted fixes), live probes of two to four real 754612 candidates per kind before and after the deletion with identical values (`log_archive/on_demand_live_probe_20261029.json`, `log_archive/on_demand_postdelete_20261029.json`), both image-offset CLIs on four real candidates. No full-pool throughput was measured; see the judgeable-scope entry above. |
| 2026-10-29 / validation descriptor log boundary | Frozen inference now writes worker stdout/stderr to `genNNN/validation_descriptor_runs/`, with no caller-supplied log-directory override. The file guard denies this tree and legacy `descriptor_runs/inference/` across generations, including explicit allowlists and resolved aliases; TRAIN logs remain readable. Session guidance and descriptor documentation state the boundary. | All execution on n277. The original synthetic probe changed from allow to deny ([probe](log_archive/validation_descriptor_log_boundary_20261029_probe.log)); the earlier allow established a channel, not historical disclosure. The five-module regression ran 56 tests: 55 passed ([log](log_archive/validation_descriptor_log_boundary_20261029_tests.log)); one new test incorrectly read an archive absent from its fixture. Its corrected assertion checks unchanged TRAIN records and passed in a focused rerun ([log](log_archive/validation_descriptor_log_boundary_20261029_worker_recheck.log)). Coverage includes live SDK guard/hook binding, current/earlier generations, explicit allowlists, aliases, normal TRAIN reads, real isolated workers printing synthetic image data to both stdout/stderr, and descriptor validation/resume. No live API calls, real-image reads or historical run changes. |
| 2026-10-29 / consistency audit (schedule v3, feedback v6) | Saturation now uses half the smallest one-hit change under the configured aggregation and effective K, replacing the mean-K heuristic that could mark a kind saturated with a hit still available. Selection descriptions count only labeled rows and match the actual fold budgets, including whole-brain holdouts. Repeated submissions record unmeasured candidate precision as null. Feedback and the manifest share one per-kind schema version; guides distinguish grouped and in-sample selection. Ablation cache identity now includes the ranking protocol implementation. The report labels raw, no-score and frozen modes separately; current documentation uses the target-kind gate and explicitly separates dated historical sections. | Three targeted cases reproduced the defects on n277 before fixes. The affected-module regression run passed 126 tests in 786 s ([log](log_archive/objective_consistency_audit_20261029_tests.log)); the final focused recheck passed 27 tests ([log](log_archive/objective_consistency_audit_20261029_recheck.log)), including two new objective regressions and the feature-diagnostic tests. JavaScript smoke checks rendered all three detector-prior modes with four kind/scope charts and exclusion labels ([log](log_archive/objective_consistency_audit_20261029_report.log)); Python compilation, JavaScript syntax and whitespace checks passed. All code execution was on n277; no real trials or historical run artifacts were changed. |
| 2026-10-29 / per-kind objective (scoring v6, search v18) | Remove cross-kind summary scores from new measurements, feedback, logs and reports. Fix candidate metadata and ablation deltas that independently averaged all brains, ignoring configured weighting and the positive floor. Restore/best and plateau ranking use the target-kind selection score; ablations use the same selection brains and partitioned K for formulas. Promotion, margin units, bootstrap intervals and scheduling momentum are target-kind quantities. Headroom uses effective K; manifest aggregation reflects the configured mode. Report serialization preserves exclusion flags. | All 407 synthetic tests covered and passing across grouped suite runs and targeted rechecks after fixes; includes 10 new regressions in `tests/test_per_kind_objective.py`. Report JavaScript syntax and synthetic DOM execution checks passed (four kind/scope charts, separate scores and exclusion labels), as did `git diff --check`. Existing run directories and artifacts are untouched. Fresh trials are needed to assess search performance. |
| 2026-10-27 / feedback budget fallback (cells' examples dropped) | **Project-specific design** (engineering). The first frozen run on the eleven-brain partition (`precision_20261027_200932_hzqw_vi7`, stopped after two generations) lost every training experiment to `Compact TRAIN feedback exceeds the 128 KB read budget even with one example per group`: five selection merge cells x about 290 frozen `h<id>_` feature columns need 155 KB for one example per group of a candidate (the seed's feedback was already 124 KB), so each `evaluate_train` call failed and the agent resubmitted the parent. Raising the byte budget is not an option: the feedback tokenises at 1.75 to 1.9 bytes per token (count_tokens on run `precision_20261026_210812_yqeacq5s`), so 128 KB is already about 70,000 of the 100,000-token MCP-output and file-read caps. `write_train_feedback` now has one more fallback after the per-group reductions, memory and history: whole cells lose their examples, fewest GT positives first (`examples_omitted_cells` in the report and the `feedback_ready` event; metrics and `ranking_delta` stay), and the error is raised only when a single cell at one example per group still does not fit. The raw arm (`precision_20261027_200939_mgv5u5gy`, three raw columns, 26 KB feedback) was unaffected and was stopped with the frozen run to restart both on the fixed code. | `tests/test_train_feedback.py` (`test_cells_with_the_fewest_positives_lose_their_examples_before_failing`: the cell with fewer positives is dropped first, its metrics and ranking_delta remain, the reading guide names the field, a single cell that still does not fit raises, the target kind filters before any drop); `test_reviser_limits`, `test_descriptor_compute` unchanged; full suite on n242 the same evening: 397 tests OK in 2,251 s. |
| 2026-10-27 / resource defaults | `--classifier-threads` 1 to 8 and `--descriptor-workers` auto to 24 (`cli/run_precision_evolution.py`), after the eleven-brain frozen seed baseline (`precision_20261027_153633_9hc964vy`, 38 auto workers, 16 threads, driver RSS 78 GB) peaked at the 200 GiB job limit on n280 (`memory.max` reached 1,305 times, no OOM kill). Documented command lines pass `--classifier-memory-mb 98304` on 200 GB nodes. | Argument defaults covered by the driver tests; the next evolution run records the resulting peak. |
| 2026-10-27 / raw-candidate ablation (`--detector-prior raw`) | **Project-specific design** (ablation arm; `plans/raw_prior_ablation.md`). Withholds the frozen score and every discovered `h<digits>_` feature column; the frame is rebuilt from the label-blind candidate attributes (`raw_*`), descriptor contexts carry them, `check_source` refuses the discovered names, own bank `descriptor_bank_raw/`, constant seed, raw-heuristic baselines (split gap, merge degree) recorded beside the frozen baseline. Decomposes the final number into discovered features / fitted detector / evolution across the three arms. | `tests/test_raw_prior.py` (raw columns for both kinds, strip once per shared table, source checks, argument defaults and bank refusals, a tiny driver run recording both baselines and withholding the columns on TRAIN and validation) and `tests/test_detector_prior.py`; full suite 2026-10-27. Seed baselines of the three arms on the eleven-brain partition recorded in the section (frozen 0.4878, constant seed 0.2515, raw heuristics 0.4417; template fits merge 0.24 / 0.24 / 0.09, split 0.83 / 0.83 / 0.83); no evolution run yet. |
| 2026-10-27 / uniform K = GT positives (objective v5) | **Project-specific design** with R-precision as the standard reference (`manning2008`). Defaults `--merge-k none` and `--k-positive-ratio 1` (merge was ratio 2 under a cap of 300), so every pool of either kind ranks exactly its GT positives in TRAIN, selection and validation; versions `*-v5-uniform-k`, `run_records` reads v1 to v5. Motivation: in runs `yqeacq5s` and `5d0_pbkb` the merge cap bound only on the selection brain 802449 (1,038 positives), so selection measured Precision@300 (recall 0.13) while validation measured K = 2 x positives (recall 0.24-0.40); over their 20 validated merge candidates the selection score's Spearman correlation with the validation merge mean was 0.67 at K = 300 and 0.88 at K = positives (`notebooks/k_rule_check/selection_k_variants.py`). Validation side (`validation_k_variants.py`, merge tables of the five validation brains re-scored from the runs' model artifacts; the re-scoring reproduced every ledger hit count at K = 2 x positives): at K = positives the seed scores 0.107 (66 hits of 524 slots) and the three descriptor-free validated candidates 0.153 to 0.158 (93 to 95 hits), against 0.096 (118 of 1,048) and 0.116 to 0.120 (138 to 150) at K = 2 x positives; the seed-to-first-acceptance gain is +29 hits at K = positives and +32 at 2 x, so the rule change halves the slots without changing the hit-level signal, and 794493 stays at 2 to 5 hits under either K. The other 17 validated merge candidates reference `bank_agent_*` descriptor columns and were not re-scored. Same day: whole-brain holdout selection brains (`--selection-holdout-brains`, `holdout_precision` as the cross-brain signal) and the positive-weighted per-kind aggregation (`--aggregation`, default positive-weighted), with the eleven-brain partition above; see the v5 section. | `tests/test_positive_scaled_k.py` (defaults, five readable objective versions, capless driver runs), `tests/test_bootstrap_gate.py` (its fixed-K fixture pins `--k-positive-ratio 2`) and `tests/test_holdout_and_weighted_mean.py` (holdout folds, protocol report, pooled aggregation, acceptance, headroom, bootstrap, flags); full suite on 2026-10-27 (regression-test section). Check scripts and logs under `notebooks/k_rule_check/`. No evolution run under v5 yet; the next run's seed is the v5 reference and v4 numbers (`yqeacq5s` 0.4948, `5d0_pbkb` 0.4909) are not comparable. |
| 2026-10-26 / repeated submissions and earlier-generation access | **Project-specific design** (no literature source). `scores_sha256` (exact kind score vectors over TRAIN and selection states) joins `component_sha256` as a candidate's identity; the pool records every outer measurement (`mark_validated` / `validation_of`) and a submission identical to a measured candidate ends the generation as `repeated` with no validation evaluation (ledger `submission_repeat`, gate `skipped: repeated_submission`, report status `repeated`, handoff host status `repeated_submission`). The agent sees `outer_measurement` (generation, promoted, by) on the search parent, complementary candidates, pool members and training-tool results; `restore_candidate("best")` and the submission fallback prefer a not-yet-measured candidate; earlier generations' agent-authored files and `experiments/`, `classifier_fits/`, `descriptor_runs/` trees are readable (validation-bearing files stay closed). Motivation: nine of twenty generations of `precision_20261025_193120_5to8nx13` re-measured known candidates (8, 10, 16, 19 cached repeats; 15 a rewrite with identical scores; 13, 14, 18 unchanged) and six reads of earlier generations' programs were denied. See "Repeated submissions and earlier-generation access". | New `tests/test_repeated_submission.py` (9 tests: cached repeat of a rejected candidate ends as repeated with the tool note, the handoff status and the agent-visible statuses; a rewritten accepted component is a repeat by scores; a scaled variant with the same ranking is still measured; the fallback prefers a not-yet-measured candidate; `scores_digest` exactness and kind scoping; pool marking and annotation without validation numbers; status vocabulary; earlier-generation listing and guard decisions). Full suite on 2026-10-26: see the regression-test section. No evolution run yet. |
| 2026-10-26 / split K = GT positives (objective v4) | **Project-specific design** with R-precision as the standard reference (Manning, Raghavan and Schütze, *Introduction to Information Retrieval*, 2008, section 8.4; `manning2008`). `Budgets` gains a per-kind `positive_ratio` and capless kinds; defaults merge ratio 2.0 / cap 300 (unchanged) and split ratio 1.0 / no cap (`--split-k none`, `--k-positive-ratio merge=2,split=1`), so each split pool ranks K = its GT positives and Precision@K equals Recall@K there. Agent-facing `budgets` is the cap or, for a capless kind, the largest TRAIN pool K (`Budgets.kind_budget`); `kind_schedule.mean_k` and the crowding warning handle capless kinds; versions `*-v4-per-kind-k`, `run_records` reads v1 to v4. Motivation: in `precision_20261025_193120_5to8nx13` the validation split cells sat at Precision@1000 0.92 to 0.98 with 1,759 to 2,783 positives per pool (recall 0.35 to 0.53) and half of the split generations were repeats; the frozen detector alone scores 0.83 to 0.88 at K = positives and 0.56 to 0.29 in the 1500 to 2500 labeled rank bands, so the capped window hid the band where ranking still matters. K = 2 x positives collapses 789202 to its labeled base rate (2P > labeled rows). | `tests/test_positive_scaled_k.py` (17 tests: per-kind ratio, capless kind, `kind_budget`, scheduler fallback, CLI parsing, a driver run with `--split-k none`) and the full suite on 2026-10-26 (see the regression-test section). Detector-only split curves: `notebooks/split_rank_curves.py` (n13, 2026-10-26; outputs under `notebooks/split_rank_curves/`). No evolution run under v4 yet; the next run's seed is the v4 reference, and v3 numbers (`5to8nx13` final 0.5190) are not comparable. |
| 2026-10-17 / companions without a detector; no default frozen detectors | **Project-specific design** (no literature source). `native_pool.build_native_universe` accepts `module=None`; the pool-only companion export and `notebooks/merge_shaft_candidate_reach.py` no longer load a frozen detector (rows and labels come from `candidate_rules.py`; the manifest records `detector: null`, `detector_rule_matches: null`). The 2026-08 detectors and all AutoDiscovery results were deleted as stale (fitted before the 2026-10-15 relabel, on the old pools), so `precompute_error_scores.DEFAULT_MERGE_DIR` / `DEFAULT_SPLIT_DIR` are `None` and `resolve_detector_runs` stops with a message until `--merge-dir` / `--split-dir` or new defaults are given (`check_image_alignment` gained both flags). Native-pool tests use stand-in detector folders; the real-detector parity test runs only when defaults are configured, and the test of the deleted split detector's `h33` group was removed. | Both test suites pass after the change; real evidence comes with the new detectors (`plans/rebuild_after_relabel_and_split_pool.md`). |
| 2026-10-16 / candidate rules defined once (`candidate_rules.py`); merge pool `junction+tip_to_shaft|nms=20|gap=20|k=2|r=150` | **Project-specific design** (no literature source). Enumeration and evaluator labels of both kinds moved out of the detector runtimes into `candidate_rules.py` at the repository root. `candidate_pools.json` (schema 2) declares both rules explicitly; the merge `null` ("the detector's own rule") is gone. `native_pool.build_native_universe` builds rows from the module and the frozen detector only computes features and scores for them (`detector_rule_matches` is recorded, not required); `POOL_VERSION` detector-native-v3; merge rows gain the GT-blind fields `candidate_family` and `tip_gap_um`; `train_coverage` adds a `tip_to_shaft` slice; companions export both fields. Detector builds freeze the declared rule and copy the module beside the detector (`CANDIDATE_RULES_SHA256`), replacing the split advice stage and the merge sweep floor. Motivation: one definition shared by benchmark, sweeps and detectors; tip-to-shaft candidates within 20 um raise cache-site reach at 20 um from 0.801 to 0.875 and the worst brain at 150 um from 0.74 to 0.90, at 2.8 times the candidates (`notebooks/merge_shaft_reach/`, findings section 6.6). | Parity tests against the frozen legacy adapters and the reach measurement (`agentic/tests/test_candidate_rules.py`); both test suites pass. On real data (2026-10-17), pool-only split companions of 794495 and 802449 kept the 2026-10-15 `pool_sha256`, and the merge sweep through the module reproduced the reach counts of every family on all eleven brains (`notebooks/merge_candidate_pool_sweep_outputs_with_oldscope/mcl100_96e1b6bbfbf36f5c`). Pending: new detectors and the rebuild (`plans/rebuild_after_relabel_and_split_pool.md`). |
| 2026-10-15 / pool-only companion export | `native_pool.build_native_universe` is the one enumeration path (candidate rows, binary labels, applied rule) shared by `build_native_table` and `export_rerank_companion --pool-only`, which builds companions straight from the cache with `label_availability.compute` / `three_valued` instead of loading prepared tables and sidecars. A companion holds rows, labels and folds only, so it no longer waits for a 3 h feature extraction by a frozen detector; its `pool_sha256` equals that of the tables built later from the same cache and pool declaration. Manifest records `export_mode`. First use: the r=80 split companions of 794495 (689,677 rows; labels 2,497 / 3,579 / 683,601; 4 min 47 s, 16.8 GB) and 802449 (1,286,517 rows; 6,535 / 9,251 / 1,270,731; 9 min 29 s, 29.8 GB); every r=50 pair is in the r=80 pool with the same label and gap (`claude_scratch/split_companion_r80_check_20261015.py`). | `proofreader_evolve/tests/test_companion_pool_only.py` (pool-only rows, hash and three-valued labels equal the enumeration and availability rules; a one-class pool is refused) and `test_native_pool.py::test_universe_and_table_share_one_enumeration`. After the table rebuild, each table's `pool_sha256` must equal its companion's (check in `plans/rebuild_after_relabel_and_split_pool.md`). |
| 2026-10-15 / split benchmark pool `tip_to_any_node|r=80|k=2` (`candidate_pools.json`) | The split candidate pool is now declared in `proofreader_evolve/candidate_pools.json` and applied to the frozen split runtime by `harness/candidate_pools.apply_pool_policy` while `build_native_table` enumerates (`POOL_VERSION` detector-native-v2; the applied rule, its digest and the detector's embedded rule are recorded in the table meta and the companion manifest). Rule: `tip_to_any_node|r=80|k=2`, the fewest-candidate configuration whose worst-brain candidate recall is at least 0.90 on all eleven mcl100 brains (`notebooks/split_candidate_pool_sweep_outputs_with_oldscope`, 2026-10-06: worst brain 754612 at 0.900, 9.97 M candidates against 7.70 M at r=50); the previous `r=50|k=2` came from the five-brain sweep of 2026-08-24 and leaves 754612 at 0.866. `run_detector_build_workflow.py` now defaults its split candidate review to the eleven-brain sweep, so new split detectors embed the same rule. Merge stays on the detector's `junction|nms=20|r=150` (the regenerated merge sweep's recommendation, now `target_unmet_best_effort` at the 0.80 floor; second candidate family pending). Caveat: the current frozen split detector was fitted on r=50 pairs, so its `detector_score` on the 50 to 80 um pairs is an extrapolation; the no-score ablation and refitted detectors are unaffected. | Tests: `proofreader_evolve/tests/test_candidate_pools.py` (declaration, validation, override, rule text) and `test_native_pool.py` (override reaches the runtime, provenance carries the policy). Consequences (rebuild deferred until the new frozen detectors exist; `plans/rebuild_after_relabel_and_split_pool.md`): all split tables, sidecars, companions and context caches must be rebuilt (new pool hash); Precision@K before and after are not comparable; the split specification's candidate rule, counts and baselines are rewritten from the new 794495 companion; `split_canonical_gap.py --measure` then reports the new pool's coverage of canonical pairs. |
| 2026-10-15 / length-based merge thresholds and one cache builder | `agentic_neuron_proofreader.canonical_labeling.MergeThresholds` (branch `feat/length-based-merge-thresholds`) makes the three GT node-count merge thresholds a parameter of `merge_labels`, `geometric_merge_sites`, `junction_merge_sites`, `combined_merge_sites`, `compute_edge_error` and `summarize`; `BrainDataset.refresh_merge_labels` / `label_gt_from_segmentation` take `thresholds=` and record `gt_label_policy` in the cache. New `labeled_cache` package in this repository (`python -m labeled_cache`) replaces `notebooks/generate_add_caches.py` and `scripts/relabel_cache.py` with one idempotent builder (stages base, label, policy; GT compared with GCS before any cache is reused; `--check-reproduce`). Policy `length_v1` = 50 um of GT cable in the cache's node spacing (11 to 13 nodes); `original` = the 50-node constants. Motivation: `notebooks/merge_label_shadow_findings.md` (cache labels hold 67% of the canonical merge sites, 84% after rescaling; the junction candidate rule already reaches 81%, so relabeling recovers most of the gap). | Package tests (`pytest tests`, 23 passed) and `agentic/tests/test_labeled_cache.py` (9 tests on a synthetic cache). Caches not yet relabeled: run the builder per brain on a compute node, then tables, sidecars, companions, receipts, context caches (`docs/dataset_artifact_dependencies.md` section 3), then `notebooks/merge_canonical_gap.py --measure` (expect pooled cache recall about 0.84) and the feature specifications' label counts. First compute-node run 2026-10-15 00:52 on 794495 (`notebooks/log/labeled_cache_20261015_005243_275840.log`): GT check 22 neurons identical to GCS, reproduction of the stored labels and sites exact, relabel 106 -> 140 merge labels and 156 -> 177 sites (12 nodes at 4.14 um spacing), equal to the shadow `scaled` variant; the old scripts were deleted afterwards. |
| 2026-10-12 / detector-prior ablation `--detector-prior no-score` | Ablation mode that withholds the frozen `detector_score` (and `bank_context_available`, `row_in_band`) from scorers, training data, descriptors and the reviser while keeping the detector feature columns; constant seed `artifacts/scorer_no_score.py`, separate `descriptor_bank_no_score/`, descriptors restricted to `all_cached`, context cache must cover every GT-labeled row. The host still evaluates the Frozen detector baseline on the unstripped tables before the column is dropped. Motivation: measure how much final validation Precision@K comes from the frozen detector ([plans/no_detector_score_ablation.md](plans/no_detector_score_ablation.md)). Default `frozen` is unchanged. | Full suite on n268 2026-10-13: 348 tests OK (8 new in `tests/test_detector_prior.py`), log `notebooks/log/proofreader_evolve_tests_detector_prior.log`; after adding `detector_prior` to `collect_run` and the stale-doc pass, `test_detector_prior`, `test_run_records` and `test_evolution_report` re-run on n268: 30 tests OK. No real ablation run yet; the gap between frozen and no-score final validation precision is unmeasured. |
| 2026-10-12 / labeled extension of the context cache | `precompute_context_cache --labeled-extension` appends the GT-labeled rows outside the detector band (`segment_on_gt`) after the band; `pilot` / `boundary` read the band block, `all_cached` both; `bank_context_available` marks the band only; `ContextCacheBuilder._grow` generalises `extend_band` (common-prefix chunk reuse) and `extend_labeled` is its second caller; manifest `extension_rows` / `extension`; identity key extended only for entries with an extension. Motivation: 29% to 73% of labeled split rows lay outside the band (selection brain 802449: 55% of labeled split rows, 34% of positives), so descriptors were NaN on the rows the metric ranks most needs. See "Labeled extension of the context cache". | New `LabeledExtensionTests` (4 tests: band chunks kept byte-for-byte and band contexts unchanged, extension rows appended in row order, scopes and the context column confined to the band, manifest-only no-op on repeat, rebuild from the band on different rows, band growth after the extension keeps every labeled row cached, descriptor values finite on every labeled row and NaN only on unlabeled out-of-band rows, bank entries recomputed once, CLI flag pass-through / exclusions / sidecar reading). Module run on n268 (`test_descriptor_compute` + `test_label_availability`): 47 tests, two failures from miscounted expectations in the new tests themselves (the code kept a longer common prefix than the test assumed, and the grown band absorbs four, not five, extension rows), corrected (`log_archive/labeled_extension_module_tests.log`); the class re-run: 4 OK (`log_archive/labeled_extension_class_tests.log`); full suite on n268: 340 tests, one failure unrelated to this change, `test_train_search.TrainingSearchTests.test_grid_restores_measured_winner_and_cache_is_free` returned `no_successful_candidate` while the suite ran 2424 s against 1897 s an hour earlier on the shared node (`log_archive/labeled_extension_full_tests_20261012.log`); the module re-run alone passed, 29 tests OK (`log_archive/labeled_extension_train_search_rerun.log`). No cache was rebuilt in this revision; the extension builds and the coverage re-measurement are the user's next step. A follow-up wording pass the same evening replaced the remaining band-only phrasing (the `compute_descriptors` tool description, `descriptor_template.py`, `artifacts/descriptors/README.md`, module and TODO notes), corrected the brain count to eleven (751473 has complete tables, sidecars and caches), marked the 2026-10-08 band growth as built (all 22 entries at 50,000 rows or the whole pool), and restricted `plot_error_contexts.labelled_band_rows` and its rank header to the band so extension rows are not shown with a cache position as their detector rank; `test_descriptor_compute` + `test_positive_scaled_k` re-run on n268: 37 tests OK (`log_archive/stale_wording_tests_20261012.log`). Build 2026-10-13 (user, n268, `log_archive/context_cache_labeled_extension_20261012.log`): eleven brains in one launcher call, 22 cells in 8,291 s, 18 entries extended by 40 to 11,649 rows, four whole-pool entries unchanged, common prefix = band everywhere, 0 new image failures, cache 117 GB. Verification 2026-10-13 on n268: structural and read checks over all 22 entries passed (`log_archive/labeled_extension_verify_20261013.log`: extension = `segment_on_gt` rows minus band, band order unchanged, digests and chunk counts, 100% of GT-labeled rows and positives cached under both definitions, sampled band and extension contexts at both tiers with the right `row_in_band`); `preflight --context-cache` passed with `extension_rows` per cell (`log_archive/preflight_labeled_extension_20261013.log`); two registered descriptors of run `precision_20261011_235340_phg8xri5` recomputed on 802449 (merge geometry 18 names in 285 s, split level-0 image 7 names in 595 s, 6 workers) are byte-identical to the band-only bank values on all 50,000 band rows and finite on the extension rows (`log_archive/labeled_extension_descriptor_compare_20261013.log`). The post-build coverage table is in TODO.md. 794495 was rebuilt from the current GT on 2026-10-13 (TODO.md "794495 ground truth"): fresh 50,000-row bands plus extensions of 52 (merge) and 1,428 (split) rows in 2 h 7 min with 0 image failures, after re-recording the image-alignment receipt that binds the dataset-cache identity; verification and `preflight --context-cache` pass for all eleven brains (`log_archive/labeled_extension_verify_794495_rebuilt_20261013.log`, `log_archive/preflight_794495_rebuilt_20261013.log`). |
| 2026-10-12 / split cap 1000 | `--split-k` default 500 to 1000; merge cap 300 and the v3 per-pool K rule unchanged. Motivation: in `precision_20261011_235340_phg8xri5` the accepted split scorer saturated the 500-row window (selection brain 802449 out-of-fold Precision@500 0.980 champion / 0.978 generation-20 candidate, 490 / 489 hits; validation pools 0.916 to 0.984 with 10 to 46% recall), so split candidates differed by a handful of hits and generation 13 passed selection but lost on the validation brains. Every split pool has at least 1,020 GT positives, so each ranks exactly 1,000 rows at ratio 2.0. See "Split cap raised to 1000". | Default-only change. `tests/test_positive_scaled_k.py` asserts the parsed default caps (merge 300, split 1000). Full suite on n268: 336 tests OK (`log_archive/split_cap_1000_full_tests_20261012.log`; module re-run `log_archive/split_cap_1000_positive_scaled_k.log`, 14 OK). Frozen-baseline Precision@1000 is below Precision@500 (TODO.md sweep: 0.86 / 0.74 / 0.71 / 0.89 against 0.88 / 0.81 / 0.76 / 0.89), so split numbers at K = 1000 are not comparable with earlier runs; the next run's seed baseline is the reference. |
| 2026-10-12 / unchanged submissions and descriptor chunk loading | A submission whose component is byte-identical to the accepted component of its kind skips descriptor inference and the validation evaluation; the generation ends as `unchanged` (ledger `submission_unchanged`, gate `skipped`, trajectory `unchanged_submission`, report status `unchanged`, handoff host status `unchanged_submission`). `ContextEntry._chunk` loads under a per-entry lock with a 12-chunk window and `release()`; `DescriptorRuns.compute` releases the entry after each run and records `chunk_loads`. Motivation: run `precision_20261011_235340_phg8xri5` generations 14 and 18 resubmitted the reference unchanged and were still evaluated; frozen inference of a new descriptor took about seven minutes per validation brain with 8.3 of 14 workers effective and 105 chunk loads for about 22 distinct chunks. See "Unchanged submissions and descriptor chunk loading". | New `tests/test_unchanged_submission.py` (3 tests: skip and bookkeeping, changed submission still evaluated, status vocabulary); `test_research_evidence` expectation updated (two outer evaluations instead of four, since its restored-parent generations are now unchanged). Focused modules on n268: 76 tests, 1 failure (the old expectation; `log_archive/unchanged_submission_focused_tests_rerun.log`), then 21 OK (`log_archive/unchanged_submission_research_evidence_rerun.log`). Full suite on n268: 336 tests OK in 1254 s (`log_archive/unchanged_submission_full_tests_20261012.log`); `test_descriptor_compute` with the added chunk-load assertions re-run afterwards, 19 OK (`log_archive/unchanged_submission_descriptor_compute_rerun.log`). A stale-text pass afterwards found the search digest (`plot_search_dynamics._outcome_reason`) still labelling unchanged generations `rejected` and the pipeline diagram without the unchanged branch; both fixed, `test_run_records` asserts the digest outcome, 22 tests OK (`log_archive/unchanged_submission_run_records_rerun.log`). Measured inference slice (747807 split, 42 batches, 14 workers): 114.1 s / 105 loads / 8.3 effective workers before, 89.9 and 87.3 s / 22 loads / 9.3 and 8.9 after. No evolution run yet. |
| 2026-10-12 / per-pool Top-K from GT positives (objective v3) | `--merge-k` / `--split-k` become per-kind caps; each pool ranks `K = min(cap, ceil(--k-positive-ratio x GT positives))` (default 2.0) and pools with fewer than `--min-positives` (default 20) GT positives are reported but excluded from the promotion mean, bootstrap and kind headroom; the mean is kind-first over counted brains (equal to the former equal-brain mean when every pool counts). Motivation: in `precision_20261011_230334_62sb04xi` and `precision_20261011_234710_sssj3jpw` (identical settings, final 0.5039 / 0.5050) the nine validation merge pools at K = 300 had ceilings 0.030 to 0.293, three of them (9 to 17 positives) were already at their ceiling with one third of the merge weight, and late generations were rejected on one- or two-hit gains. See "Per-pool Top-K from GT positives". Versions `*-v3-positive-scaled-k`; v2 records stay readable, not comparable. | New `tests/test_positive_scaled_k.py`: 14 tests OK on n268 (`log_archive/positive_scaled_k_new_tests.log`). Directly affected modules (scoring, mean, bootstrap, schedule, selection, records, report, feedback, availability, image scoring, trajectory): 117 tests OK (`log_archive/positive_scaled_k_batch1_tests.log`). Full suite on n268: 333 tests, one error (`log_archive/positive_scaled_k_full_tests_20261012.log`) caused by the test edit itself (the `--min-positives 0` opt-out had also been inserted into a `precompute_context_cache` CLI call in `test_descriptor_compute.py`); after reverting that one line the module passes, 19 tests OK (`log_archive/positive_scaled_k_descriptor_compute_rerun.log`), so every suite test passes. A follow-up wording pass (agent guides, `promotion_rule` trace, `--precision-margin` help, selection-protocol scope text and version, research/ablation identities, coverage message) re-ran the 12 touched modules: 148 tests, two failures in `test_image_scoring` (`log_archive/positive_scaled_k_batch2_tests.log`) from one leftover variable name in `plan_image_scoring` after its K variable was renamed; fixed, module re-run 15 tests OK (`log_archive/positive_scaled_k_image_scoring_rerun.log`). A static undefined-name check over the changed modules is recorded in `log_archive/positive_scaled_k_pyflakes.log`. Expected effect with the current tables (labels only, no run): validation merge K 58 to 176 with ceiling 0.5 on six brains, 754610 / 754612 / 754613 merge excluded, every split K 500, selection brain 802449 merge K 300. Future evidence: re-score both 2026-10-11 best scorers under v3 (`run_evolution --generations 0 --start-from <run>/best_scorer.py`) before the next trial. |
| 2026-10-11 / run `precision_20261009_235526_ispymdwn` (first Opus 5.5 launch) | n268-class host, 9 validation brains (three current plus six older-microscope), K merge 300 / split 500, three-valued labels. Every generation failed in seconds with `API Error: 400 Claude Code 2.1.148 does not support this model; version 2.1.280 or newer is required`: `claude-agent-sdk` 0.2.85 launches its bundled CLI (2.1.148) rather than the `claude` on PATH (2.1.296). After two failures per kind the adaptive allocation paused both kinds and the run ended after 9 minutes with the seed retained (validation macro Precision@K 0.4229 = baseline). The HTML report also never built (see the next row). | Evidence: [driver log](log_archive/precision_run_20261009_235521.log) (the run directory was removed by the user on 2026-10-11; the log mirrors its trajectory). No scorer was evaluated; the run carries no search evidence. |
| 2026-10-11 / maintenance (SDK upgrade, SDK-path preflight, report objective) | `claude-agent-sdk` upgraded in panda from 0.2.85 to 0.2.165 (bundled CLI 2.1.294). `preflight --check-api` now sends its one-turn request through the reviser's SDK path ([preflight.py](cli/preflight.py) `api_probe`) instead of a direct Anthropic client, so a CLI/model mismatch is caught before launch. `run_records.PRECISION` is now `native-precision-at-k-v2-three-valued` with the v1 objective kept readable (`PRECISION_VERSIONS`), because the 2026-10-09 three-valued revision bumped `fixed_pool_scoring.SCORING_VERSION` without updating the record readers: `run_status.json` was written with v1 next to a v2 manifest and `evolution_report` refused the run (10 `report_warning` events). A test now pins the two constants together. Project configuration and reporting only; search and evaluation unchanged. | End-to-end: a one-turn Opus 5.5 request through the upgraded SDK returned `OK` (subtype success, $0.0036); real `preflight --brains 794495 --check-api` passed with `cli_version 2.1.294` ([log](log_archive/sdk_upgrade_opus55_20261011_tests.log)); the failed run's report rebuilt with `build_evolution_report`. Focused tests: 37 record/report/image-scoring, 24 SDK-touching, 6 preflight passed on n268; [full suite](log_archive/sdk_upgrade_opus55_20261011_full_tests.log): 319 tests passed in 1514 s on n268 (slower than the usual ~600 s because the node was shared). |
| 2026-10-09 / reviser model configuration | Change the shared evolution/preflight default from `claude-opus-5` to `claude-opus-5-5` (Claude Opus 5.5) in [reviser_session.py](harness/reviser_session.py), as requested. Explicit `--model` overrides remain available; the SDK environment already requests `CLAUDE_EFFORT=high`, which Opus 5.5 honours (its thinking cannot be disabled). Project configuration only; the literature relationships and search/evaluation algorithms are unchanged. | Model ID checked against the official Opus 5.5 documentation. Static inspection confirms both CLIs import the shared default and the SDK receives it; [19 focused tests](log_archive/default_model_opus55_20261009_tests.log) (reviser limits, train feedback, submission fallback, preflight) passed on n268. No API probe or evolution run yet; the first Opus 5.5 run will add evidence here. |
| 2026-10-09 / three-valued labels throughout | Labels 1 / 0 / NaN from required sidecars in TRAIN, selection and validation; ranking, Precision@K, bootstrap, folds and `fit` use GT-labeled rows; optional `X_unlabeled`; report-only flags removed; scoring, gate, bootstrap and selection versions bumped to `*-v2-three-valued`. See "Three-valued labels throughout". | Full suite 317 tests OK on n268 (log `notebooks/log/three_valued_full_tests.log`). Real-table smoke on 789202 and 794493 (`scripts/three_valued_smoke.py`, log `notebooks/log/three_valued_smoke.log`): frozen-baseline split P@2000 0.796 / 0.661, merge 0.021 / 0.013. No evolution run under the new contract yet. |
| 2026-10-09 / label availability sidecars (report-only) | Evaluator-only GT-availability sidecars beside each table (`harness/label_availability.py`, `cli/precompute_availability.py`) and report-only Precision@K over available rows on validation (`--label-availability report`). Motivation: binary labels are positive-unlabeled; native split P@K tracks the share of GT-available rows in the Top-K. Promotion, TRAIN evaluation and reviser inputs unchanged. See the section above. | `tests/test_label_availability.py`; full suite 308 tests OK on n268 (log `notebooks/log/label_availability_full_tests.log`); sidecars for 789202 written on n268 in 35 s. Whether available-row precision changes promotion decisions is unmeasured until runs report it. |
| 2026-10-08 / reliability fixes (research sanitiser, submission fallback, grid stop) | Closes the three failure paths of run `precision_20261008_001127_bqp8vmtv` that discarded measured work: strict `research` schema (generation 16), `error_max_turns` ending the generation (15), a grid continuing after a worker kill (17). Also default turns 40 → 60 and classifier/scoring memory cap 8192 → 16384 MiB. See the section above. | New tests listed there; full suite 291 tests OK on n268 ([log](log_archive/reliability_fixes_full_20261008_tests.log)). Effect: fewer discarded generations; no change to metrics. |
| 2026-10-08 / run `precision_20261008_001127_bqp8vmtv` (v17, limits raised) | n268, 20 generations requested, killed by the user during generation 17 after 16 completed (21 h, $72). Promoted generations 1, 2, 5, 6, 9; hidden-validation mean 0.0851 → 0.1411 (split 0.162 → 0.274: 789202 0.317 → 0.446, 794493 0.146 → 0.279, 794491 0.025 → 0.098; merge unchanged at 0.0078, seed merge kept). TRAIN selection (802449 grouped OOF, split) 0.278 → 0.568 for the promoted scorer and 0.574 for later rejected tuning; auxiliary brain 794495 in-sample split fell 0.433 → 0.384. Best completed result so far under the bootstrap gate (10-05 point-gate run: 0.1401; 10-07: 0.1369). Generations 10–14 were rejected within noise while retuning one 38-column classifier; 15 failed on `error_max_turns`, 16 on a strict `research` key, 17 lost four grid cells to 8 GiB worker kills. | Ledger and per-generation handoffs in the run directory; findings and proposed fixes recorded in `TODO.md` (research schema, max-turns fallback, plateau detection, per-attempt time, merge metric, grid after worker kill). |
| 2026-10-08 / context cache band 20,000 → 50,000 and older-microscope brains | `ContextCacheBuilder.extend_band` grows complete entries in place (kept, rebuilt and appended chunks; only new rows read); `build` routes to it when `--band-rows` exceeds the cached band. Motivation and the measured band coverage are in the section above; 50,000 chosen over 200,000 for cost. Caches for 747807, 750318, 754610, 754612, 754613 use the same command. | `ExtendBandTests`; build logs under `log/context_cache_band50k_*`. The effect on evolution is unmeasured until a run uses the larger band. |
| 2026-10-07 / maintenance (limits raised) | After two completed runs, agent-facing bounds that clipped, parked or rejected work were raised: SDK file-read cap 25,000 → 100,000 tokens (13 of 34 classifier results had been parked, 4 reads failed), feedback 96 → 128 KB (6 of 10 generations pruned), hypothesis snapshot 20 → 40 KB and 5 → 8 records, handoff 300 → 600 characters and 3 → 5 items, descriptor names 16 → 32, research text 600 → 1500, default reviser turns 24 → 40, and read access to the generation's own `experiments/`, `classifier_fits/`, `descriptor_runs/`. See the section "Limit increases after two completed runs". | `tests/test_reviser_limits.py` (environment, budget, readable directories); full suite: [log](log_archive/limits_raised_full_20261007_tests.log). Effect on generation efficiency unmeasured until the next run. |
| 2026-10-07 / `branch-feedback-handoff-v17` (run + bound) | Run `precision_20261007_112554_t33clknu` (n255, lenient handoff code, 10 generations, 8.9 h, $38): validation mean 0.085 → 0.137 (split 0.162 → 0.266; merge unchanged, two floor generations rejected as noise by the bootstrap gate); generations 5 and 9 were promoted from a rejected and a failed branch respectively, i.e. the archive and branch-aligned feedback carried the work forward; handoffs were recorded in all eight non-failed generations and shown to the next sessions, each clipped 5–8 times (300-character texts, more than three items). Generations 3 and 7 failed at `submission_check` because `proposal.json.strategy` exceeded 1,500 characters (1,707 and 1,986). Change: `search_proposals.MAX_PROPOSAL_TEXT = 3000` for `hypothesis` and `strategy`. | Bound change only; the two failed generations are evidence that final-read text bounds on agent-written fields cost whole generations. Handoff text clipping (300) left as is for now. |
| 2026-10-07 / `branch-feedback-handoff-v17` (fix) | Run `precision_20261007_001936_i0bz0co4` (n268, v17 as of 2026-10-06, 20 generations requested) lost 8 of its first 15 generations (1, 2, 7, 8, 9, 11, 12, 13) at `submission_check` to strict handoff validation: the agent wrote four open questions, an extra `do_not_repeat` field or a `measurement` key in evidence items, the final `read_proposal` raised, and the measured candidates were discarded (7.0 h and $28.8 of 8.9 h and $49.9; no handoff was ever recorded). The accepted generations 3–5 raised the validation mean 0.085 → 0.120. Killed at generation 16. Fix: `hypothesis_memory.sanitize_handoff` clips and drops instead of raising; `read_proposal` discards the handoff key (it is read once by the driver, never stored in attempt entries); the driver records adjustments. | `tests/test_research_handoff.py` now feeds the real-run malformed shape through the driver fixture and requires promotion plus a recorded, clipped handoff; full suite 283 tests OK on n255 after the fix and again after the review simplifications ([log](log/handoff_simplified_full_20261007_tests.log)). Negative evidence for strict schemas on optional agent-written fields; whether handoffs help remains unmeasured. |
| 2026-10-06 / `branch-feedback-handoff-v17` | Feedback examples and failure cases now describe the assigned search branch (loaded from its stored selection state) with a `branch_vs_accepted` comparison; sessions may leave a structured `proposal.json.handoff` that the host stores next to measured facts and shows to the next session as `hypothesis_memory.handoff`. Motivation: a review of the loop found the reviser editing an archived specialist while studying the accepted scorer's failures, and cross-generation continuity resting on keyword search over free text. Project-specific; see the provenance row above. | On n257: `tests/test_research_handoff.py` (3) and the extended rejected-branch test passed with the train-search and feature-discovery suites (42 tests); full suite 283 tests OK in 20.4 min ([log](log/branch_handoff_20261006_tests.log)). No real-brain run; effect on discovery speed unmeasured. |
| 2026-10-06 / maintenance (GCS paths and credentials) | `plotting/plot_error_contexts.py` resolves the segmentation through `scripts/dataset_config.get_segmentation_path` (explicit `configs/segmentation_paths.json` entries for the older-microscope brains, else the legacy layout) and no longer falls back to `configs/zihan_gcs_token.json`, which Google rejects (`invalid_grant`). No scoring, evolution or harness behaviour changed. | Path resolution checked for 802449, 754613 and 750318; no figure regenerated. |
| 2026-10-06 / maintenance (3D analysis cases) | `MAX_CASES` for `run_volume_analysis` raised from 4 to 16 and the result cap from 24 KiB to 64 KiB, so one exploratory call can compare groups (for example eight missed positives against eight selected label-0 rows) rather than a few sites; the per-call worker timeout still covers all cases, so the default `--policy-time-budget` (scoring and feature workers, 3D analysis) was raised from 120 s to 300 s at the same time. Motivation: in `precision_20261005_114814_zxsbw5pj` the reviser used 7 of 80 allowed analyses, always 2 to 4 sites, and treated them as debugging for descriptors; the allowance was not binding but each call carried little evidence. Guides, prompt and tool description updated. | On n257: `tests/test_volume_analysis.py` (limit and oversize checks updated). Whether larger comparisons change the reviser's conclusions is unmeasured. |
| 2026-10-05 / context cache level-0 extension | `IMAGE_TIERS['level0']['max_rows']` is now `None`: the 16 um / level-0 patches cover the whole 20,000-row band instead of the first 4,000 rows, so agent descriptors can read the finest resolution everywhere (`image_tier: 'level0'` was NaN on 80% of the band, and all four image descriptor sets of `precision_20261005_114814_zxsbw5pj` chose level 1). `ContextCacheBuilder.extend_tier` plus `--extend-tier` grow a tier of complete entries in place; `ContextCache.identity_key(table, tiers=...)` and the descriptor-bank identity are tier-selective so level-1 results survive the change. Motivation: the largest gains of that run were fibre-continuity questions (split gens 4 and 6) that level-1 voxels of 1.5 x 1.5 x 2 um undersample. | On n257: `tests/test_descriptor_compute.py` extension cases (kept chunks byte-identical, partial chunk rebuilt, new chunks appended, geometry and level 1 untouched, bank identities per tier, CLI flag pass-through) passed; full suite [279 tests in 4,453 s, OK](log/level0_extension_20261005_tests.log) while sharing the allocation with the build. Five-brain extension (`precompute_context_cache --brains 802449 794495 789202 794493 794491 --mcl 100 --readers 16 --extend-tier level0`, inside the user's 16-CPU n257 allocation, [log](log/context_cache_level0_extension_20261005.log.txt)): all ten entries went from 4,000 to 20,000 level-0 rows, keeping the three full existing chunks each; 0 failed patches; 543 to 909 s per entry (about 19 to 31 reads/s), 2 h 21 min in total including five fragment-graph loads; level-0 tier now 7.77 GB (was 1.55 GB), cache 19 GB on disk. Preflight `context_cache_readiness` passed afterwards. The ranking benefit of level-0 descriptors is unmeasured until the next trial. |
| 2026-10-05 / `adaptive-kind-allocation-v16` | Generations are allocated to kinds by pending follow-up, a floor (`--kind-floor-every 4`), recent gate-passing validation gain and remaining headroom instead of strict merge/split rotation (`--kind-schedule adaptive`, default; `alternate` restores rotation); default `--generations` 15. Motivated by `precision_20261005_114814_zxsbw5pj`: five merge generations gained 0.0065 with 0.017 headroom while five split generations gained 0.048 with 0.66 headroom. Project-specific heuristic; see the provenance row above. | On n257 (inside a shared allocation, panda): `tests/test_kind_schedule.py` (8 tests: rule cases plus adaptive and alternate driver runs on a two-kind fixture) passed; full suite [276 tests in 1,331 s, OK](log/kind_schedule_20261005_tests.log) (268 pre-existing plus the 8 new ones). No real-brain run; the effect on final development-validation precision is unmeasured, and the next trial should be compared against this run's strict rotation. |
| 2026-10-05 / maintenance (reviser I/O limits) | In run `precision_20261005_114814_zxsbw5pj`, `search_memory` results (88 to 128 KB) exceeded the Claude Code MCP output cap in every generation from the third, and `train_classifier` / `restore_candidate` results (50 to 57 KB) did so in five generations, so the reviser received errors instead of content; the feedback file sat at 45 to 47 KB against its 48 KB budget. Raised the cap to 100,000 tokens via `MAX_MCP_OUTPUT_TOKENS` in the reviser's SDK environment (`reviser_session.MCP_OUTPUT_TOKENS`), raised `MAX_FEEDBACK_BYTES` to 96 KB, and let the file guard read regular files parked by the SDK under `<config>/projects/<run>/<session>/tool-results/` so a future overflow is still readable. Tool payloads themselves are unchanged. | On n257: `tests/test_reviser_limits.py` (guard allows parked results, denies writes, symlinks and other projects; environment carries the cap; budget constant) plus the guard, feedback and trajectory suites. Extra context cost per generation is unmeasured. |
| 2026-10-05 / `bootstrap-promotion-gate-v15` | Promotion now requires the paired-bootstrap lower bound of the mean validation gain to exceed zero in addition to the point gain (`--promotion-gate bootstrap`, `--bootstrap-draws 1000`, `--bootstrap-alpha 0.05`; `margin` keeps the old rule). Motivated by run `precision_20261005_114814_zxsbw5pj` (10 generations, validation 0.08508 -> 0.14008), where generations 1, 7 and 9 were promoted on gains of +0.0003, +0.00008 and +0.00008 with 95% intervals containing zero and generation 7 carried a negative TRAIN ablation. Project-specific design; see the provenance row above. | On n257 (inside the user's allocation, panda): `tests/test_bootstrap_gate.py` (7 tests) passed; 1,000 draws over six synthetic cells totalling 425,142 rows took 21 s. Full suite on n257 (6 CPUs inside a shared allocation): [262 tests in 1,724 s, OK](log/bootstrap_gate_20261005_tests.log) (255 pre-existing plus the 7 new ones). No real-brain run; the effect on final development-validation precision is unmeasured. |
| 2026-10-05 / maintenance | Deleted `proofreader_evolve/image_audits/` (134 MB: 32 sample patch `.npz` arrays, 30 PNG previews, scripts, bytecode and trajectories of the 2026-10-02 alignment audit). No code reads it; the alignment receipts in `configs/image_alignment.json` only check status, URI, transform, source-cache and image identities. | Retained the written review, the per-brain `alignment.json` identity records and the direct-volume verification JSON under `docs/image_alignment_review_20261002/` at the repository root; receipt `evidence` fields and the two evidence rows above now point there. The review can be regenerated with `cli.check_image_alignment`. |
| 2026-10-05 / `agent-descriptor-compute-v14` | Persistent context cache of the detector-ranked band (fragment neighbourhoods and two image tiers) plus `descriptor.py` / `plan_descriptor_run` / `compute_descriptors`: agent-written `describe(context)` run by the host over every cached row in parallel sandboxed workers, cached by code hash, registered as `bank_agent_*` predictors, computed on validation brains at submission, resumable through `descriptors.json`. No quantity is predefined by the host. Motivated by the unused image path in `precision_20261003_190054_96ng6ehh`. Project-specific design; see the provenance row above. | On the login host with panda: the [full suite](log/agent_descriptor_compute_20261005_tests.log) ran 255 tests in 612 s and passed (241 pre-existing plus 14 in `tests/test_descriptor_compute.py`, which exercise real sandboxed `describe` workers, parallel batches, caching, deadline kills and a mocked-reviser driver run with resume). On n257 (job 27185854, [log](log/precompute_context_cache_20261005_000011_202313_1352428.log.txt)): a 1,000-row probe of brain 802449 read level-1 and level-0 patches with 16 readers at a median 0.45 s per read, about 24 reads per second aggregate, 0 failures, 31 MB and 43 MB per 1,000 rows; geometry contexts took under 1 s per 1,000 rows. The full five-brain build (job 27185856, `precompute_context_cache --brains 802449 794495 789202 794493 794491 --mcl 100 --readers 24` under sbatch, 24 CPUs, 120 GB) completed in 2 h 37 min with 0 failed patches across all ten brain/kind entries: 20,000 band rows each, 11 GB on disk, 13 to 17 min per entry, geometry under 26 s per entry. The first evolution run with `--context-cache` is not yet recorded here. Ranking benefit from agent descriptors is unmeasured. `workflow_diagram.svg` and the repository `end_to_end_workflow_diagram.svg` were updated on 2026-10-05 to show the context cache, `descriptor.py` and the descriptor path (editable artifacts, measurement, validation-side recomputation, `descriptors.json`). |
| 2026-10-03 / `grouped-oof-selection-v13` | Rank TRAIN branches by grouped out-of-fold precision on detector-naive selection brains with auxiliary fitting-only brains; keep every eligible brain (including 794491) in the unchanged promotion gate; one unit per classifier configuration; selection-sourced feedback and failure cases; baseline auxiliary ablation; paired-bootstrap logging of promotion deltas. Motivated by the in-sample split champion and detector-fitted TRAIN brain of `precision_20261003_004137_sogl3h0d`. Project-specific design; see the provenance row above. | On the login host with panda: the [full suite](log/grouped_oof_selection_20261003.log) ran 241 tests in 529 s and passed (228 pre-existing plus 13 in `tests/test_selection_protocol.py`, which use real sandboxed fold fits on synthetic two-brain fixtures and a mocked reviser). Existing tiny-fixture driver tests were switched to `--selection-protocol in_sample`. No real-brain run, fragment-graph load for 802449, cloud read or paid LLM call was made; the startup cost of the auxiliary ablation and the 802449 split fold partition, and any development-validation gain over in-sample selection, remain unmeasured. |
| 2026-10-03 / reviser model configuration | Change the shared evolution/preflight default from `claude-opus-4-8` to `claude-opus-5` in [reviser_session.py](harness/reviser_session.py), as requested. Explicit `--model` overrides remain available. Project configuration only; the literature relationships and search/evaluation algorithms are unchanged. | Model ID checked against the [official Opus 5 documentation](https://platform.claude.com/docs/en/models/opus-5/overview). Static inspection confirms both CLIs import the shared default and the SDK receives it. No tests, API probe or evolution run; account access and comparative performance have not been measured. |
| 2026-10-03 / `measured-investigation-followup-v12` | Replace deferred investigation promises with host-verified comparisons; follow newly promoted components in the next same-kind generation. Project-specific extension of the literature relationships above. | On n257: [45 initial core checks](log/research_evidence_20261003.log) passed. Tool integration exposed three bare-session SDK fixtures needing the new receipt mock: two in the [43-test run](log/research_evidence_20261003_tools.log), then one remaining in the [78-test run](log/research_evidence_20261003_recheck.log). After those updates, [four focused checks](log/research_evidence_20261003_final.log) and [39 final checks](log/research_evidence_20261003_completed.log) passed. Executions overlap and must not be summed as distinct tests. Coverage includes negative/reused evidence, comment-only edits, registration eligibility, branch ancestry, bounded retries, unchanged validation gate, skipped validation with retained TRAIN records, isolated 3D/image tools and report compatibility. [Static checks](log/research_evidence_20261003_static.json): 79 Python files, seven Markdown files, CLI help, SVG XML and report JavaScript passed. Synthetic inputs and mocked revisers only; no real evolution, cloud reads or paid LLM calls. Discovery speed and ranking benefit remain unmeasured. |
| 2026-10-02 / `image-boundary-scoring-v11` | Project-specific bridge from existing CodeAct-style 3D actions and FAMOSE/Crafter-inspired paired diagnostics to K-aware image coverage: label-free boundary selection, a planning tool, bounded numeric batches and separate access/coverage/increment records. No new paper algorithm or speedup claim. | On n257: [55 scoped tests](log/image_boundary_scoring_20261002.log), [18 integration/recheck tests](log/image_boundary_scoring_20261002_integration.log), and [one planning-tool SDK/permission check](log/image_boundary_scoring_20261002_tool.log) passed. These are overlapping executions, not 74 unique tests. [Static checks](log/image_boundary_scoring_20261002_static.json) passed for 77 Python files, CLI help, documentation links, SVG XML and report JavaScript. Tests use synthetic images, actual isolated extraction/scoring workers, and mocked revisers. No real evolution, cloud reads, real-brain feature computation or image-ranking benefit measured for this revision. Future evidence must compare final-coverage image-only ablation and outer validation at fixed K and resource budgets. |
| 2026-10-02 / v10 maintenance audit | Reconcile active docs/templates with 3D access and image ablations; remove unused legacy training helpers and hidden report payloads. Project-specific maintenance; literature relationships and search/gating algorithms are unchanged. | Full run: 192/194 passed, with two stale assertions identified and corrected. All 23 targeted follow-up tests passed, including the new direct socket-denial probe. See the [maintenance audit](#maintenance-audit-2026-10-02) for logs, retained compatibility and verification limits. |
| 2026-10-02 / `failure-feature-hypothesis-v8` | Add matched TRAIN failures, batched local inspection, paired feature diagnostics, hypothesis-level memory, and soft stagnation scheduling. Motivated by limited local-context use and repeated ranking variants in `precision_20260930_215627_9t_i10um`; details and timing caveats are in the linked literature note. | Static source checks only; no tests, training, evolution, or data preparation run for this revision. Existing run results predate these changes and cannot validate them. Future evaluation should report feature-group deltas, fold/purge coverage, extraction/fit/wall time, tokens per distinct hypothesis, and development-validation gain under matched budgets. |
| 2026-10-02 / `candidate-image-hypothesis-v9` | Add real TRAIN image previews, opt-in image features and arbitrary raw-patch models; explicit OME coordinate mapping; per-row isolated image transport; image-feature ablations, cache identities and IO traces. Image evidence can add observations beyond the skeleton-derived table. | On n257: 27 scoped image/feature/trajectory tests passed, including an actual isolated extraction worker and SDK image content transport, with model fitting mocked. Read and visually inspected 30 native candidate patches (3 merge + 3 split per brain) across 794495, 789202, 794491, 794493 and 802449; level 0, channel/timepoint 0. The written review and per-brain identity records are retained under [docs/image_alignment_review_20261002/](../docs/image_alignment_review_20261002/) (the 109 MB of sample patch arrays and 20 MB of previews were deleted on 2026-10-05); `configs/image_alignment.json` binds source/cache identities. No consistent gross axis swap/global offset observed; local skeleton disagreement, faint signal and fusion artifacts remain. No evolution, model fitting or paid LLM call was run; performance gains remain unmeasured. |
| 2026-10-02 / `direct-volume-analysis-v10` | Make agent-written 3D analysis the primary image exploration interface; preserve optional 2D checks and the existing measured feature/model path. Separate exploration budgets, validate TRAIN handles, map fragment nodes to patch voxels and save code/input/result provenance. | On n257: 37 tests passed across `test_volume_analysis`, `test_image_context`, `test_feature_discovery`, `test_trajectory`; includes actual isolated workers, anisotropic/translated coordinates, access boundaries, request/output limits, timeout handling and MCP transport. A [real TRAIN check](../docs/image_alignment_review_20261002/direct_volume_verification.json) passed for 794495 merge row 36167 and split row 212375, each an 80x107x107 level-0 volume at zyx spacing (1, 0.748, 0.748) um. First input preparation took 49.84 s and the worker 2.60 s; these are access checks, not comparative benchmarks. No fitting, evolution or paid LLM call was run. Future runs must measure useful hypotheses, scoring coverage, IO/interaction cost and validation gain. |

For 794491, the cached image at processed timestamp `2025-10-26_12-28-14`
has a deletion marker. The explicit reviewed override uses the same acquisition
`exaSPIM_794491_2025-10-21_12-31-25` processed at `2025-11-08_09-50-12`,
`fusion/fused.zarr/`. It is recorded in the host receipt, not silently inferred
or written into `_add.pkl`. Sampled views support approximate correspondence;
peripheral merge samples contain strong block/fusion artifacts. This does not
establish pixel equivalence to the deleted volume. Other brains use their cached
image sources. Keep the receipts/evidence with the run; review again after a
source or fragment cache change. No default dataset was excluded from gating.
The [sampled review](../docs/image_alignment_review_20261002/REVIEW.md) records the observations and
limits; its sample arrays and previews were deleted on 2026-10-05 and can be regenerated
with `cli.check_image_alignment` if a re-review is needed. The raw-patch frozen prediction path was also exercised in an isolated
worker with synthetic pixels and an empty-image row; fitting remained mocked.

For paper writing, cite the source for the borrowed idea, describe the actual
implementation above, and cite a saved experiment for any performance claim.
Retain failed/unavailable diagnostics and cache repeats in the evidence trail;
do not count them as independent negative feature results. Use an untouched final
brain or a separate final evaluation for generalization claims: repeated gating
on the development-validation brains is part of adaptive model selection.

## Regression tests

On 2026-10-26 (objective v4, split K = GT positives) the full suite ran on the login node in panda: 371 tests passed in 1086 s (`python -m unittest discover -s proofreader_evolve/tests -t .`), including the three new cases in `tests/test_positive_scaled_k.py` (per-kind ratio and capless kind, capless feedback budget, driver run with `--split-k none`) and the updated CLI defaults test; no other test needed a change because the tiny fixtures pass `--split-k 1`, where the cap still binds.

Later the same day, after the repeated-submission revision, the full suite ran again: 380 tests (371 plus the nine in `tests/test_repeated_submission.py`); one stale expectation surfaced, the three-generation case in `tests/test_fixed_pool_scoring.py` resubmitted the seed scorer in its second generation and expected a validation evaluation, which the new rule skips as `repeated` (the seed is a known ranking from generation 0), so the case now submits a scaled seed (fresh scores, rejected); the rerun passed 380 tests in 1178 s.

```bash
python -m unittest discover -s proofreader_evolve/tests -t .
```

Tests use tiny fixtures, arbitrary model artifacts, sandbox-boundary probes, mocked evolution and local
plots. They do not load full brains or call a live LLM.
`tests/test_selection_noise.py` (2026-11-12) covers the TRAIN selection-noise interval (equal to `paired_bootstrap`
on whole-brain holdouts, unavailable with within-brain folds), the pool's outcome history, the prompt text and two
driver runs (a submission within noise is not measured; the check is off by default).
`tests/test_promotion_gate.py` (2026-11-12; `test_promotion_judge.py` before) covers the gate: the table's
objective interval against `paired_bootstrap`, point statistics against the reports, fragment-group
resampling, the guard rail, the rule and its margin, the three rejection categories, fail-closed paths,
the stored validation scores (round trip, the table recomputed from the files, refusal of other labels, the
reviser's guard denying the file) and two driver runs. `tests/test_mixed_objectives.py` (2026-11-13) covers
the objective per kind: the option, `Budgets`, aggregation, the point gate, bootstrap and rule, scheduling,
the archive's tolerances, and driver runs with a mapping and with one name.
`tests/test_feature_discovery.py` adds synthetic cases for matched TRAIN panels,
fragment-isolated folds, fitting-row transport, paired refits, budget refusal,
exact evidence binding, hypothesis progress, and protected-reference scheduling.
`tests/test_descriptor_compute.py` (v14) covers the context cache (build, probe,
identity binding, label-flip invariance, context schema with and without pixels),
the descriptor contract, parallel sandboxed compute with code-hash caching,
deadline kills, nondeterminism and infinity rejection, registration and
summaries, the session tools and their charging, inference-side computation,
a driver run with `--context-cache` including resume from `descriptors.json`,
the refusal without a cache, frozen-model column reindexing, feedback column
pruning and the preflight cache check.
`tests/test_selection_protocol.py` (v13) covers selection/auxiliary fold roles,
partitioned fold budgets and non-pooled ranking, a memorizing model losing to a
generalizing one under out-of-fold selection with real sandboxed fits, one unit
per configuration, cached reuse of out-of-fold scores, selection-sourced
feedback and failure cases, label-free group transport, bootstrap intervals,
the auxiliary ablation and the driver's brain-role checks. Tiny-fixture driver
tests pass `--selection-protocol in_sample` because three-row pools cannot form
three grouped folds.
`tests/test_bootstrap_gate.py` (v15; rule gate since 2026-11-12) covers the paired bootstrap and the gate on a
4,000-row synthetic pool (a single extra Top-K hit passes the margin gate and
fails the rule gate; a clear gain passes; the reverse is significantly worse;
CLI validation) and driver runs in both modes, including the
recorded `point_gate`/`gate_table` fields, TRAIN-archive retention and the
absence of a promotion follow-up after a bootstrap rejection. Tiny-fixture
driver tests pass `--promotion-gate margin` because a resampled three-row pool
cannot separate any gain from zero.
`tests/test_submission_fallback.py` (2026-10-08) covers the best-measured-candidate
fallback after the turn cap and the preserved failure when nothing was measured;
`tests/test_research_handoff.py` (v17) covers lenient handoff bounds (the malformed
real-run shape is clipped, recorded and promoted, never rejected), memory storage
and lineage ranking, and a driver run in which the first session's handoff reaches
the second; the rejected-branch test in `tests/test_train_search.py` checks that
feedback and failure cases describe the assigned branch.
`tests/test_kind_schedule.py` (v16) covers headroom, momentum from point gains
(rejections counted as zero until 2026-11-01), the floor, pending follow-ups, saturation and pauses, plus adaptive and
strict-rotation driver runs on a two-kind fixture; tiny-fixture driver tests
pass `--kind-schedule alternate`. `tests/test_positive_scaled_k.py` (2026-10-12,
objective v3) covers `Budgets` (ratio-bound and cap-bound K, the zero-ratio fixed K,
coercion of plain mappings, label-only resolution), `evaluate` at per-pool K with
membership flags, separate per-kind aggregation and exclusion of small pools,
the pinned `in_mean` benchmark identity, bootstrap intervals
that ignore excluded cells, headroom and saturation on counted cells only, feedback
caps/`k_rule`/`in_mean` without validation text, the recorded objective versions (through v6), the parsed
default caps (none for either kind since 2026-10-27; merge 300 before, split 1000 from 2026-10-12 to 2026-10-26), and driver runs recording `pool_budgets`, keeping the crowding warning in fixed-K mode and
refusing a kind whose every pool is below the floor. Tiny-fixture driver tests pass
`--min-positives 0` because their pools hold one or two GT positives. `tests/test_reviser_limits.py` covers the MCP
output and file-read caps in the reviser environment, the 128 KB feedback budget,
read access to SDK-parked tool results and to the generation's own artefact
directories (writes, symlinks, other projects and other runs denied).
`tests/test_unchanged_submission.py` (2026-10-12) drives one generation whose agent restores the
accepted component and checks that no outer evaluation runs and that the ledger, trajectory, report
status and handoff record the generation as unchanged, while a changed submission is still evaluated.
`test_descriptor_compute` additionally asserts that three racing workers load one chunk once
(`chunk_loads`) and that the chunk window is empty after a run.
`tests/test_descriptor_compute.py` also covers in-place band growth (`ExtendBandTests`, 2026-10-08) and the in-place level-0 extension
(kept chunks byte-identical, partial chunk rebuilt, new chunks appended, other
tiers untouched, tier-selective bank identities, CLI flag pass-through), and the labeled
extension (`LabeledExtensionTests`, 2026-10-12: labeled rows outside the band appended after
it with band chunks and contexts unchanged, scopes and `bank_context_available` confined to
the band, repeat as a manifest-only no-op, band growth after the extension, descriptor
values on every labeled row, `--labeled-extension` pass-through and sidecar reading).
`tests/test_detector_prior.py` (2026-10-12) covers `--detector-prior no-score`: mode-dependent
seed and bank defaults and the refused frozen bank, one strip per shared table with a host copy,
refusal of sources naming a withheld column, the preflight missing row without the score,
context-cache coverage and the hidden `row_in_band`, a driver run whose agent-visible JSON files
carry neither `detector_score` nor `bank_context_available` while the baseline still uses the
frozen score (manifest, `dataset_split.json` and `collect_run` record the mode), a refused seed
that reads the score, and a context-cache run that accepts only the `all_cached` scope.
These cases were initially left unexecuted in v8. In the subsequent v9 image
revision, `test_image_context`, `test_feature_discovery` and `test_trajectory`
ran on n257: 27 tests passed. This scoped run used synthetic fixtures and mocked
model fitting, plus one real isolated pixel-extraction worker and in-process SDK
transport; it made no live LLM request. That scoped revision did not run the full
suite. The subsequent maintenance audit above records the full-suite results,
corrected stale assertions and follow-up verification.
