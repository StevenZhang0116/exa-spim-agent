# Candidate rules found by a search

*Part of the [exa-spim-agent](../../README.md) documentation; a subfolder of [candidate/](../README.md).*

The candidates of the merge and split benchmarks come from two hand-made rules
(`candidate_rules.py`), and [candidate/](../README.md) measures what those rules reach of the errors
the capsule counts. This folder asks whether an agent can find a better rule. A rule is a small
program that reads a brain's fragment graph and returns candidates; an off-the-shelf search engine driven
by a language model writes and improves such programs, and an evaluator of ours scores them by the
capsule. Two engines can be chosen (section "Engines"): [AIDE](https://github.com/WecoAI/aideml), a
tree search over programs, and [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve), an
evolving archive of programs. The code serves both kinds; thirty-three trials are kept. Thirteen are
for split: `split_trial01` with AIDE, `split_trial02` with ShinkaEvolve, `split_trial03` with AIDE
again, after the evaluator's report had been extended, `split_trial04` and `split_trial05`
with ShinkaEvolve, that report and 100 programs each, the first two runs of one setting (results
below, each in its section, then the runs side by side), and `split_trial06` to `split_trial09`
(2026-12-08), four ShinkaEvolve searches of 40 programs by the present split score, all a rule
returns at a price, two with the findings of an exploration of the search brains in their task
text and two without (their section, after those of the merge trials), and `split_trial10` to
`split_trial13` (2026-12-09), the same with 100 programs (the section after it; the pairs
several split rules return, made one rule without a search, in the section after that). The split score reads a
candidate as a pair of segments; where the two nodes of the candidates lie, what the labels of
the evolution runs say of them and what joining them does was measured for the first five chosen
rules, on the search brains (the section before the last). Twenty are for merge, all with ShinkaEvolve and
searched by the present merge score, all a rule returns at a price for a share of a brain's
nodes, one value for all brains ("The task"), with 40 programs but for the 80 of
`merge_trial15`, `merge_trial16` and `merge_trial20` to `merge_trial25`, the 200 of
`merge_trial26` to `merge_trial28` and the 100 of `merge_trial31` and `merge_trial32`, each chosen and tested
by itself: `merge_trial13` to `merge_trial16` (2026-12-06 and 12-07, identical settings but for
80 programs in the last two), whose task text also holds the findings of an exploration of the
search brains (their section), `merge_trial17` to `merge_trial19` (2026-12-07, the settings of
`merge_trial13` without the findings), `merge_trial20` to `merge_trial22` (2026-12-07 and 12-08,
the same with 80 programs), `merge_trial23` to `merge_trial25` (2026-12-08, 80 programs with
the findings, the settings of `merge_trial15`; their sections, the last of which sets the eight
searches of 80 programs side by side) and `merge_trial26` to `merge_trial28` (2026-12-09 and
12-10, 200 programs with the findings, of which `merge_trial27` wrote 180 before the engine's
cost limit ended its search; their section). Those sixteen are of the capsule's own metric
version; the last four, `merge_trial29` to `merge_trial32` (2026-12-16 and 12-17, two of 40
programs and two of 100, with the findings), are the first searched by the newer version of
the capsule's metric package and the first chosen and tested by the present ground truth of
841260 and 794495 (their section; their numbers do not compare with the sixteen's). Eleven earlier merge trials, `merge_trial02` to
`merge_trial12` (2026-12-01 to 12-05), searched by three scores no longer in use, were deleted
on 2026-12-08 at the user's word with all they wrote; a brief record of them stands before the
sections of the merge trials ("Earlier merge trials, deleted").

![The search on four brains (754610, 754612, 754613, 802449), with the optional exploration before it whose findings the engine's model may use or not, the choice on four others (789202, 794491, 794493, 841260) and the test on 794495, with the two scores](../figures/search_workflow.png)

The dashed part of the picture is optional; `merge_trial13` to `merge_trial16`,
`merge_trial23` to `merge_trial32`, `split_trial06`, `split_trial07`, `split_trial10` and
`split_trial11` are the kept trials that used it ("An exploration before a search", and their
six sections).

**Since 2026-12-15 the truth of two hidden brains is not the one the twenty-nine runs kept until
then were chosen and tested by.** 841260 has 100 traced neurons where it had 13 (the bucket's ground truth grew and
its cache was rebuilt: by the capsule's own version 1,279 merge sites for 191 and 54,354 splits
for 6,406), and one tracing of 794495 was edited in the bucket (83 merge sites for 82, 7,734
splits for 7,736). By the user's decision the data were made ready, the packs of both brains by
both metric versions and the reference lines, and none of those runs was chosen or tested again. Every
choice, test, combination, site table and figure of theirs below is of the earlier truth: its numbers for
the brains that choose, for 841260 and for 794495 do not compare with a run made since
(`merge_trial29` to `merge_trial32`, which are of the newer metric version as well).
**Such a run's figures, comparisons and combinations cannot be made again from its stored lists:
those of 841260 are node numbers of the brain's earlier graph, and the scripts stop at them**
(`rule_evaluator.stored_list`, through which every stored list is read: one written before the
cache file its brain's pack is built from is refused;
[docs/dataset_artifact_dependencies.md](../../docs/dataset_artifact_dependencies.md), "Ground
truth changed in the bucket"). **Nor are the figures of the searches step by step drawn again
with those runs:** `plot_trial.py --progress` reads no stored list and would set the declared
rule's line by the present truth beside stars of the earlier one, so it stops at a run whose
choice or test is dated before the truth of a brain of that group was made again (the same
paragraph). The search brains and everything measured on them are unchanged.

Decisions of the user (2026-11-28 and 2026-11-29): the search and its evaluation use the caches
only and the capsule as the standard, as in `candidate/`; what a discovered pool would mean for
the evolution runs is left for later ([proofreader_evolve/TODO.md](../../proofreader_evolve/TODO.md),
section 9); a rule is judged by recall at the declared rule's number of candidates; split first;
AIDE as the first engine with Claude Opus 5.5; the roles of the brains below; and ShinkaEvolve as
a second engine, with migration between its two islands, then its first search with the choice
and the test. On 2026-11-30: the form of the task stays as it is, a ranked list cut at the declared
rule's number of candidates; the report a search is given after an evaluation says where the
errors it misses stand in its list (section "What a search is told after an evaluation"); a
third search, AIDE with that report, with its choice and its test; and then two ShinkaEvolve
searches of 100 programs with that report and identical settings, each with its choice and its
test, so that the spread between two runs of one setting is known. On 2026-12-01: the report
also says what each class of errors costs of the score and what a rule won and lost against the
rule it was made from (the same section; no split search had it before `split_trial06`); the chosen
rules' candidates are audited and their joins replayed on the four search brains only; and for
merge, leaving the labels aside, cuts beside the capsule's sites are judged by the capsule there,
and the merge score is made from what those cuts did, in `candidate/` as well; then a merge
search with its choice and its test, and a second one with the same settings while the first ran,
moved to a node of its own. On 2026-12-02, after those two: the merge score reads a list at four
lengths (split stays as it is; replaced on 2026-12-03, below), the rules that go to the choice
are those at which a search set a new best, the declared rule takes part in the choice, and
several runs can be chosen and tested as one set ("The task" and "Procedure"); then, by a second
plan of that day, what a merge search is told after an evaluation says at which of those lengths
each of its lines counts (the section named above); then three merge searches with all of these
and identical settings, as one set with its choice and its test (`merge_trial04` to
`merge_trial06`). On 2026-12-03: the found rules of
the set's two other members are tested as well, each once and beside the set's test, and the five
merge runs stand run by run on the test brain in one figure; then the two figures of a run for
each run of the set, the figures changed only where a sentence of theirs did not hold for it;
then, by a plan of that day, the merge score is the recall of all a rule returns less 0.05 for
every N candidates (the price until 2026-12-06, below), and what a merge search is told and the
choice follow it ("The task", "What a search is told after an evaluation", "Procedure"); then
two merge searches with that score on a node each, with "the complete process" and the figures
(`merge_trial07` and `merge_trial08`), and, while those ran, two more of the same setting with
80 programs (`merge_trial09` and `merge_trial10`), with their figures once they had ended. On
2026-12-04, by a plan of that day: the search brains cut at the nodes of the rule of
`merge_trial10` and judged by the capsule; and, at the user's word, three counts from an
evaluation of the results the user had asked for that day: where the sites lie that the
declared merge rule misses, how the four searches went, and what share of a graph N is (all
were in the section of those runs, which went with them on 2026-12-08). By a second plan of that day an exploration of the search brains
with AutoDiscovery, in front of a search, was built and tried with three experiments, and on
2026-12-05 made with 30 and audited ("An exploration before a search"); then, at the user's
word of that day, two merge searches of 40 programs with its findings in their task text, as
independent trials, each with its choice and its test, with the complete analysis and the
figures (`merge_trial11` and `merge_trial12`). On 2026-12-06, at the user's word: the two
figures of the merge searches of `merge_trial02` to `merge_trial06` step by step
(`merge_search_progress.png`, `merge_search_progress_2n.png`) were deleted as no longer needed,
with the code that drew the searches scored at four lengths; and the figure of the later merge
searches and the one of the split searches
got two panels for the brains that choose, by the mean of the four, which is since the one
layout of such a figure (the one with the test brain alone was removed from the script); and,
by a plan of that day, the price of the merge score is one value for all brains, 0.04 for every
1% of a brain's nodes in place of 0.05 for every N, with the task text, the report and the
records of a run following it ("The task"); then, at the user's word of that evening, two merge
searches of 40 programs with that price and the findings, run separately with the complete
workflow and the figures (`merge_trial13` and `merge_trial14`), and, while those ran, two more
as separate processes with the whole pipeline and 80 programs (`merge_trial15` and
`merge_trial16`; the four chains ended on 2026-12-06 and 12-07). On 2026-12-07, by a plan of
that day: the rule of `merge_trial16` taken apart on the search brains, what each of its parts
adds to the list or takes from it, with one place drawn for each part (the last subsection of
those runs' section). The same day, at the user's word: three merge searches of 40 programs
like those four and without the findings, run separately with the complete workflow and the
figures (`merge_trial17` to `merge_trial19`); the brains of each stage named in the picture of
the workflow; and, by a second plan of that day, the exploration with AutoDiscovery made for the
split errors, with 30 experiments, and audited, and the text of its findings agreed to by the
user ("An exploration before a search"). Then, at the user's word of that evening and night:
three merge searches of 80 programs without the findings and three with them, each run
separately with the complete workflow and the figures (`merge_trial20` to `merge_trial25`); and,
by a third plan of that day, made on 2026-12-08 after those runs: the split score takes the form
of the merge score, all a rule returns at a price for a share of a brain's nodes ("The task").
On 2026-12-08, at the user's word ("delet 2-12, delete all
artifacts, you can save some brief record in readme, but dont overcomplicate, also redraw the
summary figures of excluding them"): the eleven merge trials `merge_trial02` to `merge_trial12`,
named above with what was asked for them, deleted with all they wrote, a brief record kept
("Earlier merge trials, deleted"), and the figure of the merge searches of 40 programs drawn
again without them. The same day, at the user's word: four split searches of 40 programs with
ShinkaEvolve, the first by the new split score, two with the findings of the split exploration
and two without, each run separately with the complete workflow and the figures (`split_trial06`
to `split_trial09`, their section); and, for the runs after them, a chain's job with 20 cores
and 200 GB and the choice five solutions at a time ("Procedure"); and, in the figure of
the capsule's errors per brain, the capsule's omitted edges and its counts on every fragment of
a brain beside those on the cache graph ([../README.md](../README.md), "The capsule's errors
per brain"); and the three figures of the rule of `merge_trial16` part by part moved from
`figures/`, which keeps the figures of the trials, into a folder of their own,
`policy_illustration/`, for the figures that show what a found rule does, and the rule of
`merge_trial23` taken apart the same way ("The rule of `merge_trial23`, part by part").
On 2026-12-09, at the user's word: four more split searches, of 100 programs, two with the
findings and two without, each run separately with the complete workflow and the figures
(`split_trial10` to `split_trial13`, their section); the found split rules made one rule by the
pairs at least m of them return, with a large and a small m ("The pairs several split rules
return"); and three times the time a brain has outside a search ("Several solutions at a time");
and three merge searches of 200 programs with the findings, each run separately with the
complete workflow and the figures (`merge_trial26` to `merge_trial28`, ended on 2026-12-10;
their section), the engine's cost limit and the limit of a reply raised for them before they
started ("Engines"). On 2026-12-16 and 12-17, at the user's word: four merge searches by the
newer version of the capsule's metric package with the findings of that version's
exploration, two of 40 programs and, while those ran, two of 100, each run separately with
its choice and its test (`merge_trial29` to `merge_trial32`, their section).

## The task

**A rule.** One Python file that defines `propose(graph)`. `graph` holds plain arrays: `xyz`
(N x 3, um), `segment` (the segment id of a node), `fragment`, `degree` and `edges`. Split: the
rule returns pairs of node indices, each proposing the pair of segments its nodes lie on. Merge: it
returns node indices, each proposing a merge at that node. The candidates are returned in order of
priority.

**The same number of candidates (split until 2026-12-08; merge until 2026-12-03).** The evaluator
kept the first N candidates of a brain, each pair of segments (split) or node (merge) once, where
N is the number the declared rule produces on that brain. A rule was therefore compared with the
declared rule at equal cost, and its order was its ranking. Without a cut or a price recall has no
meaning: more candidates always reach more. A recall in this document is with N kept unless it
says otherwise. A rule is no longer cut: it decides how many candidates it returns and pays for
them (below).

**The score.** By the capsule, with the definitions of [candidate/](../README.md): a split is
reached when a kept candidate pairs two of the segments at its sides, a merge site when a kept
candidate is one of the nodes at which a cut removes its merge (since 2026-12-01: within 12 um of
path of a site that is a branch point, within 50 um along the unbranched path of any other;
section "What a cut beside a merge site does"). Recall is the share of a brain's errors
that are reached; a rule's score is the mean of the brains' scores, so that no brain decides
alone (the first five split trials were searched with the mean recall of the brains with N kept).
Precision is reported beside it and is not part of the score.

**The merge score: all a rule returns, at a price** (2026-12-03, a plan the user approved; the
price as it is since 2026-12-06, by another; `PRICE` in `rule_evaluator.py`). The user's aim for
a merge list: "a high recall rate, not just for first N (if first N is not meaningful), but for
all candidates we are selected, but meanwhile not throw all hte cnaidates to it (which will be
useless), so balance the prevision and recall but mainlyfcusing onthe recall". A brain's score
is the recall of all the distinct nodes a rule returns there, less 0.04 for every 1% of the
brain's nodes among them, `recall - 4 x (nodes returned) / (nodes of the brain's graph)`, and a
rule's score is the mean of the brains'. Nothing is cut and the order of a list is not scored.
The evaluator reads at most a quarter of a brain's nodes, which cost 1.0, as much as reaching
every site earns (`read_limit`). N has no part in the score; reports and figures still count a
list's length in N and read it there (the recall with the first N kept, "if the list ended
earlier", the reference lines of N candidates).

**One price for all brains** (the user, 2026-12-06: "i want to have the price set for a equal
and fiar value for all brain (i.e. not customized for each search, choise, and test brain)").
From 2026-12-03 to that day the price was 0.05 for every N nodes,
`recall - 0.05 x (nodes returned) / N`, and N is a number of each brain: 0.42% to 1.74% of a
graph's nodes (789202 and 794491; from the packs' `meta.json`), so that a list of
1.5% of a brain's nodes paid 0.043 on 794491 and 0.178 on 789202. A share of a graph's nodes is
the same thing on every brain: every node lies on a segment and can be a candidate, and the
nodes lie as far apart everywhere (an edge is 4.36 to 4.49 um long in the mean on the nine
brains, from `graph/xyz.npy` and `graph/edges.npy` of the packs), so 1% of the nodes is 1% of
the skeleton. A price for each candidate would not be the same thing: the graphs have 2.06 to
31.2 million nodes. 0.04 is the earlier price in this unit, rounded: N is 1.2265% of the nodes
in the mean of the four search brains, where 0.05 for every N is 0.0408 for every 1%. It is a
starting value as 0.05 was (the user then: "start with that"; N further nodes at random after
the declared rule's list reach 10 of the 62 sites it misses on the search brains, 0.039 of mean
recall in one draw). The value comes from the search brains alone; that the price by N weighs
unequally was seen in the chosen rules' results outside the search, the test brain among them
(those of `merge_trial07` to `merge_trial12`, deleted since), so the unit was set with those
results known.
The declared rule returns N nodes on a brain and pays 0.0169 to 0.0697 for them (0.0557, 0.0542,
0.0602 and 0.0261 on the search brains, 0.0249 on the test brain) where it paid 0.05:

| Mean of the group's brains: score (recall) | search brains | brains that choose | test brain |
|---|---|---|---|
| declared rule | 0.7676 (0.8166) | 0.7233 (0.7663) | 0.8166 (0.8415) |
| N nodes of the graph at random | 0.1236 (0.1726) | 0.0848 (0.1279) | |
| declared rule, at 0.05 for every N | 0.7666 | 0.7163 | 0.7915 |
| N nodes of the graph at random, at 0.05 for every N | 0.1226 | 0.0779 | |

Since 2026-12-15 the two columns outside the search read otherwise, 841260 having 100 traced
neurons and 794495 one merge site more: the declared rule 0.7261 (0.7691) on the brains that
choose and 0.8185 (0.8434) on the test brain, random nodes 0.0846 (0.1276). The kept runs were
chosen and tested against the rows above, which their tables repeat. The declared split rule
keeps its figures to the fourth digit, 0.7956 (0.8576) and 0.7798 (0.8460).

**The split score has the same form since 2026-12-08, at 0.02** (a plan the user approved on
2026-12-07, after their question "do you think we should revise the split error metric as well,
as what we have done for the merge error side"; made after the merge runs of that night). A
brain's split score is the recall of all the distinct pairs a rule returns there less 0.02 for
every 1% of the brain's nodes in pairs, `recall - 2 x (pairs returned) / (nodes of the brain's
graph)`: one pair for every 100 nodes costs 0.02. What reaches a split is unchanged. The reasons
are those of merge. The five searches had become searches for an order: on the search brains
their rules return 3.5 to 12.7 N, and of the recall a rule lacks with N kept 47% to 87% is
reached further down its list. N is another number on every brain, 1.44 pairs for every 100
nodes on 789202 to 4.31 on 794491 (from the packs' `meta.json`). And a fixed N does not show
whether a shorter or a longer list is better. The value
follows the merge price's derivation: N is 2.87 pairs for every 100 nodes in the mean of the
four search brains, where 0.05 for every N is 0.017, rounded to 0.02. It is a starting value;
the plan set 0.04 and 0.01 beside it (by the five rules' stored curves on the search brains
their lists would score highest ending at 0.96 to 1.13 N at 0.02, at 0.86 to 0.98 N at 0.04 and
at 1.29 to 1.57 N at 0.01; those rules were searched for the cut at N, where their curves bend).
The evaluator reads at most half of a brain's nodes as rows, which cost 1.0 (12.7 to 24.3 N on
the search brains). On the search brains, from stored lists and the declared rule's file run by
the evaluator (no searched rule was run; nothing outside the search brains was read):

| Mean of the four search brains | score | recall of what is counted |
|---|---|---|
| declared rule (N pairs; by brain 0.8147, 0.7711, 0.8483, 0.7156) | 0.7874 | 0.8448 |
| the N pairs with the shortest gap, without the limit of 2 partner segments | 0.7325 | 0.7899 |
| N of the same pairs at random | 0.4197 | 0.4771 |
| rules of `split_trial01` to `split_trial05`, their lists ended at N | 0.8712, 0.8749, 0.8718, 0.8828, 0.8781 | 0.9286, 0.9323, 0.9292, 0.9402, 0.9355 |

The last row is no result of this score: those rules were searched with N kept, their whole
lists as stored score 0.74, 0.33, 0.67, 0.72 and 0.73 by it (with recalls of 0.96 to 0.99; the
list of `split_trial02` on 802449 is as long as the rows now read), and a choice refuses them as
it refuses a merge run of an earlier score. The first split searches
with the score are `split_trial06` to `split_trial09` (2026-12-08, their section: lists of 1.4
to 1.6 N that score 0.865 to 0.867 on the search brains); the task text (`task_split.md`), the report and ShinkaEvolve's
figures say it in the words the plan fixed ("What a search is told after an evaluation").
`findings_split.md` names no cut and no score and stays as agreed; `explore_split.md` describes
the score of the exploration's day ("The same for split").

**Checked on 2026-12-08**, without a request to a model and on the four search brains alone.
The merge side is untouched: the declared merge rule's report by the evaluator is, line for
line, the one kept from the code before, the merge task texts of both engines
have their SHA-256 (ShinkaEvolve `5a586b5f...` without and `610982df...` with the findings, the
text `merge_trial13` to `merge_trial28` read), and the merge reference lines score 0.7676 and
0.1236. For split: the declared rule's file through the closed processes gives 0.787432 and the
four brains of the table; the task text in the repository is the draft the plan's wording was
tried in on 2026-12-07, and the text both engines are given was rendered and read through
(ShinkaEvolve 9,781 characters, 39,059 with `findings_split.md`; AIDE 14,255 and 43,533); the
five rules' stored lists were read by the evaluator's functions (the table's last row; no rule
run); `choose_and_test.against_declared` and `described` ran on the stored list of
`split_trial04`, the second with the whole list and with N kept, where it gives what that run's
summary holds; and the ShinkaEvolve self-test for split passed (the starting program alone:
0.787432). One fault was found and mended in `choose_and_test.described`: for a split list
scored whole it still cut the distances between a pair's nodes at N and stopped. What no check
without a search could reach, `choose_and_test.py` and `plot_trial.py` on a split run of this
score from end to end, was seen with `split_trial06` to `split_trial09` the same day: both ran
through, and the one thing to mend was the words of a split run's summary and figures, which
named the price as the merge score does ("for every 1% of a brain's nodes") and now say "for
every pair per 100 nodes of a brain" (the four summaries made again from their `summary.json`
and the nine figures drawn again, no rule run; the summaries of the eighteen other runs and
the figures of `merge_trial25` and `split_trial05` made by the mended code are the same bytes).

A run's `engine.json` and `summary.json` name the score of its search (for a price also what it
is for, the entry `per`, since 2026-12-06); the choice and the test refuse a run searched with
another score than the present one, and a run's summary speaks of the candidates its score
counts: the first N for the first five split runs, all a rule returns for the merge runs and
the eight split runs of 2026-12-08 and 12-09. Every merge
run kept, `merge_trial13` to `merge_trial32`, was searched with the price of nodes (their six
sections). The eleven searched with the earlier merge scores were deleted on 2026-12-08; their
record ("Earlier merge trials, deleted") has the six rules that were searched at 0.05 for every
N read by the price of nodes.

Since 2026-12-15 a run's `engine.json` also names the version of the capsule's metric package
that the truth of its packs is of (`metric`, the commit), read from the packs' `truth/meta.json`,
into which `build_packs.py` writes it. A run or a pack without the entry was made before that
day, when every pack was of the capsule's own `478aede`: the twenty-nine runs kept until
2026-12-16 are such (`split_trial01`, the first, has no `engine.json` and is read the same way;
`merge_trial29` to `merge_trial32` name `4d3b20a`), and so are seven
of the nine packs of `results/visible/` and `results/hidden/` (those of 841260 and 794495 were
built again on 2026-12-15 and name `478aede`). An exploration (`run_autodiscovery.py`)
records no version; the links of its `datalib/` name the packs of the four search brains it
read: those of `478aede` for the three kept of 2026-12-04 to 12-07, those of `4d3b20a` for
`merge_explore02` (2026-12-16).

**A merge search by the newer version `4d3b20a` is set up since 2026-12-15, and four have been
made** (`merge_trial29` to `merge_trial32`, 2026-12-16 and 12-17, their section; the set-up at
the user's "do 1,2, for 3: create a new .md file and let the code to read the new one,
but still keep the old one, do 4 and 5 (follow the original design)"). What the version changes
in the capsule's figures: [../README.md](../README.md), section 6. The exploration in front of
such a search was made and audited on 2026-12-16, and its section is agreed ("An exploration
before a search", "Merge by the newer metric version").

* **The switch.** `--metric old|new` of `run_search.py`, `run_autodiscovery.py`, `reference_lines.py`,
  `replay_cuts.py`, `build_packs.py`, since 2026-12-16 `combine_runs.py` and since 2026-12-17 `site_kinds.py` names the version; the choice, the test and the figures
  follow a run's `engine.json` (`capsule_version.use_of_runs`), and runs of two versions are no
  set, no figure, no comparison and no combination. **Since 2026-12-16 the option is `new` when
  it is absent** (the user's request; "The default of `--metric`" below). The version's files stand beside the
  others and replace none: the packs in `results/visible_4d3b20a/` and `results/hidden_4d3b20a/`,
  the reference lines in `results/references_4d3b20a_merge.csv` and `results/references_4d3b20a/`,
  the task text `task_merge_4d3b20a.md`, the frame of an exploration `explore_merge_4d3b20a.md`.
  One environment variable carries the choice to the evaluator (`CANDIDATE_METRIC`,
  `rule_evaluator.of_metric`), which is the only file of the repository a search can read.
  With `--metric old` every script reads what it read before the option existed (checked on
  2026-12-15: the four task texts are the bytes the code of `906a1af` makes; the self-tests of
  both engines; a figure of kept runs drawn again).
* **The truth.** All nine brains have a pack (the brains that choose and 794495 at the user's
  word; those of 841260 and 794495 as made again on 2026-12-15 on the bucket's present ground
  truth, 841260 with 100 neurons:
  [docs/dataset_artifact_dependencies.md](../../docs/dataset_artifact_dependencies.md)). Merge
  sites, and those the declared rule reaches: search brains 561 and 372 (262 and 200 by the
  capsule's own version; mean recall 0.7009 against 0.8166, score 0.6518 against 0.7676), brains
  that choose 2,173 and 1,789 (1,581 and 1,347; 0.6959 against 0.7691), 794495 128 and 89 (83
  and 70; 0.6953 against 0.8434). With the 13 neurons of 841260 the brains that choose had 868
  and 667 (493 and 404; 0.6958 against 0.7663). N and the price are as they were. The split side
  of every pack is the same by both versions.
* **What a merge site is** differs, and so does one paragraph of the task text: a fragment
  follows a neuron where it stays within 5 um of it over at least 50 um of path, a site is where
  such a fragment leaves the neuron for a stretch that gets more than 50 um away or where such a
  stretch comes back, at the last node on the neuron or a branch point within 40 um, and of the
  sites of a fragment within 20 um of each other that belong to different stretches one is kept
  (read from `MergeCountMetric` of the package at `4d3b20a`). The frame of an exploration
  differs in one count: the declared rule misses 189 sites, 157 of them on an unbranched path
  with no tip of another segment within 20 um (62 and 53).
* **Checked before any search reads it**, on the search brains: a second run of the capsule gave
  the same 561 sites at the same places and the same totals (on 802449 two sites under another
  neuron's name, as that brain's runs of the capsule's own version differ); and the reach
  distances hold for the version's sites ("What a cut beside a merge site does").
* **Kept as they were**: the price 0.04; the self merges the version also counts are no sites;
  a score by this truth does not compare with a score of the sixteen merge runs searched by
  the capsule's own version.
* **Left out**: reference lines of split by the version (a split search stops and asks for
  them unless it is given `--metric old`, the version of the thirteen split runs kept); the capsule on the joined graphs of 794495 and on 841260's graph
  joined without the 50 um condition (the other joined graphs of the brains that choose were run
  on 2026-12-16 for the figures of [`candidate/`](../README.md), section 6 there);
  the figure of runs searched by the new version by the candidates kept (`plot_trial.py
  --shares`); `rule_parts.py`, `site_places.py`, `position_audit.py` and
  `replay_joins.py`, which read the capsule's own version whatever a run was searched with
  (`site_kinds.py` was a fifth until 2026-12-17, when it got the option).
* **A findings file and a combination keep to one version** (2026-12-16, at the user's word).
  `findings_merge.md` is measured by the capsule's own version and `findings_merge_4d3b20a.md`
  by the new one ("An exploration before a search"). A findings file is named for its version
  as a task text is, and `run_search.py` stops at the file of another version than `--metric`
  names, before the run's folder is made. `combine_runs.py --metric old|new` takes the runs
  searched by that version and counts them against its packs and reference lines: a run of the
  other version is left out, and one named with `--trials` stops the script. The table and the
  figure of `--sites` by the new version carry its commit after the brain
  (`merge_sites_by_rule_794495_4d3b20a`), so those of the sixteen kept runs stay; a
  combination is named by its trial numbers, which no two runs share, and its tables name the
  version. Checked without a model request and on the search brains alone: the four pairings
  of a version and a findings file through the self-test (two refused, as is a split search
  with the merge file of the new version; two pass, with task texts of 35,126 characters and
  of the bytes `merge_trial28` read); for `combine_runs.py`, against a scratch results root
  with two kept runs and two copies of them made up as runs of the new version, the code
  before and after gives the same table, site table and figure for the capsule's own version,
  the made-up runs are counted against the 147 sites of 754610 into files of their own, and a
  run of either version named beside one of the other stops. No run searched by the new
  version existed then; the four made since were each chosen and tested and counted site by
  site on 794495 (their section), and no combination of them has been made.
* **The default of `--metric` is the newer version since 2026-12-16** (the user's request). In
  `candidate/capsule_version.py` the capsule's own version (`OWN`, `old`: the files without a
  commit in their names, a record that names no version) and the option's default (`DEFAULT`,
  `new`) are two names since that day; no file changed its name or its place, and the capsule
  itself still fixes `478aede`. The default is followed by the eleven scripts with the option
  (the seven of "The switch", `site_kinds.py` since 2026-12-17; in [`candidate/`](../README.md)
  steps 4 and 5 and the two figures) and by the third argument of `replay_cuts_brain.sh`. It
  is not followed by the scripts that read a run's `engine.json`; by the evaluator run by hand
  and the four scripts of "Left out", which read the capsule's own packs; by
  `prepare_test_brain.sh` and `candidate/run_brain.sh`, whose run without a version is a
  brain's own preparation. So `--metric old` is needed for everything of the twenty-nine runs
  kept until that day (a combination, the site figure of the sixteen merge runs, a cut replay at a run's
  nodes), for the kinds of the merge sites as measured on 2026-12-10, and for split, which
  has reference lines by the capsule's own version alone: a split search without it stops
  and says so, and `reference_lines.py --kind split` without it would count the split lines
  of `4d3b20a` on the brains that choose, a use of them that has not been made. Checked
  without a model request, the code before against the code after, on the search brains and
  stored tables: without the option a script gives what `--metric new` gave, and with
  `--metric old` what it gave without one, to the byte. That holds for the task texts and
  the records of the merge self-tests of both engines, with and without the findings file
  (9,391, 15,802 and 35,126 characters by the new version); the description of the
  exploration's self-test (6,837); both summaries of the cut replay; what
  `combine_runs.py --kind merge` prints (sixteen runs by `old`, none by `new`). The findings
  file of the other version is refused both ways, and a split self-test with `--metric old`
  passes with the task text `split_trial12` and `split_trial13` read. For `candidate/`, in a
  scratch tree of the four search brains, `merge_reach.csv` of 754613 and the 24 files of
  step 5 are the stored ones by both versions and the brains' summary rows equal in every
  cell; the four figures of that folder, the summary of `replay_joins.py` and the cost
  figure drawn again are the same bytes.

**From 2026-12-02 to 2026-12-03 the merge score read the list at four lengths** (a plan the user
approved on 2026-12-02; `merge_trial04` to `merge_trial06` were searched with it, their
`engine.json` holding the four as `score_shares`; the two runs before were scored with N kept,
like split). A brain's score was the mean of its recalls with the first 0.25 N, 0.5 N, N and 2 N
candidates kept, and a rule's score the mean of the brains' (the declared rule 0.6320 on the
search brains and 0.6033 on the brains that choose). It was replaced because it pays for the
order of a list at lengths a rule does not choose, which the aim above does not ask for. Two
things followed from its form. The declared rule's list ends at N, so its recall with 2 N kept
is its recall with N kept, and a searched rule could earn a quarter of a site between N and 2 N
where the declared rule could not: the rule of `merge_trial02` was below the declared rule on
the brains that choose with N kept and above it by that score, which is why the choice asks for
both ("Procedure"). And the order of a list counted, so the declared rule's score was that of
the list its rule file returns, branch points first and then the nodes at a tip (the reference
line `declared`, `reference_lines.line_score`); a pack's `truth/declared_merge.npy` holds the
same candidates in another order, which would have scored 0.5726 on the search brains. The
present score does not read the order; a line's score is still read from its stored list.

**The roles of the brains** (the user, 2026-11-29).

| Role | Brains | Who sees them |
|---|---|---|
| search | 754610, 754612, 754613, 802449 (the TRAIN brains of the evolution runs) | the search engine and the programs it writes: graphs, the capsule's errors, scores |
| choice | 789202, 794491, 794493, 841260 (the validation brains) | the evaluator only, after the search: a few rules of the search are run on them and one is chosen, if it is better than the declared rule there |
| test | 794495 | the evaluator only, once per run or set of runs, for the chosen rule (since 2026-12-03 also once for a member of a set whose rule is another run's: `--test-member`, "Procedure") |

How many errors the capsule counts on each brain, which is what a rule is scored against there,
how many traced neurons it judged the brain against and the share of their edges that no
fragment covers; the lighter bars are the same counts on every fragment of a brain, which no
search is scored on ([../README.md](../README.md), "The capsule's errors per brain";
`../plot_capsule_errors.py`, from the
brains' truth tables; training, validation and test in the figure are the roles search, choice
and test):

![Traced neurons, the capsule's merge sites and splits and its share of omitted edges on each of the nine brains, on the cache graph and on every fragment, by the brain's role](../figures/capsule_errors.png)

**Reference lines**, run through the same evaluator (`reference_lines.py`): the declared rule
written as a rule file, which must return exactly the stored candidates on every brain; for split,
the same family without its limit of two partner segments in order of the gap, and the same pairs
in random order; for merge, nodes at random. A line is N candidates: its score is that of the
first N of its list (`at_n` in the evaluator), where a searched rule is scored by all it
returns; the declared rule returns exactly N.

## What keeps the numbers honest

* **A rule never sees what it is scored against.** The evaluator runs a rule's source in a process
  per brain that loads the graph, closes itself in with the repository's sandbox (no file, no
  network, no child process; `proofreader_evolve/harness/model_sandbox.py`) and only then executes
  the source. The truth tables are read by the calling process afterwards. What that process keeps
  between the evaluations of a search, the errors each rule reached on the search brains
  (`reached/` in the run's folder, for the report), lies where a closed process cannot read.
* **The search engine cannot open the other brains.** Before its first step `run_search.py` closes
  the whole process in with the same Landlock boundary: readable are the Python environment, the
  folder of the search brains, the evaluator and the sandbox module; writable is the run's folder.
  No program can be executed inside it, so an engine and what it starts are forks of one process.
* **Nor can an exploration.** `run_autodiscovery.py` closes itself in with the same boundary
  before AutoDiscovery starts: readable are its environment and the folder of the search brains,
  writable is its run's folder. One thing more is allowed there, because AutoDiscovery runs
  analysis code in a new interpreter: the environment's own Python may be started, and it starts
  inside the boundary. What an exploration finds is measured again by our own code before a
  search is told of it ("An exploration before a search").
* **No score of the engine is reported.** AIDE records for each solution a number that a model
  read from the solution's output; ShinkaEvolve records the number our evaluator gave it.
  Whichever engine made the run, `choose_and_test.py` scores the solutions again from their code,
  chooses on the brains kept for that, and tests the chosen rule once (since 2026-12-02 only a
  rule that is better than the declared rule on those brains).
* **The evaluator counts as `candidate/` does.** `build_packs.py` scores the stored candidates of
  the declared rules with the evaluator's functions and stops unless all five counts of both kinds
  equal `candidate/results/summary.csv` on every brain (for a pack of another version of the
  capsule's metric package, that version's `summary_<commit>.csv`).
* **A rule is chosen and tested against the truth it was searched on.** A pack and a run record
  the version of the capsule's metric package (since 2026-12-15, "The task"), and
  `choose_and_test.py` stops before anything is evaluated or logged when a run's packs were of
  another version than the packs of the brains it would be chosen or tested on.

## Files

| Path | Content | In Git |
|---|---|---|
| `build_packs.py` | a brain's fragment graph as arrays and its truth tables, from the cache and the brain's folder of `candidate/results/` (panda); with `--merge-truth` only the merge truth of an existing pack is made again, without the cache; `--metric` (2026-12-15) names the version of the capsule's metric package whose runs the truth is read from, which the pack's `truth/meta.json` records, and a pack of another version than the capsule's own goes to a folder of its own | yes |
| `rule_evaluator.py` | runs a rule on brains in closed processes, scores it and writes the report a search is given; also the last call of a solution AIDE writes, the place in a rule's list at which each error is first reached, and, inside a search, the errors each rule reached, kept to set a rule beside the rule it was made from; since 2026-12-15 `stored_list`, through which every script here reads a list of candidates stored earlier and which stops at one written before the cache file its brain's pack is built from | yes |
| `rules/declared_split.py`, `rules/declared_merge.py`, `rules/random_merge.py` | the declared rules and chance as rule files; the declared ones are the working example of the task text | yes |
| `reference_lines.py` | the reference lines of a kind on the search brains and the brains that choose; keeps each line's candidates in the line's order; `line_score` reads a line's score from them without running a rule; `--metric` scores the lines against the packs of another version of the capsule's metric package, into a table and a folder of that version (2026-12-15) | yes |
| `task_split.md`, `task_merge.md` | the task text of the search, with places for the numbers of the search brains; the parts that speak to one engine's way of working stand between `[[only <engine>]]` and `[[end]]` | yes |
| `task_merge_4d3b20a.md` | the merge task text of a search on the packs of the metric package at `4d3b20a` (`run_search.py --metric new`): `task_merge.md` with the paragraph that says what a merge site is written for that version's merge search (2026-12-15, "The task"; no search has read it) | yes |
| `run_search.py` | the search: the task text, the boundary and an engine inside it (`--engine aide` or `shinka`); `--findings <file>` puts the file's text into the task text as a section before "Limits" (2026-12-04, "An exploration before a search"), and stops at the findings file of another version of the metric package than the search reads (2026-12-16); the run's `engine.json` names the version of the capsule's metric package its packs' truth is of, and `--metric` chooses that version: its packs, its reference lines and, for merge, its task text (2026-12-15) | yes |
| `run_autodiscovery.py`, `explore_merge.md`, `explore_split.md` | AutoDiscovery on the four search brains inside the boundary of a search, and the description it is given of them, which stands around four sections of the merge task text or five of the split one (2026-12-04 and, for split, 2026-12-07, "An exploration before a search"; its own environment); with `--metric new` the packs and the task text's sections are those of `4d3b20a` and the frame is `explore_merge_4d3b20a.md`, `explore_merge.md` with its one count of missed sites made again on those packs (2026-12-15; the exploration `merge_explore02` read it on 2026-12-16) | yes |
| `findings_merge.md` | the section `--findings` adds to the task text of a merge search: the 36 families of nodes the exploration `merge_explore01` tested, in the order of its experiments, each setting with our own measurement of it on the search brains and no verdict (2026-12-05; the user agreed to its text that day; `merge_trial13` to `merge_trial16` and `merge_trial23` to `merge_trial28` read it, as did the deleted `merge_trial11` and `merge_trial12`) | yes |
| `findings_merge_4d3b20a.md` | the same for a merge search by the newer metric version (`--metric new`), from the exploration `merge_explore02`: 52 families of nodes, each setting with our own measurement of it by that version's truth, a family's nodes as a percentage of the brain's nodes (2026-12-16; the user agreed to its text that day; no search has read it) | yes |
| `findings_split.md` | the same for a split search, from the exploration `split_explore01`: 44 families of pairs (2026-12-07; the user agreed to its text that day; `split_trial06`, `07`, `10` and `11` read it) | yes |
| `engine_aide.py`, `engine_shinka.py` | one module per engine with the same functions: its configuration, its self-test, the search, and the reading of a run's solutions for `choose_and_test.py` | yes |
| `shinka_evaluate.py` | the evaluation ShinkaEvolve has made of a program: its source goes to `rule_evaluator`, with the code it was changed from (`original.py`), and the score, a few figures of the evaluation and the report come back in the two files the engine reads | yes |
| `choose_and_test.py` | for a run, or several runs as one set: the solutions scored again, the choice with the declared rule taking part (the solutions of a stage several at a time, `--jobs`), the test (`--test`; `--test-member` for one further member of a set, beside the set's test); what the chosen rule and the declared rule each leave without a candidate; the recall of every line with fewer or more candidates than the declared rule's number; a run searched with another score than the present one is refused; the packs and the reference lines read are those of the version of the capsule's metric package the runs were searched with, and runs of two versions are no set (2026-12-15) | yes |
| `plot_trial.py` | the figures of a run of either kind, from its `summary.json`, `budget_curve.csv` and the chosen rule's stored output (panda; no rule is run): recall and precision per brain and role in three bars, the declared rule, the chosen rule with as many candidates and the chosen rule with all it generates, each with the number of candidates it stands for; and recall by the number of candidates kept. With `--progress`, the searches of several runs of one kind and one score step by step in one figure (the recall with N kept, or all a rule returns at a price; searches scored at four lengths are not drawn since 2026-12-06), read from each engine's own record of its search, so a run needs no choice or test for it; beside the searches stand the chosen rules on the brains outside the search, in two panels for the brains that choose (the mean of their recalls) and two for the test brain, and `--tested` names more runs for those four panels alone, whatever their score; a run searched with `--findings` is named so in its legend. `load_run`, `comparison_figure`, `budget_figure`, `whole_output`, `search_record` and `progress_figure` can be called from other code. For a run searched with a merge score since 2026-12-03 the summary counts all its rule returns, the first N of the list are counted here from the stored output, and the words of the figures follow (`price_of`, and `price_for` for what the price is for; the searches at the price of nodes have a figure of their own, `figures/merge_search_progress_nodes.png`, in which the order of the colours starts again: the merge kind has more runs than there are colours, and a run of the other order that `--tested` puts into a figure has a grey star there; `--out` names another file for a further figure of one score, as for the eight searches of 80 programs and the three of 200). A split run of the score of 2026-12-08 is drawn the same way, its price named for every pair per 100 nodes of a brain, and the eight such searches stand in `figures/split_search_progress_nodes.png`; `--cost` draws `figures_summary/search_cost.png`, and `--shares` with runs of one kind `figures_summary/<kind>_recall_by_share.png`. The packs and reference lines read are those of the version of the capsule's metric package the named runs were searched with; runs of two versions are not drawn together, and for runs of another version than the capsule's own `--progress` needs `--out` and `--shares` is not drawn (2026-12-15). Since that day `--progress` also stops at a run whose choice or test is dated before the truth of a brain of that group was made again (`of_present_truth`; all the runs kept, at 841260) | yes |
| `compare_runs.py` | two runs side by side, counted from the stored outputs of their chosen rules (panda; no rule is run): recall per brain and group with an interval of the difference between the runs, what each rule never generates and what it places after the cut, and what the two kept lists share; prints Markdown. Not made yet for a run searched by all a rule returns (merge since 2026-12-03, split since 2026-12-08; it says so and stops); two runs searched on packs of different versions of the capsule's metric package are refused (2026-12-15) | yes |
| `combine_runs.py` | several runs of one kind made one rule: the candidates at least m of their chosen rules return (a pair of segments for split, a node for merge), counted for every m from the rules' stored candidates on the search brains (the engines' environment; no rule is run), with m the one that scores highest there or the one `--least` gives (a smaller m returns more and reaches more); every run of the kind that found a rule by the present score on packs of one version of the metric package takes part, the capsule's own or the one `--metric` names, or those of `--trials` (runs of two versions are never counted together, their errors being other errors: a run of the other version is left out, and one named with `--trials` stops the script; 2026-12-15, the option 2026-12-16). A combination that scores above each of its rules, or whose m was given, is written as a rule file with its table (`results/combined/`); `--verify` runs that file on the search brains, `--choice` counts the combination on the brains that choose, once, and logs it, `--test` does the same on the test brain after it, and `--plot` draws `figures_combined/<kind>_<trial numbers>.png` from those counts, a row for every m counted; `--sites <brain> [<brain> ...]` makes no combination: for every merge site of a brain it counts which chosen rules reach it (on a brain that chooses and on the test brain a use of it, logged, once for a set of runs) and draws `figures_combined/<kind>_sites_by_rule_<brain>.png`, a panel a brain ("The pairs several split rules return"); by the newer version the table and the figure are `..._<brain>_4d3b20a` | yes |
| `position_audit.py` | where the two nodes of a split candidate lie, for the declared rule and the chosen rules, from their stored candidates on the search brains (panda; no rule is run) | yes |
| `replay_joins.py`, `replay_brain.sh` | kept candidates joined on the cache graph of a search brain and judged by the capsule, with what two readings of ground truth say of them; `replay_joins.py --summarize` writes the tables (panda, and the capsule's environment for its runs; no rule is run) | yes |
| `replay_cuts.py`, `replay_cuts_brain.sh` | the cache graph of a search brain cut at the declared merge candidate nearest to each capsule merge site and judged by the capsule: does a cut beside a site remove the merge; `replay_cuts.py --summarize` writes the tables (panda, and the capsule's environment for its runs; no rule is run). With `--run <run>` (the shell script's second argument) the cuts are made at nodes of that run's chosen merge rule, from its stored list, at every site the list reaches; `--metric` (the shell script's third argument) names the version of the capsule's metric package whose sites are taken and which judges the cuts: `new` when absent since 2026-12-16, in `results/replay_cuts_4d3b20a/`, or `old`, the capsule's own, in `results/replay_cuts/` | yes |
| `rule_parts.py` | a found merge rule taken apart, on the four search brains (`--run <run>`; it does not find the parts, it reads them from the run's file of `rule_parts_runs/`): `--measure` runs the rule once more with a copy of its `propose()` that returns the nodes of every part and scores the list after each part; `--plot` draws the figure of the parts and, one place per part, the image, the skeleton and the ground truth (panda; the cache of each brain a place is drawn on, the image from S3) | yes |
| `rule_parts_runs/<run>.py` | the parts of one rule, written by hand from its `propose()` and bound to that text by its SHA-256: their names and words, the copy of `propose()` that keeps the nodes of every part, the lists after each part, and the layout of the figures. Two rules have one: those of `merge_trial16` and `merge_trial23` | yes |
| `site_places.py` | the merge sites of a brain that few of the chosen rules reach, or some that all of them reach, a column each in the three panels of the places of `rule_parts.py` (the image with the skeleton, the skeleton, the ground truth; here all three in one box around the site, 150 um across unless `--field` gives other widths, a figure for each width in one run, a width other than 150 in the figure's name), with the nodes the rules return there and, unlike those figures, every fragment in view in a colour (the site's own dark blue, the others in four colours that stay apart, two fragments of one colour kept apart): `--sites <brain>` takes the sites at most `--most` rules reach (1 unless given) from the table of `combine_runs.py --sites`, or with `--every N` N of the sites every rule reaches, drawn at random (`--seed`, 0 unless given), and the nodes from the candidates the rules left on the brain; nothing is counted and no rule is run (panda; the brain's cache, the image from S3, a box wider than the 256 um of one read in eight reads); when `site_kinds.py` has measured the brain, a column's header also names the site's kind. A search brain or the test brain; on the test brain a look at it, made at the user's word only, a line of the log of hidden use for every run of the script | yes |
| `site_kinds.py` | what the fragment does at every merge site of a brain, measured against the whole tracing of the site's neuron by the capsule's thresholds (the capsule measures against the tracing's nodes with the fragment's label): six kinds, from "stays within 10 um" to "leaves at the site"; `--metric` names the version of the metric package whose packs, record of the sites and merge rule are used (since 2026-12-17; `new` when absent: within 5 um, a part that gets over 50 um away; `old`, the capsule's own and that of the figure of 2026-12-10: within 10 um, a part with a tip over 100 um away), and a kind by one version is not the kind by the other; `--brains` writes `results/combined/merge_site_kinds_<brain>.csv` (by the newer version `..._<brain>_4d3b20a.csv`) from the pack, the cache's tracings and the capsule's record of the sites (panda; no candidates of a search's rule, no rule run; a table that is there is kept; a brain that chooses or the test brain only at the user's word, `--note`, a line of the log of hidden use), `--plot` draws `figures_combined/merge_site_kinds.png` (`merge_site_kinds_4d3b20a.png`) from the tables and prints each group's table ("The pairs several split rules return") | yes |
| `prepare_test_brain.sh` | the test brain through steps 1 to 4 of `candidate/`, written under this folder; with a second argument that names another version of the capsule's metric package (`new`), the capsule of that version on the graph that is there, its merge reach and its pack alone (a measurement on the test brain: at the user's word, with a line of the log of hidden use) | yes |
| `figures/<run>.png`, `figures/<run>_budget.png`, `figures/split_search_progress.png`, `figures/split_search_progress_nodes.png`, `figures/merge_search_progress_nodes.png`, `figures/merge_search_progress_nodes_80.png`, `figures/merge_search_progress_nodes_200.png`, `figures/merge_search_progress_nodes_4d3b20a.png` | the figures of `plot_trial.py`, shown in the results; the last six, the searches of a kind step by step, are set as a paper's figure, each with the chosen rules on the brains that choose and on the test brain: the five split searches with N kept; the eight split searches by the present score (`split_trial06` to `split_trial13`); the merge searches `merge_trial13` to `merge_trial19` (drawn again on 2026-12-08 without the stars of the deleted runs); the eight merge searches of 80 programs (`merge_trial15`, `16` and `20` to `25`); the three of 200 programs (`merge_trial26` to `merge_trial28`); and the four merge searches by the newer metric version (`merge_trial29` to `merge_trial32`, two of 40 programs and two of 100; no figures of their own, `figures/<run>.png`, are drawn for these four) | yes |
| `policy_illustration/<run>_parts.png`, `policy_illustration/<run>_parts_removed.png`, `policy_illustration/<run>_parts_added.png` | the figures of `rule_parts.py`, in the folder of the figures that show what a found rule does (since 2026-12-08, at the user's word; the figures of the trials stay in `figures/`): what each part of a rule does to the list, and one place per part, for `merge_trial16` and `merge_trial23` ("The rule of `merge_trial16`, part by part" and the subsection of that name for `merge_trial23`) | yes |
| `figures_combined/<kind>_<trial numbers>.png` | the combinations of `combine_runs.py` outside the search (`--plot`, from their stored counts and the declared rule's N in the brains' packs; no graph is read and nothing is counted): the declared rule, each run's rule and every combination of those runs that has both counts (a row for each m, with where the m is from, read from the combination's table of the search brains: the m of the highest score there, or another given by hand) on the brains that choose and on the test brain, by recall, by the number of candidates returned (a row's brains together) and by the score; the title of each of the two gives the number of errors of the kind the capsule counts on its brains, from the packs too; `split_06_07_08_09_10_11_13.png` and `merge_13_16_23_24_26_27_28.png` are shown in "The pairs several split rules return" | yes |
| `figures_combined/merge_sites_by_rule_794495.png` | of the 82 merge sites of 794495, the share that none, one, ... all of the sixteen merge rules reach, a bar for each number of rules (`combine_runs.py --kind merge --sites 794495 --metric old`, from `results/combined/merge_sites_by_rule_794495.csv`; the sites are counted again only when the merge runs of that version that take part are no longer those of the table: step 12 of the Procedure, after every further merge run's test); shown in the same section | yes |
| `figures_combined/merge_sites_by_rule_789202_794491_794493_841260.png` | the same for the four brains that choose, a panel a brain (`combine_runs.py --kind merge --sites 789202 794491 794493 841260 --metric old`, from their four tables in `results/combined/`; counted once, on 2026-12-10 at the user's word, and not part of step 12); shown in the same section | yes |
| `figures_combined/merge_sites_by_rule_794495_places.png`, `figures_combined/merge_sites_by_rule_794495_places_300um.png` | the four of those sites that none or one of the sixteen rules reaches, a column each, its three panels one box around the site, 150 um across in the first figure and 300 um in the second: the image with the skeleton, the skeleton, a colour a fragment, with the nodes the rules return there, and the ground truth, each site's kind (`site_kinds.py`) in its column's header (`site_places.py --sites 794495 --field 150 300`, 2026-12-10 and, for the kinds, the one field and the second width, 2026-12-11, at the user's word; not part of step 12: drawn again only when the user asks, each run a look at the test brain); shown in the same section | yes |
| `figures_combined/merge_sites_by_rule_794495_places_every_rule.png`, `figures_combined/merge_sites_by_rule_794495_places_every_rule_300um.png` | the same for four of the 68 sites that all sixteen rules reach, drawn at random with seed 0 (sites 18, 40, 52 and 67; `site_places.py --sites 794495 --every 4 --field 150 300`, once, 2026-12-11, at the user's word; not part of step 12); shown in the same section | yes |
| `figures_combined/merge_site_kinds.png` | the merge sites of the search brains, of the brains that choose and of the test brain by what the site's fragment does against the neuron's whole tracing, a bar a group: the share of a group's sites of each kind, the share of a kind's sites the declared rule misses, and the share of the cable the capsule counts as added, by the capsule's own metric version (`site_kinds.py --plot`, which is `--plot --metric old` since 2026-12-17, from that version's nine tables in `results/combined/`; the brains outside the search were measured once, in the night of 2026-12-10 at the user's word, and are measured again only at their word; the tables of 841260 and 794495 are of the ground truth those brains had then, so the command stops at them since 2026-12-15 and the figure is the record); shown in the same section | yes |
| `figures_combined/merge_site_kinds_4d3b20a.png` | the same figure by the newer metric version, its sites and its merge rule (`site_kinds.py --plot`, from that version's nine tables; the brains outside the search measured once, on 2026-12-17 at the user's word); shown in the same section | yes |
| `figures_combined/merge_sites_by_rule_794495_4d3b20a.png` | of the 128 merge sites of 794495 by the newer metric version, the share that none, one, ... all of the four merge rules searched by that version reach (`merge_trial29` to `merge_trial32`; `combine_runs.py --kind merge --sites 794495`, from `results/combined/merge_sites_by_rule_794495_4d3b20a.csv`; step 12 of the Procedure for the runs of that version); shown in the same section | yes |
| `figures_summary/search_cost.png` | what the searches cost by their rounds, a panel for split and one for merge (`plot_trial.py --cost`, from the runs' records; no brain read): a dot a run, at the programs its search wrote and at what its requests cost in USD by the engine's accounting (the last total of ShinkaEvolve's `evolution_run.log`); runs of one length share a place on the axis, and two lengths too near for both labels under their marks have them to either side (the 180 programs of `merge_trial27`, which its cost limit ended, and 200). The twenty-seven ShinkaEvolve runs kept until 2026-12-16 are drawn (the four merge runs made since are not in the figure); the two AIDE runs, `split_trial01` and `split_trial03`, record no cost and are left out. The three figures of this folder are set as a run's own two figures are (since 2026-12-10, at the user's word; until then as the figures of the searches): a title with grey lines under it, panels of the width of a budget figure's without a frame, the legend in a row, the declared rule grey, and where the numbers are from at the foot | yes |
| `figures_summary/split_recall_by_share.png` | the chosen rules of `split_trial06` to `split_trial13` with 0.1 N, 0.2 N, ... of their lists kept, each list in its own order and each line to where its list has ended (`plot_trial.py --shares` and those runs, from the runs' `budget_curve.csv`; no rule run): the mean recall of the brains that choose and the recall on the test brain, a line a run in its colour of `figures/split_search_progress_nodes.png` with a dot at its end, the declared rule grey and thicker, as in a run's budget figure, drawn over them, to N, and a dashed line at the highest recall of the panel, of any run at any length. These searches were scored by all a rule returns, not by the order of its list | yes |
| `figures_summary/merge_recall_by_share.png` | the same for the sixteen merge runs `merge_trial13` to `merge_trial28` (`--shares` and those runs). The stored curves end at 2 N: of a longer list the end alone is drawn beyond, with the recall of all the rule returns, joined to the point at 2 N by a dotted line. The runs are more than the eleven colours: `merge_trial24` to `merge_trial28` take the first five again with a broken line | yes |
| `../figures/search_workflow.png` | the workflow of this folder as a picture: the search, the optional exploration before it (dashed, added 2026-12-05), the choice, the test and the two scores (2026-12-03; the merge score's line as it is since 2026-12-06 and the split score's since 2026-12-08; under each stage's name the brains it uses, since 2026-12-07; drawn by hand as an SVG that is not kept in the repository) | yes |
| `../figures/combine_runs.png` | what `combine_runs.py` does, as a picture in the same style (2026-12-08, the test brain's count added 2026-12-09; drawn for four searches and the m of the score, no result in it): the rules of K searches, the count on the search brains of how many rules return each candidate, the candidates at least m rules return as one rule file, and the one count on the brains that choose and on the test brain; shown in "The pairs several split rules return" (drawn by hand as an SVG that is not kept in the repository) | yes |
| `results/visible/<brain>/`, `results/hidden/<brain>/` | `graph/*.npy` and `truth/` (the capsule's merge sites and splits, the nodes that reach each merge site, the evaluated segments, the declared candidates, `meta.json`, which names the commit of the capsule's metric package the truth is of when the pack was made since 2026-12-15); the packs of another version than the capsule's own lie in `results/visible_<commit>/` and `results/hidden_<commit>/`: those of `4d3b20a` for all nine brains since 2026-12-15 | no (`results/` is ignored) |
| `results/references_<kind>.csv` | the reference lines, one row per line and brain; by the packs of another version `results/references_<commit>_<kind>.csv`, with the lines' candidates in `results/references_<commit>/` (merge at `4d3b20a`, 2026-12-15; no split lines of that version) | no |
| `results/references/<kind>/<line>/<brain>/` | each reference line's candidates in the order its file returns them (`candidates.npy`); read by `choose_and_test.py` for the recall at other numbers of candidates and, since 2026-12-02, for the declared rule's score in the choice, and by `run_search.py` for the scores of the task text, so they are kept (1.1 GB). The merge line of random nodes holds the first 20 N rows of what its file returns, the evaluator's limit until 2026-12-06; made again it would hold a quarter of a brain's nodes, and the summaries of the kept runs, which count that line's whole list, could no longer be made again as they are: the merge lines are made again only when the packs are ([docs/dataset_artifact_dependencies.md](../../docs/dataset_artifact_dependencies.md)) | no |
| `results/runs/<run>/` | `task.md` (the task text as the search read it), `engine.json` (engine, model, start and, from 2026-12-02 on, the score of its search: the shares of N it is made at as `score_shares`, or for merge from 2026-12-03 its price as `score`: of N candidates, or from 2026-12-06, with the entry `per`, of 1% of a brain's nodes, as for split from 2026-12-08; from 2026-12-15 on also `metric`, the commit of the capsule's metric package its packs' truth is of), `done.json`; `reached/` (the errors each rule of the search reached on the search brains, for the reports of the rules after it; runs from 2026-12-01 on); of an AIDE run `logs/` (journal, tree), `workspaces/` and `aide.log` (every request and reply); of a ShinkaEvolve run `shinka/` (`initial.py`, the starting program; `results/gen_<n>/` with each program, its evaluation and the model's replies; `results/programs.sqlite`, the engine's database; `results/evolution_run.log`); from `choose_and_test.py` `chosen_rule.py`, `summary.json`, `summary.md`, `budget_curve.csv` (recall by the share of the declared rule's number of candidates, per group and line) and the chosen rule's candidates (`rescored/step_<n>/`, `choice/step_<n>/`, `test/chosen/`, with the reference lines on the test brain beside them in `test/`); `rule_in_words.txt`, the rule in a sentence for the figure, written by whoever read the code; `against_<run>.md`, the output of `compare_runs.py` with an earlier run, where it was kept | no |
| `results/runs/<run>.log`, `<run>.choose.log`, `<run>.test.log` | the console logs: the search (AIDE: one line per step, counted from 1, while its journal and `choose_and_test.py` count from 0; ShinkaEvolve: the engine's own log, then one line per program with the steps of its record), the choice, the test; the choice and the test of a set under a name of the set, the test of a member beside its set as `<run>.test_member.log` (no set is kept) | no |
| `results/test_source/794495/` | the test brain's candidates and capsule run (made again on 2026-12-15 on the bucket's present tracings, by both versions of the metric package); since that day also `raw_swcs/`, the capsule on its raw fragment SWCs, for `../plot_capsule_errors.py` (inside it since 2026-12-16 `capsule_4d3b20a/`, the same by the newer version, for that script's `--metric new`) | no |
| `results/position/` | `sides/<brain>/` (the capsule on a search brain's unedited graph once more, with `split_sides.csv`), `audit.csv.gz` and `audit.md` | no |
| `results/replay/` | per line and search brain `labels.json` and, per joined graph, its joins and the capsule's results; `summary.csv` and `summary.md`. The declared rule's `joined` and `joined_s50` are those of `candidate/results/` | no |
| `results/replay_cuts/` | per search brain `sites.csv` (every capsule merge site with the cut made for it) and, per cut graph, its record and the capsule's results; `summary.csv` and `summary.md`; under `<run>/` the same for the cuts at the nodes of a run's rule (none is kept: those of `merge_trial10` went with the run on 2026-12-08); `results/replay_cuts_4d3b20a/` holds the same cuts at that version's sites, judged by it (2026-12-15) | no |
| `results/rule_parts/<run>/` | of `rule_parts.py`: `parts.csv` (per search brain and for the four together, the list after each part and what the part changed), `<brain>.npz` (the list after each part and the sites it reaches), `examples.csv` (the places drawn) and `work/` (the copy's output; safe to delete) | no |
| `results/work/` | working folders of the evaluator's command line (`rule_evaluator.py --rule ...`) and of `combine_runs.py --verify` (`<name>_<kind>_verify`, removed when the check passes); made by a call, safe to delete | no |
| `results/combined/` | what `combine_runs.py` writes: `<kind>_<trial numbers>_m<m>.py`, the rule file of a combination, with its table on the search brains (`.search.json`) and, once counted there, on the brains that choose (`.choice.json`) and on the test brain (`.test.json`). It holds the two combinations of seven split rules of 2026-12-09 (`split_06_07_08_09_10_11_13_m4` and `..._m2`; the three made before were deleted that day) and one of seven merge rules of 2026-12-10 (`merge_13_16_23_24_26_27_28_m2`), and beside them `merge_sites_by_rule_794495.csv`, the table of the count of 794495's merge sites rule by rule that `--sites` writes (a row a site, a column a rule; the one of 2026-12-10 is of the scratch script the option was made from and has two columns more), and the four tables of the brains that choose of the same day (`merge_sites_by_rule_<brain>.csv`; a table by the newer metric version is `..._<brain>_4d3b20a.csv`: that of 794495, for `merge_trial29` to `merge_trial32`); and the tables of `site_kinds.py`, nine by each metric version (`merge_site_kinds_<brain>.csv` and `merge_site_kinds_<brain>_4d3b20a.csv`, a row a merge site with its kind and what it was measured by) | no |
| `results/autodiscovery/<run>/` | a run of `run_autodiscovery.py`: `datalib/` (the description as `README.md` and a link to each search brain), `out/` (AutoDiscovery's records), `work/`, `tmp/`, `home/`, and for `merge_explore01` `audit/` (our measurement of its families: `audit.md`, the listing `audit_listing.md` from which `findings_merge.md` is made, a ranking of our own `audit_rank.md`, `audit_by_brain.csv` and the code that makes and checks them), for `split_explore01` `audit/` likewise (`audit.md`, `audit_by_brain.csv`, `make_findings.py`, which writes and checks `findings_split.md`, and the code beside them), for `merge_explore02` `audit/` too (`audit.md`, `measure_families.py` with its tables in `measured/`, and `make_findings.py`, which fills `findings_template.md` with their figures as `findings_merge_4d3b20a.md` and checks it); `selftest/` is made by its self-test and safe to delete | no |
| `results/logs/` | the console logs of `build_packs.py` per brain, of `reference_lines.py` and of `prepare_test_brain.sh`; of the audit and the replays (steps 7 to 9); of the merge runs kept and of the split runs from `split_trial06` on, the chains that ran a search, a choice and a test one after the other (`<run>.chain.log`) and the engine's self-test on the node of a search (`<run>.selftest.log`), for those split runs also the batch job's output (`<run>.job.log`) | no |
| `results/hidden_use.log` | every run of a search's rules on the brains that choose and on the test brain, the one score of a rule made of two of them, every count of `combine_runs.py --choice` and `--test`, every count of a hidden brain's merge sites rule by rule (`--sites`: 794495 first on 2026-12-10, the four brains that choose once that day, 794495 twice on 2026-12-17 for the runs by the newer metric version), every run of `site_places.py` on the test brain (seven, two on 2026-12-10 and five on 2026-12-11: six of the four sites that none or one rule reaches and one of four sites every rule reaches), the one measurement of those four sites against the tracings (a scratch script, the same day), and every measurement of a hidden brain's merge sites by `site_kinds.py` (five that night, the four brains that choose and the test brain, and the same five by the newer metric version on 2026-12-17); and, on 2026-12-15, the capsule's runs and the packs of the five by the metric package at `4d3b20a` (one line, and one for 841260 run again with the 13 neurons of its cache), the merge reference lines of that version on the four brains that choose (one line), a check of the bucket's 100 tracings of 841260 as files (one line) and four lines for the data made again on the bucket's present ground truth (the tracings of 794495 in the bucket's two folders; the candidate side of 841260 and 794495 with the reference lines of the brains that choose; the capsule on the raw SWCs of 794495; the rebuilt cache of 841260 against the reference metric) | no |

The environment of AIDE is separate from panda:
`/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs/aide_candidate`
(Python 3.11; `aideml` from its repository at commit `b39bb0e`, installed without its declared
dependencies, which pull in torch, transformers and more; numpy, scipy, pandas and networkx at
panda's versions; the modules AIDE imports). The PyPI release 0.2.2 cannot use Claude Opus 5.5 (it
forces a tool call and expects a reply of one block); the repository's version can.
ShinkaEvolve has its own: `.../conda_envs/shinka_candidate` (Python 3.11; `shinka-evolve` 0.0.8
from PyPI with its dependencies; numpy, scipy, pandas and networkx at panda's versions; 3.0 GB).
AutoDiscovery has its own as well: `.../conda_envs/autodiscovery_candidate` (Python 3.12, which it
requires; `asta-autodiscovery` 2.0.1 from PyPI with its dependencies; the same four packages at
panda's versions; 3.5 GB; `conda create -p <env> python=3.12 pip`, then one `pip install` of the
five, recorded with the installed versions in `conda_envs/autodiscovery_candidate.create.log`).
All three are used with `PYTHONNOUSERSITE=1`.

## Engines

What a rule is, how it is scored, what the search may read and how a run is chosen from and tested
are the same for every engine; `run_search.py --engine` chooses who writes the rules.

| | AIDE (`aide`) | ShinkaEvolve (`shinka`) |
|---|---|---|
| The search | a tree: five first drafts, then at each step the best solution so far is improved, or a failed one repaired | an archive of the best programs by score, at most 40 (the engine's database keeps every program: 42 and 102 rows at the end of the runs of 40 and of 100 programs, the starting program once per island, of which the archive held 40), kept as two islands; a step takes one island and samples a parent among its programs of the archive (weight: a sigmoid of ten times the score's distance from their median, in units of their median deviation, divided by one plus the number of the program's children, so one deviation below the median a program has about a ten-thousandth of the weight it would have at the median) and changes it; after every ten programs a tenth of each island's programs (at least one, never its best) move to the other |
| What the model writes | a whole solution each time | a patch of the parent (60% of the steps), a rewrite (30%) or a crossover with another program of the archive (10%); these are the engine's defaults |
| What it is shown | the task text, the code of the solution to improve and a memory of every working solution so far (its plan, a summary of its output written by a second request, its score); an output itself only when a failed solution is repaired | the task text, the parent with its score, a few figures of its evaluation and the evaluator's report, up to two other programs of the parent's island that are in the archive, and after every ten programs one recommendation from a summary of the whole run written by the same model |
| Where it starts | from the task text, which holds the declared rule as an example | from the declared rule, which is the first program of the archive (step 0 of the run) |
| Who calls the evaluator | the solution itself, as its last line; a second request to the model reads the score from the output | the engine, once per program (`shinka_evaluate.py`); the score is the evaluator's number |
| Requests to the model | two per step (write, read the output) | one per step, more when a patch does not apply (up to nine); a summary takes one request per program since the last summary and two more |
| How the model is called | the writing requests without a reasoning setting (the model's default) and with at most 20,000 tokens a reply; the request that reads an output with effort `low` and at most 8,000 tokens | proposals and summaries with adaptive thinking, effort `high` and at most 64,000 tokens a reply (32,000 until 2026-12-09) |

The engines do not call the model alike (last row), and what that is worth in score has not been
measured.

`engine_shinka.py` holds the settings that are ours, as constants: two islands with migration (the
user, 2026-11-29: the engine's default is two islands that exchange nothing, its paper describes
occasional migration as part of the method, and the run is to stand for the method as described;
the values are those of the engine's "small" preset, a rate of 0.1 every ten programs, which moves
one program of an island while it holds fewer than twenty); one program at a time, proposals and
evaluations taking turns; reasoning effort `high` and at most 64,000 tokens a reply (32,000
until 2026-12-09; reasoning and reply share the limit, and a reply cut at it is a patch that does
not apply and is asked for again);
the summaries every ten programs; no embedding model, so that no program is sent to a second
provider; 25 minutes per evaluation; and a cost limit of 180 USD after which the engine proposes
nothing more (30 USD for `split_trial02`; 60 USD from 2026-11-30, raised at the user's word for a
run of 100 programs, and for every run reported below before `merge_trial26`; the cost limit and
the reply's limit were
raised on 2026-12-09 at the user's word for searches of 200 programs: in the five merge searches
of 80 programs with the findings 14 of 400 replies took 28,000 tokens or more, the largest 31,717,
and such a search cost 41 to 49 USD. In the three searches made with them, `merge_trial26` to
`merge_trial28`, 54 of 580 replies took more than 32,000 tokens, 48 of them in `merge_trial27`
and the largest 54,618, and `merge_trial27` reached the cost limit after 180 programs; their
section). Two things in that module reach into the engine and are tied to its version 0.0.8:
the engine starts an evaluation as a new Python, which the boundary forbids, so its launcher is
replaced by one that forks the search process and calls `shinka_evaluate.main` in the child; and
the engine is given the score in percent, because it shows scores with two decimals.

The engine's check for near-copies is not part of these runs, and would not be under the engine's
own settings: beside the embeddings it needs a model that judges (`novelty_llm_models`), which
neither the engine's defaults nor its three presets name. The embeddings are read by that check
and by the engine's display alone, so a search is the same without them. Of the presets (`small`:
one model, 20 programs, as many rewrites as patches, migration; `medium`, the default: four models
of two providers chosen by a bandit, 50 programs, no migration; `large`: five models, 300
programs, five islands, migration) our runs have the default's mix of changes, its archive and its
two islands with the migration of `small`, one model in place of several, 40, 80, 100 or 200 programs, and
the summaries, for which among the presets only `large` names a model.

What was checked before the engine's first search (2026-11-29): its self-test passes inside the
boundary (the declared rule alone goes through the engine and comes back with its known score,
0.8448; one short request reaches the model through the engine's client), `shinka_evaluate.py`
gives the declared rule and the rule of `split_trial01` exactly their known scores, and
`choose_and_test.py` reads, scores again and summarises the engine's database (tried on the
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
  migration chosen after it was checked without a model: on a copy of the rehearsal's database,
  filled up to 21 programs with made-up scores through the engine's own code, one program of
  each island moved at program 10 and again at program 20, the best of an island stayed, a program
  moved by changing its island (no copy is made), and the reader of `choose_and_test.py` gave one
  row per step.

`split_trial02`, the first ShinkaEvolve search (split, 40 programs, the settings above), ran on
2026-11-29 from 18:26 to 22:32, and its choice and test in the night that followed (section
"Results: `split_trial02`"). In it one program of each island moved after programs 10 and 20, and
three programs in all after programs 30 and 40, when an island held twenty or more. The rehearsal's
folder and log were deleted once the search had been made.

`split_trial04` and `split_trial05` (split, 100 programs each, the settings above and the
evaluator's report as extended on 2026-11-30) ran side by side from 23:40 and 23:47 on 2026-11-30
to 07:44 and 07:21 the next morning, each followed by its choice and its test (section "Results:
`split_trial04` and `split_trial05`"). They are two runs of one setting.

The eleven merge searches `merge_trial02` to `merge_trial12` (2026-12-01 to 12-05, the settings
above, 40 programs each but for the 80 of `merge_trial09` and `merge_trial10`) were deleted on
2026-12-08 ("Earlier merge trials, deleted").

`merge_trial13` to `merge_trial16` (merge, the settings above, with `--findings` the section of
"An exploration before a search" in the task text,
the merge score and report of 2026-12-06; 40 programs each in the first two, 80 in the last two)
started at 19:34 (the first two) and 20:20 (the last two) on 2026-12-06 and ended at 22:33 and
22:12 that evening and at 01:57 and 02:18 the next morning, each as a batch job on a node of its
own with 4 cores and 100 GB, followed there by its choice and its test (section "Results:
`merge_trial13` to `merge_trial16`"). They are two runs of each of two lengths.

`merge_trial17` to `merge_trial19` (merge, 40 programs each, the settings, merge score and
report of `merge_trial13` and no `--findings`) started at 14:35 on 2026-12-07 and ended at
16:28, 17:09 and 16:32, each as a batch job on a node of its own with 4 cores and 100 GB,
followed there by its choice and its test (section "Results: `merge_trial17` to
`merge_trial19`"). They are three runs of one setting.

`merge_trial20` to `merge_trial22` (those settings with 80 programs; 19:42 on 2026-12-07 to
23:24, 00:14 and 23:37) and `merge_trial23` to `merge_trial25` (the same with `--findings`;
01:19 on 2026-12-08 to 06:52, 06:21 and 06:20) ran the same way (their two sections): three
runs of each of two settings, which with `merge_trial15` and `merge_trial16` are the eight
searches of 80 programs by this score.

`merge_trial26` to `merge_trial28` (the settings of `merge_trial23`, with `--findings`, 200
programs and the two limits of 2026-12-09) started at 18:12 on 2026-12-09 and ended at 10:27,
11:03 (after 180 programs, at the cost limit) and 04:28 the next day, each as a batch job on a
node of its own with 20 cores and 200 GB, followed there by its choice, five solutions at a
time, and its test (their section): three runs of one setting.

`merge_trial29` to `merge_trial32` (those settings by the newer metric version, with that
version's `--findings` file; 40 programs for the first two and 100 for the others) started at
22:13 on 2026-12-16 and at 01:08 the next day and ended, with the choice and the test, at
05:13, 00:36, 05:53 and 09:10 on 2026-12-17, each as a batch job on a node of its own with 20
cores and 200 GB (their section): two runs of each of two lengths.

`split_trial06` to `split_trial09` (split, 40 programs each, the settings above and the split
score of 2026-12-08, the first two with `--findings`; 11:59 and 12:00 on 2026-12-08 to 14:47,
14:32, 16:37 and 14:50) and `split_trial10` to `split_trial13` (the same with 100 programs; 01:21 and 01:26
on 2026-12-09 to 07:06, 07:17, 13:37 and 07:18, in jobs of 20 cores and 200 GB with the choice
five solutions at a time) ran the same way (their two sections): two runs of each of four
settings.

## What a search is told after an evaluation

The evaluator's report is the same for every engine (`rule_evaluator.report_text`): a line per
brain (for split until 2026-12-08: the errors reached, the recall beside the declared rule's,
the candidates kept of the rows returned, the precision, the seconds; the report of a list scored
by all a rule returns, which both kinds have now, is at the end of this part),
then lines for the brains together. For program 99 of
`split_trial04` on the search brains, evaluated again with the present evaluator after its parent,
program 95, they read:

```
against the program this one was made from (score 0.939381), errors newly reached / no longer reached: brain 754610 5 / 4; brain 754612 10 / 2; brain 754613 6 / 6; brain 802449 54 / 25
still without a candidate, all brains, with what each class costs of the score (of these: in the list after the first N / not in the list): edges between two fragments 81 of 6,899 (65 / 16), 0.0050; unlabeled stretches 0-50 um 124 of 10,460 (104 / 20), 0.0053; unlabeled stretches 50-100 um 90 of 3,430 (77 / 13), 0.0043; unlabeled stretches 100-200 um 298 of 3,104 (217 / 81), 0.0112; unlabeled stretches over 200 um 961 of 2,585 (619 / 342), 0.0337; all classes 0.0594 (0.0387 / 0.0208)
recall with another number of candidates kept, mean of the brains: 0.25 N 0.6366; 0.5 N 0.8432; N 0.9406; 2 N 0.9682; 4 N 0.9789; the whole list 0.9792 (4.36 to 4.73 N)
```

The report has grown twice. **Since 2026-11-30** (the user's decision that day: the form of the
task stays, the feedback changes) it has the two numbers in brackets and the line of recall along
the list. An error that the first N candidates miss is either reached by a candidate further down
the rule's list, which is a matter of the rule's order, or by none of the list, which is a matter
of what the rule generates. Both are read from the rows the evaluator has in any case, a rule's
first 20 N (of a merge rule since 2026-12-06 the rows that cost 1.0, a quarter of a brain's
nodes, and of a split rule since 2026-12-08 half of them), as the place in the list at which each error is first reached (`first_reach`,
`along_list`). The score is not made of them: it is counted as before, and the evaluator stops if
the two countings ever disagree about what the first N reach.

**Since 2026-12-01** (the user's word, on a reviewer's comment) it has two things more.

* **What a class costs of the score.** The misses of a class are summed over the brains, but the
  score is the mean of the brains' recalls, so an error of a brain with few errors weighs more
  than an error of a brain with many: one split is worth 0.000128 of the score on 754613 (1,955
  splits) and 0.000013 on 802449 (18,678). The number after a class's brackets is the mean over
  the brains of the class's misses on a brain divided by the brain's errors, which is what the
  score would gain if the class were reached. The costs add up to one minus the score (the
  evaluator stops if they do not), and the end of the line divides that sum as the brackets
  divide a count.
* **What a rule changed against the rule it was made from.** The line "against ..." counts, brain
  by brain, the errors a rule reaches that its reference did not and the errors the reference
  reached that it no longer reaches; a change of the score shows only their difference. The
  reference is the rule the search made this one from. ShinkaEvolve leaves the parent's code
  beside every program (`original.py`; in the eight runs made to 2026-12-02 it is, white space at
  its ends aside, the parent's code of the engine's database for all 440 programs), and
  `shinka_evaluate.py` hands it to the evaluator. AIDE does not say which solution one was made
  from; it improves its best solution (`Agent.search_policy`), so there the reference is the
  best-scoring solution so far and the line begins "against the best solution so far". The errors
  a rule reached are kept in the run's folder (`reached/<hash of the source>.npz`, about 4 KB a
  rule; `run_search.py` names the folder to the evaluator by `CANDIDATE_REACHED`). The first rule
  of a run has no reference and no line, nor has a rule that failed on a brain or whose reference
  is not in the store. An evaluation outside a search (`choose_and_test.py`, the command line) has
  no store and no line. A rule itself cannot read the store: it runs in a closed process.

The task texts explain the lines in a section of their own, "The report".

**From 2026-12-02 to 2026-12-03** (the two plans the user approved on the first day: the score,
then what a search is told of it), for merge alone, whose score was then the mean of the recalls
with 0.25 N, 0.5 N, N and 2 N kept ("The task"): every line said at which length it counted. A
brain's line and the line "against ..." were marked "with N kept"; the second counted the sites
reached with N kept beside the reference's score, so a change of order alone inside the first N
showed 0 / 0 while the score moved, which the task text said. The cost of a class was said of
the mean recall with N kept. And the report ended with each brain's score beside the four
recalls it was the mean of. The task text gave the declared rule's line in the same words, and
ShinkaEvolve's figures beside a program's score were marked "with N kept" where they were
counted so. `merge_trial04` to `merge_trial06`, deleted since, read this report.

**Since 2026-12-03** (the plan of that day, with its wording), for merge alone, whose score was
from that day the recall of all a rule returns less 0.05 for every N nodes ("The task"; the
price since 2026-12-06 is below): every line counts all a rule returns. A brain's line gives the
nodes returned and their number in N, then the recall and the score, each beside the declared
rule's. The line "against ..." counts the sites that all of a list reaches, and "still without a
candidate" has no brackets: a site is reached by the list or it is not. The line of recall along
the list became "if the list ended earlier", with the score beside each recall, so that a search
sees whether the tail of its list is worth its price; the order of a list earns nothing else.
The last line makes the score from the mean recall and the mean length. For the rule of
`merge_trial03` (deleted since) on the search brains, evaluated with the evaluator of that day
after the declared rule (a check of the report, not a result: that rule was searched with N
kept; the first of the four brains' lines, then the lines for the brains together):

```
brain 754610: 535,323 candidates returned, 2.80 N; 50 of 54 capsule merge sites reached, recall 0.9259 (declared rule 0.7593); score 0.7858 (declared rule 0.7093); precision 0.0094; 120 s
against the program this one was made from (score 0.766640), errors newly reached / no longer reached: brain 754610 9 / 0; brain 754612 3 / 0; brain 754613 2 / 0; brain 802449 21 / 0
still without a candidate, all brains, with what each class costs of the mean recall: merge sites 27 of 262, 0.0540
if the list ended earlier, mean of the brains, recall / score: 0.25 N 0.5022 / 0.4897; 0.5 N 0.8616 / 0.8366; N 0.9244 / 0.8744; 2 N 0.9444 / 0.8444; 4 N 0.9460 / 0.8072; the whole list 0.9460 / 0.8072 (2.23 to 3.55 N)
score: mean recall 0.9460 less 0.05 x 2.78 N returned (mean of the brains) = 0.8072
```

Here the list scores more if it ends at N than whole, which is what the line is for. The task
text gives the declared rule's recall and score by brain in the words of a brain's line.

**Since 2026-12-06** the price is for a share of a brain's nodes ("The task"), and two lines
follow it: a brain's line also gives the nodes returned as a share of the brain's nodes, and the
last line makes the score from the mean recall and the mean of those shares. The lengths at
which "if the list ended earlier" reads a list stay shares of N; its scores are by the new
price. For the declared rule on the search brains (the evaluator's run of its rule file on
2026-12-06, which gives the score of its stored list, 0.767578; the first of the four brains'
lines, then the lines for the brains together):

```
brain 754610: 191,083 candidates returned, 1.00 N, 1.39% of the nodes; 41 of 54 capsule merge sites reached, recall 0.7593 (declared rule 0.7593); score 0.7036 (declared rule 0.7036); precision 0.0128; 34 s
still without a candidate, all brains, with what each class costs of the mean recall: merge sites 62 of 262, 0.1834
if the list ended earlier, mean of the brains, recall / score: 0.25 N 0.3447 / 0.3325; 0.5 N 0.5500 / 0.5254; N 0.8166 / 0.7676; 2 N 0.8166 / 0.7676; 4 N 0.8166 / 0.7676; the whole list 0.8166 / 0.7676 (1.00 N)
score: mean recall 0.8166 less 0.04 x 1.23% of the nodes returned (mean of the brains) = 0.7676
```

**Since 2026-12-08 a split report has this form too** (the plan of 2026-12-07, with its wording;
"The task"): every pair a rule returns is counted, "still without a candidate" has no brackets,
and the line of recall along the list is "if the list ended earlier". Two phrases differ from
the merge report, because a split candidate is a pair and not a node: a brain's line gives the
pairs returned "for every 100 nodes", and the last line makes the score from the mean of those
numbers. For the declared rule on the search brains (the evaluator's run of its rule file on
2026-12-08; the first of the four brains' lines, then the lines for the brains together):

```
brain 754610: 401,056 candidates returned, 1.00 N, 2.92 for every 100 nodes; 2,699 of 3,091 capsule splits reached, recall 0.8732 (declared rule 0.8732); score 0.8147 (declared rule 0.8147); precision 0.7022; 58 s
still without a candidate, all brains, with what each class costs of the mean recall: edges between two fragments 35 of 6,899, 0.0026; unlabeled stretches 0-50 um 74 of 10,460, 0.0031; unlabeled stretches 50-100 um 299 of 3,430, 0.0108; unlabeled stretches 100-200 um 2,273 of 3,104, 0.0671; unlabeled stretches over 200 um 2,260 of 2,585, 0.0716
if the list ended earlier, mean of the brains, recall / score: 0.25 N 0.5431 / 0.5288; 0.5 N 0.7067 / 0.6780; N 0.8448 / 0.7874; 2 N 0.8448 / 0.7874; 4 N 0.8448 / 0.7874; the whole list 0.8448 / 0.7874 (1.00 N)
score: mean recall 0.8448 less 0.02 x 2.87 pairs returned for every 100 nodes (mean of the brains) = 0.7874
```

The split task text says the same in seven passages (what `propose` returns, the score, the
report's lines, the present rule with its recall and score by brain, ShinkaEvolve's figures,
AIDE's review instruction), the brain table gives N as pairs for every 100 nodes, and the two
reference lines are named as N pairs. The split report of the paragraphs above, with its
brackets, is what the first five split trials read; a list read with N kept, as a reference line is,
still has it.

Beside a program's score ShinkaEvolve shows a few figures (`shinka_evaluate.py`): each brain's
score in percent, so that the brains' figures average to the score shown; the mean recall and
the mean share of a brain's nodes that is returned (for split the pairs returned for every 100
nodes of a brain; for merge until 2026-12-06 the mean number returned in N), of which the score
is made; the precision and the errors without a candidate; and the seconds of the slowest brain.
Until 2026-12-08 a brain's figure for split was its recall with N kept, and none of the plans
before that day changed the split report, figures or task text.

**Why the brackets and the line along the list (2026-11-30).** The first two trials were made
with a report whose last line gave the misses by class and nothing more, and both searches
steered by that line. It does not say which of the two an error is, and the two call for opposite
changes:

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

**Why the costs and the comparison (2026-12-01).** A reviewer pointed out that the class line and
the score weigh the brains differently, and that a net change hides what was won and what was
lost. Checked on the search brains from stored outputs, without running a rule:

* 802449 has 18,678 of the 26,478 splits of the search brains (70.5%) and a quarter of the score.
  Of the 1,554 splits that program 94 of `split_trial04` misses, 69% are on that brain, which
  holds 24% of the 0.0598 the score has left (0.0116, 0.0219, 0.0119 and 0.0144 on the four
  brains).
* The order of the classes is the same either way, because the brains' mix of classes is alike:
  stretches over 200 um are 61.9% of that program's misses and 56.7% of what they cost, stretches
  of 100 to 200 um 19.0% and 18.7%, the three small classes together 19.1% and 24.6%. The summed
  line did not point at the wrong class; what it could not show is a trade between brains.
* Such trades happen. Programs 94 and 99 of `split_trial04` reach the same number of splits (the
  second 2, 1 and 1 more on the three smaller brains and 4 fewer on 802449) and score 0.940249
  and 0.940576. In `split_trial05` the summed misses rose from 1,646 (program 34) to 1,684
  (program 87) while the score rose from 0.9337 to 0.9355.
* A net change hides a larger turnover. Program 99 of `split_trial04` reaches 29 splits more than
  its parent on 802449: 54 won and 25 lost (the example above). The chosen rule of that run
  against the declared rule wins 276, 294, 139 and 2,903 splits on the four brains and loses 27,
  46, 16 and 136 that the declared rule reached.

A third proposal of the reviewer, a geometric example of the worst regression, was not taken up:
the evaluator knows a rule as a ranked list and nothing of its partners or directions.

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
(the merge score of that day; 0.816640 since the merge criterion of 2026-12-01) and 0.932293, the
last with the same two lines as from its stored output. A stand-in rule that
fails on two of the brains or on all, or returns a short or an empty list, gets its report: the
first of the two lines counts the brains the rule ran on, and the second is left out when a brain
failed. The self-test of both engines passed for both kinds inside the boundary (the task texts
are made without a token left; ShinkaEvolve stores the new report as a program's text feedback),
and `compare_runs.py` printed for the first two runs what it had printed before. A split report is
1,170 to 1,200 characters (900 before), a merge report 920. Finding the places takes 2 s for the
declared split rule on the four search brains, 5 s for the rule of `split_trial01` and 17 s for
that of `split_trial02`, whose lists are three times as long and whose evaluation takes eight
minutes.

**Checked on 2026-12-01, on the search brains only and without a request to a model.** The stored
outputs of the three reference lines and of the five chosen rules (split) and of the declared rule
and random nodes (merge) went through `evaluate` with no rule run: every score is the recorded
one, the costs add up to one minus the score, the counts and brackets are those of the report
before, and for the chosen programs of `split_trial04` and `split_trial05` the two older lines
are, character for character, those of the feedback stored in the runs. Every error of the nine
brains is in exactly one class, for both kinds. With a store, the chosen rule of `split_trial04`
after the declared rule gives the 276 / 27, 294 / 46, 139 / 16 and 2,903 / 136 counted
independently, the same output against itself 0 / 0 on every brain, and a rule whose parent is
not in the store no line. Through the whole path: programs 95 and 99 of `split_trial04`, each
from a copy of its generation folder through `shinka_evaluate.main`, scored 0.939381 and 0.940576
as recorded, and the line of program 99 against its parent has, brain by brain, the difference of
the splits reached in the run's own feedback (1, 8, 0 and 29). The declared rule and the chosen
rule of `split_trial03`, run one after the other as AIDE runs a solution, scored 0.844833 and
0.929168, the second "against the best solution so far (score 0.844833)", and run once more 0 / 0
on every brain. That first run through the whole path showed the brains of the new line in the
order in which they had ended, not in the order of the report; it was corrected and run again.
A stand-in rule that fails on two brains gets the counts without costs and no comparison, and is
not kept; one that returns a thousand rows is compared and kept. The self-test of both engines
passed for both kinds inside the boundary, where the store is written, and `compare_runs.py`
printed for `split_trial04` and `split_trial05` the file it had printed before. A split report
is 1,290 to 1,320 characters and about 1,490 with the comparison (1,170 to 1,200 before), a merge
report 1,000; the comparison and the keeping take 0.05 s.

**Checked on 2026-12-02, on the search brains only and without a request to a model.** With the
code before the second plan and after it, from the same results (the declared rules of both kinds
and the rule of `merge_trial03` through the whole path, scoring 0.844833, 0.631995 and 0.808156
as recorded; once more from stored outputs with no rule run, the rule of `split_trial05` among
them), the reports, ShinkaEvolve's figures, the task texts and the scores of the reference lines
were written: every split file is the same bytes, and the merge files differ in the places named
above alone. The four figures of a merge program average to the score shown, and the declared
rule's line of the task text is the last line of its report. The self-test of both engines
passed for both kinds inside the boundary. A merge report is about 1,400 characters and 1,600
with the comparison (1,100 and 1,300 before), inside the last 2,500 characters that AIDE keeps of
a long output.

**Checked on 2026-12-03, on the search brains only and without a request to a model.** With the
code of `085f876` and the present code, from the same stored lists: the split report,
ShinkaEvolve's split figures, both split task texts and the split scores of the reference lines
are the same (the seconds of a run aside), and the merge task texts differ in the six places of
the plan alone. Made again with the present code, the ten runs' `summary.md`, `summary.json` and
`budget_curve.csv`, the 23 figures and two comparisons of runs are the stored files byte for
byte. The merge score through the closed processes equals a count made apart from the evaluator,
from the candidates it stored: the declared rule 0.766640, the rule of `merge_trial03` 0.807168,
every number of "if the list ended earlier", an empty list (0), a list of 1,000 nodes, and every
node of a graph, of which 20 N are read (-0.7407); a rule that fails on a brain has no score.
The four figures of a brain average to the score ShinkaEvolve shows. The self-test of both
engines passed for both kinds inside the boundary. A score below zero is an ordinary low score
to both engines as they are set here (read in the installed sources: ShinkaEvolve draws its
islands uniformly and weighs a parent by a sigmoid of its score against the island's median; any
float is a metric to AIDE). And the chain was rehearsed in a scratch results root, search brains
standing for the others: a run searched with the score of 2026-12-02 is refused before anything
is evaluated, two runs are chosen and taken as a set, the set's rule and then a member are
tested, every further test is refused, the summaries hold `recall - 0.05 x length` as the score
of every group, and `plot_trial.py` and `compare_runs.py` stop with their sentence. A merge
report is about 1,150 characters and 1,350 with the comparison.

**Checked on 2026-12-06, without a request to a model and with no rule of a search run** (the
price of nodes). With the scripts of `8357b58` and the present ones, from the same stored lists:
the split report (for the declared rule and for its family without the limit of two partners, on
the search brains) and the split task texts of both engines are the same bytes, and the merge
task texts differ in the passages of the plan, the rows of the brain table and the scores of the
declared rule and of the random line alone; the split scores of the reference lines and every
recall are the same, and the merge scores are those of the new price. The declared rule's score
on the search brains is one number by three ways: 0.767578 from its stored list, from the
evaluator's run of its rule file through the closed processes, and counted apart from the
evaluator from the packs' `meta.json`; ShinkaEvolve's evaluation of that file gives 76.7578 with
four figures that average to it. The rule of `merge_trial11` on the four search brains, from its
stored lists, has on each brain the score that the recall and the count of its summary give.
Made again with the present code, the `summary.json`, `summary.md` and `budget_curve.csv` of the
sixteen runs, their 32 figures and the two figures of the searches are the stored files byte for
byte. The records of `merge_trial07` to `merge_trial12` named another score than the present one,
which is what the choice and the test refuse (neither was started). What only a run at the price
of nodes reaches in `choose_and_test.py` was run once in memory on the records of
`merge_trial11`, read as if that had been its score, with nothing written: the difference to the
declared rule by the score is the difference of the two scores, and the summary in words counts
the scores from the stored lists as the summary's rows and the packs' nodes give them. A merge
report is about 1,250 characters and 1,440 with the comparison (1,150 and 1,350 before), inside
the last 2,500 characters that AIDE keeps of a long output. Not made: the self-test of the
engines, which opens the model's address and stands at the head of every search's job; and a
figure of a run searched at the price of nodes, of which there is none (where the new words
stand in the figures was looked at on a drawing of the earlier runs' records, which was not
kept). Both were made with `merge_trial13` to `merge_trial16` that evening and night: each job
began with that self-test and went on to its search when the task text had the SHA-256 worked
out for it, and the figures of the four runs are the first of that price (their section).

**The first search with the report of 2026-11-30** is `split_trial03` (AIDE with the settings of
`split_trial01`, 2026-11-30; section "Results: `split_trial03`"). One of its 40 solutions repeats
an earlier score, against nine. Its plans use both numbers: the sixth says that most misses "are
already in the list but ranked after the first N, so ordering is the lever", and the two that
lengthen the list name "the largest class that no pair in the list reaches". Its rule scores as
that of `split_trial01` on every group of brains.

**ShinkaEvolve with that report** are `split_trial04` and `split_trial05` (100 programs each,
2026-11-30 and 12-01; section "Results: `split_trial04` and `split_trial05`"). This engine hands
the report to the model word for word. Of the 20 recommendations its summaries gave after 10 and
20 programs of the two runs, 12 cite one of the two figures that report added and three ask for
more reach, each of the three for the errors it calls "absent" or "never-listed" (a reading of
their text; in `split_trial02` 14 of 20 asked for more reach). The lists of both rules stayed at
4 to 5 N, where that of `split_trial02` grew to 10 to 13 N. Programs that score as an earlier one
did not become rarer: 16 of 100 in each run, against 9 of 40.

**What this does not show.** One AIDE run was made with each of the first two reports, and the
ShinkaEvolve runs with the second are also longer than the one before it, so neither the equal
score of the AIDE runs, nor the fewer repeats of the second, nor the higher scores of the
ShinkaEvolve runs can be given to the report beyond what the plans and recommendations say of
themselves. The paragraph "Optional analysis" of AIDE's task text is as it was, and again no
solution used it. The report of 2026-12-01 came to the split searches with a new score:
`split_trial01` and `split_trial02` had the first report, `split_trial03` to `split_trial05` the
second, and `split_trial06` to `split_trial13` that of 2026-12-01 with the split score of
2026-12-08; of the
merge searches before `merge_trial13`, deleted since, nothing could be given to a report alone
(what the first two made of the report of 2026-12-01 was not looked into, and every later
change of the report came with a new score); `merge_trial13` to `merge_trial16` had the
findings of an exploration in their task text with the score and report of 2026-12-06, whose
price is for a share of the nodes,
`merge_trial17` to `merge_trial22` that score and report without the findings, and
`merge_trial23` to `merge_trial28` with them again. Two
split runs of one setting differ by 0.2 to 0.5 points (two of 2026-12-09 by 1.5 to 2.1), and of the merge runs of 2026-12-06 the
two with 40 programs by 0.2 to 1 and the two with 80 by 2 to 4, the three of 2026-12-07 by
0.5 to 2 and the three of 200 programs by 2 to 6 (the deleted merge runs of one setting by up
to 11), so what a change of the report is worth will not show in one run.

## An exploration before a search (2026-12-04 and 12-05; explored, audited, and read by sixteen searches)

The model that writes rules never looks at the data: it reads the task text and the numbers of
the report. AutoDiscovery (allenai/asta-autodiscovery, v2.0.1, read on 2026-12-04) works the
other way: its agents propose hypotheses, write analysis code, run it on the data and read the
output. It writes no rule and has no place for an outside score (its search follows how much an
experiment changes a model's belief, and a model reviews each experiment), so it is no third
engine. By a plan the user approved on 2026-12-04 it is tried as a stage in front of a search,
for merge first:

1. `run_autodiscovery.py --kind merge` gives it the four search brains (graph arrays and truth
   tables) with a description, `explore_merge.md` around four sections of the task text, inside
   the boundary of "What keeps the numbers honest".
2. Every family an experiment set out to test, and further ones that its analysis names, is
   brought to the form of a family of nodes defined from the graph alone and is measured again
   by our own code on the four search brains: its nodes in N, the merge sites it reaches, and
   those of them the declared rule does not reach. Nothing known of the other brains takes
   part.
3. The families become `findings_merge.md`, which `run_search.py --findings` puts into the task
   text as a section before "Limits". The section reports and does not judge, by two words of
   the user on 2026-12-05. The first: what the exploration hands on rests on the exploration
   alone, not on what an earlier search found. The second, when a first draft ranked the
   families by whether they pay the price of the score: "should the autodiscovery just inform
   the results and let the later on agent to decide?", and a plan for that approved the same
   day. So it lists every family with its settings and their figures in the order of the
   experiments, and says neither what gained nor what to use (the plan of 2026-12-04 had at
   most five kept families). Engines, evaluator, choice and test are unchanged, and without
   the option the task text is the same to the byte (the four task texts, checked on
   2026-12-04 after the change; the self-test of both engines passed for both kinds then).
4. Two searches with the section (ShinkaEvolve, 40 programs) are set beside two that read the
   same task text without it.

State on 2026-12-05: built, tried with three experiments
(`results/autodiscovery/merge_explore_trial`), explored with 30 (`merge_explore01`) and audited.
The user agreed to the text of `findings_merge.md`, and the two searches were made that evening,
`merge_trial11` and `merge_trial12`, beside `merge_trial07` and `merge_trial08` (all deleted
since; "Earlier merge trials, deleted"): the section was used from the first program on, the
searches started higher on the search brains, and outside the search their rules were no better
than those found without it. Four more searches read the same file on 2026-12-06, the first
with the price of that day: `merge_trial13` to `merge_trial16` (their section). Three searches
with the settings of the first two of these and without the file followed on 2026-12-07,
`merge_trial17` to `merge_trial19` (their section, which sets the seven side by side), then
three of 80 programs without it and three with it, `merge_trial20` to `merge_trial25` (the
section of the last three sets the eight searches of 80 programs side by side: with the file a
rule is higher on the search brains and on the brains that choose in every run, and no higher
on the test brain), and on 2026-12-09 three of 200 programs with it, `merge_trial26` to
`merge_trial28` (their section).

* **The exploration** (`merge_explore01`, a batch job of 4 cores on n242) took 130 minutes and
  461 requests (4,134,658 input and 968,463 output tokens, 35.91 USD at 4 and 20 USD a million;
  AutoDiscovery records tokens and no cost, the prices are those of litellm's packaged table).
  Thirty experiments followed the loading experiment, and its reviewer passed all of them. By
  its own verdicts two hypotheses held as stated beforehand (dropping the declared rule's nodes
  on fragments of under 150 um of length, or of diameter, loses no site) and 28 failed at least
  one of their stated criteria, most of them cleanly: crossings and contacts with another
  segment, crowding, long edges, edges along z, block boundaries, tips that point at a shaft
  and sharp local kinks do not tell the missed sites from other places, and a branch point
  cannot be dropped for a short arm. Three pieces of analysis code failed and were written
  again by its agents; none met the boundary.
* **The audit** (2026-12-05; `results/autodiscovery/merge_explore01/audit/`: the account in
  `audit.md`, the listing `audit_listing.md`, by brain `audit_by_brain.csv`, the code beside
  them). The 30 experiments hold 36 quantities (a family of nodes with its constants left
  open). Sixty-three settings of them were built again from the graph arrays by code of our
  own and measured with the truth tables of the four search brains: the 32 that a hypothesis
  or its plan fixed before its experiment was run, and 31 from what the experiments found.
  No rule was run and no other brain opened.
  * Against AutoDiscovery's own figures: the mean change of score has its direction for every
    setting it gives one for. Of eighteen families set beside the node counts its outputs
    print, fourteen have them to the node, two within 0.3%, and two that its code thins in a
    random order are 2 to 10% larger. Its counts of new or lost sites are met exactly but for
    three settings (by one or two sites); three means differ by more than 0.003.
  * The listing, from which the section is made (`audit_rank.py --listing`): the 36
    quantities in the order AutoDiscovery made its experiments, a quantity at the first
    experiment that set out to test it, and under each its settings, the 32 fixed beforehand
    and 28 that an analysis names in its own words (`audit.md` has the sentence of each).
    Three of the 63 are not listed: cells of an experiment's table that no analysis names
    (the elbow of a run with those of its two parts, the sharp turn over 8 um at 45 degrees,
    the end of a stretch with shares 0.7 and 0.3). Not every setting an analysis mentions was
    measured (`audit.md`, "What the ranking leaves out").
  * A reading of our own, in no text a search reads (`audit_rank.md`). By the price the
    merge score had then (a setting pays when it gains more than 0.05 of recall for every N nodes it
    adds, or loses less than that for every N it drops, on at least two of the four brains
    and on their mean) 22 quantities pay at one of their settings, 14 beside the declared
    rule and 8 of its own nodes, and 14 do not. The largest gains, each family alone beside
    the declared rule (0.7666): the elbow of a run (+0.0589 with the elbows of its two parts,
    +0.0498 without), the course of a path turning over 100 um (+0.0558), a sharp turn over
    8 um (+0.0398), a change of straightness over 60 um (+0.0364) and the end of a stretch
    beside another segment (+0.0221); of the rule's own nodes, those on fragments whose
    bounding box has a diagonal under 150 um (+0.0189, no site lost). The five stand at the
    places 7, 36, 6, 33 and 8 of the listing. AutoDiscovery judges a hypothesis by the
    criteria it stated (a size, a multiple of what random nodes reach), so a quantity can
    fail there and pay here; the sharp turn and the change of straightness do.
  * A look of our own at families together, made by hand in the first round and in no text a
    search reads (`audit.md`): the turning, the elbow and the change of straightness reach
    largely the same new sites; the declared rule less two families and with the turning and
    the elbow of runs of at least 300 um scores 0.8458 on the search brains at 1.03 to
    1.17 N by the same price, where the chosen rules of `merge_trial07` to `merge_trial10`
    (deleted since) scored 0.8374, 0.8620, 0.8340 and 0.9024. That is a figure of the brains the families were
    found on, no measurement of a rule.
* **The section** (`findings_merge.md`, 13,284 characters; the user agreed to its text on
  2026-12-05): after an introduction and a legend of terms the 36 quantities in the order of
  the experiments, 23 marked "Outside the rule's list" (measured as an addition to the
  declared rule: the nodes it does not return) and 13 "Inside the rule's list" (a part of the
  nodes it returns). Each is a family of nodes in words with a line for each of its settings,
  60 in all: "before" or "after", the constants, and by brain the nodes in N and the sites
  new or lost. It holds no change of score, no order by gain and none of AutoDiscovery's
  verdicts. `check_findings.py` holds it to the listing (the order, each item's label, each
  line's source, constants and figures, a phrase of each definition, no change of score, no
  word of a verdict, none of the three settings left out); it refused six altered copies (a
  changed figure, two items exchanged, a change of score, a wrong source, a setting not
  listed, a word of a verdict) and, after the labels changed, two more (a wrong label, an
  earlier label). With the section the task text of a merge search by ShinkaEvolve had
  21,946 characters in place of 8,661 and differed by that section alone
  (`task_with_findings.py`; 22,431 in place of 9,146 since the merge score's price is for a
  share of a brain's nodes, 2026-12-06, again by that section alone). Two earlier forms: the
  draft in commit `83c1471` was the ranking as text (the 22 that pay first, each at the
  setting that gained most, with its change of score), which the user's second word
  replaced; and in commit `24bbc55` the two labels read "Beside the rule" and "Of the rule",
  which the user asked the meaning of and had changed (the words of the items are otherwise
  the same; checked).

* **What AutoDiscovery is given.** The description was 6,144 characters of the 8,000 it reads
  of one (the exploration read that one; rendered on 2026-12-06 with the merge score's price of
  nodes it is 6,590, which no exploration has read: `merge_explore02` read the newer metric
  version's, 6,837). It shows the description whole in its
  first experiment only, a fixed one that loads the data; the one sentence of intent (`INTENT`
  in `run_autodiscovery.py`) goes into every request for new hypotheses.
* **The self-test** (`--self-test`, no request to a model) passes in AutoDiscovery's environment:
  inside the boundary its own runner of analysis code reads an array of a search brain and
  cannot open a brain that chooses, and no other program starts.
* **The trial** took 15 minutes and 52 requests (464,379 input and 109,962 output tokens, about
  4.1 USD at 4 and 20 USD a million): the loading experiment and three experiments, two at a
  time, each a hypothesis with thresholds stated beforehand, code, its output, an analysis and a
  review (`out/mcts_node_*.json`, `out/mcts_nodes.csv`, an HTML report in `out/report/`). The
  loading experiment counted again from the files what the description stated (the declared
  rule's 41 of 54, 26 of 29, 15 of 17 and 118 of 162 sites, score 0.7666 by the price of that
  day). The three, by
  AutoDiscovery's own figures (the second and the third hold in the audit above): edges longer
  than 12 um reach no site the declared rule misses (a quantity that fails); branch points
  whose second arm is under 40 um cannot be dropped without losing sites on 802449 (under
  30 um: none lost, +0.002 of score); dropping the declared rule's nodes on fragments of under
  150 um of path loses no site and shortens the list by 24% to 31% (+0.0135 of score).
* **What left the node besides the requests to the model.** In the trial one piece of analysis
  code asked pip for numba: pip fetched it from the package index into the run's folder and
  could not install it, the environment being read-only inside the boundary; the code was then
  written without it. The launcher has set `PIP_NO_INDEX` since, and in the exploration the one
  such request ended at once. A token counter (tiktoken) fetches its vocabulary file once a
  run, from `openaipublic.blob.core.windows.net`, into the run's `tmp/`; that still happens.
  Neither request carries anything of ours. litellm's fetch of a price table is switched off
  (`LITELLM_LOCAL_MODEL_COST_MAP`).

### The same for split (2026-12-07; explored and audited, read by four searches)

At the user's word of 2026-12-07 the stage was made for the split errors as well, for later
split searches, by a plan approved that day with the two texts AutoDiscovery is given in it.

* **What it is given.** `run_autodiscovery.py --kind split`: the description `explore_split.md`
  around five sections of the split task text (those of merge and "What propose returns": a
  candidate is a pair of nodes and a list is cut at N), 7,115 characters of the 8,000 it reads,
  and a sentence of intent of its own (`INTENT["split"]`). The merge description is the same
  bytes as before. That is the task text of the exploration's day: with the split task text of
  2026-12-08 ("The task") the description would be 8,513 characters and the launcher stops, so
  a further split exploration needs a shorter description, agreed again.
* **The exploration** (`split_explore01`, a batch job of 16 cores and 200 GB on n270) took 141
  minutes and 449 requests (4,249,600 input and 1,015,318 output tokens, 37.30 USD at the
  prices above). Thirty experiments followed the loading experiment, which found the
  description's figures again. Four pieces of analysis code failed and were written again by
  its agents; none met the boundary.
* **The audit** (`results/autodiscovery/split_explore01/audit/`; the account, with each
  experiment's own verdict and the recall of its lists, in `audit.md`): the 396 families of
  pairs of the 30 experiments were built again from the graph arrays by code of our own, each
  as the experiment's code built it, and measured with the truth tables of the four search
  brains (`audit_by_brain.csv`, 1,584 rows, a family on a brain). Of these 1,384 are equal to
  what the experiment printed, 48 are curves equal as text, 140 were printed by no experiment
  in that form, and 12 lack a part that AutoDiscovery's kept output cut off or never held. No
  rule was run and no other brain opened.
* **The section** (`findings_split.md`, 29,277 characters; the user agreed to its text on
  2026-12-07; `split_trial06` and `split_trial07` read it, and `split_trial10` and
  `split_trial11`, and their two sections set them beside searches without it; with it the task text of a ShinkaEvolve split search
  was 37,587 characters for 8,309 that day and is 39,059 for 9,781 since 2026-12-08): the form of `findings_merge.md`, 44 families of pairs in
  the order of the experiments, 28 "Outside the rule's list" and 16 "Inside the rule's list",
  with 180 lines of figures: by brain a family's pairs in N and the split errors new or lost.
  It holds no recall, no change of score and none of AutoDiscovery's verdicts.
  `audit/make_findings.py` writes it from the table and checks it (`--check`); what it lists
  and what it leaves out is in `audit.md`.

### Merge by the newer metric version (2026-12-16; explored and audited, read by four searches)

At the user's word of 2026-12-16 the merge exploration was made again on the truth of `4d3b20a`
("The task", "A merge search by the newer version"), with 50 experiments, after they had agreed
to the wording of the two texts of that version (`task_merge_4d3b20a.md`,
`explore_merge_4d3b20a.md`).

* **The exploration** (`merge_explore02`: `run_autodiscovery.py --kind merge --metric new
  --experiments 50`, a batch job of 4 cores and 100 GB on n269; a description of 6,837 of the
  8,000 characters) took 278 minutes and 773 requests (8,304,369 input and 1,896,156 output
  tokens, 71.14 USD at the prices above). Fifty experiments followed the loading experiment,
  all recorded as successful; five of them fitted a model to the merge sites of three brains
  and are no family of nodes. Its analysis code ran without numba (not installed, and pip is
  closed). After every one of the 50 its belief in the hypothesis was lower than before
  (`belief_dir` in `out/mcts_nodes.csv`).
* **The audit** (`results/autodiscovery/merge_explore02/audit/`; the account in `audit.md`):
  125 settings of 47 experiments (those a hypothesis or its plan fixed, those an analysis names
  as gaining, and one more to compare with an experiment's figures; of the five model
  experiments the rankings of nodes by one quantity that two analyses name) were built again
  from the graph arrays by code of our own (`measure_families.py`) and measured with the truth
  tables of the four search brains in `results/visible_4d3b20a/`. No rule was run, no other
  brain opened, nothing the exploration wrote was executed. Where a plan and an analysis leave
  open how a family is built, it follows the experiment's code, read as text. Against the sizes
  the experiments print, most families are equal to the node or within 0.1%, with the same
  sites new or lost. Left different and written down: the ends of stretches beside another
  segment (a third fewer nodes here), three families of a segment that comes near itself (some
  hundreds of nodes, no or one site in both countings), one family that is thinned in a random
  order there, the families of crowded nodes, whose sizes the experiments estimate from a
  sample, and the four rankings (a site apart on a brain or two).
* **A reading of our own**, in no text a search reads: the largest mean changes of score on the
  search brains, each family alone beside the declared rule (0.6518 by this truth), are those
  of a change of the path's texture (+0.1281 over 60 um and +0.1165 over 40 um, item 34), of a
  sideways jump of a run's line (+0.0710 for an offset over 5 um and +0.0487 over 8 um,
  item 24) and of a bend over two nodes (+0.0557, item 42).
* **The section** (`findings_merge_4d3b20a.md`, 25,734 characters; the user agreed to its text
  on 2026-12-16; read by `merge_trial29` to `merge_trial32`): the form of `findings_merge.md`, 52 quantities in the
  order of the experiments, a quantity at the first experiment that tested it, 39 "Outside the
  rule's list" and 13 "Inside the rule's list", with 120 lines of figures (75 "before" and 45
  "after"). A line gives a family's nodes as a percentage of the brain's nodes, the unit of
  the score's price, where `findings_merge.md` gives them in N (the user's choice of that
  day), and the sites new or lost. `audit/make_findings.py` fills the hand-written
  `audit/findings_template.md` with the figures of the tables and checks it (each line's
  source and kind, every measured setting once, no change of score, no word of a verdict).
  With the section the task text of a merge search by this version has 35,126 characters for
  ShinkaEvolve in place of 9,391 and 41,537 for AIDE in place of 15,802, and differs by the
  section alone (rendered without a run on 2026-12-16).

## Procedure

```bash
# on a compute node, from the repository root
export PYTHONNOUSERSITE=1
PANDA=/home/zihan.zhang/.conda/envs/panda/bin/python
ENVS=/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs
ENGINE=aide                  # or shinka
PY=$ENVS/${ENGINE}_candidate/bin/python
# 1. arrays and truth tables of the eight brains of candidate/ (panda; one to two minutes a brain).
#    After a change of candidate/merge_reach.py, --merge-truth makes only the merge truth again.
#    --metric names the version of the capsule's metric package (candidate/capsule_version.py), in
#    steps 1 to 3, 9, 11 and 12. Without it the scripts read new (4d3b20a) since 2026-12-16: the
#    packs of results/visible_4d3b20a/ and hidden_4d3b20a/, that version's reference lines (made for
#    merge alone) and its merge task text. --metric old is the capsule's own version: results/visible/
#    and hidden/, the lines of both kinds, and every run kept until that day. The split search of
#    this example is of old; a merge search takes either. Both versions' packs are made for all nine
#    brains ("The task"; on a brain outside the search a pack is a measurement, at the user's word
#    and with a line of the log)
METRIC=old
for b in 754610 754612 754613 802449 789202 794491 794493 841260; do $PANDA -u candidate/discovery/build_packs.py --brain $b --metric $METRIC; done
# 2. reference lines (the declared rule's file must give the stored candidates), scored against the
#    version's packs
$ENVS/aide_candidate/bin/python -u candidate/discovery/reference_lines.py --kind split --metric $METRIC
# 3. the boundary and the evaluator from inside it, then the search (needs ANTHROPIC_API_KEY). The
#    choice and the test of step 4 follow the run's record of its version
RUN=split_trial01            # a name is used once; the next split run is split_trial14
RUNS=candidate/discovery/results/runs
$PY -u candidate/discovery/run_search.py --kind split --engine $ENGINE --name selftest_$ENGINE --self-test --api --metric $METRIC
$PY -u candidate/discovery/run_search.py --kind split --engine $ENGINE --steps 40 --name $RUN --metric $METRIC > $RUNS/$RUN.log 2>&1
# 4. the solutions scored again and the choice (five solutions at a time; --jobs 1 for one after
#    another); the test brain; the test (once per run, and only of a run that found a rule).
#    Several runs as one set, with one rule and one test: --run with all their names, both times
$PY -u candidate/discovery/choose_and_test.py --run $RUN > $RUNS/$RUN.choose.log 2>&1
bash candidate/discovery/prepare_test_brain.sh 794495        # the brain's own preparation; "794495 new" after it for 4d3b20a
$PY -u candidate/discovery/choose_and_test.py --run $RUN --test > $RUNS/$RUN.test.log 2>&1
# 5. the two figures of a run that found a rule (panda, a minute); first write the rule in a sentence into
#    $RUNS/$RUN/rule_in_words.txt; then the searches of the kind's runs step by step, in one figure (seconds;
#    needs no choice or test). The runs named in steps 5 and 6 were chosen and tested before 2026-12-15, by
#    the earlier truth of 841260 and 794495 (head of this file): --run, --progress and compare_runs.py stop
#    for them. --shares reads the runs' own records and does not check: do not name a run of before that
#    day beside a later one
$PANDA candidate/discovery/plot_trial.py --run $RUN
$PANDA candidate/discovery/plot_trial.py --progress split_trial01 split_trial02 split_trial03 split_trial04 split_trial05
#    and the figures of figures_summary/, which hold the runs of a kind together and are drawn again
#    with a new run (seconds): what the searches cost by their rounds, and the chosen rules by the
#    candidates kept (the runs of the kind's present score, the new one with them)
$PANDA candidate/discovery/plot_trial.py --cost
$PANDA candidate/discovery/plot_trial.py --shares split_trial06 split_trial07 split_trial08 split_trial09 split_trial10 split_trial11 split_trial12 split_trial13 $RUN
# 6. beside an earlier run, from the stored outputs of the two chosen rules (panda, four minutes)
$PANDA candidate/discovery/compare_runs.py split_trial01 $RUN > $RUNS/$RUN/against_split_trial01.md
# 7. where the nodes of the candidates lie, on the search brains (no rule is run). Once per
#    brain, the capsule on the unedited graph with the nodes at the edges of its splits (the
#    capsule's environment; 2 to 16 minutes a brain), then the audit of the declared rule and
#    of the chosen rules named (panda, seven minutes for five runs)
CAPSULE=$ENVS/arborist_eval/bin/python
SIDES=candidate/discovery/results/position/sides
for b in 754610 754612 754613 802449; do
    $CAPSULE -s -u evaluation/run_capsule_original.py --brain $b --split-places \
        --fragments candidate/results/$b/unedited/fragments.zip --out $SIDES/$b
done
$PANDA candidate/discovery/position_audit.py --runs split_trial01 $RUN
# 8. kept candidates joined and judged by the capsule, on the search brains: those ground truth
#    labels 1, those of them with 50 um on both pieces, and every kept candidate at a capsule
#    split (REPLAY_GRAPHS names one or two of the three). No rule is run; one rule on 754610 two
#    minutes; five rules on the four brains side by side 28 and 23 minutes, see below. Then
#    the tables
LOGS=candidate/discovery/results/logs
for b in 754610 754612 754613 802449; do
    bash candidate/discovery/replay_brain.sh $b split_trial01 $RUN > $LOGS/replay_$b.log 2>&1
done
$PANDA candidate/discovery/replay_joins.py --summarize
# 9. merge: the cache graph cut at the declared candidate nearest to each capsule merge site and
#    judged by the capsule, on the search brains (no rule is run; the four brains side by side
#    17 minutes). Then the tables. The third argument is the version (results/replay_cuts/ for old,
#    results/replay_cuts_4d3b20a/ for new, which it is when absent)
for b in 754610 754612 754613 802449; do
    bash candidate/discovery/replay_cuts_brain.sh $b "" $METRIC > $LOGS/replay_cuts_$b.log 2>&1
done
$PANDA candidate/discovery/replay_cuts.py --summarize --metric $METRIC
#    The same at the nodes of a found merge rule, from its stored list: every site the list
#    reaches, cut at the node of the list that reaches it from farthest along the path (the four
#    brains side by side 20 minutes; made once, for merge_trial10, deleted since with its cuts).
#    The version must be the one the run was searched with
RUN=merge_trialNN
for b in 754610 754612 754613 802449; do
    bash candidate/discovery/replay_cuts_brain.sh $b $RUN $METRIC \
        > $LOGS/replay_cuts_${RUN}_$b.log 2>&1
done
$PANDA candidate/discovery/replay_cuts.py --summarize --run $RUN --metric $METRIC
# 10. a found merge rule part by part, on the search brains (merge_trial16 and merge_trial23 have
#     their parts written down in rule_parts_runs/; for another rule that file comes first): the
#     rule once more with a copy of its propose() that returns the nodes of every part (the
#     environment the search ran its programs in; three minutes), then the three figures, written
#     into policy_illustration/ (panda, two to three minutes: the cache of each brain a place is
#     drawn on, the image from S3). -I: the rule is a model's text
$ENVS/shinka_candidate/bin/python -I -B candidate/discovery/rule_parts.py --run merge_trial23 --measure
AWS_EC2_METADATA_DISABLED=true $PANDA -I -B candidate/discovery/rule_parts.py --run merge_trial23 --plot
# 11. several runs of one kind made one rule: the candidates at least m of their chosen rules
#     return, counted from the rules' stored candidates on the search brains (no rule is run; a
#     minute or two). Every run that found a rule by the present score, or those of --trials.
#     m is the one that scores highest there; --least 2 gives it by hand (more returned, more
#     reached). --verify runs the rule file it writes on the search brains (the rules' times
#     together). --choice counts the combination on the brains that choose, once, and is
#     logged: a use of the hidden brains, like a run's choice. --test, after it, does the same
#     on the test brain (a use of 794495: at the user's word, for a combination fixed
#     beforehand, never to pick among several). --plot draws
#     figures_combined/<kind>_<trial numbers>.png from the counts, a row for every m counted.
#     --metric: the runs searched by that version, never beside the others (without it the runs of
#     the newer version; the runs kept until 2026-12-16 take --metric old)
$ENVS/shinka_candidate/bin/python -I -B candidate/discovery/combine_runs.py --kind split --verify --metric $METRIC
# 12. after the test of every further merge run: the merge sites of 794495 by the number of chosen
#     rules that reach them, counted again with that run from the candidates the runs' tests left
#     (no rule is run; a minute; a use of 794495, one line of the log, once for a set of runs),
#     and figures_combined/merge_sites_by_rule_794495.png drawn again (the user, 2026-12-10: the
#     figure is to hold every merge run made). Then the numbers of its paragraph in "The pairs
#     several split rules return", from what the command prints. The same figure of the four
#     brains that choose (2026-12-10) is not part of this: counted again only at the user's word.
#     The command counts the runs searched by the newer metric version (--metric new, which it is
#     when absent) into a table and a figure of their own (merge_sites_by_rule_794495_4d3b20a); the
#     figure of the sixteen runs kept until 2026-12-16 is that of --metric old and stays as it is
$ENVS/shinka_candidate/bin/python -I -B candidate/discovery/combine_runs.py --kind merge --sites 794495
```

The search needs its engine's environment. Step 4 runs in either engine's environment for a run of
either engine, and step 5 in panda: reading a run's record does not need the engine's package.
`--steps` is the number of solutions the engine writes: AIDE's 40 steps are 40 solutions,
ShinkaEvolve's are the declared rule (step 0) and 40 programs after it (`--steps 100` for
`split_trial04` and `split_trial05`, `--steps 80` for `merge_trial15`, `merge_trial16` and
`merge_trial20` to `merge_trial25`, `--steps 200` for `merge_trial26` to `merge_trial28`). The
self-test makes no
search: it checks the boundary from the inside and the declared rule's score, and for ShinkaEvolve
it passes the declared rule alone through the engine; only with `--api` does it send a request to
the model (two short ones for AIDE, one for ShinkaEvolve).

For merge the same commands with `--kind merge` (the next merge run is `merge_trial33`); what
differs is the score ("The task"). For a run searched by all a rule returns, step 5
draws the figures of any other run with the words that hold for it (the bars
of all a rule returns are the summary's, those of the first N of its list are counted from the
stored output, and its search stands with the others of its score: the seven runs
`merge_trial13` to `merge_trial19` in `figures/merge_search_progress_nodes.png`, drawn with
`--progress` and those runs, the eight of 80 programs in
`figures/merge_search_progress_nodes_80.png`,
drawn with `--progress`, those eight runs and `--out`, and the three of 200 programs in
`figures/merge_search_progress_nodes_200.png`, drawn the same way, as are the four searched by
the newer metric version (`merge_trial29` to `merge_trial32`) in
`figures/merge_search_progress_nodes_4d3b20a.png`; the eight split runs `split_trial06` to
`split_trial13` in `figures/split_search_progress_nodes.png`, drawn with `--progress` and those
runs), and step 6 is not made yet:
`compare_runs.py` says
so and stops. `merge_trial13` to `merge_trial25` were each run as one batch job on a node of
its own (4 cores, 100 GB): the self-test with `--api`, the search, the choice with `--jobs 1` and
the test, one after the other; `merge_trial13` to `merge_trial16` and `merge_trial23` to
`merge_trial25` with
`--findings candidate/discovery/findings_merge.md` in the search and in that self-test; each job
went on to the search only when the task text that
self-test wrote had the SHA-256 worked out for it beforehand. **From the next run on** (the
user, 2026-12-08) a chain's job asks 20 cores and 200 GB and its choice keeps the default
`--jobs 5`: one solution after another, the solutions scored again and the choice took 54, 70,
84 and 137 minutes for `split_trial07`, `06`, `09` and `08`, and five at a time 21 minutes for
`split_trial03` ("Several solutions at a time" below). The search uses 4 of the cores.
`split_trial10` to `split_trial13` ran that way (2026-12-09): the choice took 17 to 20 minutes
for three of them and 165 for `split_trial12`, whose rules are slow (their section). So did
`merge_trial26` to `merge_trial28` (2026-12-09 and 12-10, with `--findings`): their choices
took 10 to 20 minutes. So did `merge_trial29` to `merge_trial32` (2026-12-16 and 12-17, the
first by the newer metric version): from the end of the search to the test about 71, 12, 11
and 18 minutes. A merge search is by the newer metric version unless its self-test and
the search are given `--metric old` (since 2026-12-16), and takes for the section
`--findings candidate/discovery/findings_merge_4d3b20a.md`: `findings_merge.md` is measured by
the other version's truth, and `run_search.py` stops at it there.

**The choice since 2026-12-02** (the first plan of that day; both kinds; the first five split runs
were chosen the earlier way and are not chosen again). Three things changed in step 4.

* **Which solutions go to the choice.** Those at which the search set a new best, the last five
  (`--top`), in place of the five with the highest scores, which were near copies of one another:
  those of a split run lay within 0.01 to 0.11 points on the brains that choose. The option
  `--rescore` is gone: the solutions scored again are those that
  go to the choice.
* **The declared rule takes part.** Its score on the brains that choose is read from its stored
  list. The run's rule is the solution with the highest score there among those that reach no
  less than the declared rule with N kept, and the run has found a rule when that solution also
  scores above the declared rule. For a run searched with N kept (the first five split trials) the two
  conditions are one number. For a run searched by all a rule returns (merge since 2026-12-03,
  split since 2026-12-08) the recall is that of all a rule returns: a rule then
  wins neither by returning more alone, which it pays for, nor by returning less alone, which
  leaves it below the declared rule's recall. A run that found none says so in the first line of
  its `summary.md`, keeps its best-scoring solution for the record and is not tested (the rule
  of `merge_trial02`, deleted since, was tested the earlier way with all five of its solutions
  below the declared rule).
* **A set of runs.** Two merge runs of one setting (`merge_trial02` and `merge_trial03`) lay 11
  points apart on the brains that choose, so one run says little. `--run A B C` takes several runs as one set: each makes its choice as
  above, the set's rule is the found rule with the highest score on the brains that choose, and
  `--test` tests that rule alone, once for the set. Every member's `summary.json` names the set
  and the run whose rule it is; a run is in one set at most, `--test` tests no other run of a set,
  and a set that cannot be one is refused before anything is evaluated. The more solutions a choice
  sees, the more its best score flatters, so a set's number is the one of the test.
  `--test-member` (2026-12-03, at the user's word) tests the found rule of one other member, once
  and after the set's test, for a comparison run by run with runs that were each tested by
  themselves. The member's summary, `results/hidden_use.log` and the name of the test brain in
  the member's two figures say that its test stands beside the set's; the set's rule and result
  stay those of the run named, and each such test is one more look at the test brain.

The chain was rehearsed once on the search brains alone (2026-12-02; in a scratch results folder
that held no other brain, two of them as the search brains, one in the place of the brains that
choose and one in the place of the test brain): two runs chosen and taken as a set, the set's
rule tested, every refusal. On the brains that choose themselves it was used once, for the set
`merge_trial04` to `merge_trial06` (2026-12-02 and 12-03; deleted since): the fifteen solutions
scored again gave their recorded scores, each run found a rule, and the set's rule was tested
once. `--test-member` was used for that set's two other members, after five refusals had been
tried on the set's records (`--test` for a member; `--test-member` for the set's own rule, for an
earlier run, for two runs and together with `--test`): each stopped before anything was
evaluated, and the summaries and the log of hidden use stayed the same bytes.

The AIDE search of `split_trial01` took 2 h 46 min for 40 steps, the scoring again and the choice
1 h 55 min, the test 4 minutes. The ShinkaEvolve search of `split_trial02` took 4 h 5 min for 40
programs, the scoring again 1 h 21 min, the choice 2 h 53 min and the test 9 minutes: its rules
take twice as long on a brain (33 minutes on 794491, the largest), and in those two runs
`choose_and_test.py` evaluated one solution after another. The AIDE search of `split_trial03` took
1 h 48 min, the scoring again 6 minutes, the choice 15 minutes and the test 5 minutes, with five
solutions at a time (below). The ShinkaEvolve searches of `split_trial04` and `split_trial05`, 100
programs each and the two side by side on one node, took 8 h 3 min and 7 h 34 min; the scoring
again 10 and 9 minutes, the choice 19 and 18 minutes and the test 5 and 6 minutes, one chain after
the other. The ShinkaEvolve merge searches, each on 4 cores of a node of its own:
`merge_trial13` to `merge_trial16` took 2 h 58 min and 2 h 37 min with 40 programs and
5 h 36 min and 5 h 58 min with 80, the scoring again and the choice of five solutions one after
another (`--jobs 1`) 60, 38, 46 and 58 minutes, and the test 2 minutes;
`merge_trial17` to `merge_trial19` 1 h 54 min, 2 h 35 min and 1 h 57 min, 34, 49 and 31 minutes
and under 2 minutes; the six of 80 programs after them 3 h 41 min to 5 h 32 min, 38 to 61
minutes and under 2 minutes (their sections); the three of 200 programs, in jobs of 20 cores,
10 h 15 min to 16 h 51 min, 10 to 20 minutes with five solutions at a time and under 3 minutes
(their section).
The summary and both figures can be
made at any stage after the choice (before the test they hold two groups of brains).

**Several solutions at a time** (2026-11-30, after the first two runs). `choose_and_test.py` now evaluates
the solutions of a stage `--jobs` at a time, 5 by default: with four brains a solution that is 20
processes, one per core of the allocation the runs are made on (20 cores, 400 GB). Each solution
is evaluated in a process of its own that calls the evaluator as before, so the evaluator, its
limits and what it stores are unchanged, and `--jobs 1` is the earlier way. The limits are per
brain and by the clock: a solution that fails on a brain beside others is evaluated again by
itself once the others have ended, and that result is its result (the summary lists it under
`again_by_itself`, and `results/hidden_use.log` has a line for it when the brains are those that
choose). The number at a time therefore changes how long a stage takes and the seconds a rule is
measured to take, never a score, unless a rule reads the clock, as that of `split_trial08` does
(its section). The test makes one evaluation at a time.

**A brain outside a search has 10,800 s since 2026-12-09** (`rule_evaluator.TIMEOUT_S`; 3,600 s
until then; at the user's word). In the choice of `split_trial12`, five solutions at a time,
three took 3,048 to 3,421 s on 794491 and two passed 3,600 s there and were evaluated again by
themselves, the chosen one in 2,723 s. The limit holds for the choice, the test, the
evaluator's command line and `combine_runs.py --verify`; inside a search a brain keeps its
900 s, which the task texts name, so nothing a search reads changed. No run was made again.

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
of the 60 minutes a brain then had on 794491 alone: by the rehearsal's figures the chain after a search like that
one would take 1 h 10 min to 1 h 20 min (19 minutes, 40 to 50, and 9 for the test) instead of
4 h 23 min, which is not measured: the chains of `split_trial04` and `split_trial05` took 34 and
33 minutes, but their rules are faster than that one (966 and 819 s on 794491 beside the others,
against 2,005 s alone). One solution on the four brains peaked at 12 and 19 GB in the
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
per run or set of runs, not one in all: every further run or set that reaches its test looks at
794495 again, and its finalists at the brains that choose. The thirteen split runs and the twenty
merge runs kept have done so, each with its choice and its test, and so have twelve merge runs
deleted since: `merge_trial01` (2026-12-01, 40 programs, scored by the 20 um radius the merge
score had until that day; it found no better rule and was deleted at the user's word that day)
and `merge_trial02` to `merge_trial12` (deleted on 2026-12-08; three of them a set, with three
choices, the set's test and, with `--test-member`, the tests of its two other members). Their
lines stay in `results/hidden_use.log`, which has one hundred and thirty-six (forty-four are no run's:
on 2026-12-08 the pairs that the rules of `split_trial07` and `split_trial09` both return were
scored once on the brains that choose, 794495 not used, and that night `combine_runs.py
--choice` counted the same score there again from the two runs' stored candidates; on
2026-12-09 the pairs at least three of the four split rules return were counted once on the
brains that choose and once on 794495, for their figure, and so were, each, the pairs at least
four and at least two of seven split rules return; on 2026-12-10 the nodes at least two of
seven merge rules return were counted once on each, for their figure, and the merge sites of
794495 once, site by site, for the sixteen merge rules, and four of those sites were drawn twice
with the image and the tracings (four times more on 2026-12-11: with each site's kind in its
header, twice with one field in the three rows, and once in boxes of 150 and of 300 um; four
of the sites all sixteen rules reach were drawn once that day) and measured once against the
tracings,
and the merge sites of the four brains that choose were counted the same way, a line a brain,
and that night the fragment at every merge site of those four brains and of 794495 was measured
against the tracings, a line a brain; "The pairs several split rules return"; on 2026-12-15
eight lines: the capsule and the packs of the five by the metric package at `4d3b20a`, the merge
reference lines of that version on the brains that choose, the capsule on 841260 once more with
the 13 neurons of its cache, a check of the 100 tracings the bucket holds for 841260 as
files, and, for the data made again on the bucket's present ground truth, the tracings of 794495
in the bucket's two folders set side by side, the candidate side of 841260 and 794495 with the
three reference lines on the brains that choose, the capsule on the raw SWCs of 794495, and the
rebuilt cache of 841260 against the reference metric; on 2026-12-16 one line, the capsule at
`4d3b20a` on the joined graphs of the brains that choose and on the raw SWCs of the brains
outside the search, for the figures of [`candidate/`](../README.md); on 2026-12-17 seven
lines, the merge sites of 794495 site by site for the runs searched by the newer metric
version, twice, and the fragment at every merge site of the four brains that choose and of
794495 measured against the tracings by that version, a line a brain;
`split_trial12` has four lines, two of them for the solutions evaluated again by themselves), and
the next runs are `merge_trial33` and `split_trial14`.

**Two searches on one node** (2026-11-30, at the user's word; one run a node is the rule
otherwise). `split_trial04` and `split_trial05` ran side by side on the 20-core allocation: a
search evaluates one program at a time, four brains side by side, so two searches hold eight
cores for evaluations. Nothing failed for want of time or memory (0 of 200 programs; the slowest
brain of a program took 181 and 190 s in the median and 611 s at most, of the 900 s allowed). The
seconds of these two searches are measured under that load. The two chains after the searches do
not share the node: each makes 20 processes of its own, so the second search waited with its
choice until the first chain had ended.

**The audit and the replay** (2026-12-01; steps 7 and 8). Both read stored candidates and run no
rule, so they need no engine and no boundary. They are made for the search brains; the brains
that choose and the test brain need the user's word. In step 7 the capsule took 80 to 965 s a
brain and the audit of six lines 7 minutes; the capsule's fragment archives of those runs are
copies of what `candidate/results/` holds and can be deleted. In step 8 `replay_brain.sh` runs
the capsule `REPLAY_JOBS` at a time (5 by default; a run on 802449 holds 15 to 18 GB), leaves a
graph that has its capsule result alone, and deletes the joined graph and the capsule's fragment
archives after each run. The four brains side by side took 28 minutes for the 38 runs of the two
label graphs and 23 minutes for the 24 runs of `joined_at_splits`. The control is one more run:
`bash candidate/discovery/replay_brain.sh --random-place 754610 split_trial04`. Step 9 writes two
cut graphs a brain and runs the capsule on both at once; the four brains side by side took 17
minutes, and 20 for the cuts at the nodes of `merge_trial10` (deleted since with those results;
a run's cuts are kept apart from the first in `results/replay_cuts/<run>/`).

## Results: `split_trial01`, the split trial of 2026-11-29

![Recall and precision of the split rule found by the search beside the declared rule, per brain](figures/split_trial01.png)

The first search, `split_trial01`: 40 steps of AIDE with Claude Opus 5.5 for split, then the
choice and the test. **With the declared rule's number of candidates, the rule it found reaches
more of the capsule's splits on each of the nine brains: 94.4% against 84.6% on the test brain,
92.9% against 85.8% on the four brains the search never saw. For the declared rule's recall it
needs 46% of that number on the test brain and about 60% on the others.** It is one run of one
engine with one model; nothing here says how much a second run would differ (two runs of one
setting were first made with the other engine: "Results: `split_trial04` and `split_trial05`").
The rule returns a ranked list and is judged by its first candidates, so part of what it gains is
the order it gives them (see "What the trial does not show"). The run was made under the name
`split_trial` and renamed the same day, with its folder, logs and figure, so that runs are
numbered. Numbers: `results/runs/split_trial01/summary.md` and `summary.json`.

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
  neurons only; two runs of one setting, made later with the other engine, differ by more than
  such an interval allows ("The runs side by side").
* **Reaching is not repairing.** A split counts as reached when a kept candidate pairs two of the
  segments at its sides. The candidates behind the gain bridge hundreds of micrometres, where the
  cache graph has no fragment (it holds fragments of at least 100 um). Whether a policy can rank
  such candidates is not measured. What the labels of the pools say about them and what joining
  them does was measured on the search brains on 2026-12-01 (section "Where the candidates lie,
  what the labels say of them, and what joining them does"). The pools, labels and evolution runs
  are untouched; what a discovered pool would ask of them is deferred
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
* **Merge was searched later**, once its score had been changed (the sections of the merge
  trials). The code and the task text for it are
  `task_merge.md` and `rules/declared_merge.py`, and its reference lines are in
  `results/references_merge.csv`.

## Results: `split_trial02`, the ShinkaEvolve trial of 2026-11-29 and 30

![Recall and precision of the split rule found by the ShinkaEvolve search beside the declared rule, per brain](figures/split_trial02.png)

The second search, `split_trial02`: 40 programs of ShinkaEvolve with Claude Opus 5.5 for split,
begun from the declared rule, then the choice and the test (both at the user's word). **With the
declared rule's number of candidates, the rule it found reaches 95.6% of the capsule's splits on
the test brain against 84.6%, and 93.7% against 85.8% on the four brains the search never saw.
For the declared rule's recall it needs 35% of that number on the test brain and 53% to 59% on
the others.** It is one run of its setting; two longer runs of this engine followed ("Results:
`split_trial04` and `split_trial05`"). The rule generates about twelve times the candidates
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
  the 60 minutes the evaluator then allowed a brain.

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
engine's check for near-copies was not in use, as it is not under the engine's own settings
(section "Engines"), and nothing else keeps a program from repeating a score.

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
evaluator's report as extended on 2026-11-30, with its two further lines, and the section of the
task text that explains them ("What a search is told after an evaluation"). **With the declared
rule's number of candidates, the rule it found reaches 94.5% of the capsule's splits on the test
brain against 84.6%, and 93.1% against 85.8% on the four brains the search never saw. That is the
rule of `split_trial01` to within 0.14 points on every group of brains, and each interval of the
difference includes zero.** What changed is how the search went: one of its 40 solutions repeats
an earlier score, against nine. Numbers: `results/runs/split_trial03/summary.md` and
`summary.json`, and beside the earlier runs `against_split_trial01.md` and
`against_split_trial02.md` in the same folder.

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

`results/runs/split_trial03/chosen_rule.py`, 189 lines. Each fragment tip gets a direction from up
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
  number of candidates.

## Results: `split_trial04` and `split_trial05`, two ShinkaEvolve trials of 100 programs (2026-11-30 and 12-01)

![Recall and precision of the split rule found by the first ShinkaEvolve search of 100 programs beside the declared rule, per brain](figures/split_trial04.png)

The fourth and fifth searches: 100 programs of ShinkaEvolve with Claude Opus 5.5 for split, each
followed by its choice and its test (at the user's word for all of it, given before the
searches). The settings are those of `split_trial02` but for three things: 100 programs where that
run had 40, the evaluator's report as extended on 2026-11-30 ("What a search is told after an
evaluation"), and a cost limit of 60 USD. The two runs have identical settings and ran side by
side on one node, which makes them the first two runs of one setting. **With the declared rule's
number of candidates their rules reach 96.0% and 95.6% of the capsule's splits on the test brain
against 84.6%, and 94.4% and 94.1% against 85.8% on the four brains the searches never saw. Both
are ahead of the rule of `split_trial02` on the brains that choose, by 0.68 and 0.45 points; on
the test brain one is 0.32 points ahead and the other level with it. The two runs differ from
each other by 0.48, 0.23 and 0.32 points (search brains, brains that choose, test brain), and
each interval of that difference lies off zero: an interval here is over the ground-truth neurons
and does not hold what a second run of the same search changes.** Numbers: `summary.md` and
`summary.json` in `results/runs/split_trial04/` and `results/runs/split_trial05/`; beside other
runs `against_split_trial02.md` and `against_split_trial03.md` in both folders and
`against_split_trial04.md` in the second. The figure is of `split_trial04`; the other run's is
`figures/split_trial05.png`, and the recall of each rule by the number of candidates kept is in
`figures/split_trial04_budget.png` and `figures/split_trial05_budget.png`.

| Recall, mean of the brains | search brains (4) | brains that choose (4) | test brain 794495 |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| the declared family in order of the gap | 0.7899 | 0.8331 | 0.7945 |
| the same pairs in random order | 0.4771 | 0.5366 | 0.4814 |
| chosen rule of `split_trial04` (program 94 of 100) | 0.9402 | 0.9436 | 0.9595 |
| chosen rule of `split_trial05` (program 98 of 100) | 0.9355 | 0.9413 | 0.9563 |
| `split_trial04` minus declared | +0.0954 (+0.0820 to +0.1138) | +0.0860 (+0.0750 to +0.0973) | +0.1135 (+0.0954 to +0.1310) |
| `split_trial05` minus declared | +0.0906 (+0.0771 to +0.1095) | +0.0837 (+0.0728 to +0.0946) | +0.1103 (+0.0929 to +0.1272) |
| `split_trial04` minus the rule of `split_trial02` | +0.0080 (+0.0041 to +0.0123) | +0.0068 (+0.0043 to +0.0092) | +0.0032 (+0.0002 to +0.0065) |
| `split_trial05` minus the rule of `split_trial02` | +0.0032 (+0.0005 to +0.0063) | +0.0045 (+0.0012 to +0.0074) | +0.0000 (-0.0032 to +0.0035) |
| `split_trial05` minus `split_trial04` | -0.0048 (-0.0072 to -0.0021) | -0.0023 (-0.0048 to -0.0001) | -0.0032 (-0.0056 to -0.0003) |

The intervals are those of the other runs: the ground-truth neurons of each brain resampled 2,000
times (64, 44 and 22 neurons); the brains are not resampled, and neither is the search.

| Brain | role | capsule splits | candidates kept (N) | recall, declared | recall, `split_trial04` | recall, `split_trial05` | generated, `split_trial04` | generated, `split_trial05` | precision, declared | precision, `split_trial04` | precision, `split_trial05` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 754610 | search | 3,091 | 401,056 | 0.8732 | 0.9537 | 0.9482 | 1,760,441 | 1,740,699 | 0.7022 | 0.6786 | 0.6909 |
| 754612 | search | 2,754 | 134,265 | 0.8224 | 0.9125 | 0.9078 | 617,714 | 601,661 | 0.5747 | 0.6648 | 0.6640 |
| 754613 | search | 1,955 | 107,076 | 0.8895 | 0.9524 | 0.9488 | 478,538 | 469,175 | 0.6177 | 0.7103 | 0.7178 |
| 802449 | search | 18,678 | 479,867 | 0.7942 | 0.9423 | 0.9370 | 2,282,800 | 2,212,941 | 0.5219 | 0.6324 | 0.6362 |
| 789202 | choice | 10,075 | 29,743 | 0.7515 | 0.9236 | 0.9289 | 115,694 | 122,324 | 0.7362 | 0.8514 | 0.8598 |
| 794491 | choice | 3,848 | 1,343,936 | 0.9176 | 0.9602 | 0.9566 | 5,879,542 | 5,670,168 | 0.5854 | 0.6461 | 0.6388 |
| 794493 | choice | 4,008 | 510,914 | 0.9281 | 0.9668 | 0.9598 | 2,139,397 | 2,094,806 | 0.5724 | 0.6401 | 0.6404 |
| 841260 | choice | 6,406 | 571,197 | 0.8333 | 0.9238 | 0.9198 | 2,296,259 | 2,369,417 | 0.5822 | 0.6492 | 0.6422 |
| 794495 | test | 7,736 | 302,077 | 0.8460 | 0.9595 | 0.9563 | 1,283,722 | 1,286,184 | 0.5669 | 0.6372 | 0.6476 |

On the nine brains together the two rules reach 55,140 and 54,964 of the capsule's 58,551 splits,
the rule of `split_trial02` 54,822 and the declared rule 48,242. Their precision with N kept is
higher than the declared rule's on eight brains (by 6.1 to 11.5 points and by 5.3 to 12.4) and
lower on 754610 (0.679 and 0.691 against 0.702), and 67% to 69% of the candidates they keep are
also the declared rule's. They generate 3.9 to 4.8 and 4.1 to 4.6 times N on a brain (16.9 M and
16.6 M candidates on the nine brains for the 3.88 M that are kept), all of which reach 0.9795,
0.9792 and 0.9853, and 0.9822, 0.9837 and 0.9863 (search brains, brains that choose, test brain).
They have the declared rule's mean recall with 51%, 55% and 31% of N, and with 55%, 59% and 40%.

### The rules

`results/runs/split_trial04/chosen_rule.py`, 870 lines, and
`results/runs/split_trial05/chosen_rule.py`, 721 lines. From the same starting program the two
searches came to one plan: several directions for each tip, taken at different distances behind
it; partners from a search nearby, a search among the tips and probes ahead along the direction;
a further search for the tips that have found nothing convincing; and an order made of many small
corrections, for agreement (both sides propose the pair, several sources found it, each tip is
the other's best) and for competition (a tip's further partners, a segment many tips point at).

* **`split_trial04`.** A tip has three directions, from about 24, 60 and 150 um of path behind
  it, and a curved tip a fourth that carries its turn on. Every tip collects its three best other
  segments within 80 um; other tips up to 500 um away, each lying ahead of the other (cosines
  above 0.7); and segments met by spheres set 90 to 380 um ahead, whose radius grows with the
  distance (25 um plus 0.22 of it). A tip whose best partner costs more than 65, or that has no
  long-range partner, is searched further: spheres 460 to 860 um ahead, spheres along the 150 um
  direction where that one differs from the others (a tip that ends in a hook), and tips up to
  900 um. A partner's cost is its distance times an alignment factor, lower for two tips that
  face each other. A pair is scored by (cost + 4) × (1 + half the partner's rank at its tip),
  long-range partners being ranked among themselves, and the score is adjusted for crowding (many
  segments near the tip, many tips pointing at one segment), for how isolated the tip is, for the
  extent of the two segments, and for tips that are already another tip's mutual best. A pair of
  segments keeps its best row and moves up when both sides propose it, when several sources found
  it or when a sphere met the segment at two distances. The final order fuses four rankings by
  their ranks: this one, one that lifts each tip's best partner beyond 200 um, one that lifts a
  best partner far ahead of the second, and one that lifts long pairs with no third segment in
  the straight corridor between them.
* **`split_trial05`.** A tip has directions from 6, 25 and 50 nodes back: the mean of the first
  two where they agree, otherwise the longer one with the shorter as a second try. Partners are
  the three best other segments within 80 um; other tips among the 48 nearest within 380 um and
  tips 120 to 600 um ahead, the two facing each other; segments met near points 60 to 420 um
  ahead (the twelve nearest nodes within a third of the distance); and, for a tip whose best
  partner so far costs more than 100, segments in wide balls centred 300 and 420 um ahead. A near
  partner's cost is its distance × (1 + half its misalignment); a far partner's is half its
  distance × (1 + its misalignment), with the part of a gap beyond 180 um (250 um for a segment
  met ahead) counted at 45% to 90% according to the alignment and to how free the tip is of other
  segments within 80 um. The costs are then changed in turn: lowered for a pair of segments
  proposed from both sides or by many rows, raised for the further partners of a tip that has a
  cheap best partner, lowered for a partner far ahead of the next one, lowered when each of two
  tips is the other's best (more for a long gap between facing tips), and raised by 12, 35, 70
  and then 40 a rank for the second and later partners of a tip. The pairs are ordered by the
  cost that results.

They differ in how a direction is taken (a length of path, a number of nodes), in the probes
ahead (spheres that widen, the nodes nearest to points of a ray), in the farthest reach (900 um
and about 600 um) and in the last step (four rankings fused, one cost changed in turn). The two
kept lists share 83% to 85% of a group's N candidates, as much as either shares with the list of
`split_trial02` (82% to 84%). On a search brain the rules took 85 to 301 s and 54 to 210 s beside
four other solutions, on 794491 966 and 819 s, and on the test brain, where an evaluation runs
alone, 106 and 89 s against the 232 s of the rule of `split_trial02`.

### What they leave, and where that stands in their lists

With N kept the two rules leave 3,411 and 3,587 of the 58,551 splits without a candidate, the
rule of `split_trial02` 3,729. Their whole outputs leave 1,155 and 934, that rule's 405. So 2,256
and 2,653 splits have a candidate that the rule places after N, 66% and 74% of what each misses,
against 89%: these lists are less than half as long (4.3 N against 11.7 N on the nine brains
together), generate fewer of the errors and have more of them among the first N. For the chosen
program of `split_trial04` the report reads on the search brains, for the errors without a
candidate among the first N (in brackets: in the list after N / not in the list): edges between
two fragments 81 of 6,899 (65 / 16); unlabeled stretches up to 50 um 126 of 10,460 (106 / 20); 50
to 100 um 90 of 3,430 (77 / 13); 100 to 200 um 295 of 3,104 (214 / 81); over 200 um 962 of 2,585
(623 / 339). Stretches over 200 um are 62% of what it leaves there and 72% of what its list does
not hold. Its recall along the list on the search brains: 0.6369, 0.8448, 0.9402, 0.9682 and
0.9792 with 0.25, 0.5, 1, 2 and 4 N; with half of N it stands at the declared rule's recall,
0.8448.

### How the searches went

A hundred programs each in 8 h 3 min and 7 h 34 min, none of which failed
(`results/runs/split_trial04.log`, `split_trial05.log`). The best score on the search brains:

| after programs | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| `split_trial02` | 0.9214 | 0.9246 | 0.9315 | 0.9324 | | | | | | |
| `split_trial04` | 0.9266 | 0.9288 | 0.9329 | 0.9358 | 0.9358 | 0.9362 | 0.9365 | 0.9365 | 0.9388 | 0.9406 |
| `split_trial05` | 0.9264 | 0.9303 | 0.9335 | 0.9337 | 0.9338 | 0.9347 | 0.9351 | 0.9353 | 0.9355 | 0.9355 |

* **After 40 programs both stood above the 0.9324 of `split_trial02`**, by 0.34 and 0.13 points.
  The two runs of one setting were 0.21 points apart there and 0.50 at the end.
* **The 60 further programs added 0.48 and 0.18 points.** In `split_trial05` they came in ten
  small steps, the last at program 87. In `split_trial04` the best stood at 0.9365 from program
  65 to program 83, and four steps then added 0.40 points (programs 84, 92, 94 and 99). They are
  one idea, the direction from 150 um of path behind a tip, for tips that end in a hook. The
  summary after 80 programs recommended "a long-arc direction cone", and program 84 gives its
  reason in the report's terms: "392 + 99 errors have no candidate anywhere in the list". From
  program 65 to program 94 the errors not in the list fell from 543 to 469 on the search brains
  while those in the list after N stayed at 1,082 and 1,085.
* **The lists stayed short.** The list of the best program was about 2 N long after the first
  program, 3 to 3.6 N after the tenth and 4.3 to 4.8 N at the end, and the whole of it reached
  0.975 to 0.982 from the thirtieth program on; the list of `split_trial02` grew to 10 to 13 N
  and 0.991. Of the errors a program missed with N kept, a
  quarter to two fifths were not in its list (means of twenty programs: 31% to 39% in
  `split_trial04`, 25% to 31% in `split_trial05`) and the rest stood after N.
* **The recommendations use the report.** Of the 20 recommendations the summaries gave after 10
  and 20 programs of the two runs, 12 cite one of the two figures the report had gained on
  2026-11-30, such as "the 835 long stretches and 247 stretches of 100–200 µm that are in the list
  but beyond N, where recall rises from 0.9266 at N to 0.9637 at 2N" or "the 403 never-listed
  >200 µm stretches". Three ask for more reach, each naming the errors not in the list as its
  target and two of them for the unresolved tips alone; one says of a steeper penalty by rank
  that it "needs no new reach and so costs no ceiling" (a reading of their text; in
  `split_trial02` 14 of 20 asked for more reach).
* **Repeats did not become rarer.** 16 programs of each run scored as an earlier one (in
  `split_trial04` two of the 16 only to within the 5e-7 the count allows, so 14 are identical),
  3 and 7 of them among the first 40, where `split_trial02` had 9.
* **The kinds of change**: 65 and 56 patches, 27 and 31 rewrites, 8 and 13 crossovers.

`choose_and_test.py` scored the ten best recorded programs of each run again, five at a time: all
twenty scores equal the recorded ones, and no program had to be evaluated again by itself. The
five best of `split_trial04` scored 0.94349, 0.94359, 0.94361, 0.94359 and 0.94330 on the brains
that choose (programs 99, 100, 94, 96 and 92), 0.0003 apart; program 94 was chosen, which is
0.0003 behind program 99 on the search brains. Those of `split_trial05` scored 0.94100, 0.94095,
0.94128, 0.94118 and 0.94107 (programs 87, 99, 98, 92 and 85), again 0.0003 apart, and program 98
was chosen. As in every run to that day the choice among the finalists decided nothing.

By the engine's accounting `split_trial04` cost 41.45 USD (31.35 for the 100 proposals and 10.10
for the eleven summaries) and `split_trial05` 37.03 USD (28.16 and 8.88): 0.31 and 0.28 USD a
proposal against 0.24 in `split_trial02`. Evaluations took 382 and 359 of the 483 and 454 minutes
and the waiting for proposals 98 and 91. A search of 100 programs had been put at 13 hours from
the pace of `split_trial02` after its twentieth program; the slowest brain of a program took
about three minutes here (181 and 190 s in the median) where the later programs of
`split_trial02` took over seven.

### What the two trials do not show

* **What the length is worth outside the search.** On the search brains the programs after the
  fortieth added 0.48 and 0.18 points. Outside the search a run has its chosen program alone, so
  what the program chosen after 40 would have reached there is not known. Both rules are ahead of
  that of `split_trial02` on the brains that choose (0.68 and 0.45 points) and one of them on the
  test brain (0.32 and 0.00), but that run differs from them in two things, the length and the
  report, and is one run.
* **A spread.** Two runs give one difference, 0.48, 0.23 and 0.32 points. That is enough to say
  that a difference of this size between two runs proves nothing about what was changed between
  them, and not enough to say how large the spread is.
* **What the report did.** The recommendations cite its figures and the lists stayed short, and
  the late gain of `split_trial04` was aimed at errors the report had counted as not in the list.
  Whether a search with the old report and 100 programs would have done as well was not run.
* **Where the rules differ from that of `split_trial02`.** Brain by brain both gain most on the
  three search brains that are not of the `segment_09` model (0.5 to 1.1 points) and on 789202
  (1.6 and 2.2); on 794491 and 794493 the first gains half a point and the second nothing (+0.2
  and -0.2). On 802449, 841260 and 794495, where the rule of `split_trial02` had its gain over
  AIDE's, the three ShinkaEvolve rules lie within 0.6 points of each other. Why was not looked
  into.
* The rest as for `split_trial01`: one model, reaching is not repairing, no search for another
  number of candidates.

## The runs side by side

This section is about the five split runs searched with N kept; the merge runs are set side by
side in their own two sections, and the eight split runs of 2026-12-08 and 12-09 in their two. `compare_runs.py <run> <run>` sets two runs side by side, counted from the stored outputs
of their chosen rules; no rule is run for it. Its outputs are kept in the later run's folder:
`results/runs/split_trial02/against_split_trial01.md`, `against_split_trial01.md` and
`against_split_trial02.md` of `results/runs/split_trial03/`, `against_split_trial02.md` and
`against_split_trial03.md` of `results/runs/split_trial04/` and of `results/runs/split_trial05/`,
and `against_split_trial04.md` of the last.

| Recall with N candidates, mean of the brains | search brains | brains that choose | test brain |
|---|---|---|---|
| declared rule | 0.8448 | 0.8576 | 0.8460 |
| `split_trial01` (AIDE, solution 40 of 40) | 0.9286 | 0.9292 | 0.9442 |
| `split_trial02` (ShinkaEvolve, program 39 of 40) | 0.9323 | 0.9368 | 0.9563 |
| `split_trial03` (AIDE with the extended report, solution 39 of 40) | 0.9292 | 0.9305 | 0.9448 |
| `split_trial04` (ShinkaEvolve with the extended report, program 94 of 100) | 0.9402 | 0.9436 | 0.9595 |
| `split_trial05` (the setting of `split_trial04` again, program 98 of 100) | 0.9355 | 0.9413 | 0.9563 |
| `split_trial02` minus `split_trial01` | +0.0037 (-0.0020 to +0.0096) | +0.0077 (+0.0047 to +0.0107) | +0.0122 (+0.0061 to +0.0177) |
| `split_trial03` minus `split_trial01` | +0.0006 (-0.0050 to +0.0061) | +0.0014 (-0.0020 to +0.0047) | +0.0006 (-0.0044 to +0.0054) |
| `split_trial03` minus `split_trial02` | -0.0031 (-0.0065 to +0.0003) | -0.0063 (-0.0083 to -0.0044) | -0.0115 (-0.0163 to -0.0064) |
| `split_trial04` minus `split_trial02` | +0.0080 (+0.0041 to +0.0123) | +0.0068 (+0.0043 to +0.0092) | +0.0032 (+0.0002 to +0.0065) |
| `split_trial05` minus `split_trial02` | +0.0032 (+0.0005 to +0.0063) | +0.0045 (+0.0012 to +0.0074) | +0.0000 (-0.0032 to +0.0035) |
| `split_trial04` minus `split_trial03` | +0.0111 (+0.0068 to +0.0158) | +0.0131 (+0.0096 to +0.0166) | +0.0147 (+0.0103 to +0.0190) |
| `split_trial05` minus `split_trial03` | +0.0063 (+0.0027 to +0.0108) | +0.0107 (+0.0070 to +0.0142) | +0.0115 (+0.0072 to +0.0161) |
| `split_trial05` minus `split_trial04`: one setting, two runs | -0.0048 (-0.0072 to -0.0021) | -0.0023 (-0.0048 to -0.0001) | -0.0032 (-0.0056 to -0.0003) |

The interval is over resampled ground-truth neurons, with the draws that give each run's
difference to the declared rule as its summary has it. The rules of the two AIDE runs are alike
on every group of brains, and the rules of the three ShinkaEvolve runs are ahead of both on every
group: by 0.3 to 1.2 points on the search brains, 0.6 to 1.4 on the brains that choose and 1.2 to
1.5 on the test brain.

**The last row is what an interval of this table does not hold.** `split_trial04` and
`split_trial05` are two runs of one setting, and their rules differ by 0.48, 0.23 and 0.32 points
with every interval off zero. An interval says how far a difference depends on which neurons
were traced. It does not say what another run of the same search would give. The one pair of
runs that measures that differs on the test brain by as much as the rule of `split_trial02` does
from the better of the two (0.32 points), and on the brains that choose by 0.23 points, where
that rule lies 0.45 and 0.68 behind.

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

**`split_trial04` and `split_trial05` beside `split_trial02`, and beside each other.**

| Brain | role | `split_trial02` | `split_trial04` | `split_trial05` | `split_trial05` minus `split_trial04` | whole output, `split_trial04` (times N) | whole output, `split_trial05` (times N) | seconds, `split_trial04` | seconds, `split_trial05` |
|---|---|---|---|---|---|---|---|---|---|
| 754610 | search | 0.9437 | 0.9537 | 0.9482 | -0.0055 | 0.9799 (4.39) | 0.9822 (4.34) | 251 | 184 |
| 754612 | search | 0.9016 | 0.9125 | 0.9078 | -0.0047 | 0.9626 (4.60) | 0.9670 (4.48) | 102 | 61 |
| 754613 | search | 0.9417 | 0.9524 | 0.9488 | -0.0036 | 0.9908 (4.47) | 0.9923 (4.38) | 85 | 54 |
| 802449 | search | 0.9422 | 0.9423 | 0.9370 | -0.0054 | 0.9847 (4.76) | 0.9873 (4.61) | 301 | 210 |
| 789202 | choice | 0.9074 | 0.9236 | 0.9289 | +0.0054 | 0.9708 (3.89) | 0.9807 (4.11) | 22 | 15 |
| 794491 | choice | 0.9550 | 0.9602 | 0.9566 | -0.0036 | 0.9860 (4.37) | 0.9870 (4.22) | 966 | 819 |
| 794493 | choice | 0.9618 | 0.9668 | 0.9598 | -0.0070 | 0.9870 (4.19) | 0.9893 (4.10) | 345 | 242 |
| 841260 | choice | 0.9230 | 0.9238 | 0.9198 | -0.0041 | 0.9732 (4.02) | 0.9777 (4.15) | 321 | 269 |
| 794495 | test | 0.9563 | 0.9595 | 0.9563 | -0.0032 | 0.9853 (4.25) | 0.9863 (4.26) | 106 | 89 |

* **Two runs of one setting, half a point apart.** The first run's rule is ahead on eight brains
  by 0.3 to 0.7 points and the second's on 789202 by 0.5. With N kept 327, 259 and 62 splits
  are reached by the first rule alone and 190, 245 and 37 by the second alone (search brains,
  brains that choose, test brain), and 1,364, 1,299 and 276 by neither. The second rule
  generates more of the errors (its whole output leaves 934 of the 58,551 splits, the first's
  1,155) and has fewer of them among its first N (3,587 left against 3,411).
* **Beside the rule of `split_trial02`: ahead outside the search on the brains that choose.**
  Both intervals lie above zero there (0.68 and 0.45 points). On the test brain the first rule is
  0.32 points ahead with an interval that begins at +0.0002, and the second reaches exactly as
  many splits as the rule of `split_trial02`, 7,398 of 7,736, though not the same ones: 56 are
  reached by each alone.
* **Shorter lists that hold fewer of the errors and place more of them within N.** 4.3 N
  against 11.7 N on the nine brains; the whole outputs leave 1,155 and 934 splits against 405,
  the first N 3,411 and 3,587 against 3,729.
* **A second rule's list still adds no more than further candidates of the first.** The kept
  lists of the two runs share 83% to 85% of N. Together they are 1.15 to 1.17 N and reach 0.9474,
  0.9518 and 0.9643; the rule of `split_trial04` alone with as many candidates reaches 0.9482,
  0.9512 and 0.9641.
* **Less computing than the rule of `split_trial02`.** 15 to 966 s a brain beside four other
  solutions against 14 to 2,005 s alone; on the test brain 106 and 89 s against 232.

![The split searches step by step](figures/split_search_progress.png)

**The searches step by step** (`plot_trial.py --progress` with the five runs, from each engine's
own record of its search; set the way a paper's figures are since 2026-12-01, at the user's word,
in the face of the other figures). Panel a: a dot is a solution at the score the
search was given for it, the mean recall of the search brains with N candidates kept, and a line
is the best so far, dashed for AIDE and solid for ShinkaEvolve; a star is the solution chosen
afterwards and the dotted line the declared rule. Each panel names its N, the number of
candidates the declared rule produces on a brain: 107 K to 480 K on a search brain (401,056,
134,265, 107,076 and 479,867), 29.7 K to 1.34 M on a brain that chooses (29,743, 1,343,936,
510,914 and 571,197) and 302 K on the test brain (302,077). After ten solutions `split_trial01`
had 0.9152, `split_trial02` 0.9214 and `split_trial03` 0.8985, against the declared rule's 0.8448.
The thirty that followed
added 1.35, 1.10 and 3.07 points, 0.69 of ShinkaEvolve's in one step (program 26), and the last
ten 0.1 point or less in every one of the three. The two runs of 100 programs had 0.9266 and
0.9264 after ten, 0.9358 and 0.9337 after forty and 0.9406 and 0.9355 at the end: their last
sixty programs added 0.48 and 0.18 points, and 0.40 of the first run's came after program 83.
Solutions that scored as an earlier one are not marked; there were nine, nine, one, 16 and 16 of
them (the table the script prints has the counts). These are the searches' own scores, which only
rise along a line. The four other panels are the brains outside the search: b and c the four
brains that choose, by the mean of their recalls (a row added on 2026-12-06 at the user's word),
d and e the test brain. Each row has a scale of its own that begins above the declared rule's
recall there, 0.8576 and 0.8460, so that rule is named under the stars and not drawn. A run has
one solution in these panels, its chosen one: the test brain is used once per run, and of the
five solutions a choice measures on the brains that choose the chosen one alone is drawn. So
each panel holds a star a run, on an axis of runs, and no line. In b and d the first N of a list
are kept, as in a: 0.9292, 0.9368, 0.9305, 0.9436 and 0.9413 on the brains that choose, and
0.9442, 0.9563, 0.9448, 0.9595 and 0.9563 on the test brain. In c and e everything a rule
generates is kept: 0.9736, 0.9932, 0.9651, 0.9792 and 0.9837 from lists 3.7, 11.1, 5.7, 4.1 and
4.1 times N long in the mean of the four brains, and 0.9780, 0.9942, 0.9712, 0.9853 and 0.9863
from lists 3.8, 11.5, 5.5, 4.2 and 4.3 times N long, the number under each star; the declared
rule generates N and stays at 0.8576 and 0.8460. A longer list always reaches more, and no
search was scored on it. How the other solutions of a search do on the test brain is not known;
it would take running each of them there.

**What the comparison cannot say.** Four settings have been run: AIDE, ShinkaEvolve with 40
programs, AIDE with the extended report, and ShinkaEvolve with that report and 100 programs; the
last twice, the others once. The first two differ in more than the engine: where the search
starts (the declared rule as the first program, or as an example in the task text), the model's
reasoning (effort `high` against no setting; section "Engines"), the requests (91 against 80),
their cost (12.8 against 9.6 USD) and the time (4 h 5 min against 2 h 46 min).
The two AIDE runs differ in the report and ended 0.06 to 0.14 points apart, which is either a
small spread between runs of this engine or two larger things that cancel; one pair cannot tell.
The two runs of 100 programs have one setting and ended 0.2 to 0.5 points apart. So a difference
of that size between two ShinkaEvolve runs cannot be given to what was changed between them. On
the test brain that covers everything the two runs have over `split_trial02` (0.32 and 0.00
points). On the brains that choose they are 0.68 and 0.45 points ahead where the pair differs by
0.23, and on the search brains 0.80 and 0.32 where it differs by 0.48: more than the one
difference measured, which is itself a single pair, and what was changed there is two things at
once, the length and the report. Every ShinkaEvolve rule is ahead of every AIDE rule on every
group of brains, outside the search by 0.6 to 1.5 points where the two runs of one setting differ
by 0.2 and 0.3. That is five runs speaking for this engine with this model on this task and not a
measurement of the engines: they differ in more than the search (above), and three of the five
runs are longer or told more. 794495 had then been the test brain of five runs. Setting the runs
side by side on it describes them; choosing between runs by it would make it a brain that
chooses.

## What a cut beside a merge site does (2026-12-01)

Until 2026-12-01 the merge score counted a site as reached when a kept node of its segment lay
within 20 um, the radius `candidate/` had chosen. The capsule's own rule is wider
(`MergeCountMetric`): a merge is a part of a fragment that runs more than 10 um from the neuron
and ends in a tip more than 100 um from it, the fragment having followed the neuron for at least
50 um of cable. Measured on the four search brains (262 capsule merge sites; `replay_cuts.py`):
every site with a declared candidate of its segment within 150 um was cut at the nearest one as
`evaluation/cut_merge_sites.py` cuts (`remove`, 12 um of path around the candidate), the sites
with a candidate within 20 um and the others on two separate graphs, and the capsule was run on
each cut graph. No rule was run and no label read.

| Cut from the site | Sites cut | Merge gone | Found at another node | Still found |
|---|---:|---:|---:|---:|
| up to 20 um (the sites the score counted as reached) | 181 | 173 | 4 | 4 |
| 20 to 50 um | 28 | 28 | 0 | 0 |
| 50 to 100 um | 9 | 3 | 0 | 6 |
| 100 to 150 um | 1 | 0 | 0 | 1 |

A merge is gone when the capsule finds no site within 20 um on the cut graph (one to one) and no
other site of the segment within 60 um; the latter is "found at another node".

* **A cut 20 to 50 um from a site removes the merge every time**, where the 20 um score counted
  the site as missed. Along the fragment the merge is gone with the cut up to 63 um of path away
  (31 of 31 sites) and still found from 72 um (7 of 7): the cut then leaves the stray part less
  than 50 um of the neuron, which the capsule does not count as following it.
* **Cut at their nearest declared candidate, 204 of the 262 sites are gone (78%).** The 20 um
  score counted 181 as reached (69%), and 8 of those stay, all at branching nodes: three were cut
  on an arm 17 to 19 um from the branch point, which leaves the other arms together.
* **The cuts cost little by the capsule.** The 38 cuts beside missed sites: merges 262 to 230, 36
  more splits, no new merge site, merged edges down and edge accuracy up on every brain. The 181
  cuts at reached sites: merges 262 to 89 and 1.4 more splits a cut.

**The merge score made from it** (the user's decision of that day). A site is reached by a kept
node at which a cut removes its merge: within 12 um of path of a site that is a branch point,
which is what the cut itself deletes; on the same unbranched path within 50 um of any other site,
up to the first branch point on either side. `candidate/merge_reach.py` lists those nodes per
site, `candidate/` counts by them as well, and the packs hold the list (`truth/merge_reach.csv`).
The same cuts by this score:

| The cut's node | Sites cut | Merge gone | Found at another node | Still found |
|---|---:|---:|---:|---:|
| reaches the site by the score | 200 | 195 | 4 | 1 |
| does not | 19 | 9 | 0 | 10 |

* **By the score the declared rule reaches 200 of the 262 sites of the search brains** (181 by
  the 20 um radius): mean recall of the brains 0.8166 (0.7080 before), 0.7663 on the brains that
  choose (0.7108) and 0.8415 on the test brain (0.8171). Merge figures of before that day do not
  compare with later ones.
* **It leaves out some cuts that work**: 9 of the 19 it does not count removed the merge, 8 of
  them 50 to 63 um along the path. A cut on the straying arm beside a branch point is not counted
  either; telling the arms apart takes ground truth.
* **Not shown**: the 43 sites without a declared candidate within 150 um; a cut on the stray side
  of a site (6 of the 38 cuts beside sites, 5 of them removed the merge); any brain outside the
  search, where the definition is applied without having been tested. On 2026-12-04 cuts were
  made at the nodes of a found rule, which lie within reach of 59 of the 62 sites the declared
  rule misses, for 19 of them off the neuron: 58 of the 59 merges were gone (the rule of
  `merge_trial10`; the run and those cuts were deleted on 2026-12-08).

**The same replay by the metric package at `4d3b20a` (2026-12-15).** The newer version finds
merges by another search and counts 561 sites on the four search brains ("The task"). Before a
search reads that truth the replay was made again with it (`replay_cuts_brain.sh <brain> "" new`,
`replay_cuts.py --summarize --metric new`; `results/replay_cuts_4d3b20a/`): the version's sites,
the same cut at the nearest declared candidate, the cut graphs judged by the capsule with
`4d3b20a`.

| The cut's node | Sites cut | Merge gone | Found at another node | Still found |
|---|---:|---:|---:|---:|
| reaches the site by the score | 372 | 371 | 1 | 0 |
| does not | 75 | 39 | 0 | 36 |

* **The reach distances hold for the new version**: the cut removed the merge at 371 of the 372
  sites the score counts as reached, so `merge_reach.py` is applied to its sites as it stands.
* **They leave out more cuts that work than before**: 39 of the 75 cuts the score does not
  count. Of the sites cut 20 to 150 um away, the merge was gone at 55 of the 56 cut within 50 um
  of path along the fragment, at 29 of 42 cut 50 to 100 um away and at 8 of 24 cut 100 to 200 um
  away (8 of 13 and 0 of 1 by the capsule's own version). Why a cut that far removes a merge of
  this version was not looked at.

## Earlier merge trials, deleted: `merge_trial02` to `merge_trial12` (made 2026-12-01 to 12-05, deleted 2026-12-08)

Eleven ShinkaEvolve searches made while the merge score was being settled, each by a score that
is no longer in use ("The task"). At the user's word of 2026-12-08 they were deleted with all
they wrote: the runs' folders and logs, their figures and the figure of the searches at the price
for every N, their four sections of this document, and the cuts made at the nodes of the rule of
`merge_trial10`. Kept are this record, their lines in `results/hidden_use.log` (the brains that
choose and the test brain were used for every one of them), and the sections and figures as the
repository's history has them (commit `c923b09`). From the runs' summaries, read before the
deletion: the chosen rule's score less the declared rule's, by the score the run was searched
with, one number for each run.

| runs | searched by | programs | search brains | brains that choose | test brain |
|---|---|---|---|---|---|
| `02`, `03` (2026-12-01) | the recall with N kept | 40 | +0.0674, +0.1077 | -0.0403, +0.0724 | +0.0122, +0.0732 |
| `04` to `06` (12-02), chosen as one set | the mean of the recalls with 0.25, 0.5, 1 and 2 N kept | 40 | +0.0892, +0.1406, +0.1165 | +0.0997, +0.1088, +0.1095 | +0.0244, +0.0671, +0.0396 |
| `07` to `10` (12-03) | all a rule returns less 0.05 for every N | 40, 40, 80, 80 | +0.0707, +0.0954, +0.0674, +0.1358 | +0.0536, +0.1000, +0.0471, +0.1252 | +0.0547, +0.0403, +0.0720, +0.0408 |
| the same four, read by the present price | | | +0.0708, +0.0942, +0.0667, +0.1407 | +0.0567, +0.1086, +0.0479, +0.1430 | +0.0578, +0.0568, +0.0665, +0.0754 |
| `11`, `12` (12-05), with the findings | the same price | 40 | +0.1115, +0.1129 | +0.0730, +0.0532 | +0.0341, +0.0040 |
| the same two, read by the present price | | | +0.1129, +0.1171 | +0.1018, +0.1015 | +0.0537, +0.0449 |

"Read by the present price" is arithmetic on the summaries (a brain's recall and the number of
nodes a rule returns there, worked out on 2026-12-06): no search and no choice was made by that
price. Two things of these runs are used further down. In `11` and `12`, the first searches with
the findings in their task text, the model's account of a program names an item of the findings
by its number in 20 and 21 of the 40 programs, and in none of the 240 programs of `07` to `10`:
the section was used, from the first program on. And the rule of `merge_trial10`, found without
the findings, has +0.1430 on the brains that choose by the present price, more than any rule
found since.

## Results: `merge_trial13` to `merge_trial16`, four merge trials scored by the price for a share of a brain's nodes, with the findings in their task text (2026-12-06 and 12-07)

![The seven merge searches of 2026-12-06 and 12-07 step by step on the search brains by the recall of all a rule returns less 0.04 for every 1% of a brain's nodes, four with the findings of an exploration in their task text and three without, and their chosen rules on the brains that choose (the mean of the four) and on the test brain](figures/merge_search_progress_nodes.png)

The figure is drawn as the one of the split runs ("The runs side by side"), the row of the
brains that choose included (panels b and c, the mean of the four; d and e are the test brain),
with two differences: panel a is the score, and the declared rule lies within the scale of
panels b to e and is drawn there as a line. It holds seven runs: the four of this section and
the three of the next, which were searched by the same score without the findings. Until
2026-12-08 panels b to e also held, as grey stars, the six searches scored at 0.05 for every N,
`merge_trial07` to `merge_trial12`, which were deleted that day ("Earlier merge trials,
deleted"); what this section says of "the six" was read from their records before.

Four ShinkaEvolve searches with Claude Opus 5.5 and identical settings but for their length,
`merge_trial13` and `merge_trial14` of 40 programs and `merge_trial15` and `merge_trial16` of 80:
the engine set as before, the merge score of 2026-12-06 (the recall of all a rule returns less
0.04 for every 1% of a brain's nodes; "The task"), of which they are the first searches, the
report that follows it, and `--findings candidate/discovery/findings_merge.md` as
`merge_trial11` and `merge_trial12` had it. Their task text has 22,431 characters and differed
from that of `merge_trial12` (21,946) in the passages of the price alone, 25 lines gone and 30
new; the `task.md` of each run has the SHA-256 of the text that was expected (code of commit
`e8994f0`). The user's words for the first two: "launch 2 more run on merge search, with useig
the evidence, run them seprately and run hte completely workflow, including the final figure
generation, run with 40 steps"; "the evidence" was read as the findings of the exploration, and
that reading was told to the user at the launch. For the last two, while those ran (their jobs
began 46 minutes after the first two's): "launch 2 more, again as sepearte process, do the whole
pipeline, but this time run with 80 runs". Each
was chosen and tested by itself, so the test brain was looked at four
more times. Each ran as one batch job on a node of its own (the self-test with `--api` and the
findings, the check of the task text, the search, the choice with `--jobs 1`, the test). Mean of
a group's brains: the score, in brackets the recall of all the rule returns, and the share of a
brain's nodes its list is, which is what the price of these runs is charged on:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7676 (0.8166), 1.23% | 0.7233 (0.7663), 1.08% | 0.8166 (0.8415), 0.62% |
| `merge_trial13` (program 37 of 40) | 0.8850 (0.9352), 1.26% | 0.8104 (0.8673), 1.42% | 0.8483 (0.8902), 1.05% |
| `merge_trial14` (program 4 of 40) | 0.8787 (0.9429), 1.61% | 0.8244 (0.8937), 1.73% | 0.8466 (0.9024), 1.40% |
| `merge_trial15` (program 74 of 80) | 0.8789 (0.9306), 1.29% | 0.8229 (0.8802), 1.43% | 0.8441 (0.8902), 1.15% |
| `merge_trial16` (program 69 of 80) | 0.8967 (0.9506), 1.35% | 0.8581 (0.9162), 1.45% | 0.8780 (0.9268), 1.22% |
| `13` minus declared, by the score | +0.1174 (+0.0757 to +0.1806) | +0.0871 (+0.0447 to +0.1265) | +0.0317 (-0.0171 to +0.0983) |
| `14` minus declared, by the score | +0.1111 (+0.0699 to +0.1721) | +0.1011 (+0.0569 to +0.1465) | +0.0300 (-0.0176 to +0.0867) |
| `15` minus declared, by the score | +0.1114 (+0.0686 to +0.1751) | +0.0996 (+0.0567 to +0.1430) | +0.0275 (-0.0213 to +0.0941) |
| `16` minus declared, by the score | +0.1291 (+0.0829 to +0.1944) | +0.1349 (+0.0924 to +0.1817) | +0.0614 (+0.0031 to +0.1201) |
| `13` minus declared, by the recall | +0.1185 (+0.0768 to +0.1817) | +0.1010 (+0.0586 to +0.1404) | +0.0488 (+0.0000 to +0.1154) |
| `14` minus declared, by the recall | +0.1263 (+0.0850 to +0.1873) | +0.1274 (+0.0832 to +0.1727) | +0.0610 (+0.0133 to +0.1176) |
| `15` minus declared, by the recall | +0.1139 (+0.0712 to +0.1776) | +0.1138 (+0.0709 to +0.1572) | +0.0488 (+0.0000 to +0.1154) |
| `16` minus declared, by the recall | +0.1340 (+0.0878 to +0.1992) | +0.1499 (+0.1074 to +0.1968) | +0.0854 (+0.0270 to +0.1441) |
| length of the list in N: `13`, `14`, `15`, `16` | 1.05, 1.38, 1.10, 1.16 | 1.87, 2.21, 1.88, 1.92 | 1.69, 2.24, 1.86, 1.96 |
| recall of the first N of the list: `13`, `14`, `15`, `16` | 0.9213, 0.8980, 0.9167, 0.9096 | 0.8423, 0.8356, 0.8299, 0.8397 | 0.8902, 0.8780, 0.8659, 0.9024 |
| sites without a candidate: declared, `13`, `14`, `15`, `16` | 62, 28, 25, 31, 24 of 262 | 89, 49, 42, 52, 35 of 493 | 13, 9, 8, 9, 6 of 82 |

The intervals are over resampled ground-truth neurons, as in the sections above. Per brain:
[merge_trial13](figures/merge_trial13.png), [merge_trial14](figures/merge_trial14.png),
[merge_trial15](figures/merge_trial15.png), [merge_trial16](figures/merge_trial16.png); by the
number of candidates kept: [merge_trial13](figures/merge_trial13_budget.png),
[merge_trial14](figures/merge_trial14_budget.png), [merge_trial15](figures/merge_trial15_budget.png),
[merge_trial16](figures/merge_trial16_budget.png). They are the two figures of a run, with the
words of this price.

Four readings were fixed at the launch of the first two, before any of the searches had ended:
the best score on the search brains at equal numbers of programs; the
chosen rules outside the search by the score less the declared rule's, beside the six rules
searched at 0.05 for every N as their record reads them by this price; the length of the lists by
brain, in N and as a share of the nodes, above all on 789202, 841260 and 794495, where the price
for every N took the gain of `merge_trial11` and `merge_trial12`; and which items of the findings
the programs cite and the chosen rules hold. `merge_trial15` and `merge_trial16` are also read at
their first 40 programs, as these stand in searches set to 80.

* **All four found a rule. Outside the search `merge_trial16` stands near the top of the ten
  rules scored by all they return, and the three others in their lower half.** On the brains
  that choose they score 0.8104, 0.8244, 0.8229 and 0.8581 against the declared rule's 0.7233,
  each with its interval above zero: +0.0871, +0.1011, +0.0996 and +0.1349, where the six read by
  this price have +0.0479 to +0.1430; `merge_trial16` is the second of the ten there, behind
  `merge_trial10`, and the three others the sixth to eighth. On the test brain they score
  0.8483, 0.8466, 0.8441 and 0.8780 against 0.8166: +0.0317, +0.0300 and +0.0275, each with an
  interval that includes zero and each under the lowest of the six (+0.0449 to +0.0754), and
  +0.0614 for `merge_trial16`, with an interval from +0.0031 up, the third of the ten. They
  reach 73, 74, 73 and 76 of its 82 sites, the declared rule 69 and the six 74 to 78, with lists
  of 1.05% to 1.40% of its nodes, where the declared rule's is 0.62% and those of the six are
  0.48% to 1.63%; one site is 0.012 of that brain's recall. Every one of the twenty solutions
  scored again gave its recorded score. In each run the best program of the search is not the
  one chosen: of the programs a run sent to the choice it is the lowest on the brains that
  choose in `merge_trial14` and `merge_trial15` (programs 17 and 75, 0.8061 and 0.8164 against
  the chosen 0.8244 and 0.8229), the second lowest in `merge_trial13` (38, 0.8061 against
  0.8104) and 0.0005 under the chosen one in `merge_trial16` (80, 0.8576 against 0.8581). The
  programs that went to the choice lie within 0.01 of one another there in `merge_trial13` and
  `merge_trial15`, within 0.02 in `merge_trial14` (the four of its own: its search set four new
  bests, and the fifth that went to the choice was the declared rule it started from), and in
  two groups in `merge_trial16`: programs 63, 65 and 68 at 0.8356 to 0.8359, programs 69 and 80
  at 0.8581 and 0.8576.
* **On the search brains the four lie within 0.015 at 40 programs, and of the two long searches
  one ends above both short ones and one under both.** The best score after a number of
  programs (the declared rule scores 0.7676):

  | programs | `13` | `14` | `15` | `16` |
  |---:|---:|---:|---:|---:|
  | 1 | 0.8297 | 0.8716 | 0.8403 | 0.8403 |
  | 10 | 0.8706 | 0.8787 | 0.8692 | 0.8817 |
  | 20 | 0.8799 | 0.8887 | 0.8750 | 0.8871 |
  | 30 | 0.8803 | 0.8887 | 0.8750 | 0.8890 |
  | 40 | 0.8864 | 0.8887 | 0.8756 | 0.8903 |
  | 60 | | | 0.8776 | 0.8927 |
  | 80 | | | 0.8804 | 0.8975 |

  `merge_trial14` started highest, with a first program of 451 lines that holds the constants
  of five items of the section at once (items 7, 8, 24, 30 and 36), and set its last best at
  its 17th program; `merge_trial13` rose in fourteen steps to its 38th; `merge_trial15` stood
  at 0.8750 from its 15th program until its 33rd; `merge_trial16` set 28 new bests, the last at
  its 80th program. The two long searches gained 0.0048 and 0.0072 in their second forty. None of
  the 240 programs failed, and none scored under the declared rule (the lowest 0.8297). These
  scores are by another price than those of the six searches before and are not set beside them
  program by program. The two prices are close on these brains (0.04 for every 1% of the nodes is
  0.049 for every N in the mean of the four), and read by the present one the chosen rules of
  `merge_trial11` and `merge_trial12` gain +0.1129 and +0.1171 over the declared rule there
  (their record), where these four gain +0.1174, +0.1111, +0.1114 and +0.1291.
* **The lists are about the same share of every brain's nodes, as those of the two searches with
  the findings before; what that share costs and earns differs by brain** (from the runs'
  summaries and the packs' `meta.json`; the last five columns are the score less the declared
  rule's by the score of these runs, the six rules searched at 0.05 for every N read by it):

  | brain | group | N, of the graph's nodes | lists of `13`, `14`, `15`, `16`, of the nodes | the same in N | `13` | `14` | `15` | `16` | the six before |
  |---|---|---:|---|---|---:|---:|---:|---:|---|
  | 754610 | search | 1.39% | 1.44%, 1.79%, 1.45%, 1.46% | 1.03, 1.28, 1.04, 1.05 | +0.1094 | +0.1138 | +0.1088 | +0.1641 | +0.0683 to +0.1964 |
  | 754612 | search | 1.36% | 1.38%, 1.76%, 1.40%, 1.50% | 1.02, 1.30, 1.04, 1.10 | +0.1025 | +0.0874 | +0.1015 | +0.0979 | +0.0462 to +0.0964 |
  | 754613 | search | 1.51% | 1.41%, 1.71%, 1.38%, 1.43% | 0.94, 1.14, 0.92, 0.95 | +0.1214 | +0.1093 | +0.1227 | +0.1209 | +0.0590 to +0.1157 |
  | 802449 | search | 0.65% | 0.79%, 1.16%, 0.93%, 1.01% | 1.21, 1.78, 1.42, 1.55 | +0.1364 | +0.1339 | +0.1124 | +0.1337 | +0.0672 to +0.2171 |
  | 789202 | choice | 0.42% | 1.55%, 1.75%, 1.53%, 1.58% | 3.68, 4.14, 3.64, 3.74 | +0.1029 | +0.1693 | +0.1777 | +0.2131 | +0.0384 to +0.1619 |
  | 794491 | choice | 1.74% | 1.44%, 1.86%, 1.44%, 1.44% | 0.83, 1.07, 0.83, 0.82 | +0.0958 | +0.0791 | +0.0679 | +0.1128 | +0.0513 to +0.1485 |
  | 794493 | choice | 1.51% | 1.40%, 1.79%, 1.43%, 1.42% | 0.93, 1.18, 0.95, 0.94 | +0.1294 | +0.1243 | +0.1384 | +0.1807 | +0.0391 to +0.1918 |
  | 841260 | choice | 0.63% | 1.30%, 1.54%, 1.32%, 1.38% | 2.05, 2.43, 2.08, 2.18 | +0.0205 | +0.0319 | +0.0145 | +0.0329 | +0.0205 to +0.0738 |
  | 794495 | test | 0.62% | 1.05%, 1.40%, 1.15%, 1.22% | 1.69, 2.24, 1.86, 1.96 | +0.0317 | +0.0300 | +0.0275 | +0.0614 | +0.0449 to +0.0754 |

  Over the nine brains the four lists are 0.79% to 1.55%, 1.16% to 1.86%, 0.93% to 1.53% and
  1.01% to 1.58% of a brain's nodes, the longest 1.6 to 2.0 times the shortest, where N varies
  4.1 times (0.42% to 1.74%); in N they are 0.8 to 4.1. The lists of `merge_trial11` and
  `merge_trial12` vary as little (2.0 and 1.8 times), and those of the four searches without the
  findings follow N (2.5 to 3.4 times as a share of the nodes, 1.3 to 2.0 times in N): the
  evenness came with the families of the section, most of them taken by a threshold on the
  graph's geometry, before the price changed. A list of the four is shortest on the three brains
  where N is 0.62% to 0.65% of the nodes (0.79% to 1.16% on 802449, 1.05% to 1.40% on 794495,
  1.30% to 1.54% on 841260) and as long on 789202, where N is 0.42%, as where N is 1.4% to 1.7%.
  On 789202, where the price for every N left `merge_trial11` and `merge_trial12` +0.0579 and
  -0.0121, the four gain +0.1029 to +0.2131, three of them more than each of the six read by this
  price: they reach 20, 22, 22 and 23 of its 27 sites, the declared rule 16 and the six 17 to 22.
  On 841260 and 794495 the gain stays small: +0.0145 to +0.0329 on 841260, at the low end of
  what the six have there or under it, and +0.0275 to +0.0614 on 794495, for three of the four
  under each of the six. The declared rule reaches 163 of the 191 sites of 841260 and 69 of the
  82 of 794495 with 0.63% and 0.62% of the nodes. The four reach 8 to 13 and 4 to 7 sites more, worth
  0.042 to 0.068 and 0.049 to 0.085 of recall, with lists that cost 0.027 to 0.036 and 0.017 to
  0.031 more than the declared rule's. `merge_trial07` and `merge_trial09`, whose lists follow N,
  reach 173 and 170 of the 191 and 74 each of the 82 with 0.74% and 0.57%, and 0.70% and 0.48%
  of the nodes. On 794491 and 794493, where N is as large a share as on three of the search
  brains, the four gain +0.07 to +0.18, within what the six have.
* **The section was used again, from the first program on.** The model's account of a program
  cites an item of the section by its number in 23 and 26 of the 40 programs and in 27 and 15 of
  the 80, 20 and 14 of them among the first 40 (20 and 21 of 40 in `merge_trial11` and
  `merge_trial12`; most cited: items 7, 23, 24 and 28 in `merge_trial13`, items 19, 13, 33 and
  23 in `merge_trial14`, items 36, 24, 13 and 19 in `merge_trial15`, items 13, 23, 24, 30 and 33
  in `merge_trial16`). "elbow" is in the code of 29, 40, 80 and 80 programs and "straightness"
  in that of 0, 17, 3 and 0. Four programs of three searches, each with code of its own, score
  the same on every search brain, 0.8403 in the mean: the first program of `merge_trial15` and
  of `merge_trial16` and the second of `merge_trial14` and of `merge_trial16`. Beside the
  declared rule's code each has the elbow of runs of at least 150 um at 0.05 (the second line of
  item 7) and the fragments whose bounding box has a diagonal under 150 um (item 30), and no
  other function. The first program of `merge_trial13` has the elbow of runs of at least 300 um
  (the third line of that item) and leaves out the fragments with a bounding box diagonal or a
  path length under 150 um (items 30 and 2); it scores 0.8297 with a list shorter than the
  declared rule's, 0.93% of the nodes for 1.23%. The accounts of three of the four chosen
  programs cite no item, and that of `merge_trial14` cites one (23): an account speaks of what
  a program changes in the one it was made from.
* **The four rules are built from the section's items, and that of `merge_trial16` adds a cover**
  (each in full in the band of its figure, and in `results/runs/<run>/rule_in_words.txt` and
  `chosen_rule.py`; a reading of the rules, no part was taken out and scored; the parts of the
  rule of `merge_trial16` are counted one by one in the subsection below). All four keep the
  declared rule's two families and add the elbow of a run (item 7: of runs of at least 300 um
  in `merge_trial13`, of at least 150 um in the others), the end of a stretch beside another
  segment at w 20 (item 8) and the turns of a course over 100 um at 30 degrees (item 36). All
  four leave out the nodes on fragments whose bounding box has a diagonal under 150 um (item 30)
  and path nodes within 20 um of path of the tip their run ends in (a form of item 24 at d 20;
  in `merge_trial16` among the shaft nodes alone). Three, all but `merge_trial14`, also leave
  out branch points with two twigs under 30 um (a form of item 19 at a 30) and nodes that every
  tip within 20 um points away from (item 13 at c -0.5). `merge_trial13` and `merge_trial14`
  keep one branching node per 12 um on a segment, the distance of the rules of `merge_trial08`
  and `merge_trial10` to `merge_trial12`; the two long searches kept the declared rule's 20 um.
  Of its own each has more. `merge_trial13`: branch points with
  two arms that go no further than 25 um (item 23 at e 25), fragments with less than 150 um of
  path (item 2 at L 150), path nodes at the end of an edge over 6.5 um (item 27), and three
  families held to a share of the brain's nodes, turns over 50 um at 45 degrees (item 36; 0.02%),
  the ends of edges with a long step along z (0.015%) and path nodes at planes where tips crowd
  (after item 29, with a count of its own; 0.06%): the one rule of the four with a cap in the
  unit of the price. `merge_trial14`: the path nodes of runs too short to hold a site away from
  their ends are left out, a removal no item names. `merge_trial15`: fragments whose longest
  path is under 175 um (after item 3, whose line is 150 um), and a tip's second nearest segment
  only within 12 um. `merge_trial16`: the branching nodes that the thinning left out and that
  have three arms of 50 um or more (item 15 at a 50), path nodes at the end of an edge over
  6.5 um (item 27), and a last pass no item names: on every unbranched path the path nodes are
  replaced by a cover of what they covered. A node stands for 50 um of path to either side;
  from one end of the path to the other the listed node that reaches farthest is kept, and a
  node of the path that no family named is taken where it reaches over 3 um farther. The rules
  of `merge_trial08` and `merge_trial10` cover too (one node per 96 and 100 um of the paths
  nothing reaches yet); this one covers only the stretches the section's families point at.
  49%, 48% and 35% of what the rule of `merge_trial13` returns on the three groups of brains
  are candidates of the declared rule, 39%, 40% and 27% for `merge_trial14`, 42%, 43% and 29%
  for `merge_trial15`, and 31%, 31% and 19% for `merge_trial16`.
* **The searches.** 14, 4, 17 and 28 programs set a new best and 3, 10, 8 and 21 repeat an
  earlier score; none failed. In the two long searches the best program after 10 and after 40
  programs has the same recall (0.9321 and 0.9460) and a shorter list (1.57% and then 1.41% of
  the nodes; 1.61% and then 1.39%); the chosen programs have 1.26%, 1.61%, 1.29% and 1.35% at a
  recall of 0.9352, 0.9429, 0.9306 and 0.9506. 2 h 58 min, 2 h 37 min, 5 h 36 min and
  5 h 58 min; 18.64, 20.71, 40.82 and 49.11 USD by the engine's accounting (its totals in
  `shinka/results/evolution_run.log`; the engine's limit was 60 USD). With the choice (60, 38, 46
  and 58 minutes) and the test a chain took 4 h 4 min, 3 h 20 min, 6 h 27 min and 7 h 1 min.
* **Not shown**: that the price for a share of the nodes makes a search or its rules better or
  worse. The two pairs that differ in the price alone are `merge_trial11` and `merge_trial12`
  against `merge_trial13` and `merge_trial14` (40 programs, the findings): read by the present
  price the first pair gains +0.1018 and +0.1015 on the brains that choose and +0.0537 and
  +0.0449 on the test brain, the second +0.0871 and +0.1011, and +0.0317 and +0.0300. That is
  two runs a setting: on the test brain the second pair is 1.3 to 2.4 points under the first,
  with 73 and 74 of the 82 sites for 75 and 76, where two runs of one setting are up to 3.5
  points apart (0.2 to 1.4 between `merge_trial13` and `merge_trial14` on the three groups, 1.8
  to 3.5 between `merge_trial15` and `merge_trial16`), and the intervals of the second pair
  against the declared rule hold the first pair's values. On its own brains a search sees
  little of the change: there the two prices are close in the mean (0.049 for 0.05 for every N;
  0.026 on 802449).
  That 80 programs are better than 40: the rule of one long search is above those of both
  short ones on every group of brains, that of the other between them on the search brains and
  the brains that choose and under both on the test brain.
  Which items did the work in the rules of `merge_trial13` to `merge_trial15` (the rules were
  read, no part was taken out and scored). For `merge_trial16` the subsection below counts the
  parts in the rule's order on the search brains: not what a part is worth with the others in
  place, not what the cover is worth without the kinds added before it, and nothing
  outside the four brains the search saw. Why a list of 1.3% to 1.5% of the nodes
  wins so few sites on 841260 (the brain was not opened: the counts are the summaries'). That
  the candidates gained are of use to a policy. 794495 had by then been looked at for twenty kept
  runs and for the deleted `merge_trial01`.

### The rule of `merge_trial16`, part by part (2026-12-07)

![The rule of merge_trial16 on the four search brains, one row per part of its propose() in the rule's order: the nodes the part takes off the list and puts on it as a share of a brain's nodes, the merge sites it newly reaches, the change of the score, and the list after the part](policy_illustration/merge_trial16_parts.png)

The rule of `merge_trial16` is 998 lines and its sentence in the band of its figure is hard to
read. Its `propose()` puts the list together from eleven parts in a fixed order: the declared
rule's list, four kinds of nodes taken out of it, five kinds added, and last the cover.
`rule_parts.py --run merge_trial16 --measure` runs the rule once more on the four search brains, in closed processes
as any rule is run, with a copy of `propose()` that returns the nodes of every part, and scores
the list after each part as the evaluator scores a rule's list. On all four brains the copy's
last list is the list the choice stored for the rule, node for node and in the same order, and
its first holds the nodes of the declared rule's list. The four brains together (262 sites; the
counts are sums, the shares of a brain's nodes and the score are the mean of the brains, as a
rule's score is; the thresholds in full are in the run's `rule_in_words.txt`):

| part, in the rule's order | how the rule tells it | nodes taken off the list, put on it (of a brain's nodes) | sites newly reached | change of the score | the list after it | sites reached | score |
|---|---|---:|---:|---:|---:|---:|---:|
| the declared rule | branching nodes, and shaft nodes within 20 um of another segment's tip | | | | 419,907 (1.23%) | 200 | 0.7676 |
| less the branching nodes with two short twigs | two or more arms that end in a tip within 30 um of path | -17,463 (-0.06%) | 0 | +0.0023 | 402,444 (1.17%) | 200 | 0.7699 |
| less the shaft nodes the near tips point away from | every tip of another segment within 20 um points over 120 degrees away | -21,274 (-0.06%) | 0 | +0.0025 | 381,170 (1.11%) | 200 | 0.7723 |
| less the nodes of small fragments | the fragment's bounding box has a diagonal under 150 um | -129,558 (-0.38%) | 0 | +0.0154 | 251,612 (0.72%) | 200 | 0.7877 |
| less the path nodes near the tip of their run | within 20 um of path of the tip the unbranched run ends in | -35,082 (-0.10%) | 0 | +0.0039 | 216,530 (0.63%) | 200 | 0.7916 |
| with the branching nodes with three long arms | left out by the declared rule's thinning; three arms with no tip within 50 um | +17,613 (+0.06%) | 3 | +0.0054 | 234,143 (0.68%) | 203 | 0.7970 |
| with the nodes where a run leaves another segment's side | beside a parallel path of another segment (within 10 um) on one side, not on the other | +16,709 (+0.04%) | 5 | +0.0223 | 250,852 (0.73%) | 208 | 0.8193 |
| with the elbows of long runs | of a run of 150 um or more the node farthest from the line through its ends | +218,780 (+0.60%) | 22 | +0.0394 | 469,632 (1.33%) | 230 | 0.8587 |
| with the ends of long edges | a path node at an edge over 6.5 um long, 50 um or more from a tip | +18,048 (+0.05%) | 2 | +0.0041 | 487,680 (1.38%) | 232 | 0.8628 |
| with the turns of a run's course | over 30 degrees between the chords to 100 um of path before and after | +41,156 (+0.11%) | 5 | +0.0235 | 528,836 (1.49%) | 237 | 0.8863 |
| after the cover along every run | a run's listed path nodes give way to the fewest of its nodes that reach as far | -213,229 (-0.58%), +160,206 (+0.43%) | 1 | +0.0104 | 475,813 (1.35%) | 238 | 0.8967 |

No part loses a site on any brain.

* **Half of the declared rule's list goes at no cost.** The four removals take 203,377 of its
  419,907 nodes off, the list falls from 1.23% to 0.63% of a brain's nodes, and each of the 200
  sites it reaches stays reached: +0.024 of score, 0.015 of it from the nodes of small fragments.
* **The elbows carry most of the sites.** The five kinds added put 312,306 nodes on the list and
  newly reach 37 sites, +0.095: the elbows 22 of them with 218,780 nodes (+0.0394; 17 of the 22
  on 802449), the turns and the nodes where a run leaves another segment's side 5 each with
  41,156 and 16,709 nodes (+0.0235 and +0.0223), the branching nodes with three long arms 3 and
  the ends of long edges 2 (+0.0054 and +0.0041). A kind is counted here with what the parts
  before it left: it is added after them, and the four after the first only where no node
  already listed lies within 12 to 20 um on its segment. Where a kind reaches no new site on a
  brain it costs its nodes there, which is so for six of the twenty pairs of a kind and a brain,
  -0.0019 to -0.0060: the long arms and the long edges on 754612 and 754613, the nodes where a
  run leaves another's side on 754613, the turns on 754610.
* **The cover shortens the list and loses nothing.** It takes 213,229 listed nodes off and puts
  on 160,206 that were not on the list, which leaves it 53,023 nodes shorter (1.49% to 1.35% of
  a brain's nodes), and one more site is reached: +0.0104. A third of the 475,813 nodes of the
  final list are nodes the cover put on, and 146,362 are the declared rule's.
* **By brain** (`parts.csv`): of the 38 sites the rule reaches beyond the declared rule's 200,
  24 are on 802449 (118 to 142 of its 162), 9 on 754610 (41 to 50 of 54), 3 on 754612 and 2 on
  754613, where it reaches all 29 and all 17.

![One place on brain 802449 for each of the four kinds of nodes the rule of merge_trial16 takes out of the declared rule's list, in three panels: the image with the skeleton, the skeleton within 150 um with the nodes that leave the list, and the ground truth](policy_illustration/merge_trial16_parts_removed.png)

![One place on brain 802449 for each of the five kinds of nodes the rule of merge_trial16 adds, each at a merge site it newly reaches, and the list before and after the cover at one of these places, in the same three panels](policy_illustration/merge_trial16_parts_added.png)

One place per part, a column each (`rule_parts.py --run merge_trial16 --plot`): the image around a node in a box of
100 um (XY maximum projection) with the skeleton, the skeleton within 150 um with what the part
does to the list there, and the ground truth in the image's box; the panels are those of
`proofreader_evolve/plotting/plot_error_contexts.py`. A blue plus is a node that enters the list
at the part, an orange cross one that leaves it, a black dot one listed before and after; a star
is a merge site of the capsule, and the nodes at which a cut removes its merge are laid under the
skeleton in yellow. The places follow a fixed order and are not picked by eye. A kind the rule
adds is shown at the first site it newly reaches, the brains taken in the order 802449, 754610,
754612, 754613 and a brain's sites in the order of its table, at the added node nearest to the
site along the path. A kind it removes, which loses no site, is shown at the first node it
removes on a segment the capsule evaluated, so that a tracing lies near. The cover is shown at
the one of the five added kinds' places around which it takes most nodes off the list. All ten
places are on 802449, which has 162 of the 262 sites and stands first in the order; `--pick`,
which takes a later place for a part, was not used (`examples.csv`).

**Not shown**: what a part is worth with the others in place. The parts are counted in the
rule's order, so a kind added later is credited only with what the kinds before it left, the
cover is counted on top of all of them, and no part was taken out of the complete rule.
Anything outside the four search brains, which are the brains the search scored its programs
on: the table describes the rule and does not test it.
The smaller kinds by more than a few sites (2, 3 and 5 of 262). A kind by more than one place:
a column shows what a kind of node looks like, not what its nodes are like in general.

## Results: `merge_trial17` to `merge_trial19`, three merge trials without the findings, beside the four with them (2026-12-07)

The figure at the head of the section before holds these three runs beside its four.

Three ShinkaEvolve searches of 40 programs with Claude Opus 5.5 and identical settings, those of
`merge_trial13` and `merge_trial14` but for the findings: their task text is the one those read
without the section (9,146 characters for 22,431; each job went on to its search only when the
text its self-test wrote had the SHA-256 worked out beforehand; code of commit `31fb720`). The
user's words: "launch 3 more seprarate merge run, alike the previous 4, but not using hte
findings,". Each ran as one batch job on a node of its own and was chosen and tested by itself,
so the test brain was looked at three more times. Mean of a group's brains, as in the table of
the section before: the score, in brackets the recall of all the rule returns, and the share of
a brain's nodes its list is:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7676 (0.8166), 1.23% | 0.7233 (0.7663), 1.08% | 0.8166 (0.8415), 0.62% |
| `merge_trial17` (program 37 of 40) | 0.8214 (0.8632), 1.05% | 0.7633 (0.8025), 0.98% | 0.8766 (0.9024), 0.65% |
| `merge_trial18` (program 22 of 40) | 0.8097 (0.8577), 1.20% | 0.7615 (0.8064), 1.12% | 0.8709 (0.9024), 0.79% |
| `merge_trial19` (program 23 of 40) | 0.8140 (0.8576), 1.09% | 0.7667 (0.8077), 1.03% | 0.8888 (0.9146), 0.65% |
| `17` minus declared, by the score | +0.0538 (+0.0292 to +0.0763) | +0.0401 (+0.0255 to +0.0567) | +0.0600 (+0.0129 to +0.1055) |
| `18` minus declared, by the score | +0.0421 (+0.0209 to +0.0656) | +0.0382 (+0.0210 to +0.0658) | +0.0544 (+0.0073 to +0.0998) |
| `19` minus declared, by the score | +0.0464 (+0.0204 to +0.0889) | +0.0434 (+0.0243 to +0.0699) | +0.0722 (+0.0139 to +0.1258) |
| `17` minus declared, by the recall | +0.0466 (+0.0220 to +0.0690) | +0.0362 (+0.0216 to +0.0528) | +0.0610 (+0.0139 to +0.1064) |
| `18` minus declared, by the recall | +0.0410 (+0.0198 to +0.0645) | +0.0401 (+0.0229 to +0.0677) | +0.0610 (+0.0139 to +0.1064) |
| `19` minus declared, by the recall | +0.0409 (+0.0149 to +0.0834) | +0.0414 (+0.0223 to +0.0679) | +0.0732 (+0.0149 to +0.1268) |
| length of the list in N: `17`, `18`, `19` | 0.86, 1.00, 0.89 | 1.02, 1.18, 1.06 | 1.04, 1.27, 1.04 |
| recall of the first N of the list: `17`, `18`, `19` | 0.8632, 0.8561, 0.8576 | 0.8012, 0.7932, 0.8051 | 0.9024, 0.9024, 0.9024 |
| sites without a candidate: declared, `17`, `18`, `19` | 62, 47, 46, 48 of 262 | 89, 66, 67, 64 of 493 | 13, 8, 8, 7 of 82 |

Per brain: [merge_trial17](figures/merge_trial17.png), [merge_trial18](figures/merge_trial18.png),
[merge_trial19](figures/merge_trial19.png); by the number of candidates kept:
[merge_trial17](figures/merge_trial17_budget.png), [merge_trial18](figures/merge_trial18_budget.png),
[merge_trial19](figures/merge_trial19_budget.png).

Four readings were fixed at the launch, before any of the searches had ended: the score of the
first program on the search brains and the best after 10, 20, 30 and 40 programs, beside
`merge_trial13`, `merge_trial14` and the first forty programs of `merge_trial15` and
`merge_trial16`; the chosen rules outside the search by the score less the declared rule's; the
lists as a share of each brain's nodes; and the kinds of nodes the chosen rules hold, beside
those of the four. Said then as well: three runs beside two or four cannot show by their scores
what the findings are worth, where two runs of one setting are 0.2 to 3.5 points apart outside
the search (the section before; said then as 0.2 to 4); what can be written is where the three
stand among the others.

* **On the search brains a search without the findings starts 5 to 10 points lower and is 5 to
  7 points lower after forty programs.** The best score after a number of programs (the declared
  rule scores 0.7676; `13` to `16` as in the section before):

  | programs | `13` | `14` | `15` | `16` | `17` | `18` | `19` |
  |---:|---:|---:|---:|---:|---:|---:|---:|
  | 1 | 0.8297 | 0.8716 | 0.8403 | 0.8403 | 0.7775 | 0.7777 | 0.7742 |
  | 10 | 0.8706 | 0.8787 | 0.8692 | 0.8817 | 0.8027 | 0.8071 | 0.7914 |
  | 20 | 0.8799 | 0.8887 | 0.8750 | 0.8871 | 0.8132 | 0.8093 | 0.8108 |
  | 30 | 0.8803 | 0.8887 | 0.8750 | 0.8890 | 0.8207 | 0.8234 | 0.8158 |
  | 40 | 0.8864 | 0.8887 | 0.8756 | 0.8903 | 0.8214 | 0.8234 | 0.8222 |

  The first program of each of the four is above the best of forty of each of the three, which
  end within 0.003 of one another.
* **Outside the search the three are under the four on the brains that choose and not on the
  test brain.** On the brains that choose they gain +0.0401, +0.0382 and +0.0434 over the
  declared rule, each with its interval above zero and each under the ten rules scored by all
  they return before them, read by this price (+0.0479 to +0.1430; the four with the findings
  +0.0871 to +0.1349). On the test brain they gain +0.0600, +0.0544 and +0.0722, each with its
  interval above zero: more than three of the four (+0.0275 to +0.0317) and about what the
  fourth has (+0.0614). They reach 74, 74 and 75 of its 82 sites, the four 73, 74, 73 and 76,
  with lists of 0.65% to 0.79% of its nodes for 1.05% to 1.40%. Read by this price the seven
  rules found without the findings, those of the deleted `merge_trial07` to `merge_trial10` and these, have
  +0.0544 to +0.0754 there, and the six found with them +0.0275 to +0.0614. One site is 0.012
  of that brain's recall, and the interval of each of the three against the declared rule holds
  the values of all four. Every one of the fifteen solutions scored again gave its recorded
  score. In two runs the best program of the search is not the one chosen: program 28 of
  `merge_trial18` (0.8234 on the search brains) scores 0.7553 on the brains that choose where
  the chosen program 22 (0.8097) scores 0.7615, and program 34 of `merge_trial19` (0.8222)
  0.7551 where program 23 (0.8140) scores 0.7667; in `merge_trial17` the best program is the
  chosen one, and its five lie within 0.003 there.
* **The lists follow N again, and by brain the two kinds of rule differ in where a longer list
  wins sites** (from the runs' summaries and the packs' `meta.json`; N as a share of a brain's
  nodes is in the table of the section before; the last three columns are the score less the
  declared rule's):

  | brain | group | sites | declared reaches | `13`, `14`, `15`, `16` reach | `17`, `18`, `19` reach | lists of `17`, `18`, `19`, of the nodes | the same in N | `17` | `18` | `19` |
  |---|---|---:|---:|---|---|---|---|---:|---:|---:|
  | 754610 | search | 54 | 41 | 47, 48, 47, 50 | 44, 44, 43 | 1.21%, 1.36%, 1.27% | 0.87, 0.98, 0.91 | +0.0627 | +0.0568 | +0.0418 |
  | 754612 | search | 29 | 26 | 29, 29, 29, 29 | 28, 27, 26 | 1.18%, 1.34%, 1.22% | 0.87, 0.99, 0.90 | +0.0758 | +0.0351 | +0.0054 |
  | 754613 | search | 17 | 15 | 17, 17, 17, 17 | 15, 15, 16 | 1.21%, 1.37%, 1.27% | 0.81, 0.91, 0.84 | +0.0117 | +0.0055 | +0.0683 |
  | 802449 | search | 162 | 118 | 141, 143, 138, 142 | 128, 130, 129 | 0.57%, 0.73%, 0.59% | 0.88, 1.12, 0.91 | +0.0649 | +0.0710 | +0.0703 |
  | 789202 | choice | 27 | 16 | 20, 22, 22, 23 | 16, 17, 16 | 0.57%, 0.65%, 0.58% | 1.34, 1.54, 1.38 | -0.0058 | +0.0279 | -0.0064 |
  | 794491 | choice | 179 | 150 | 165, 165, 160, 168 | 160, 159, 160 | 1.42%, 1.60%, 1.50% | 0.81, 0.92, 0.86 | +0.0689 | +0.0560 | +0.0656 |
  | 794493 | choice | 96 | 75 | 87, 88, 88, 92 | 79, 77, 81 | 1.23%, 1.41%, 1.32% | 0.82, 0.93, 0.87 | +0.0526 | +0.0249 | +0.0701 |
  | 841260 | choice | 191 | 163 | 172, 176, 171, 175 | 172, 173, 172 | 0.70%, 0.84%, 0.71% | 1.10, 1.32, 1.12 | +0.0445 | +0.0442 | +0.0441 |
  | 794495 | test | 82 | 69 | 73, 74, 73, 76 | 74, 74, 75 | 0.65%, 0.79%, 0.65% | 1.04, 1.27, 1.04 | +0.0600 | +0.0544 | +0.0722 |

  Over the nine brains the three lists are 0.57% to 1.42%, 0.65% to 1.60% and 0.58% to 1.50% of
  a brain's nodes, the longest 2.5 to 2.6 times the shortest, and 0.81 to 1.54 N: they follow N
  as those of the four searches without the findings before them (2.5 to 3.4 times as a share
  of the nodes), where the lists of the four with the findings are about one share of every
  brain's nodes (1.6 to 2.0 times) and 0.8 to 4.1 N. The four reach more on every search brain
  (231 to 238 of the 262 sites for 214 to 216), on 789202, where their lists are 1.53% to 1.75%
  of the nodes and those of the three 0.57% to 0.65% (20 to 23 of the 27 sites for 16, 17 and
  16, the declared rule's 16), and on 794493 (87 to 92 of 96 for 77 to 81). On 794491 the two
  kinds are close (160 to 168 of 179 for 159 to 160). On 841260 and 794495 they reach the same
  number of sites (171 to 176 of 191 for 172, 173 and 172; 73 to 76 of 82 for 74, 74 and 75)
  and the lists of the four are 1.3 to 2.2 times as long (1.30% to 1.54% and 1.05% to 1.40% of the
  nodes for 0.70% to 0.84% and 0.65% to 0.79%), so the three score higher there: +0.044 each on
  841260 where the four have +0.0145 to +0.0329.
* **The three rules have one build, and none holds the families the four took from the section**
  (each in full in the band of its figure, and in `results/runs/<run>/rule_in_words.txt` and
  `chosen_rule.py`; a reading of the rules, no part was taken out and scored). Each leaves out
  small fragments by two measures, the path they hold and how far they extend: under 145, 135
  and 145 um of path, or under 92, 85 and 90 um across (the bounding box's diagonal or a closer
  bound of the diameter; `merge_trial19` also wants a tip from which some of the fragment may
  lie 92 um away). Each covers the branching nodes along the path where the declared rule thins them by
  distance: one node stands for the branching nodes within 11, 11.95 and 11.5 um of path of it,
  under the 12 um of path at which the task text counts a node as reaching a site at a branch
  point. Each sets aside branching nodes whose arms are twigs (in `merge_trial17` those with
  twigs of at most 6 um on a path that runs on straight need no node; the two others drop those
  with fewer than two arms that are no twig, of 15 um or of five edges). Each keeps the shaft
  nodes within 20 um of another segment's tip (in `merge_trial17` as what the cover has to
  reach within 24 um along the path). And each adds sharp turns of an unbranched path, capped
  at 0.2% of the brain's nodes in all three, with one or two smaller families: path nodes
  within 3.5 um of another stretch of their own segment (0.03%; `merge_trial17`), path nodes a
  tip points at from 24 to 48 um (0.06%) and turns over arms of sixteen edges (0.015%;
  `merge_trial18`), nodes of the segment nearest to a tip at 20 to 30 um (0.06%;
  `merge_trial19`). Every cap is a share of the brain's nodes, the unit of the price. None has
  the elbow of a run, the end of a stretch beside another segment or the turns of a course over
  100 um (items 7, 8 and 36 of the section), which all four rules with the findings add. Two
  things the three hold are in the section too and came here without it: small fragments left
  out (item 2, under 150 or 200 um of path, and item 30, a bounding box diagonal under 150 um;
  all four rules use item 30) and branch points with short arms (item 19, in three of the
  four). 64%, 63% and 60% of
  what the rule of `merge_trial17` returns on the three groups of brains are candidates of the
  declared rule, 73%, 76% and 64% for `merge_trial18` and 76%, 77% and 75% for `merge_trial19`,
  where the four have 19% to 49%.
* **The searches.** 17, 9 and 16 programs set a new best and 5, 10 and 6 repeat an earlier
  score; one of the 120 failed (program 4 of `merge_trial19`, a line of a diff left in the
  code), and none scored under the declared rule (the lowest 0.7691). 1 h 54 min, 2 h 35 min
  and 1 h 57 min; 17.11, 17.35 and 17.28 USD by the engine's accounting. With the choice (34, 49
  and 31 minutes) and the test a chain took 2 h 31 min, 3 h 27 min and 2 h 32 min.
* **Not shown**: what the findings are worth to a rule outside the search. The runs that differ
  in the findings alone are `merge_trial13` and `merge_trial14` against these three: on the
  brains that choose the two gain +0.0871 and +0.1011 and the three +0.0382 to +0.0434, on the
  test brain the two +0.0317 and +0.0300 and the three +0.0544 to +0.0722. That is two runs
  against three, the two groups of brains point opposite ways, and the test brain's intervals
  hold both. Why the section's families win sites on 789202 and 794493 and none on 841260 and
  794495 (no brain outside the search was opened: the counts are the summaries'). What a part
  of one of the three rules is worth (the rules were read). That the candidates gained are of
  use to a policy. 794495 had then been looked at for twenty-four runs (twelve of them deleted
  since); setting runs side by side on it describes them and chooses nothing.

## Results: `merge_trial20` to `merge_trial22`, three merge trials of 80 programs without the findings (2026-12-07 and 12-08)

Three ShinkaEvolve searches of 80 programs with Claude Opus 5.5 and identical settings: those of
`merge_trial17` to `merge_trial19` at twice the length, so those of `merge_trial15` and
`merge_trial16` but for the findings (the task text of 9,146 characters, checked by its SHA-256
before each search; code of commit `31fb720`). The user's words: "run 3 more runs without
finding, again seprate runs and with figure generation, but with 80 genreations". Each ran as
one batch job on a node of its own and was chosen and tested by itself, so the test brain was
looked at three more times. The eight searches of 80 programs are drawn step by step at the
head of the next section. The table is read as the one of the section before:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7676 (0.8166), 1.23% | 0.7233 (0.7663), 1.08% | 0.8166 (0.8415), 0.62% |
| `merge_trial20` (program 77 of 80) | 0.8299 (0.8677), 0.95% | 0.7757 (0.8117), 0.90% | 0.8393 (0.8659), 0.66% |
| `merge_trial21` (program 66 of 80) | 0.8342 (0.8785), 1.11% | 0.7803 (0.8221), 1.04% | 0.8850 (0.9146), 0.74% |
| `merge_trial22` (program 80 of 80) | 0.8502 (0.8942), 1.10% | 0.7815 (0.8224), 1.02% | 0.8492 (0.8780), 0.72% |
| `20` minus declared, by the score | +0.0623 (+0.0248 to +0.1123) | +0.0524 (+0.0282 to +0.0779) | +0.0227 (-0.0017 to +0.0621) |
| `21` minus declared, by the score | +0.0666 (+0.0321 to +0.1152) | +0.0571 (+0.0265 to +0.0863) | +0.0684 (+0.0101 to +0.1220) |
| `22` minus declared, by the score | +0.0826 (+0.0494 to +0.1277) | +0.0582 (+0.0287 to +0.0868) | +0.0326 (-0.0389 to +0.0901) |
| `20` minus declared, by the recall | +0.0511 (+0.0136 to +0.1011) | +0.0454 (+0.0211 to +0.0708) | +0.0244 (+0.0000 to +0.0638) |
| `21` minus declared, by the recall | +0.0619 (+0.0274 to +0.1105) | +0.0558 (+0.0253 to +0.0850) | +0.0732 (+0.0149 to +0.1268) |
| `22` minus declared, by the recall | +0.0776 (+0.0444 to +0.1227) | +0.0561 (+0.0266 to +0.0846) | +0.0366 (-0.0349 to +0.0941) |
| length of the list in N: `20`, `21`, `22` | 0.80, 0.92, 0.92 | 0.96, 1.08, 1.08 | 1.07, 1.19, 1.16 |
| recall of the first N of the list: `20`, `21`, `22` | 0.8677, 0.8770, 0.8912 | 0.8011, 0.8130, 0.8040 | 0.8659, 0.8902, 0.8780 |
| sites without a candidate: declared, `20`, `21`, `22` | 62, 46, 43, 42 of 262 | 89, 68, 63, 62 of 493 | 13, 11, 7, 10 of 82 |

Per brain: [merge_trial20](figures/merge_trial20.png), [merge_trial21](figures/merge_trial21.png),
[merge_trial22](figures/merge_trial22.png); by the number of candidates kept:
[merge_trial20](figures/merge_trial20_budget.png), [merge_trial21](figures/merge_trial21_budget.png),
[merge_trial22](figures/merge_trial22_budget.png).

The four readings of the section before were fixed again at the launch, with the best score on
the search brains read after 1, 10, 20, 40, 60 and 80 programs beside `merge_trial15` and
`merge_trial16` and, to 40 programs, beside `merge_trial17` to `merge_trial19`. As said there:
the runs are too few to show by their scores what the findings are worth; what can be written
is where the three stand among the others.

* **On the search brains the three end 3.0 to 6.7 points under the two long searches with the
  findings, and their second forty programs add 0.4 to 0.5 points.** The best score after a
  number of programs (the declared rule scores 0.7676):

  | programs | `15` | `16` | `20` | `21` | `22` | `17` | `18` | `19` |
  |---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | 1 | 0.8403 | 0.8403 | 0.7785 | 0.7788 | 0.7726 | 0.7775 | 0.7777 | 0.7742 |
  | 10 | 0.8692 | 0.8817 | 0.8201 | 0.8003 | 0.8136 | 0.8027 | 0.8071 | 0.7914 |
  | 20 | 0.8750 | 0.8871 | 0.8235 | 0.8221 | 0.8456 | 0.8132 | 0.8093 | 0.8108 |
  | 40 | 0.8756 | 0.8903 | 0.8266 | 0.8304 | 0.8456 | 0.8214 | 0.8234 | 0.8222 |
  | 60 | 0.8776 | 0.8927 | 0.8285 | 0.8321 | 0.8461 | | | |
  | 80 | 0.8804 | 0.8975 | 0.8310 | 0.8342 | 0.8502 | | | |

  The six searches without the findings stand at 0.8214 to 0.8456 after forty programs, five of
  them within 0.009 of one another; `merge_trial22` set 0.8456 at its 15th program and gained
  0.0046 in the 65 after it. The second forty gained 0.0044, 0.0038 and 0.0046, where the two
  with the findings gained 0.0048 and 0.0072. The first program of `15` and `16` (0.8403) is
  above the best of eighty of two of the three.
* **All three found a rule. On the brains that choose they are above the three short searches
  without the findings and under all four with them; the test brain does not order them so.**
  On the brains that choose they gain +0.0524, +0.0571 and +0.0582 over the declared rule, each
  with its interval above zero (`17` to `19` +0.0382 to +0.0434; the four with the findings
  +0.0871 to +0.1349). On the test brain they gain +0.0227, +0.0684 and +0.0326, and the
  interval of `merge_trial21` alone is above zero; they reach 71, 75 and 72 of its 82 sites,
  the declared rule 69, `15` and `16` 73 and 76. With these the ten rules found without the
  findings have +0.0227 to +0.0754 there by this price and the six found with them +0.0275 to
  +0.0614. Every one of the fifteen solutions scored again gave its recorded score. The best
  program of a search is the chosen one in `merge_trial22`; in `merge_trial20` program 79
  (0.8310 on the search brains) scores 0.7753 on the brains that choose where the chosen
  program 77 (0.8299) scores 0.7757, and in `merge_trial21` programs 66 and 69 (both 0.8342)
  score 0.7803 and 0.7791. The five of a run lie within 0.013, 0.004 and 0.012 there.
* **The lists follow N, as those of the three short searches** (from the runs' summaries and the
  packs' `meta.json`; the last three columns are the score less the declared rule's):

  | brain | group | sites | declared reaches | `15`, `16` reach | `20`, `21`, `22` reach | lists of `20`, `21`, `22`, of the nodes | the same in N | `20` | `21` | `22` |
  |---|---|---:|---:|---|---|---|---|---:|---:|---:|
  | 754610 | search | 54 | 41 | 47, 50 | 43, 45, 45 | 1.08%, 1.29%, 1.24% | 0.78, 0.92, 0.89 | +0.0495 | +0.0783 | +0.0802 |
  | 754612 | search | 29 | 26 | 29, 29 | 27, 27, 29 | 1.08%, 1.26%, 1.23% | 0.80, 0.93, 0.91 | +0.0455 | +0.0384 | +0.1084 |
  | 754613 | search | 17 | 15 | 17, 17 | 16, 16, 16 | 1.01%, 1.22%, 1.24% | 0.67, 0.81, 0.82 | +0.0785 | +0.0704 | +0.0694 |
  | 802449 | search | 162 | 118 | 138, 142 | 130, 131, 130 | 0.61%, 0.68%, 0.69% | 0.94, 1.04, 1.06 | +0.0756 | +0.0793 | +0.0724 |
  | 789202 | choice | 27 | 16 | 22, 23 | 18, 18, 18 | 0.51%, 0.55%, 0.60% | 1.21, 1.29, 1.43 | +0.0705 | +0.0691 | +0.0669 |
  | 794491 | choice | 179 | 150 | 160, 168 | 158, 158, 161 | 1.25%, 1.50%, 1.44% | 0.72, 0.86, 0.83 | +0.0643 | +0.0543 | +0.0736 |
  | 794493 | choice | 96 | 75 | 88, 92 | 76, 79, 78 | 1.10%, 1.31%, 1.26% | 0.73, 0.87, 0.84 | +0.0267 | +0.0497 | +0.0410 |
  | 841260 | choice | 191 | 163 | 171, 175 | 173, 175, 174 | 0.74%, 0.82%, 0.78% | 1.17, 1.30, 1.24 | +0.0481 | +0.0552 | +0.0515 |
  | 794495 | test | 82 | 69 | 73, 76 | 71, 75, 72 | 0.66%, 0.74%, 0.72% | 1.07, 1.19, 1.16 | +0.0227 | +0.0684 | +0.0326 |

  Over the nine brains the three lists are 0.51% to 1.25%, 0.55% to 1.50% and 0.60% to 1.44% of
  a brain's nodes (the longest 2.4 to 2.8 times the shortest) and 0.67 to 1.43 N, where those of
  `15` and `16` are 0.93% to 1.58% (1.6 and 1.7 times) and 0.82 to 3.74 N. By brain the two
  kinds differ as at 40 programs: the two with the findings reach 231 and 238 of the 262 sites
  of the search brains for 216, 219 and 220, 22 and 23 of the 27 of 789202 for 18 each (lists of
  1.53% and 1.58% of its nodes for 0.51% to 0.60%) and 88 and 92 of the 96 of 794493 for 76, 79
  and 78; on 841260 and 794495 they reach about as many (171 and 175 of 191 for 173, 175 and
  174; 73 and 76 of 82 for 71, 75 and 72) with lists 1.6 to 1.9 times as long, so the three
  score higher on 841260 (+0.048 to +0.055 for +0.0145 and +0.0329).
* **Two of the three rules extend the declared rule's build and the third is a cover; none holds
  the families the rules with the findings took from the section** (each in full in the band of
  its figure, and in `results/runs/<run>/rule_in_words.txt` and `chosen_rule.py`; a reading of
  the rules, no part was taken out and scored). All leave out small fragments (under 160, 150
  and 140 um of path, with bounds on the bounding box and on how far a fragment extends). The
  rule of `merge_trial20` thins the branching nodes by distance (one per 20 um, then one per
  12 um among the others) and keeps the nodes nearest to another segment's tip within 24 um;
  that of `merge_trial21` thins by distance along the path and within an unbranched path, drops
  branching nodes with fewer than two arms that are no twig (22 um) and takes the nodes at a
  tip within 25 um and those 25 to 45 um ahead of it; that of `merge_trial22` lists neither
  family as such and builds a cover, a set of nodes from which every branching node is reached
  within 11.9 um of path and every node at a tip (within 20 um) within 20 um along its path.
  Each then adds families capped at a share of the brain's nodes, of two kinds: turns of an
  unbranched path over arms of 2 to 32 edges (0.16% and 0.25% in `20`, 0.03% and 0.03% in `21`,
  0.16% in `22`) and nodes of another segment farther from a tip, up to 40, 65 and 40 um
  (0.04%, 0.08% in two bands, 0.08%). The three rules of 40 programs added turns as well, and
  two of them nodes farther from a tip; none of the six has the elbow of a run or the end of a
  stretch beside another segment (items 7 and 8 of the section). 75%, 75% and 65% of what the rule of `merge_trial20` returns on the
  three groups of brains are candidates of the declared rule, 69%, 69% and 60% for
  `merge_trial21` and 33%, 35% and 39% for `merge_trial22` (`15`: 42%, 43%, 29%; `16`: 31%,
  31%, 19%). **The rule of `merge_trial22` reads a clock**: the second build of its cover and
  the rounds that replace two nodes by one are left out once 420 s have passed since its start,
  so what it returns can depend on the machine; scored again at the choice, its five solutions
  gave their recorded scores.
* **The searches.** 24, 26 and 15 programs set a new best and 10, 11 and 17 repeat an earlier
  score (as in every section, the count of the table `plot_trial.py --progress` prints: equal to
  six decimals, which at this price is the same sites with a list a few nodes longer or shorter;
  8, 9 and 14 are equal to the last digit); one of the 240 failed (program 4 of `merge_trial22`, a line of a diff left in the
  code), and none scored under the declared rule (the lowest 0.7726). 3 h 41 min, 4 h 30 min
  and 3 h 54 min; 26.19, 34.11 and 28.40 USD by the engine's accounting, where the two with
  the findings took 5 h 36 min and 5 h 58 min and 40.82 and 49.11 USD. With the choice (38, 61
  and 39 minutes) and the test a chain took 4 h 24 min, 5 h 36 min and 4 h 38 min.
* **Not shown**: what the findings are worth to a rule outside the search. At 80 programs it is
  two runs against three: on the brains that choose +0.0996 and +0.1349 against +0.0524 to
  +0.0582, on the test brain +0.0275 and +0.0614 against +0.0227 to +0.0684, where each
  interval of the three holds both values of the two. What a part of one of the three rules is
  worth (the rules were read). That the candidates gained are of use to a policy. 794495 had
  then been looked at for twenty-seven runs (twelve of them deleted since); setting
  runs side by side on it describes them and chooses nothing.

## Results: `merge_trial23` to `merge_trial25`, three merge trials of 80 programs with the findings, and the eight of 80 programs side by side (2026-12-08)

![The eight merge searches of 80 programs scored by the recall of all a rule returns less 0.04 for every 1% of a brain's nodes, step by step on the search brains, five with the findings of an exploration in their task text and three without, and their chosen rules on the brains that choose (the mean of the four) and on the test brain](figures/merge_search_progress_nodes_80.png)

The figure is drawn as the one at the head of the section of `merge_trial13`, for the eight
searches of 80 programs by this price alone: `merge_trial15`, `merge_trial16` and the three of
this section with the findings, `merge_trial20` to `merge_trial22` without.

Three ShinkaEvolve searches of 80 programs with Claude Opus 5.5 and identical settings, those of
`merge_trial20` to `merge_trial22` with `--findings candidate/discovery/findings_merge.md` and
no other change, so those of `merge_trial15` and `merge_trial16` (their task text of 22,431
characters, checked by its SHA-256 before each search; code of commit `31fb720`). The user's
words: "run 3 more trails also 80 generations but the only changes is with findings included,
again separate complete run including the figure generation". Each ran as one batch job on a
node of its own and was chosen and tested by itself, so the test brain was looked at three more
times. The table is read as those of the sections before:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7676 (0.8166), 1.23% | 0.7233 (0.7663), 1.08% | 0.8166 (0.8415), 0.62% |
| `merge_trial23` (program 73 of 80) | 0.9044 (0.9630), 1.47% | 0.8460 (0.9138), 1.70% | 0.8744 (0.9268), 1.31% |
| `merge_trial24` (program 64 of 80) | 0.8988 (0.9491), 1.26% | 0.7953 (0.8604), 1.63% | 0.8355 (0.8902), 1.37% |
| `merge_trial25` (program 65 of 80) | 0.8765 (0.9213), 1.12% | 0.8105 (0.8618), 1.28% | 0.8418 (0.8780), 0.91% |
| `23` minus declared, by the score | +0.1368 (+0.0907 to +0.2049) | +0.1227 (+0.0722 to +0.1650) | +0.0578 (-0.0005 to +0.1166) |
| `24` minus declared, by the score | +0.1312 (+0.0844 to +0.1983) | +0.0721 (+0.0300 to +0.1088) | +0.0189 (-0.0299 to +0.0855) |
| `25` minus declared, by the score | +0.1089 (+0.0650 to +0.1737) | +0.0873 (+0.0445 to +0.1254) | +0.0252 (-0.0113 to +0.0848) |
| `23` minus declared, by the recall | +0.1463 (+0.1003 to +0.2144) | +0.1475 (+0.0970 to +0.1897) | +0.0854 (+0.0270 to +0.1441) |
| `24` minus declared, by the recall | +0.1324 (+0.0857 to +0.1995) | +0.0941 (+0.0520 to +0.1308) | +0.0488 (+0.0000 to +0.1154) |
| `25` minus declared, by the recall | +0.1047 (+0.0607 to +0.1695) | +0.0955 (+0.0528 to +0.1336) | +0.0366 (+0.0000 to +0.0962) |
| length of the list in N: `23`, `24`, `25` | 1.24, 1.11, 0.93 | 2.33, 1.91, 1.66 | 2.11, 2.20, 1.46 |
| recall of the first N of the list: `23`, `24`, `25` | 0.9127, 0.9167, 0.9198 | 0.7544, 0.8367, 0.8262 | 0.8293, 0.8780, 0.8780 |
| sites without a candidate: declared, `23`, `24`, `25` | 62, 20, 25, 35 of 262 | 89, 30, 50, 53 of 493 | 13, 6, 9, 10 of 82 |

Per brain: [merge_trial23](figures/merge_trial23.png), [merge_trial24](figures/merge_trial24.png),
[merge_trial25](figures/merge_trial25.png); by the number of candidates kept:
[merge_trial23](figures/merge_trial23_budget.png), [merge_trial24](figures/merge_trial24_budget.png),
[merge_trial25](figures/merge_trial25_budget.png).

The readings are the four of the sections before, for the eight searches of 80 programs: five
with the findings (`15`, `16`, `23`, `24`, `25`) and three without (`20`, `21`, `22`).

* **On the search brains all five searches with the findings end above all three without:
  0.8774 to 0.9045 for 0.8310 to 0.8502.** The best score after a number of programs (the
  declared rule scores 0.7676):

  | programs | `15` | `16` | `23` | `24` | `25` | `20` | `21` | `22` |
  |---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | 1 | 0.8403 | 0.8403 | 0.8381 | 0.8570 | 0.8453 | 0.7785 | 0.7788 | 0.7726 |
  | 10 | 0.8692 | 0.8817 | 0.8758 | 0.8744 | 0.8660 | 0.8201 | 0.8003 | 0.8136 |
  | 20 | 0.8750 | 0.8871 | 0.8815 | 0.8792 | 0.8698 | 0.8235 | 0.8221 | 0.8456 |
  | 40 | 0.8756 | 0.8903 | 0.8824 | 0.8959 | 0.8747 | 0.8266 | 0.8304 | 0.8456 |
  | 60 | 0.8776 | 0.8927 | 0.9022 | 0.8986 | 0.8765 | 0.8285 | 0.8321 | 0.8461 |
  | 80 | 0.8804 | 0.8975 | 0.9045 | 0.8988 | 0.8774 | 0.8310 | 0.8342 | 0.8502 |

  The two kinds are 2.7 to 7.4 points apart after 80 programs and 5.9 to 8.4 after the first:
  the three without the findings gain 5.3 to 7.8 points over their first program and the five
  with them 3.2 to 6.6, and the three do not reach where the five start, but for
  `merge_trial22` (0.8502, above the first program of four of the five). The second forty add 0.0027 to 0.0072
  in seven of the eight; `merge_trial23` gains 0.0221, most of it in one step at its 59th
  program (0.8886 to 0.9022), which holds outside the search: its programs 58 and 59 score
  0.8136 and 0.8440 on the brains that choose.
* **All three found a rule. On the brains that choose every rule found with the findings is
  above every rule found without them; on the test brain the two kinds are not apart.** On the
  brains that choose the three gain +0.1227, +0.0721 and +0.0873 over the declared rule, each
  with its interval above zero. Of the eight searches of 80 programs the five with the findings
  have +0.0721 to +0.1349 and the three without +0.0524 to +0.0582 (were the eight alike, five
  given ones would be the five highest in 1 of 56 orders); of the thirteen searches by this
  price made by then, the seven with the findings +0.0721 to +0.1349 and the six without +0.0382 to +0.0582.
  The nearest two are 0.014 apart, and two runs of the one setting with the findings up to
  0.063 (`16` and `24`). On the test brain the three gain +0.0578, +0.0189 and +0.0252, each
  with an interval that includes zero; they reach 76, 73 and 72 of its 82 sites (the declared
  rule 69) with lists of 1.31%, 1.37% and 0.91% of its nodes (0.62%). There the five with the
  findings have +0.0189 to +0.0614 and the three without +0.0227 to +0.0684: they reach about
  as many sites (72 to 76 for 71 to 75) with lists of 0.91% to 1.37% of the nodes for 0.66% to
  0.74%. Every one of the fifteen solutions scored again gave its recorded score. The best
  program of a search is the chosen one in `merge_trial24`; in `merge_trial23` program 78
  (0.9045 on the search brains) scores 0.8429 on the brains that choose where the chosen
  program 73 (0.9044) scores 0.8460, and in `merge_trial25` program 73 (0.8774) 0.8102 where
  program 65 (0.8765) scores 0.8105.
* **By brain the picture of the sections before holds: the rules with the findings win sites on
  the search brains, 789202 and 794493, and their longer lists cost on 841260 and 794495** (from
  the runs' summaries and the packs' `meta.json`; the last three columns are the score less the
  declared rule's):

  | brain | group | sites | declared reaches | `20`, `21`, `22` reach | `23`, `24`, `25` reach | lists of `23`, `24`, `25`, of the nodes | the same in N | `23` | `24` | `25` |
  |---|---|---:|---:|---|---|---|---|---:|---:|---:|
  | 754610 | search | 54 | 41 | 43, 45, 45 | 52, 50, 46 | 1.66%, 1.84%, 1.33% | 1.19, 1.32, 0.96 | +0.1929 | +0.1488 | +0.0949 |
  | 754612 | search | 29 | 26 | 27, 27, 29 | 29, 29, 29 | 1.60%, 1.05%, 1.22% | 1.18, 0.77, 0.90 | +0.0938 | +0.1158 | +0.1089 |
  | 754613 | search | 17 | 15 | 16, 16, 16 | 17, 17, 17 | 1.61%, 1.07%, 1.25% | 1.07, 0.71, 0.83 | +0.1134 | +0.1350 | +0.1279 |
  | 802449 | search | 162 | 118 | 130, 131, 130 | 144, 141, 135 | 0.99%, 1.07%, 0.68% | 1.52, 1.64, 1.04 | +0.1470 | +0.1253 | +0.1039 |
  | 789202 | choice | 27 | 16 | 18, 18, 18 | 22, 19, 20 | 2.02%, 1.12%, 1.35% | 4.78, 2.66, 3.22 | +0.1584 | +0.0831 | +0.1108 |
  | 794491 | choice | 179 | 150 | 158, 158, 161 | 171, 162, 162 | 1.55%, 1.83%, 1.35% | 0.89, 1.05, 0.77 | +0.1251 | +0.0637 | +0.0829 |
  | 794493 | choice | 96 | 75 | 76, 79, 78 | 91, 89, 87 | 1.59%, 1.85%, 1.28% | 1.05, 1.23, 0.85 | +0.1634 | +0.1322 | +0.1340 |
  | 841260 | choice | 191 | 163 | 173, 175, 174 | 179, 173, 171 | 1.63%, 1.71%, 1.14% | 2.57, 2.71, 1.81 | +0.0439 | +0.0092 | +0.0214 |
  | 794495 | test | 82 | 69 | 71, 75, 72 | 76, 73, 72 | 1.31%, 1.37%, 0.91% | 2.11, 2.20, 1.46 | +0.0578 | +0.0189 | +0.0252 |

  Over the nine brains the three lists are 0.99% to 2.02%, 1.05% to 1.85% and 0.68% to 1.35% of
  a brain's nodes (the longest 1.8 to 2.0 times the shortest) and 0.71 to 4.78 N. They reach
  242, 237 and 227 of the 262 sites of the search brains for 216 to 220, 19 to 22 of the 27 of
  789202 for 18 each and 87 to 91 of the 96 of 794493 for 76 to 79. On 841260 and 794495 they
  reach about as many as the three without (171 to 179 of 191 for 173 to 175; 72 to 76 of 82
  for 71 to 75) with lists 1.2 to 2.3 times as long, and score lower on 841260 (+0.009 to +0.044
  for +0.048 to +0.055).
* **The three rules are built from items of the section, each with a last step of its own**
  (each in full in the band of its figure, and in `results/runs/<run>/rule_in_words.txt` and
  `chosen_rule.py`; a reading of the rules with the section's constants beside them, no part
  was taken out and scored). All three take from the declared rule's two families what four
  items name: fragments whose bounding box has a diagonal under 150 um (item 30), branch points
  with two arms that end in a tip within 30 um (19), path nodes within 20 um of path of a tip of
  their own (24) and nodes that every tip beside them points away from (13). All three add the
  elbow of a run (7, of 300 um, 200 um on some brains in `24`), the node where a run stops
  running beside another segment (8) and the turns of a course over 100 um of path (36, over
  30 degrees). `23` and `25` add path nodes at an edge longer than 6.5 um (27) and nodes 20 to
  35 um ahead of a tip (12 and 31; capped at 0.05% and 0.025% of the brain's nodes), `23` and
  `24` changes of straightness over 60 um (33) and bends at the planes at whose period the
  brain's tips pile up (29; capped at 0.03% and 0.10%), `23` branch points with three arms of
  at least 50 um (15; `25` keeps these where it drops those of item 19), and `24` edges 1.6
  times the median of their path (0.06%). The
  last steps: **`23` replaces, on every unbranched path, the listed path nodes by the fewest
  nodes of that path that reach what those reached**, and drops a branching node where a listed
  path node lies within 11.5 um of path of it and listed path nodes reach as far as it does on
  every arm, so its list is in no order of belief (with the
  first N kept it is under the declared rule outside the search, 0.7544 for 0.7663 on the
  brains that choose, which the score does not read); **`24` has two settings by the number of
  a brain's fragments**, four of its families and the looser limits being for brains of at
  least 150,000, which are two of the four search brains (754610 and 802449 with 236,185 and
  314,973; 754612 and 754613 have under 100,000) and, by the counts in the packs' `meta.json`,
  all outside the search but 789202: a line drawn between two pairs of brains; **`25` keeps of the nodes at tips the fewest that leave each within 20 um of path of
  a kept one**, and thins the whole list along the path at the end. None reads a clock. 23%,
  21% and 12% of what the rule of `merge_trial23` returns on the three groups of brains are
  candidates of the declared rule, 43%, 38% and 27% for `merge_trial24` and 55%, 53% and 41%
  for `merge_trial25`.
* **The searches.** 23, 19 and 19 programs set a new best and 13, 20 and 16 repeat an earlier
  score (12, 19 and 13 to the last digit); one of the 240 failed (program 23 of `merge_trial23`, a line of a diff left in the
  code), and none scored under the declared rule (the lowest 0.8381). 5 h 32 min, 5 h 1 min and
  5 h 0 min; 46.30, 42.99 and 44.08 USD by the engine's accounting. With the choice (45, 51 and
  49 minutes) and the test a chain took 6 h 21 min, 5 h 56 min and 5 h 53 min.
* **Not shown**: that a rule found with the findings is better on a new brain. The brains that
  choose say so for every run, and they are also where each run's rule was chosen among five;
  the one brain no run chose on, 794495, does not: there the two kinds overlap, each rule's
  interval against the declared rule holds the values of the other kind, and one site is 0.012
  of the recall. Why the section's families win sites on 789202 and 794493 and none on 841260
  and 794495 (no brain outside the search was opened: the counts are the summaries'). What a
  part of a rule is worth with the others in place (the rules were read; the parts of the rule
  of `merge_trial23` are counted in the rule's order in the subsection below). That the
  candidates gained are of use to a
  policy. 794495 had then been looked at for thirty runs (twelve of them deleted since);
  setting runs side by side on it describes them and chooses nothing.

### The rule of `merge_trial23`, part by part (2026-12-08)

![The rule of merge_trial23 on the four search brains, one row per part of its propose() in the rule's order: the nodes the part takes off the list and puts on it as a share of a brain's nodes, the merge sites it newly reaches, the change of the score, and the list after the part](policy_illustration/merge_trial23_parts.png)

The reading made for the rule of `merge_trial16` ("The rule of `merge_trial16`, part by part",
which has the method, the checks and the legend of the figures of places), made for the rule of
`merge_trial23` (program 73 of 80; 1,081 lines) with `rule_parts.py --run merge_trial23`; its
parts are written down in `rule_parts_runs/merge_trial23.py`. Its `propose()` has fifteen: the
declared rule's two families, four kinds of nodes taken out of them, eight kinds added, a step
that drops branching nodes, and the cover. The rule does not compute the declared rule's list, so
the first list is the declared rule's stored one and the first part is what the rule's own two
families differ from it by. On all four brains the copy's last list is the list the choice
stored for the rule, node for node and in the same order. The four brains together (262 sites;
the counts are sums, the shares and the score the mean of the brains):

| part, in the rule's order | how the rule tells it | nodes taken off the list, put on it (of a brain's nodes) | sites newly reached | change of the score | the list after it | sites reached | score |
|---|---|---:|---:|---:|---:|---:|---:|
| the declared rule | branching nodes, and shaft nodes within 20 um of another segment's tip | | | | 419,907 (1.23%) | 200 | 0.7676 |
| less the shaft nodes the near tips point away from | every tip of another segment within 20 um points over 120 degrees away; the thinning comes after it | -24,189 (-0.07%), +2,018 (+0.01%) | 0 | +0.0026 | 397,736 (1.16%) | 200 | 0.7702 |
| less the nodes of small fragments | the fragment's bounding box has a diagonal under 150 um | -144,388 (-0.43%) | 0 | +0.0173 | 253,348 (0.73%) | 200 | 0.7875 |
| less the branching nodes with two short twigs | two or more arms that end in a tip within 30 um of path | -1,902 (-0.01%) | 0 | +0.0002 | 251,446 (0.72%) | 200 | 0.7877 |
| less the path nodes near the tip of their run | within 20 um of path of the tip the unbranched run ends in | -34,805 (-0.10%) | 0 | +0.0039 | 216,641 (0.63%) | 200 | 0.7916 |
| with the turns of a run's course | over 30 degrees between the chords to 100 um of path before and after; one per 40 um | +125,889 (+0.36%) | 19 | +0.0617 | 342,530 (0.98%) | 219 | 0.8533 |
| with the nodes where a run leaves another segment's side | beside a parallel path of another segment (within 10 um) on one side, not on the other | +19,615 (+0.05%) | 3 | +0.0127 | 362,145 (1.03%) | 222 | 0.8660 |
| with the branching nodes with three long arms | left out by the declared rule's thinning; three arms of 50 um or more | +16,256 (+0.05%) | 2 | +0.0040 | 378,401 (1.09%) | 224 | 0.8701 |
| with the elbows of long runs | of a run of 300 um or more the node farthest from the line through its ends | +43,208 (+0.12%) | 0 | -0.0047 | 421,609 (1.20%) | 224 | 0.8654 |
| with the ends of long edges | a path node at an edge over 6.5 um long, 50 um or more from a tip | +21,634 (+0.06%) | 5 | +0.0083 | 443,243 (1.27%) | 229 | 0.8737 |
| with the nodes where a run's straightness changes | the straightness over 60 um of path before and after differs by more than 0.1 | +91,335 (+0.26%) | 4 | +0.0021 | 534,578 (1.52%) | 233 | 0.8758 |
| with the path nodes a tip points at from afar | 20 to 35 um ahead of another segment's tip, within 26 degrees of its direction; capped at 0.05% of a brain's nodes | +18,177 (+0.05%) | 1 | +0.0026 | 552,755 (1.57%) | 234 | 0.8784 |
| with the bends at the planes where tips pile up | a bend of 10 degrees or more within 4 um of one of the evenly spaced planes at which the brain's tips pile up; capped at 0.03% | +6,790 (+0.02%) | 1 | +0.0006 | 559,545 (1.60%) | 235 | 0.8790 |
| less the branching nodes that path nodes stand in for | a listed path node within 11.5 um of path, and on every arm one that reaches as far | -1,507 (-0.005%) | 0 | +0.0002 | 558,038 (1.59%) | 235 | 0.8792 |
| after the cover along every run | a run's listed path nodes give way to the fewest of its nodes that reach as far | -415,548 (-1.15%), +373,801 (+1.02%) | 7 | +0.0251 | 516,291 (1.47%) | 242 | 0.9044 |

No part loses a site on any brain.

* **The removals are those of `merge_trial16`.** The same four kinds in another order, so that a
  kind's own count differs (the branching nodes with two short twigs come after the small
  fragments here: 1,902 nodes for 17,463), and nearly the same list after them: 216,641 nodes
  for 216,530, 0.63% of a brain's nodes, all 200 sites still reached, 0.7916 in both. The
  condition on the near tips stands before the thinning, so 2,018 shaft nodes that are not in
  the declared rule's list enter where a neighbour goes.
* **The turns carry the sites, and the elbows none.** The eight kinds added put 342,904 nodes
  on the list and newly reach 35 sites, +0.0874: the turns 19 of them with 125,889 nodes
  (+0.0617; 13 of the 19 on 802449), the ends of long edges 5, the changes of straightness 4
  with 91,335 nodes (+0.0021), the nodes where a run leaves another segment's side 3 (+0.0127),
  the branching nodes with three long arms 2, the two capped kinds 1 each. The elbows reach no
  new site and cost 0.0047; in the rule of `merge_trial16` they newly reach 22. There they are
  added before the turns and from runs of 150 um, here after them and from runs of 300 um: the
  counts say what the kinds before leave to a kind, not what the kind is worth.
* **On the two smaller brains the later kinds only cost.** 754613 has all 17 of its sites after
  the turns and 754612 all 29 after the kind that follows, so the seven and six kinds added
  after that take 0.0279 and 0.0240 off their scores. In 16 of the 32 pairs of an added kind and
  a brain the score falls (the elbows on all four brains). The kinds after the turns earn on
  754610 and 802449, which hold 216 of the 262 sites.
* **The cover writes most of the list.** It takes 415,548 listed nodes off and puts on 373,801
  that were not on the list, which leaves it 41,747 nodes shorter (1.59% to 1.47% of a brain's
  nodes), and 7 more sites are reached (3 on 754610, 4 on 802449): +0.0251. 72% of the 516,291
  nodes of the final list are nodes the cover put on, and 116,591 (23%) are the declared
  rule's. The cover is made to reach every point within 62 um of path of a listed path node,
  more than the 50 um within which a node itself reaches a site, which is where further sites
  can come from (a reading of the rule's constants; not counted site by site).
* **By brain** (`parts.csv`): of the 42 sites the rule reaches beyond the declared rule's 200,
  26 are on 802449 (118 to 144 of its 162), 11 on 754610 (41 to 52 of 54), 3 on 754612 and 2 on
  754613, where it reaches all 29 and all 17. Beside the rule of `merge_trial16` on these
  brains: 242 sites for 238, a list of 1.47% of a brain's nodes for 1.35%, 0.9044 for 0.8967.

![One place on brain 802449 for each of the five kinds of nodes the rule of merge_trial23 takes off the list, in three panels: the image with the skeleton, the skeleton within 150 um with the nodes that leave the list, and the ground truth](policy_illustration/merge_trial23_parts_removed.png)

![One place for each of the eight kinds of nodes the rule of merge_trial23 adds, seven on brain 802449 and one on 754610, and the list before and after the cover at one of these places, in the same three panels, in two rows of columns](policy_illustration/merge_trial23_parts_added.png)

The places follow the fixed order of the earlier subsection and none was picked by eye (`--pick`
was not used; `examples.csv`). The five kinds the rule takes off the list lose no site and are
shown at the first node they remove on a segment the capsule evaluated, all on 802449. Seven of
the eight kinds added are shown at the first site they newly reach, six on 802449 and the node
a tip points at on 754610, where that kind's one site is; the elbows, which newly reach none,
at the first node they add on an evaluated segment. The cover is shown at that place on 754610,
around which it takes most nodes off the list. With more than six columns a figure has two rows
of columns.

**Not shown**: what the earlier subsection names (a part with the others in place; anything
outside the four search brains, on which the search scored its programs; a kind by more than
one place). The rules of `merge_trial24` and `merge_trial25`, whose parts are not written down.

## Results: `merge_trial26` to `merge_trial28`, three merge trials of 200 programs with the findings (2026-12-09 and 12-10)

![The three merge searches of 200 programs with the findings of an exploration in their task text, scored by the recall of all a rule returns less 0.04 for every 1% of a brain's nodes, step by step on the search brains, one of them ended by the engine's cost limit after 180 programs, and their chosen rules on the brains that choose (the mean of the four) and on the test brain](figures/merge_search_progress_nodes_200.png)

The figure is drawn as the one at the head of the section of `merge_trial13`, for these three
searches alone.

Three ShinkaEvolve searches with Claude Opus 5.5 and identical settings, those of
`merge_trial23` to `merge_trial25` with 200 programs in place of 80 and the two limits of the
engine raised for them on 2026-12-09 (180 USD a search for 60, 64,000 tokens a reply for
32,000; "Engines"). Their task text is the same bytes as that of those three runs (22,431
characters, checked by its SHA-256 before each search; code of commit `9baa429` with the two
limits, which were not committed then). The user's words: "launch 4 merge search run,
inepdentn and complete (including figure generation), with finding useing shinka_evolve for
200 steps; before do that, check if there is any budget constraint we ant to loose?", then
"revise first, dont yet start running", and with the limits raised "launch 3 runs, instead of
4, indepdent run". Each ran as one batch job on a
node of its own (20 cores, 200 GB; the choice five solutions at a time) and was chosen and
tested by itself, so the test brain was looked at three more times. **The search of
`merge_trial27` ended at the cost limit after 180 programs**; its choice and its test were made
from those. The table is read as those of the sections before:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7676 (0.8166), 1.23% | 0.7233 (0.7663), 1.08% | 0.8166 (0.8415), 0.62% |
| `merge_trial26` (program 184 of 200) | 0.9014 (0.9475), 1.15% | 0.8108 (0.8555), 1.12% | 0.8856 (0.9390), 1.33% |
| `merge_trial27` (program 175 of 180) | 0.9230 (0.9846), 1.54% | 0.8715 (0.9455), 1.85% | 0.8782 (0.9390), 1.52% |
| `merge_trial28` (program 199 of 200) | 0.9096 (0.9722), 1.57% | 0.8378 (0.9096), 1.79% | 0.8666 (0.9268), 1.51% |
| `26` minus declared, by the score | +0.1338 (+0.0910 to +0.1983) | +0.0876 (+0.0463 to +0.1323) | +0.0691 (-0.0285 to +0.1579) |
| `27` minus declared, by the score | +0.1554 (+0.1117 to +0.2209) | +0.1483 (+0.1009 to +0.2036) | +0.0616 (-0.0086 to +0.1215) |
| `28` minus declared, by the score | +0.1420 (+0.0972 to +0.2083) | +0.1146 (+0.0746 to +0.1733) | +0.0500 (-0.0204 to +0.1075) |
| `26` minus declared, by the recall | +0.1309 (+0.0882 to +0.1954) | +0.0892 (+0.0479 to +0.1340) | +0.0976 (+0.0000 to +0.1865) |
| `27` minus declared, by the recall | +0.1679 (+0.1242 to +0.2334) | +0.1792 (+0.1318 to +0.2345) | +0.0976 (+0.0274 to +0.1574) |
| `28` minus declared, by the recall | +0.1556 (+0.1107 to +0.2218) | +0.1433 (+0.1034 to +0.2020) | +0.0854 (+0.0149 to +0.1429) |
| length of the list in N: `26`, `27`, `28` | 1.06, 1.32, 1.34 | 1.43, 2.63, 2.42 | 2.15, 2.45, 2.42 |
| recall of the first N of the list: `26`, `27`, `28` | 0.9306, 0.9219, 0.9142 | 0.7710, 0.7412, 0.8239 | 0.8537, 0.8293, 0.8902 |
| sites without a candidate: declared, `26`, `27`, `28` | 62, 22, 10, 16 of 262 | 89, 51, 26, 38 of 493 | 13, 5, 5, 6 of 82 |

Per brain: [merge_trial26](figures/merge_trial26.png), [merge_trial27](figures/merge_trial27.png),
[merge_trial28](figures/merge_trial28.png); by the number of candidates kept:
[merge_trial26](figures/merge_trial26_budget.png), [merge_trial27](figures/merge_trial27_budget.png),
[merge_trial28](figures/merge_trial28_budget.png). The sixteen chosen rules by the candidates
kept are in `figures_summary/merge_recall_by_share.png`, and what the searches cost in
`figures_summary/search_cost.png`.

* **On the search brains all three end above every earlier search: 0.9096 to 0.9230, where the
  highest of the thirteen before was 0.9045 (`merge_trial23`).** The best score after a number
  of programs (the declared rule scores 0.7676):

  | programs | `26` | `27` | `28` |
  |---:|---:|---:|---:|
  | 1 | 0.8460 | 0.8403 | 0.8526 |
  | 10 | 0.8621 | 0.8844 | 0.8909 |
  | 20 | 0.8635 | 0.8984 | 0.8912 |
  | 40 | 0.8756 | 0.9020 | 0.8936 |
  | 80 | 0.8826 | 0.9138 | 0.8972 |
  | 120 | 0.8886 | 0.9161 | 0.9051 |
  | 160 | 0.8916 | 0.9215 | 0.9080 |
  | 180 | 0.9010 | 0.9230 | 0.9085 |
  | 200 | 0.9102 | | 0.9096 |

  After 80 programs the three stand where the five searches of 80 programs with the findings
  ended (0.8774 to 0.9045), `merge_trial27` above them. The programs after the 80th add 0.0276,
  0.0092 and 0.0124; in `merge_trial26` the last forty add more (0.0186) than the eighty before
  them (0.0090), and what its programs after the 184th add does not show on the brains that
  choose (next bullet).
* **All three found a rule. On the brains that choose `merge_trial27` is the highest of the
  sixteen searches by this price, and the three lie as far apart as runs of one setting did
  before; on the test brain no gain is apart from zero by the score.** On the brains that choose
  the three gain +0.0876, +0.1483 and +0.1146 over the declared rule, each with its interval
  above zero: 0.8715 for `27`, then 0.8581 (`16`), 0.8460 (`23`) and 0.8378 (`28`), and
  `26` (0.8108) seventh. Every rule found with the findings is still above every rule found
  without them there (+0.0721 to +0.1483 for the ten, +0.0382 to +0.0582 for the six). By the
  length of a search with the findings: 0.8104 and 0.8244 after 40 programs, 0.7953 to 0.8581
  after 80 (five runs), 0.8108 to 0.8715 after 200 (three), so the three runs of one setting
  are 0.061 apart, as the two farthest of 80 programs were (0.063), and the lengths overlap. On
  the test brain the three gain +0.0691, +0.0616 and +0.0500 by the score, each with an
  interval that includes zero (by the recall the intervals of `27` and `28` are above zero and
  that of `26` begins at it); they reach 77, 77 and 76 of its 82 sites (the declared rule 69;
  77 is the most of the sixteen) with lists of 1.33%, 1.52% and 1.51% of its nodes (0.62%).
  There the ten with the findings have +0.0189 to +0.0691 and the six without +0.0227 to
  +0.0722: the highest score is still that of a rule found without them in 40 programs
  (`merge_trial19`, 0.8888, 75 sites with a list of 0.65% of the nodes), and `26`, `27` and
  `28` are second, fourth and ninth of the sixteen. Every one of the fifteen solutions scored
  again gave its recorded score, and none had to be evaluated again by itself. The best program
  of a search is the chosen one in `27` and `28`. In `merge_trial26` the five that went to the
  choice (programs 184 to 196, 0.9014 to 0.9102 on the search brains) reach the same sites on
  the brains that choose (recall 0.8555 each) and score within 0.00003 there, the two earliest
  highest and program 184 chosen: the last 0.0088 of that search does not show on those brains
  (the test brain saw program 184 alone).
* **By brain the picture of the sections before holds: sites are won on the search brains,
  789202 and 794493, and least is gained on 841260** (from the runs'
  summaries and the packs' `meta.json`; the last three columns are the score less the declared
  rule's):

  | brain | group | sites | declared reaches | `26`, `27`, `28` reach | lists of `26`, `27`, `28`, of the nodes | the same in N | `26` | `27` | `28` |
  |---|---|---:|---:|---|---|---|---:|---:|---:|
  | 754610 | search | 54 | 41 | 48, 54, 53 | 1.18%, 1.77%, 1.76% | 0.85, 1.27, 1.27 | +0.1382 | +0.2256 | +0.2073 |
  | 754612 | search | 29 | 26 | 29, 29, 29 | 1.13%, 1.62%, 1.71% | 0.83, 1.20, 1.26 | +0.1125 | +0.0928 | +0.0892 |
  | 754613 | search | 17 | 15 | 17, 17, 17 | 1.13%, 1.64%, 1.65% | 0.75, 1.09, 1.09 | +0.1326 | +0.1121 | +0.1120 |
  | 802449 | search | 162 | 118 | 146, 152, 147 | 1.18%, 1.12%, 1.14% | 1.81, 1.71, 1.74 | +0.1518 | +0.1913 | +0.1596 |
  | 789202 | choice | 27 | 16 | 19, 25, 23 | 1.16%, 2.27%, 2.04% | 2.76, 5.38, 4.84 | +0.0814 | +0.2595 | +0.1945 |
  | 794491 | choice | 179 | 150 | 166, 171, 167 | 1.19%, 1.51%, 1.67% | 0.68, 0.86, 0.96 | +0.1114 | +0.1268 | +0.0978 |
  | 794493 | choice | 96 | 75 | 86, 93, 90 | 1.17%, 1.60%, 1.75% | 0.77, 1.06, 1.16 | +0.1283 | +0.1838 | +0.1465 |
  | 841260 | choice | 191 | 163 | 171, 178, 175 | 0.95%, 2.02%, 1.72% | 1.50, 3.20, 2.72 | +0.0291 | +0.0229 | +0.0194 |
  | 794495 | test | 82 | 69 | 77, 77, 76 | 1.33%, 1.52%, 1.51% | 2.15, 2.45, 2.42 | +0.0691 | +0.0616 | +0.0500 |

  They reach 240, 252 and 246 of the 262 sites of the search brains (242 was the most before,
  `merge_trial23`) and 442, 467 and 455 of the 493 of the brains that choose (the declared rule
  404; `23` 463). `merge_trial27` reaches every site of 754610, 754612 and 754613, and 25 of the
  27 of 789202 and 93 of the 96 of 794493 (`23`: 22 and 91). On 841260 the three
  reach 171, 178 and 175 of 191 (179, 173 and 171 for `23` to `25`) and each gains
  least of its nine brains there, +0.019 to +0.029. The list of `26` is nearly one share of every
  brain's nodes, 0.95% to 1.33% (its last steps fill a list up to shares of the nodes, below);
  those of `27` and `28` are 1.12% to 2.27% and 1.14% to 2.04%.
* **The three rules are those of the sections before made longer, each with a cover along
  every path** (each in full in the band of its figure, and in
  `results/runs/<run>/rule_in_words.txt` and
  `chosen_rule.py`, of 1,661, 2,481 and 1,530 lines; a reading of the rules, no part was taken
  out and scored). All three leave out the fragments whose bounding box has a diagonal under
  150 um (item 30 of the findings; `26` but for one capped family), the branching nodes with
  two arms of under 30 um (19; 50 um in one of the three gatherings of `27`), the path nodes
  within 20 um of path of a tip of their own (24) and the nodes that every tip beside them
  points away from (13), and all three hold the step `merge_trial23` ended with: on every
  unbranched path the listed path nodes give way to the fewest nodes that reach, at 49.5 to
  49.99 um of path each, what those reached (in `26` and `28` the fewest of the listed nodes
  themselves; a node reaches a site within 50 um on its path). What differs: **`26` adds turns
  of a course over 100 um (36), nodes with a node of another segment inside an ellipsoid that
  is longer along the third axis, and four families capped at 0.02% to 0.1% of a brain's nodes,
  and at the end fills every stretch of a path farther than 49.5 um from a listed node with one
  node per 95 um, up to 0.55% of the nodes**; that fill and one of the capped families run only
  while the list is under 0.8% of the brain's nodes, which by the plan its model wrote for
  program 184 is 802449 alone among the search brains (a line drawn between brains, as in
  `merge_trial24`; not counted on any brain here). **`27` gathers nodes three times over with
  different constants** (branching nodes, nodes at a tip, the elbows of long runs (7), turns
  (36), tips that face each other, the nodes where a run stops running beside another segment
  (8), changes of the share of the third axis in a path's direction) **and then covers the
  path nodes within 50 um of path of a listed path node**, with conditions near branching ends
  and tips, each placed node moved toward the nearest node of another segment within 8 um.
  **`28` takes the fewest nodes that cover each group of branching nodes linked by paths of at
  most 24 um**, the elbows of runs of 150 um or more and of their pieces, also on the paths
  left when short branches are taken away, and bends at the planes where a brain's tips pile
  up (29), and thins the list three ways at the end. None reads a clock. 34%, 43% and 20% of
  what the rule of `merge_trial26` returns on the three groups of brains are candidates of the
  declared rule, 27%, 26% and 16% for `merge_trial27` and 33%, 33% and 21% for `merge_trial28`.
  With the first N kept, the list of `27` is under the declared rule outside the search (0.7412
  for 0.7663 on the brains that choose, 0.8293 for 0.8415 on the test brain) and that of `26`
  barely above it (0.7710 and 0.8537): a cover leaves a list in no order of belief, which the
  score does not read.
* **The searches.** 43, 34 and 43 programs set a new best and 39, 52 and 50 repeat an earlier
  score (the count of the table `plot_trial.py --progress` prints); one of the 580 failed
  (program 85 of `merge_trial28` did not finish on 754610 within the 900 s a search brain has),
  and none scored under the declared rule (the lowest 0.7906). 16 h 14 min, 16 h 51 min and
  10 h 15 min; 121.13, 180.95 and 122.40 USD by the count the engine's limit reads (122.54,
  181.70 and 122.88 by the last total of its log, the figure's number). A program cost 0.61,
  1.01 and 0.61 USD, where those of `merge_trial23` to `25` cost 0.54 to 0.58: a request holds
  the programs it is made from, and these grew through a search (the median program of the
  three searches has 39,624, 76,418 and 39,332 characters, the last 52,441, 91,040 and 46,561),
  and `merge_trial27`, whose programs are twice as long, met the limit at 180. 5, 48 and 1 of
  the replies took more than the 32,000 tokens a reply had before (the largest 54,618 of
  64,000). With the choice (15, 20 and 10 minutes) and the test a chain took 16 h 34 min,
  17 h 16 min and 10 h 29 min.
* **Not shown**: that a longer search finds a better rule for a new brain. On the search brains
  the three searches end highest; on the brains that choose their rules are first, fourth and seventh
  of sixteen and as far apart as two runs of 80 programs; on the test brain their intervals
  against the declared rule include zero. The lengths were also not run under one setting: the
  200-program runs had the longer reply. What `merge_trial27` would have found with its last
  twenty programs. What a part of one of the three rules is worth (the rules were read; they
  were not taken apart as those of `merge_trial16` and `merge_trial23` were). That the
  candidates gained are of use to a policy. 794495 has now been looked at for forty-one runs,
  the twenty-nine kept and twelve deleted since, three times for combinations of split
  rules (2026-12-09), once for a combination of merge rules, once for its merge sites rule by
  rule, twice for a drawing of four of those sites with the image and the tracings and once
  for a measurement of those four against the tracings
  (2026-12-10; "The pairs several split rules return"); setting runs side by side on it
  describes them and chooses nothing.

## Results: `merge_trial29` to `merge_trial32`, four merge trials by the newer metric version with the findings, two of 40 programs and two of 100 (2026-12-16 and 12-17)

![The four merge searches by the newer version of the capsule's metric package with the findings of that version's exploration in their task text, two of 40 programs and two of 100, scored by the recall of all a rule returns less 0.04 for every 1% of a brain's nodes, step by step on the search brains, and their chosen rules on the brains that choose (the mean of the four) and on the test brain](figures/merge_search_progress_nodes_4d3b20a.png)

The figure is drawn as the one at the head of the section of `merge_trial13`, for these four
searches alone.

The first searches by the version `4d3b20a` of the capsule's metric package ("The task", "A
merge search by the newer version") and the first chosen and tested by the present ground
truth of 841260 and 794495. The merge sites are that version's (561 on the search brains,
2,173 on the brains that choose, 128 on 794495; the declared rule scores 0.6518 on the search
brains, where it scored 0.7676), so **no number of this section compares with a number of the
sixteen merge runs before it**. Four ShinkaEvolve searches with Claude Opus 5.5 and the
engine's settings of `merge_trial26` to `merge_trial28`, each with
`--findings candidate/discovery/findings_merge_4d3b20a.md`: a task text of 35,126 characters,
the same bytes for the four, checked by its SHA-256 before each search (code of commit
`76f4d6d`). The user's words: "do that, but maybe for 2 runs, 40 generations," for
`merge_trial29` and `merge_trial30`, and, while those ran, "launch 2 more independent runs but
this time run with 100 generations for each" for `merge_trial31` and `merge_trial32`. Each ran
as one batch job on a node of its own (20 cores, 200 GB; the choice five solutions at a time)
and was chosen and tested by itself, so the test brain was looked at four more times. The
table is read as those of the sections before:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.6518 (0.7009), 1.23% | 0.6529 (0.6959), 1.08% | 0.6704 (0.6953), 0.62% |
| `merge_trial29` (program 34 of 40) | 0.8315 (0.9025), 1.77% | 0.7296 (0.8047), 1.88% | 0.7472 (0.8125), 1.63% |
| `merge_trial30` (program 30 of 40) | 0.8130 (0.8806), 1.69% | 0.7238 (0.7985), 1.87% | 0.7525 (0.8125), 1.50% |
| `merge_trial31` (program 81 of 100) | 0.8436 (0.9103), 1.67% | 0.7413 (0.8127), 1.78% | 0.7828 (0.8438), 1.52% |
| `merge_trial32` (program 49 of 100) | 0.8519 (0.9478), 2.40% | 0.7552 (0.8524), 2.43% | 0.7752 (0.8672), 2.30% |
| `29` minus declared, by the score | +0.1797 (+0.1158 to +0.2309) | +0.0768 (+0.0524 to +0.0956) | +0.0768 (+0.0350 to +0.1170) |
| `30` minus declared, by the score | +0.1612 (+0.1020 to +0.2161) | +0.0710 (+0.0417 to +0.0957) | +0.0821 (+0.0335 to +0.1273) |
| `31` minus declared, by the score | +0.1918 (+0.1250 to +0.2417) | +0.0885 (+0.0635 to +0.1109) | +0.1124 (+0.0555 to +0.1639) |
| `32` minus declared, by the score | +0.2001 (+0.1337 to +0.2507) | +0.1024 (+0.0699 to +0.1357) | +0.1048 (+0.0579 to +0.1551) |
| `29` minus declared, by the recall | +0.2016 (+0.1377 to +0.2528) | +0.1088 (+0.0844 to +0.1276) | +0.1172 (+0.0755 to +0.1575) |
| `30` minus declared, by the recall | +0.1797 (+0.1205 to +0.2346) | +0.1026 (+0.0734 to +0.1273) | +0.1172 (+0.0686 to +0.1624) |
| `31` minus declared, by the recall | +0.2094 (+0.1427 to +0.2593) | +0.1168 (+0.0919 to +0.1393) | +0.1484 (+0.0916 to +0.2000) |
| `32` minus declared, by the recall | +0.2469 (+0.1806 to +0.2975) | +0.1565 (+0.1241 to +0.1898) | +0.1719 (+0.1250 to +0.2222) |
| length of the list in N: `29`, `30`, `31`, `32` | 1.53, 1.44, 1.45, 2.17 | 2.33, 2.34, 2.24, 3.09 | 2.63, 2.41, 2.45, 3.70 |
| recall of the first N of the list: `29`, `30`, `31`, `32` | 0.8370, 0.8400, 0.8429, 0.8197 | 0.7555, 0.7613, 0.7564, 0.7393 | 0.7266, 0.7422, 0.7266, 0.7344 |
| sites without a candidate: declared, `29`, `30`, `31`, `32` | 189, 91, 97, 84, 45 of 561 | 384, 204, 203, 209, 154 of 2,173 | 39, 24, 24, 20, 17 of 128 |

* **All four found a rule, and on every group of brains each of the twenty-four intervals
  against the declared rule lies above zero**, by the score and by the recall. On the test
  brain the rules score 0.7472 to 0.7828 against 0.6704 and reach 104 to 111 of its 128 sites
  (81.3% to 86.7%) where the declared rule reaches 89, with 1.50% to 2.30% of the brain's
  nodes for its 0.62%.
* **The two rules of 100 programs score above the two of 40 on every group, and two runs of
  one length lie 0.6 and 1.4 points apart on the brains that choose.** On the search brains
  the searches end at 0.8315 and 0.8161 after 40 programs and at 0.8454 and 0.8551 after 100
  (the chosen rules score 0.8315, 0.8130, 0.8436 and 0.8519 there); the rules of 100 programs
  are 1.2 to 3.1 points above those of 40 on the brains that choose and 2.3 to 3.6 on the test
  brain. `merge_trial32` stood at 0.8463 after 25 programs, above where both searches of 40
  ended: with two runs a length, the difference is not shown to be the length's.
* **`merge_trial32` returns the longest list and reaches the most sites**: 2.3% to 2.4% of a
  brain's nodes where the three others return 1.5% to 1.9%, the highest recall on every group
  and the fewest sites without a candidate. By the score it is the highest on the search
  brains and on the brains that choose and below `merge_trial31` on the test brain (0.7752
  for 0.7828). With the first N of a list kept all four are above the declared rule outside
  the search (0.7393 to 0.7613 for 0.6959 on the brains that choose, 0.7266 to 0.7422 for
  0.6953 on the test brain).
* **By brain** the lowest recall is that of 789202 among the brains that choose (0.4667 to
  0.5867 for the declared rule's 0.3867) and of 802449 among the search brains (0.7516 to
  0.8805 for 0.6415).
* **The searches.** 7, 8, 27 and 18 programs set a new best and 5, 7, 9 and 35 repeat an
  earlier score (the count of the table `plot_trial.py --progress` prints); none of the 280
  programs failed. 5 h 47 min, 2 h 9 min, 4 h 32 min and 7 h 41 min; 19.17, 17.42, 41.35 and
  62.31 USD by the last total of the engine's log, 140.25 together (0.48, 0.44, 0.41 and 0.62
  a program).
* **Site by site on 794495, and what the fragment does at a site by this version**: "The
  pairs several split rules return" (the sites the four rules reach; the kinds of the sites).
* **Not made, not shown.** The four rules were not read (no `rule_in_words.txt`) and a run's
  own two figures were not drawn (`plot_trial.py --run`); the figures of `figures_summary/`
  do not hold these runs; no rule was taken apart and no combination of the four was made. No
  search by this version was run without the findings, so nothing is shown of what the
  findings are worth by it. That the candidates gained are of use to a policy. 794495 has now
  been looked at for forty-five runs, the thirty-three kept and twelve deleted since; every
  other look at it is listed under "More runs" in the Procedure. Setting runs side by side on
  it describes them and chooses nothing.

## Results: `split_trial06` to `split_trial09`, four split trials scored by the price for a share of a brain's nodes, two with the findings and two without (2026-12-08)

The four searches step by step, and their chosen rules outside the search, are in the figure of
the next section, with the four searches of 100 programs that followed.

Four ShinkaEvolve searches of 40 programs with Claude Opus 5.5 and identical settings, the first
by the split score of 2026-12-08 ("The task"): `split_trial06` and `split_trial07` with the
findings of the split exploration in their task text (`--findings
candidate/discovery/findings_split.md`; 39,059 characters), `split_trial08` and `split_trial09`
without (9,781). The user's words: "launch 4 split runs with shinka_evolve, 40 steps, 2 use
findings and 2 dont use, run hte complete run, including the figure generations, each run as
separate". Each ran as one batch job on a node of its own (4 cores, 100 GB; code of commit
`c923b09`, docstrings aside; a job went on to its search only when the task text its self-test wrote had the
SHA-256 worked out beforehand) and was chosen and tested by itself, so the test brain was looked
at four more times. Mean of a group's brains: the score, in brackets the recall of all the rule
returns, and the length of its list in N:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7874 (0.8448), 1 N | 0.7956 (0.8576), 1 N | 0.7798 (0.8460), 1 N |
| `split_trial06` (findings; program 39 of 40) | 0.8653 (0.9494), 1.48 N | 0.8697 (0.9543), 1.40 N | 0.8658 (0.9570), 1.38 N |
| `split_trial07` (findings; program 31 of 40) | 0.8667 (0.9484), 1.43 N | 0.8696 (0.9505), 1.34 N | 0.8674 (0.9563), 1.34 N |
| `split_trial08` (program 29 of 40) | 0.8658 (0.9580), 1.62 N | 0.8627 (0.9548), 1.50 N | 0.8662 (0.9652), 1.50 N |
| `split_trial09` (program 37 of 40) | 0.8658 (0.9482), 1.45 N | 0.8668 (0.9495), 1.33 N | 0.8734 (0.9599), 1.31 N |
| `06` minus declared, by the score | +0.0779 (+0.0658 to +0.0940) | +0.0741 (+0.0641 to +0.0847) | +0.0860 (+0.0693 to +0.1021) |
| `07` minus declared, by the score | +0.0793 (+0.0668 to +0.0961) | +0.0740 (+0.0633 to +0.0855) | +0.0876 (+0.0707 to +0.1043) |
| `08` minus declared, by the score | +0.0784 (+0.0648 to +0.0966) | +0.0670 (+0.0563 to +0.0781) | +0.0864 (+0.0692 to +0.1025) |
| `09` minus declared, by the score | +0.0784 (+0.0655 to +0.0967) | +0.0712 (+0.0605 to +0.0820) | +0.0936 (+0.0765 to +0.1095) |
| recall of the first N of the list: `06`, `07`, `08`, `09` | 0.8660, 0.8606, 0.8422, 0.8902 | 0.8830, 0.8816, 0.8610, 0.9053 | 0.8763, 0.8702, 0.8471, 0.9131 |
| splits without a candidate: declared, `06`, `07`, `08`, `09` | 4,941, 1,563, 1,505, 1,141, 1,374 of 26,478 | 4,177, 1,148, 1,262, 1,164, 1,297 of 24,337 | 1,191, 333, 338, 269, 310 of 7,736 |

Per brain: [split_trial06](figures/split_trial06.png), [split_trial07](figures/split_trial07.png),
[split_trial08](figures/split_trial08.png), [split_trial09](figures/split_trial09.png); by the
number of candidates kept: [split_trial06](figures/split_trial06_budget.png),
[split_trial07](figures/split_trial07_budget.png), [split_trial08](figures/split_trial08_budget.png),
[split_trial09](figures/split_trial09_budget.png).

* **All four found a rule, and the four are level.** The chosen rules score 0.8653 to 0.8667 on
  the search brains, 0.8627 to 0.8697 on the brains that choose and 0.8658 to 0.8734 on the test
  brain, +0.067 to +0.094 over the declared rule outside the search, every interval above zero.
  They reach 95% to 97% of the splits where the declared rule reaches 84% to 86%, with lists of
  1.3 to 1.6 N, which cost 0.019 to 0.035 of the 0.092 to 0.119 of recall they gain. What they
  leave is mostly unlabeled stretches over 200 um: 802 to 1,107 of the 1,141 to 1,563 splits
  without a candidate on the search brains (the declared rule: 2,260 of 4,941, with 2,273
  stretches of 100 to 200 um, of which the four leave 175 to 305). Over the nine brains a list
  is 2.0 to 6.4 pairs for every 100 nodes and 1.2 to 1.7 N: the lists follow N, which is 1.44 to
  4.31 pairs for every 100 nodes, not the nodes the price counts.
* **With the findings and without: no difference shows.** The best score on the search brains
  after a number of programs (the declared rule scores 0.7874):

  | programs | `06` (findings) | `07` (findings) | `08` | `09` |
  |---:|---:|---:|---:|---:|
  | 1 | 0.8572 | 0.8572 | 0.8627 | 0.8500 |
  | 10 | 0.8626 | 0.8630 | 0.8651 | 0.8603 |
  | 20 | 0.8637 | 0.8665 | 0.8653 | 0.8656 |
  | 30 | 0.8646 | 0.8667 | 0.8658 | 0.8656 |
  | 40 | 0.8653 | 0.8667 | 0.8658 | 0.8658 |

  The first program of every search is 6.3 to 7.5 points above the declared rule and the 39
  that follow add 0.3 to 1.6; the four end within 0.14 points. A merge search with the findings
  began 5 to 10 points above one without and stayed there (the section of `merge_trial17` to
  `merge_trial19`); here the first programs with the findings (0.8572 twice) lie between the two
  without. Outside the search the two with the findings have 0.8697 and 0.8696 on the brains
  that choose and 0.8658 and 0.8674 on the test brain, the two without 0.8627 and 0.8668, and
  0.8662 and 0.8734. On the brains that choose both runs with the findings are above both
  without, by 0.3 to 0.7 points, where the two without are 0.4 apart; on the test brain the
  highest is a run without, and the other three lie within 0.2 points.
* **Two builds of rule** (each in full in the band of its figure, and in
  `results/runs/<run>/rule_in_words.txt` and `chosen_rule.py`; a reading of the rules, no part
  was taken out and scored). The two with the findings keep the declared rule's pairs in the
  order of the gap, without a tip's second pair where it is several times as far as the first,
  and then add families of farther pairs up to caps that are shares of the declared rule's rows
  (tips matched one to one, a cone ahead of a tip with no segment within 80 um, long segments,
  two tips that point at each other); 68% to 74% of what they return are pairs of the declared
  rule. The two without do not start from the declared list: from every tip the nearest segment
  and one chosen by the tip's direction, then pairs of tips ahead of each other at growing
  distances (to 500 and 1,000 um in `split_trial08`, which also takes a node 100 to 400 um ahead
  of a tip with nothing nearer ahead; to 300, 600 and 1,000 um in `split_trial09`); 58% to 62%
  are pairs of the declared rule. The first N of the list of `split_trial09` reach 4.5 to 6.7
  points more than the declared rule on the three groups, those of the others -0.3 to +3.0; the
  score does not read the order.
* **The rule of `split_trial08` reads the clock.** Its third, fourth and fifth list are left out
  on a brain where the rule has by then run for 400, 450 and 600 s. It took 122 to 456 s on the
  search brains, 16 to 1,340 s on the brains that choose and 200 s on the test brain: over 400 s
  on 802449, 794491, 794493 and 841260, where a list may have been left out (the records do not
  say), and what it returns there depends on the machine and on what runs beside it, also on
  the number of solutions evaluated at a time ("Several solutions at a time"). Its search took
  4 h 37 min and its choice 137 minutes, the others' 2 h 32 min to 2 h 48 min and 54 to 84
  minutes.
* **The searches.** 12, 9, 9 and 8 programs set a new best and 4, 2, 4 and 4 repeat an earlier
  score; none of the 160 failed and none scored under the declared rule (the lowest 0.8407). In
  every run the best program of the search is the one chosen, and all twenty solutions scored
  again gave their recorded score. 2 h 47 min, 2 h 32 min, 4 h 37 min and 2 h 48 min; 16.35,
  16.30, 13.96 and 10.58 USD by the engine's accounting (the last total of
  `shinka/results/evolution_run.log`). With the choice (70, 54, 137 and 84
  minutes, one solution after another) and the test (5 to 8 minutes) a chain took 4 h 7 min,
  3 h 36 min, 7 h 6 min and 4 h 23 min.
* **Not shown**: what the findings are worth to a split search (two runs a setting, and the
  settings no farther apart than the runs of one). What a part of a rule is worth (the rules
  were read). What the rule of `split_trial08` returns under another load. That the candidates
  gained are of use to a policy: reaching is not repairing ("Where the candidates lie, what the
  labels say of them, and what joining them does", measured for the first five split rules
  only). 794495 had by then been looked at for thirty-four runs (the count since: the section
  of `merge_trial26` to `merge_trial28`, "Not shown"); setting runs side by side on it
  describes them and chooses nothing.

## Results: `split_trial10` to `split_trial13`, four split trials of 100 programs, two with the findings and two without (2026-12-09)

![The eight split searches by the present score step by step by the score on the search brains, and their chosen rules on the brains that choose and on the test brain, with the first N of a list and with all of it](figures/split_search_progress_nodes.png)

Four ShinkaEvolve searches of 100 programs with Claude Opus 5.5, the settings of `split_trial06`
to `split_trial09` but for the number of programs: `split_trial10` and `split_trial11` with the
findings of the split exploration in their task text (39,059 characters), `split_trial12` and
`split_trial13` without (9,781). The user's words: "launch 4 more split runs, this time 100
generations, 2 with findsing and 2 withnot, using shinka_evolve, each run is separate to each
other, and run the complete process, including the figure generation". Each ran as one batch job
on a node of its own (20 cores, 200 GB; code of commit `0478bcc`; a job went on to its search
only when the task text its self-test wrote had the expected bytes), with the choice five
solutions at a time, and was chosen and tested by itself, so the test brain was looked at four
more times. The figure holds the eight searches by the present split score. Mean of a group's
brains: the score, in brackets the recall of all the rule returns, and the length of its list in
N:

| | search brains | brains that choose | test brain (794495) |
|---|---|---|---|
| declared rule | 0.7874 (0.8448), 1 N | 0.7956 (0.8576), 1 N | 0.7798 (0.8460), 1 N |
| `split_trial10` (findings; program 88 of 100) | 0.8764 (0.9473), 1.24 N | 0.8696 (0.9434), 1.21 N | 0.8739 (0.9545), 1.22 N |
| `split_trial11` (findings; program 77 of 100) | 0.8732 (0.9487), 1.33 N | 0.8743 (0.9491), 1.24 N | 0.8779 (0.9594), 1.23 N |
| `split_trial12` (program 91 of 100) | 0.8892 (0.9465), 1.04 N | 0.8908 (0.9466), 0.97 N | 0.8967 (0.9527), 0.85 N |
| `split_trial13` (program 84 of 100) | 0.8686 (0.9358), 1.19 N | 0.8722 (0.9391), 1.10 N | 0.8822 (0.9519), 1.05 N |
| `10` minus declared, by the score | +0.0889 (+0.0758 to +0.1075) | +0.0740 (+0.0635 to +0.0854) | +0.0941 (+0.0765 to +0.1122) |
| `11` minus declared, by the score | +0.0858 (+0.0732 to +0.1034) | +0.0787 (+0.0682 to +0.0899) | +0.0981 (+0.0815 to +0.1149) |
| `12` minus declared, by the score | +0.1018 (+0.0870 to +0.1216) | +0.0951 (+0.0831 to +0.1072) | +0.1169 (+0.0990 to +0.1344) |
| `13` minus declared, by the score | +0.0811 (+0.0685 to +0.1002) | +0.0765 (+0.0661 to +0.0875) | +0.1023 (+0.0847 to +0.1185) |
| recall of the first N of the list: `10`, `11`, `12`, `13` | 0.9123, 0.9160, 0.9404, 0.9048 | 0.9028, 0.9100, 0.9399, 0.9261 | 0.9305, 0.9400, 0.9527, 0.9497 |
| splits without a candidate: declared, `10`, `11`, `12`, `13` | 4,941, 1,563, 1,496, 1,517, 1,685 of 26,478 | 4,177, 1,500, 1,287, 1,355, 1,564 of 24,337 | 1,191, 352, 314, 366, 372 of 7,736 |

Per brain: [split_trial10](figures/split_trial10.png), [split_trial11](figures/split_trial11.png),
[split_trial12](figures/split_trial12.png), [split_trial13](figures/split_trial13.png); by the
number of candidates kept: [split_trial10](figures/split_trial10_budget.png),
[split_trial11](figures/split_trial11_budget.png), [split_trial12](figures/split_trial12_budget.png),
[split_trial13](figures/split_trial13_budget.png).

* **All four found a rule, and that of `split_trial12` scores highest of the eight.** Three of
  the four score 0.8686 to 0.8764 on the search brains, 0.8696 to 0.8743 on the brains that
  choose and 0.8739 to 0.8822 on the test brain (the four of 40 programs: 0.8653 to 0.8667,
  0.8627 to 0.8697, 0.8658 to 0.8734). `split_trial12` has 0.8892, 0.8908 and 0.8967, 1.3 to
  1.6 points above the next run on every group. It does not reach more than the other three
  (their recall: 0.9358 to 0.9487, 0.9391 to 0.9491, 0.9519 to 0.9594); it returns less: 2.86,
  2.79 and 2.80 pairs for every 100 nodes, where they return 3.36 to 3.78, 3.35 to 3.74 and
  3.49 to 4.07 and the declared rule 2.87, 3.10 and 3.31. Outside the search it returns fewer
  pairs than the declared rule and reaches 8.9 and 10.7 points more of the splits.
* **A rule that sets the length of its list by the price.** The rule of `split_trial12` (in
  full in the band of its figure, in `results/runs/split_trial12/rule_in_words.txt` and
  `chosen_rule.py`; a reading, no part was taken out and scored) makes one list: the declared
  rule's pairs, two tips up to 700 um apart that face each other, and nodes 50 to 400 um ahead
  of a tip, all ordered by one count, the tips expected by chance in the volume a pair spans.
  It then counts the pairs the declared rule would return and cuts its list at 2.8 pairs for
  every 100 nodes, between 0.8 and 1.25 times N: 0.80 N on 802449, 794491 and 794493, 0.85 N on
  794495, 0.96 to 1.14 N on 754610, 841260 and 754612, and 1.25 N on 754613 and 789202, where N
  is fewest for a brain's nodes. The lists of the seven other rules follow N (1.0 to 1.7 N on
  every brain). Its order is the best of the eight as well: its first N reach 0.9404, 0.9399
  and 0.9527, and it has the declared rule's recall with 46%, 54% and 31% of N kept (the other
  three of this section: 85% to 90%, 78% to 88%, 60% to 89%). 64% to 66% of what it returns are
  pairs of the declared rule (the other three: 65% to 75%).
* **The other three.** The two with the findings are built as the two with the findings before
  them: the declared rule's pairs pruned, then families of farther pairs up to caps that are
  shares of those pairs (eight families and a vote among them in `split_trial10`, six in
  `split_trial11`). `split_trial13` lists pairs of tips ahead of each other first and then the
  declared rule's pairs, filtered by them. None of the four rules reads the clock.
* **100 programs against 40.** The best score on the search brains after a number of programs
  (the four searches of 40 programs ended at 0.8653 to 0.8667):

  | programs | `10` (findings) | `11` (findings) | `12` | `13` |
  |---:|---:|---:|---:|---:|
  | 1 | 0.8599 | 0.8608 | 0.8544 | 0.8530 |
  | 10 | 0.8614 | 0.8613 | 0.8653 | 0.8537 |
  | 25 | 0.8689 | 0.8669 | 0.8707 | 0.8590 |
  | 40 | 0.8714 | 0.8693 | 0.8778 | 0.8610 |
  | 50 | 0.8738 | 0.8729 | 0.8812 | 0.8614 |
  | 75 | 0.8755 | 0.8730 | 0.8881 | 0.8670 |
  | 100 | 0.8765 | 0.8733 | 0.8899 | 0.8698 |

  The 60 programs after the fortieth add 0.4 to 1.2 points (0.0051, 0.0041, 0.0121, 0.0088),
  and the last new best is program 100, 98, 96 and 92. After 40 programs, where the eight
  searches differ in the findings and in the programs still to come, these four stand at
  0.8610 to 0.8778, 1.7 points apart: three above all four of 2026-12-08 and one below them.
* **With the findings and without: no difference shows, and two runs of one setting are two
  points apart.** `split_trial12` and `split_trial13` have identical settings, and their rules
  score 2.1 points apart on the search brains, 1.9 on the brains that choose and 1.5 on the
  test brain; the two with the findings are 0.3 to 0.5 apart. Of the eight runs, on the brains
  that choose the four with the findings have 0.8697, 0.8696, 0.8696 and 0.8743 and the four
  without 0.8627, 0.8668, 0.8908 and 0.8722; on the test brain 0.8658, 0.8674, 0.8739 and
  0.8779 against 0.8662, 0.8734, 0.8967 and 0.8822. The first program of a search scores
  0.8572, 0.8572, 0.8599 and 0.8608 with the findings and 0.8627, 0.8500, 0.8544 and 0.8530
  without.
* **The rule of `split_trial12` is slow, and the evaluator's limit outside a search was raised
  after it.** It takes 158 to 702 s on the search brains (the other three 46 to 210 s; a brain
  has 900 s there), 13 to 2,723 s on the brains that choose (7 to 755 s) and 254 s on the test
  brain (65 to 75 s). Its search took 12 h 10 min (5 h 44 min to 5 h 55 min) and its choice
  165 minutes (17 to 20): evaluated five at a time, three of its finalists took 3,048 to
  3,421 s on 794491 and two passed the 3,600 s a brain had, and those two were evaluated again
  by themselves, one after the other. The chosen rule is one of the two (2,723 s there by
  itself). Since then a brain outside a search has 10,800 s ("Several solutions at a time").
* **The searches.** 28, 19, 30 and 26 programs set a new best and 4, 8, 4 and 12 repeat an
  earlier score; none of the 400 failed and none scored under the declared rule (the lowest
  0.8440). The five finalists of a run are within 0.0007 to 0.0016 on the brains that choose,
  and in no run is the one chosen the search's last new best; all twenty solutions scored again
  gave their recorded score. 5 h 44 min, 5 h 55 min, 12 h 10 min and 5 h 51 min; 50.11, 45.09,
  42.22 and 34.79 USD by the engine's accounting (the last total of
  `shinka/results/evolution_run.log`; the engine's limit was 60 USD). With the choice (17, 17,
  165 and 20 minutes) and the test (5 to 8 minutes) a chain took 6 h 10 min, 6 h 22 min,
  15 h 7 min and 6 h 19 min.
* **Beside the pairs several rules return.** The rule of `split_trial12` is not among the seven
  rules combined on 2026-12-09 (its search had not ended). By itself it scores above the pairs
  at least four of the seven return, 0.8908 against 0.8808 on the brains that choose and 0.8967
  against 0.8858 on the test brain, with 0.5 and 0.9 points less recall and 2.79 and 2.80 pairs
  for every 100 nodes against 3.54 and 3.80; the pairs at least two of the seven return reach
  2.1 points more than it on both, with 5.03 and 5.41 pairs ("The pairs several split rules
  return"). No combination with it has been counted.
* **Not shown**: what the findings are worth to a split search (four runs a setting, and the
  runs of one setting farther apart than the settings). Why one search of the four found the
  build of `split_trial12` (one run; another run of its setting ended 2 points below). What a
  part of a rule is worth (the rules were read). That the candidates gained are of use to a
  policy ("Where the candidates lie, what the labels say of them, and what joining them does",
  measured for the first five split rules only). 794495 had then been looked at for thirty-eight
  runs, the twenty-six then kept and twelve deleted since, and three times for combinations of
  split rules (2026-12-09: one of four rules, deleted since, and two of seven; the count since:
  the section of `merge_trial26` to `merge_trial28`, "Not shown"); setting runs
  side by side on it describes them and chooses nothing.

## The pairs several split rules return (2026-12-08 to 12-10; no search)

Rules found by searches made apart return mostly the same right pairs and different wrong ones,
so a pair of segments that several of them return is worth its price more often than a pair one
rule returns alone. `combine_runs.py` makes one rule of that, for any number of runs of one kind:

![The chosen rules of K searches; on the four search brains, from the rules' stored candidates, how many of the rules return each candidate; the candidates at least m rules return, m being the number that scores highest there, written as one rule file; the same count once on the four brains that choose and, after it, once on 794495](../figures/combine_runs.png)

Every run of the kind that found a rule by the present score takes part, or the runs of
`--trials`; they are the runs searched by one version of the metric package, the capsule's own
or the one `--metric` names ("The task"). From the chosen rules' stored candidates on the search brains the script scores, for
every m, the candidates at least m of the rules return, and takes the m that scores highest
there, or the m of `--least`: the score takes the m of a short list, and a smaller m keeps more
of what the rules return and reaches more errors. The combination is written as one rule file,
the rules unchanged in it, when it scores above each of them or when its m was given (for merge
it does not score above them: below; one was written with its m given). `--verify` runs the file
on the search brains and compares what it returns with the count, row by row. `--choice` counts the
combination on the brains that choose from the candidates the runs' choices left there, that m
and no other, once, and logs it; `--test` does the same on the test brain from the candidates
the runs' tests left there, after the count on the brains that choose; `--plot` draws the
counts, a row for every m counted. The picture shows the m of the score.

**Seven rules at two values of m (2026-12-09, at the user's word).** The user's aim is "a
integrated policy that have a high recall rate overall" from the runs made, "one with large m
and small m". The rules are those of `split_trial06` to `09` and of `split_trial10`, `11` and
`13` (searches of 100 programs of 2026-12-09, the first two with the findings);
`split_trial12` was still searching and was left out ("just run the combined results using
existed runs"; its rule beside these combinations: its section, above). On the search brains, from the rules' stored lists (mean of the brains):

| Pairs kept | recall | pairs per 100 nodes | score |
|---|---|---|---|
| the rule of `split_trial10`, the highest single rule by the score | 0.9473 | 3.55 | 0.8764 |
| the rule of `split_trial08`, the single rule that reaches most | 0.9580 | 4.61 | 0.8658 |
| returned by all seven rules | 0.9111 | 2.24 | 0.8663 |
| by at least six | 0.9300 | 2.71 | 0.8757 |
| by at least five | 0.9406 | 3.05 | 0.8796 |
| by at least four | 0.9501 | 3.49 | 0.8803 |
| by at least three | 0.9592 | 4.12 | 0.8767 |
| by at least two | 0.9683 | 5.03 | 0.8676 |
| by any | 0.9753 | 7.05 | 0.8344 |

Two of them were written as rules, `results/combined/split_06_07_08_09_10_11_13_m4.py` (the m of
the score) and `..._m2.py` (given, for recall), and each was counted once on the brains that
choose and once on 794495, from the candidates each run's own choice and test left there; no
rule was run, and each count is a line of `results/hidden_use.log`:

![On the four brains that choose (mean) and on the test brain 794495: recall, number of candidates returned (of the four brains together, and of the test brain) and score of the declared rule, of the rules of split_trial06 to split_trial11 and split_trial13, and of the pairs at least four and at least two of the seven rules return; at least four has the rules' recall with fewer pairs than all but one of them and scores above each on both; at least two reaches more than every rule, returns more pairs and scores at the rules' level; under each combination's name stands where its m is from, chosen on the search brains (four) or given by hand (two), and neither on the brains shown](figures_combined/split_06_07_08_09_10_11_13.png)

| Pairs kept | brains that choose: recall | pairs per 100 nodes | score | 794495: recall | pairs per 100 nodes | score |
|---|---|---|---|---|---|---|
| the declared rule | 0.8576 | 3.10 | 0.7956 | 0.8460 | 3.31 | 0.7798 |
| the rule of `split_trial06` | 0.9543 | 4.23 | 0.8697 | 0.9570 | 4.56 | 0.8658 |
| of `split_trial07` | 0.9505 | 4.04 | 0.8696 | 0.9563 | 4.45 | 0.8674 |
| of `split_trial08` | 0.9548 | 4.61 | 0.8627 | 0.9652 | 4.95 | 0.8662 |
| of `split_trial09` | 0.9495 | 4.14 | 0.8668 | 0.9599 | 4.33 | 0.8734 |
| of `split_trial10` | 0.9434 | 3.69 | 0.8696 | 0.9545 | 4.03 | 0.8739 |
| of `split_trial11` | 0.9491 | 3.74 | 0.8743 | 0.9594 | 4.07 | 0.8779 |
| of `split_trial13` | 0.9391 | 3.35 | 0.8722 | 0.9519 | 3.49 | 0.8822 |
| returned by at least four of the seven | 0.9516 | 3.54 | 0.8808 | 0.9619 | 3.80 | 0.8858 |
| returned by at least two of the seven | 0.9676 | 5.03 | 0.8670 | 0.9734 | 5.41 | 0.8652 |

* **At least two: more of the splits than any rule reaches.** Its recall is above each of the
  seven rules by 1.3 to 2.8 points on the brains that choose and by 0.8 to 2.2 on 794495 (1.0 to
  3.3 on the search brains), and above all seven on each of the nine brains: it leaves 3.2% and
  2.7% of the splits where the declared rule leaves 14.2% and 15.4%. It returns 9% to 55% more
  pairs than the rules: 3.95 M on the four brains that choose together against 2.62 M to 3.62 M
  (1.61 of the declared rule's N there) and 494 K on 794495 against 318 K to 452 K (1.63 N). By
  the score it is at the rules' level and not above it: on the brains that choose above `08`,
  level with `09` and 0.3 to 0.7 points under the other five; on 794495 under all seven, by 0.1
  to 1.7 points (the intervals against `06`, `07` and `08` hold zero).
* **At least four: the rules' recall from fewer pairs, and the highest score.** Its score less
  each rule's is +0.0064 to +0.0181 on the brains that choose and +0.0036 to +0.0199 on 794495
  (+0.0039 to +0.0149 on the search brains), every interval over resampled neurons above zero but
  the one against `13` on 794495, the highest rule there (+0.0000 to +0.0075). Its recall is
  above five of the rules on the brains that choose and above six on 794495 (under `06` and `08`
  by 0.3 points, under `08` by 0.3), and it returns 4% to 24% fewer pairs than six of the rules
  and 5% and 9% more than `13`: 2.76 M and 347 K (1.12 N and 1.15 N).
* **What a point of recall costs.** From at least four to at least two the recall rises by 1.60
  points on the brains that choose and by 1.15 on 794495, for 43% and 42% more pairs and 1.4 and
  2.1 points of the score. On the search brains the pairs any rule returns add 0.7 points to at
  least two for 40% more pairs again, and 2.5% of the splits are reached by no rule.
* **By brain.** At least four scores 0.9162, 0.8641, 0.8801 and 0.8626 on the brains that choose
  (789202, 794491, 794493, 841260), above all seven rules on each. At least two scores 0.9229,
  0.8319, 0.8498 and 0.8635: above all seven on 789202 and 841260, under all seven on 794491 and
  794493; its recall there is 0.9731, 0.9725, 0.9760 and 0.9486.
* **The rule files** returned the counted rows on every search brain (`--verify`; 0.8803 and
  0.8676 there) and take the seven rules' time, one rule after another: 1,035, 429, 393 and
  1,173 s (754610, 754612, 754613, 802449) for at least four and 1,039, 407, 388 and 1,155 s for
  at least two, 0.72 to 0.82 of the seven rules' recorded seconds together. On 794491 those are
  5,324 s together: more than the 3,600 s a brain the evaluator allowed until 2026-12-09, and
  within the 10,800 s it allows since ("Several solutions at a time"); a file was not run
  there. The rule of `split_trial08` in them reads the clock (its section, above).
* **What the counts on 794495 are.** Both combinations were fixed before a hidden brain was
  read, one by the score of the search brains and one by hand, and the two counts describe two
  working points. They choose nothing: counting several combinations there to keep the best
  would make 794495 a brain that chooses.
* **Not shown**: at least three, or any rule's pairs, outside the search brains. The rule files
  run outside the search brains (the counts are of stored candidates). A combination with the
  rule of `split_trial12`, which by itself scores above both. Whether a search that starts from a combined rule finds more. What joining
  the pairs gained does ("Where the candidates lie, what the labels say of them, and what
  joining them does").

**Why runs, and why split (2026-12-08; search brains).**

* **Runs, not the programs of one run** (the five highest programs of `split_trial07` and of
  `split_trial09`, one that repeats another's score left out; the eight that are not a run's
  chosen rule were run once more by the evaluator; no script in the repository). The pairs two
  programs of one run both return score 0.00 to 0.15 points above the better of the two (20 pairs
  of programs, median 0.03): of the pairs either returns, both return 88% to 100%. For two
  programs of different runs it is 0.60 to 0.75 points (25, median 0.64) and 55% to 56%. The
  pairs all five programs of a run return: +0.14 and +0.10.
* **A run's other programs were tried again, with little gain** (the engine's databases of
  `split_trial06` to `09` and the errors each program reached, `reached/`; no rule run, no
  script in the repository). All
  programs of a run together reach 1.4 to 2.0 points of recall beyond its final rule (433 to
  604 errors, at least 80% of them unlabeled stretches over 100 um). Of the 160 proposals 26
  were made from the best program so far. Of the 38 programs that scored below the best so far
  and reached at least 0.5 points it missed, 25 became parents; the 32 proposals made from them
  set 3 new bests, 0.36 points in all.
* **For merge the same count shows no gain** (the stored lists on the search brains of the
  thirteen merge rules kept on 2026-12-09, `merge_trial13` to `merge_trial25`; counted again
  with the sixteen on 2026-12-10, below): the highest single rule scores 0.9044
  (`merge_trial23`), the nodes at
  least three of the seven rules searched with the findings return 0.8825, those at least three
  of the thirteen return 0.8655, the best pair's common nodes 0.8740 and the best pair's nodes
  together 0.8959. A merge candidate is a node, and the rules reach one site by different
  nodes: 228 of the 262 sites are reached by at least seven of the thirteen rules, and 12% of
  the nodes any rule returns are returned by at least seven. Not tried: agreement of merge rules
  by place, not by node.

**Seven merge rules at m = 2, and the merge sites of 794495 one by one (2026-12-10, at the
user's word).** With the sixteen merge rules kept, no vote scores above its best rule on the
search brains, `merge_trial27` by itself (0.9230): of all sixteen the highest is the nodes at
least four return, 0.8781; of the six, seven and eight rules that score highest there by
themselves (`16`, `23`, `24`, `26`, `27`, `28`; with `13`; with `15`) the nodes at least two
return, 0.8897, 0.8940 and 0.8902. The user asked for the figure with six to eight of the runs
and chose the seven with m = 2. The runs were picked by the search brains alone, and so was
the m: of the seven's votes it scores highest there (m = 1 to 7: 0.7949, 0.8940, 0.8882,
0.8195, 0.6949, 0.5626, 0.2067). It was passed with `--least`, without which the script writes
no combination that is not above its best rule
(`results/combined/merge_13_16_23_24_26_27_28_m2.py`; the file was not run), and the
combination was counted once on the brains that choose and once on 794495:

![On the four brains that choose (mean; 493 merge errors together) and on the test brain 794495 (82 merge errors): recall, number of nodes returned and score of the declared rule, of the rules of merge_trial13, 16, 23, 24, 26, 27 and 28, and of the nodes at least two of the seven rules return, the m that scores highest on the search brains; on both the combination lies among its rules and below the best of them](figures_combined/merge_13_16_23_24_26_27_28.png)

| The nodes at least two of the seven return | search brains | brains that choose | 794495 |
|---|---|---|---|
| recall | 0.9583 | 0.8937 | 0.9268 |
| % of the nodes | 1.61 | 1.86 | 1.49 |
| score | 0.8940 | 0.8195 | 0.8673 |
| the seven rules by themselves, score | 0.8850 to 0.9230 | 0.7953 to 0.8715 | 0.8355 to 0.8856 |
| the highest of them | `27` | `27` | `26` |

On every group the combination lies among its rules and below the best of them (less
`merge_trial27` on the brains that choose: -0.0521, -0.0932 to -0.0232). The rules reach a site
by different nodes, as above: the nodes all seven return have a recall of 0.21 on the search
brains.

Whether the rules miss the same sites of 794495 was then counted once, site by site, from the
candidates the sixteen runs' own tests left there (by a scratch script that is now
`combine_runs.py --kind merge --sites 794495 --metric old`; table
`results/combined/merge_sites_by_rule_794495.csv`; one line of the log; counted again after
every further merge run's test, step 12 of the Procedure):

![Of the 82 merge sites of the test brain 794495, the share reached by none, one, ... all sixteen of the chosen rules of merge_trial13 to merge_trial28: all sixteen reach 82.9% (68 sites), ten to fifteen 8.5% (7), one to five 6.1% (5), none 2.4% (2)](figures_combined/merge_sites_by_rule_794495.png)

Of the brain's 82 merge sites a rule reaches 71 to
77 and the declared rule 69; all sixteen reach 68, and the nodes any of them returns reach 80.
That list is 10.7 N long (6.68% of the nodes) and scores 0.7086, below every rule (0.8355 to
0.8888): a site there is 1.22 points of recall, the price of 0.305% of the nodes (27,812). Two
sites no rule reaches, both on one neuron and on an unbranched path, 23 nodes reaching each;
five more are reached by one to five rules, all on a path, three of them by `merge_trial26` to
`28` alone. Of the 61 sites at a branch point every rule reaches 59, of the 21 on a path 9. So
a rule misses 5 to 11 sites and only two of them are missed by all, and those two have nodes
that reach them, which no rule returns.

For the four runs searched by the newer metric version the same count has a table and a
figure of its own (`combine_runs.py --kind merge --sites 794495`;
`results/combined/merge_sites_by_rule_794495_4d3b20a.csv`; counted on 2026-12-17 after the
tests of `merge_trial29` and `merge_trial30` and again with `merge_trial31` and
`merge_trial32`, a line of the log each time). The sites are that version's by the brain's
present tracings, 128 where the figure above has 82, so the two figures do not compare:

![Of the 128 merge sites of the test brain 794495 by the newer metric version, the share reached by none, one, two, three and all four of the chosen rules of merge_trial29 to merge_trial32: all four reach 78.1% (100 sites), three 3.1% (4), two 3.1% (4), one 5.5% (7), none 10.2% (13)](figures_combined/merge_sites_by_rule_794495_4d3b20a.png)

Of the 128 sites a rule reaches 104 to 111 and the declared rule 89; all four reach 100, and
the nodes any of them returns reach 115. That list is 5.67 N long (3.52% of the nodes) and
scores 0.7575, between the rules (0.7472 to 0.7828): a site there is 0.78 points of recall,
the price of 0.195% of the nodes (17,817). Thirteen sites no rule reaches, twelve on an
unbranched path and one at a branch point, with 8 to 27 nodes reaching each; fifteen more are
reached by one to three rules, all on a path. Of the 72 sites at a branch point every rule
reaches 71, of the 56 on a path 29. Every site that not all four reach is one the declared
rule misses: of its 39, all four reach 11 and none reaches 13.

The count of the sixteen rules was then made on the four brains that choose, at the user's word (2026-12-10;
`combine_runs.py --kind merge --sites 789202 794491 794493 841260`, with `--metric old` since
2026-12-16; from the candidates each
run's choice left there, no rule run; a table a brain in `results/combined/` and a line a brain
in the log; not part of step 12, counted again only at the user's word):

![Of the merge sites of each of the four brains that choose (789202 with 27, 794491 with 179, 794493 with 96, 841260 with 191), the share reached by none, one, ... all sixteen of the chosen rules of merge_trial13 to merge_trial28, a panel a brain: all sixteen reach 55.6% (15 sites), 81.0% (145), 75.0% (72) and 84.8% (162), none 3.7% (1), 2.2% (4), no site and 3.7% (7)](figures_combined/merge_sites_by_rule_789202_794491_794493_841260.png)

Of the 493 merge sites of the four brains all sixteen rules reach 394 (79.9%), none reaches 12
(1, 4, 0 and 7 by brain) and one rule reaches 3; the nodes any rule returns reach 481. A rule
reaches 16 to 25 of the 27 sites of 789202, 158 to 171 of 179, 76 to 93 of 96 and 171 to 179 of
191, the declared rule 16, 150, 75 and 163. As on 794495, every site that no rule reaches is on
an unbranched path and is one the declared rule misses too (it misses 89): of the 293 sites at
a branch point every rule reaches 282, of the 200 on a path 112. No site of these brains was
looked at, and the count takes no part in a choice.

The four sites that no rule or one rule reaches were then drawn, at the user's word
(`site_places.py --sites 794495`; a look at the test brain's image and tracings at these four
places, drawn twice that day, the second time for the fragments' colours, and four times on
2026-12-11: for each site's kind in its column's header (the kinds of "Why the capsule counts
such sites", below), twice for one field in all three rows (300 um across, then the 150 um
the user had meant), and once more for a second figure with a wider field, both written by
one run (`--field 150 300`); six more lines of the log; no rule run and nothing counted). The
field is 150 um across in the first figure and 300 um in the second:

![The four merge sites of the test brain 794495 that none of the sixteen chosen merge rules reaches (sites 41 and 43, on neuron N012-794495-YZ, of the kind "stays within 10 um of its neuron's tracing") or one of them (sites 26 and 27, on N011-794495-PP, the rule of merge_trial26, of the kind "strays beyond 10 um, no tip past 100 um: along another neuron's tracing"), a column each in three panels, each the box of 150 um around the site: the image with the skeleton, the skeleton, a colour a fragment, with the nodes the rules return there, and the ground truth](figures_combined/merge_sites_by_rule_794495_places.png)

![The same four merge sites of the test brain 794495 in the same three panels, each the box of 300 um around the site](figures_combined/merge_sites_by_rule_794495_places_300um.png)

A column a site, in the three panels of the places of `rule_parts.py` ("The rule of
`merge_trial16`, part by part"), here all three of one field, a box around the site that is
150 um across in the first figure (75 um to each side on every axis; the user, 2026-12-11) and
300 um across in the second (the figures of `rule_parts.py` have the image and the ground
truth in a box of 100 um and the skeleton in one of 300 um): the image (XY maximum projection
of the box) with the skeleton, the skeleton with the nodes the rules return, and the ground
truth. The ring is the site, a star another site in view, the nodes at which a cut removes a
site's merge are yellow, a black dot is a node at least one of the sixteen rules returns, a
blue plus a node by which a rule reaches the column's site. The site's own fragment is dark
blue, and every other fragment in view has one of four colours, given so that two fragments of
one colour lie apart (1, 2, 7 and 5 fragments in the four views of 150 um and 3, 4, 18 and 12
in those of 300 um, the site's own among them). The sites are the table's and not picked by
eye. Sites 41 and 43, which no rule reaches, are each on a fragment with one tracing along it,
the only tracing in either box; no rule returns a node within the 150 um box of either, and
within the 300 um boxes none around site 41 and four around site 43, all on other fragments.
Sites 26 and 27 are 63 um apart on one fragment, along a fibre that two tracings follow side
by side between them (the two tracings in the box of 150 um; that of 300 um holds a third);
the rule of `merge_trial26` returns two nodes there, both within the reach of site 27 and one
within that of site 26, and the nodes the other rules return on that fragment lie outside
both. Not shown: the depth (the panels project along z), the segmentation, and any other site;
why the capsule counts the four sites is measured below ("Why the capsule counts such sites").

For comparison, four of the 68 sites that all sixteen rules reach were drawn the same way, at
the user's word (2026-12-11; `site_places.py --sites 794495 --every 4 --field 150 300`: one
draw at random with seed 0, the seed fixed before the draw and no second draw made; sites 18,
40, 52 and 67; one line of the log):

![Four of the 68 merge sites of the test brain 794495 that all sixteen chosen merge rules reach, drawn at random (sites 18, 40, 52 and 67, each at a branch point of its fragment, of the kinds "leaves at the site, onto another neuron's tracing" and, site 52, "leaves at the site, onto no tracing"), a column each in the same three panels, each the box of 150 um around the site](figures_combined/merge_sites_by_rule_794495_places_every_rule.png)

![The same four merge sites that all sixteen rules reach, each in the box of 300 um around the site](figures_combined/merge_sites_by_rule_794495_places_every_rule_300um.png)

All four are at a branch point of their fragment (a cut at one of 10, 7, 6 and 9 nodes
removes the merge) and of a kind "leaves at the site": at sites 18, 40 and 67 a second tracing
meets the neuron's at the site and the fragment's branches go on along both, at site 52 one
branch goes on where the box holds no tracing. The rules reach the four sites by 3, 2, 2 and 1
of those nodes, and return 18, 15, 12 and 2 further nodes in the boxes of 150 um (59, 58, 24
and 13 in those of 300 um; 4, 2, 2 and 2 fragments in view, then 6, 3, 3 and 5). Beside them,
the four sites above lie on a plain path with no branch at the site. Four sites of 68 in one
draw: an illustration, from which no share is to be read (the shares by kind are those of
`site_kinds.py`, below). None of the four figures is part of step 12 of the Procedure: they
are drawn again only at the user's word, each run of the script a look at the test brain.

Why the capsule counts such sites, and how many sites are of their kind (2026-12-10, by the
capsule's own metric version; `site_kinds.py`, with `--metric old` since 2026-12-17, which
gives again, site by site, the tables of the scratch scripts this was first counted with; the
script by the newer version is the last paragraph of this part). The capsule measures a fragment against the
nodes of the tracing that carry the fragment's label, not against the tracing (`MergeCountMetric`:
a part of the fragment more than 10 um from those nodes, a run of under 50 um along them counted
as away, that ends in a tip more than 100 um from them), so a site can stand where the tracing's
labels end while the fragment goes on beside the tracing. The same rule was applied with the
neuron's whole tracing in place of the labelled nodes (the distance to its polyline in the
cache) to the fragment of every merge site of the four search brains:

| What the site's fragment does, measured against its neuron's whole tracing | Sites | At a branch point | On a path | The declared rule misses | Of the cable the capsule counts as added |
|---|---|---|---|---|---|
| stays within 10 um of it (at most 50 um of its cable beyond) | 46 | 0 | 46 | 27 | 6.0% |
| lies beyond 10 um for more cable than that, with no tip beyond 100 um, along another tracing | 10 | 5 | 5 | 0 | 3.0% |
| the same, along no other tracing | 77 | 37 | 40 | 15 | 14.7% |
| leaves it at the site, onto another tracing | 21 | 15 | 6 | 2 | 30.5% |
| leaves it at the site, onto no tracing | 101 | 75 | 26 | 17 | 43.0% |
| leaves it elsewhere on the fragment | 7 | 2 | 5 | 1 | 2.8% |
| all | 262 | 134 | 128 | 62 | |

"Leaves it at the site": a part the rule counts (over 10 um from the whole tracing, a tip over
100 um from it) begins within 50 um of path of the site; "along" or "onto another tracing": at
least half of the cable beyond 10 um, or of that part's nodes, lies within 10 um of another
neuron's tracing. So 46 of the 262 sites (18%, all on a path, 27 of the 62 the declared rule
misses) are on a fragment that does not leave its neuron's tracing by more than the capsule's
10 um, and at 87 more it leaves by less than the rule counts. Over the 46, the fragment is a
median 1.0 um from the tracing beside nodes with its label (the cache's labels), 3.7 um beside
nodes with no label and 6.2 um beside nodes with another segment's label; at 44 of them at
least 50 um of the fragment lies beside nodes without its label, at 21 mostly beside nodes
with none and at 23 mostly beside nodes with another segment's. The four sites of 794495 that
none or one rule reaches, measured the same way once (one more line of the log; no candidates
read): 41 and
43 are of the first row (on one side of the site the fragment is 0.6 to 3.8 um from the
tracing, medians of every 20 um of path, and the tracing carries its label there; on the
other, 109 and 166 um long, 6.4 to 9.6 um from it, at most 10.9, beside nodes with no label
or with that of segments too short for the graph; the nearest other tracing over 400 um
away), 26 and 27 of the second (their fragment, 570 um long, lies under 2 um, medians again,
from the tracing of another neuron, N018-794495-YZ, from tip to tip; the tracing of the
sites' own neuron runs within 4 um of it for about 60 um between the two sites and lies up
to 81 um away beyond them). Not shown: whether a second fibre lies beside the tracing where a
fragment keeps 6 to 10 um from it (no image was read for this), and a count with the capsule's
own labels (the cache's are not the capsule's: at one of the 46 sites the cache gives the
segment's label to no node of the tracing).

The same was then measured at every merge site of the four brains that choose and of 794495, at
the user's word (the night of 2026-12-10; `site_kinds.py --brains <brain> --note ...`, to which
`--metric old` belongs since 2026-12-17, a line a
brain in the log; the pack's graph and sites, the cache's tracings and the capsule's record of
the sites are read, no candidates of a search's rule, no image, and no rule is run):

![The merge errors of the search brains (262), of the brains that choose (493) and of the test brain 794495 (82) by what the error's fragment does against the whole tracing of its neuron, a bar a group in three panels: the share of a group's errors of each kind, the share of a kind's errors that the present rule misses, and the share of the cable the capsule counts as added. The fragment stays within 10 um at 17.6%, 8.1% and 3.7% of the errors; it leaves at the site onto no tracing at 38.5%, 45.0% and 34.1%, and onto another neuron's tracing at 8.0%, 7.1% and 32.9%, with 30.5%, 14.3% and 85.8% of the added cable](figures_combined/merge_site_kinds.png)

| What the site's fragment does, measured against its neuron's whole tracing | Brains that choose: sites | At a branch point | On a path | The declared rule misses | Of the added cable | Test brain: sites | At a branch point | On a path | The declared rule misses | Of the added cable |
|---|---|---|---|---|---|---|---|---|---|---|
| stays within 10 um of it (at most 50 um of its cable beyond) | 40 | 1 | 39 | 13 | 1.0% | 3 | 0 | 3 | 2 | 0.1% |
| lies beyond 10 um for more cable than that, with no tip beyond 100 um, along another tracing | 4 | 3 | 1 | 0 | 0.3% | 4 | 2 | 2 | 2 | 0.3% |
| the same, along no other tracing | 174 | 80 | 94 | 42 | 9.4% | 19 | 12 | 7 | 6 | 1.5% |
| leaves it at the site, onto another tracing | 35 | 28 | 7 | 5 | 14.3% | 27 | 25 | 2 | 0 | 85.8% |
| leaves it at the site, onto no tracing | 222 | 173 | 49 | 27 | 72.8% | 28 | 21 | 7 | 3 | 12.2% |
| leaves it elsewhere on the fragment | 18 | 8 | 10 | 2 | 2.3% | 1 | 1 | 0 | 0 | 0.1% |
| all | 493 | 293 | 200 | 89 | | 82 | 61 | 21 | 13 | |

The first row is a smaller share outside the search: 8% of the sites of the brains that choose
(5, 10, 23 and 2 by brain) and 4% of 794495's, against 18% on the search brains, where 35 of
the 46 are 802449's; in every group it is the kind the declared rule misses most often (27 of
46, 13 of 40, 2 of 3). The sites at which the fragment leaves the tracing at the site are 47%,
52% and 67% of a group's sites and carry 74%, 87% and 98% of the cable the capsule counts as
added; on 794495 the 27 at which it goes onto another neuron's tracing carry 86% alone, and the
declared rule reaches each of them. The sites of rows two and three, where the fragment lies
farther than 10 um without a tip that the rule would count, are 33%, 36% and 28% of the sites
and hold 15 of the 62, 42 of the 89 and 8 of the 13 sites the declared rule misses. The four
sites of 794495 that none or one rule reaches are in the rows the first measurement gave them.
The tables are kept (`results/combined/merge_site_kinds_<brain>.csv`), and the figure is drawn
from them (`site_kinds.py --plot --metric old`) without a further look at a brain; a brain is
measured again only at the user's word. The tables of 841260 and 794495 are of the ground truth
those brains had until 2026-12-15 (191 and 82 sites): the command stops at them since, as the
packs name other sites, and the figure and the tables above are the record of that truth.
Nothing of these brains' sites goes into a task text, a findings file
or a rule. Not shown: why a fragment lies where it does (no image was read), the capsule's own
labels, and which of the chosen rules reach the sites of a kind (the two kinds of table were
not joined).

**The script by the newer metric version (2026-12-17, at the user's word).** `site_kinds.py`
takes `--metric` since that day and without it measures by the metric package at `4d3b20a`:
that version's packs and record of the sites, and its merge rule in place of the one above,
again with the neuron's whole tracing in place of the labelled nodes. By that rule
(`_partition_nodes` and `find_merge_junctions` of its `MergeCountMetric`; "What a merge site
is" under "A merge search by the newer version") a node within 5 um of the tracing is along
it, a gap of under 5 um of cable between two such nodes is bridged, a run along the tracing
whose longest path is under 50 um counts as away, and a part away from the tracing is a
merge's when it begins at a run along the tracing and holds a node over 50 um from it, with or
without a tip. The six kinds keep their names with 5 um in place of 10 and "not past 50 um"
in place of "no tip past 100 um", so a kind by one version is not the kind by the other and
the shares of the two versions do not compare. Checked on the search brains before another
brain was read: on the same fragment and distances the script's rule returns the nodes the
package's own two functions return in 390 of 390 cases (195 fragments of 754610, 754612 and
754613, by the distances to the whole tracing and to its labelled part), and with
`--metric old` the stored tables of 754612 and 754613 come out to the byte. All nine brains
were then measured, the five outside the search once and with a line a brain in the log, into
tables and a figure of their own (`results/combined/merge_site_kinds_<brain>_4d3b20a.csv`,
`figures_combined/merge_site_kinds_4d3b20a.png`), which replace nothing:

![The merge errors of the search brains (561), of the brains that choose (2,173) and of the test brain 794495 (128) by the newer metric version, by what the error's fragment does against the whole tracing of its neuron by that version's rule, a bar a group in three panels: the share of a group's errors of each kind, the share of a kind's errors that the present rule misses, and the share of the cable the capsule counts as added. The fragment stays within 5 um at 17.8%, 1.9% and 10.2% of the errors; it leaves at the site onto no tracing at 36.5%, 51.9% and 44.5%, and onto another neuron's tracing at 6.1%, 23.7% and 25.0%, with 27.7%, 40.7% and 89.3% of the added cable](figures_combined/merge_site_kinds_4d3b20a.png)

| What the site's fragment does, by the newer version's rule | Search brains: sites | At a branch point | The declared rule misses | Of the added cable | Brains that choose: sites | At a branch point | The declared rule misses | Of the added cable | Test brain: sites | At a branch point | The declared rule misses | Of the added cable |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stays within 5 um of it (at most 50 um of its cable beyond) | 100 | 7 | 72 | 4.6% | 42 | 0 | 33 | 0.1% | 13 | 1 | 10 | 0.3% |
| lies beyond 5 um for more cable than that, never 50 um away, along another tracing | 5 | 3 | 0 | 0.4% | 34 | 23 | 3 | 0.4% | 0 | 0 | 0 | 0.0% |
| the same, along no other tracing | 206 | 34 | 70 | 18.3% | 398 | 104 | 126 | 3.1% | 24 | 2 | 16 | 0.5% |
| leaves it at the site, onto another tracing | 34 | 25 | 4 | 27.7% | 514 | 390 | 51 | 40.7% | 32 | 29 | 1 | 89.3% |
| leaves it at the site, onto no tracing | 205 | 156 | 36 | 46.1% | 1,127 | 820 | 154 | 55.3% | 57 | 40 | 10 | 9.8% |
| leaves it elsewhere on the fragment | 11 | 2 | 7 | 3.0% | 58 | 17 | 17 | 0.4% | 2 | 0 | 2 | 0.1% |
| all | 561 | 227 | 189 | | 2,173 | 1,354 | 384 | | 128 | 72 | 39 | |

The sites at which the fragment leaves the tracing at the site are 43%, 76% and 70% of a
group's sites (239, 1,641 and 89) and carry 74%, 96% and 99% of the cable the capsule counts
as added; the declared rule misses 40, 205 and 11 of them (17%, 12% and 12%). On 794495 the
32 at which it goes onto another neuron's tracing carry 89% alone, and the declared rule
reaches all but one. The first row is 18%, 2% and 10% of the sites (90 of the search brains'
100 are 802449's, 26 of the 42 of the brains that choose 789202's) and in every group the
kind the declared rule misses most often (72 of 100, 33 of 42, 10 of 13); with rows two and
three, where the fragment lies beyond 5 um without getting 50 um away, it is 55%, 22% and
29% of the sites and holds 142 of the 189, 162 of the 384 and 26 of the 39 sites the
declared rule misses. As above, nothing of the sites of the brains outside the search goes
into a task text, a findings file or a rule, and a brain is measured again only at the
user's word. Not shown: which of the four rules of this version reach the sites of a kind
(the two kinds of table were not joined), and why a fragment lies where it does.

**Earlier combinations, deleted on 2026-12-09 at the user's word** (rule files, records and
figure; their four lines stay in `results/hidden_use.log`). The pairs the rules of `07` and `09`
both return, first as a rule file made by hand (2026-12-08): 0.8742 on the search brains and,
scored once on the brains that choose, 0.8759 (recall 0.9349 with 2.95 pairs per 100 nodes), 0.6
to 1.3 points above each of the rules of `06` to `09` there, every interval above zero;
`combine_runs.py --trials 7 9` counted the same from the stored candidates. The pairs at least
three of those four rules return (2026-12-09): score 0.8754, 0.8767 and 0.8816 on the search
brains, the brains that choose and 794495, recall 0.9428, 0.9453 and 0.9549 with 3.37, 3.43 and
3.66 pairs per 100 nodes, above each of the four rules on both hidden groups.

## Where the candidates lie, what the labels say of them, and what joining them does (2026-12-01)

The split score reads a candidate as a pair of segments, so it says neither where the two nodes
are nor what the capsule counts once candidates are joined. Both were measured for the declared
split rule and the five chosen split rules on the four search brains, from their stored
candidates (the merge rules found later are not part of this): no rule was run, and the brains
that choose and the test brain were not used (the user's choices of that day). All numbers are of
the four brains together: 26,478 capsule splits, 262 merges, 1,122,264 kept candidates.

In short: the found rules place their candidates as the declared rule does. Joined at every
capsule split they remove 91.8% to 94.0% of the splits against 80.9%, with no more new merge
sites. The labels of the evolution runs name a sixth of that gain, because they count fragments
the cache does not hold. Edge accuracy falls with every join, further the more is joined.

### Where the two nodes lie

`position_audit.py`. For every split a rule reaches, the distance from each node of the reaching
kept candidate to its side of the split: the labeled ground-truth node at the split's edge in the
capsule's labeled graph (`run_capsule_original.py --split-places`, `split_sides.csv`). The larger
of the two distances is given.

| Line | Splits reached | Worse node to its side, median | 90th percentile | both nodes within 20 um | within 50 um | worse node over 100 um |
|---|---:|---:|---:|---:|---:|---:|
| declared | 21,537 | 4.9 um | 37.4 um | 84.2% | 92.2% | 3.1% |
| `split_trial01` | 24,387 | 4.5 um | 29.4 um | 86.1% | 93.6% | 2.6% |
| `split_trial02` | 24,839 | 4.4 um | 27.8 um | 86.7% | 93.9% | 2.5% |
| `split_trial03` | 24,587 | 4.4 um | 28.9 um | 86.3% | 93.7% | 2.4% |
| `split_trial04` | 24,924 | 4.4 um | 27.9 um | 86.7% | 94.0% | 2.3% |
| `split_trial05` | 24,787 | 4.4 um | 28.4 um | 86.4% | 93.9% | 2.4% |

Both nodes within 20 um, by class of split (of the splits of the class a rule reaches):

| Class of split | declared | `split_trial01` | `split_trial02` | `split_trial03` | `split_trial04` | `split_trial05` |
|---|---|---|---|---|---|---|
| edges between two fragments | 80.0% of 6,864 | 80.3% of 6,831 | 78.7% of 6,808 | 80.1% of 6,837 | 80.2% of 6,818 | 80.0% of 6,816 |
| unlabeled stretches 0-50 um | 90.3% of 10,386 | 91.0% of 10,328 | 91.7% of 10,319 | 90.8% of 10,368 | 91.3% of 10,334 | 90.9% of 10,320 |
| unlabeled stretches 50-100 um | 83.0% of 3,131 | 86.8% of 3,197 | 87.9% of 3,305 | 86.1% of 3,254 | 87.2% of 3,340 | 87.1% of 3,313 |
| unlabeled stretches 100-200 um | 57.5% of 831 | 84.0% of 2,515 | 87.0% of 2,792 | 86.4% of 2,625 | 86.0% of 2,809 | 85.9% of 2,789 |
| unlabeled stretches over 200 um | 58.8% of 325 | 81.6% of 1,516 | 84.9% of 1,615 | 84.2% of 1,503 | 84.8% of 1,623 | 84.6% of 1,549 |

* On the stretches over 100 um the declared rule reaches few splits and often at another place
  than the split: it looks 80 um from a tip. Over 200 um, 24.3% of those it reaches have a node
  more than 100 um from its side, against 3.9% to 5.3% for a found rule.
* The distance overstates misplacement. A side is where ground truth stops being labeled by the
  fragment, and a fragment can run on beside ground truth it does not label; how often was not
  looked at, nor why edges between two fragments are placed worst for every rule alike.

### What the labels say of the splits a rule reaches

`replay_joins.py`. Each kept candidate gets the label of the evolution runs (1 when ground truth
puts its two fragments next to each other on one neuron, `candidate_rules.split_truth`), which
the search never read, and a second reading of ground truth made on the fragments the cache holds
(`evaluation/join_split_candidates.py --truth graph`).

| Line | Capsule splits with a kept candidate | with one labeled 1 | with one the second reading names | Kept candidates at a capsule split | of them labeled 1 | named by the second reading |
|---|---:|---:|---:|---:|---:|---:|
| declared | 21,537 (81.3%) | 16,988 (64.2%) | 21,269 (80.3%) | 18,807 | 14,107 (75.0%) | 18,621 (99.0%) |
| `split_trial01` | 24,387 (92.1%) | 17,455 (65.9%) | 24,124 (91.1%) | 21,657 | 14,569 (67.3%) | 21,472 (99.1%) |
| `split_trial02` | 24,839 (93.8%) | 17,560 (66.3%) | 24,565 (92.8%) | 22,340 | 14,764 (66.1%) | 22,134 (99.1%) |
| `split_trial03` | 24,587 (92.9%) | 17,545 (66.3%) | 24,317 (91.8%) | 21,914 | 14,686 (67.0%) | 21,715 (99.1%) |
| `split_trial04` | 24,924 (94.1%) | 17,598 (66.5%) | 24,654 (93.1%) | 22,418 | 14,801 (66.0%) | 22,220 (99.1%) |
| `split_trial05` | 24,787 (93.6%) | 17,561 (66.3%) | 24,518 (92.6%) | 22,250 | 14,751 (66.3%) | 22,050 (99.1%) |

| Class of split | Capsule splits | with a kept candidate, declared | found rules | with one labeled 1, declared | found rules |
|---|---:|---:|---:|---:|---:|
| edges between two fragments | 6,899 | 99.5% | 98.7% to 99.1% | 96.8% | 96.0% to 96.4% |
| unlabeled stretches 0-50 um | 10,460 | 99.3% | 98.7% to 99.1% | 79.7% | 79.4% to 79.7% |
| unlabeled stretches 50-100 um | 3,430 | 91.3% | 93.2% to 97.4% | 44.7% | 44.8% to 46.5% |
| unlabeled stretches 100-200 um | 3,104 | 26.8% | 81.0% to 90.5% | 9.5% | 21.0% to 23.4% |
| unlabeled stretches over 200 um | 2,585 | 12.6% | 58.1% to 62.8% | 5.5% | 11.8% to 13.1% |

* **Five sixths of what a found rule gains lies in pairs the labels do not name.** It has a
  candidate at 2,850 to 3,387 more splits than the declared rule and one labeled 1 at 467 to 610
  more; nearly all of the gain is on stretches over 100 um.
* **The labels count fragments the cache does not hold.** A label reads the segment of every
  ground-truth node, also of a fragment under 100 um, which the cache lacks; the capsule is given
  the cache's fragments alone. Two fragments on either side of a missing one are the two sides of
  one split for the capsule and no pair for the labels. Read on the fragments the cache holds,
  ground truth names 99% of the kept candidates at a capsule split, for every line
  ([markdowns/labeled_dataset_cache.md](../../markdowns/labeled_dataset_cache.md), "Known gaps").
* A policy trained and scored on these labels would be told that most of the new candidates are
  no splits ([proofreader_evolve/TODO.md](../../proofreader_evolve/TODO.md), section 9, item 3).

### Joined, and judged by the capsule

`replay_joins.py` and `replay_brain.sh`. Kept candidates are joined on the cache graph by an edge
between the two nodes the rule gave, closest first, and the capsule runs on the result. Three
selections: every kept candidate labeled 1 (`joined`) and those of them with 50 um of the neuron
on both pieces (`joined_s50`), as `candidate/` made them for the declared rule (section 4 there;
the declared rows are its stored runs, and the script makes its selection and joins again before
it writes anything); and every kept candidate at a capsule split, whatever its label
(`joined_at_splits`).

| Line | labeled 1: joins made | splits removed | new merge sites | labeled 1, 50 um on both pieces: joins made | splits removed | new merge sites | at a capsule split: joins made | splits removed | new merge sites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| declared | 14,667 | 16,971 (64.1%) | 127 | 14,174 | 15,796 (59.7%) | 29 | 18,345 | 21,413 (80.9%) | 182 |
| `split_trial01` | 15,235 | 17,446 (65.9%) | 127 | 14,741 | 16,272 (61.5%) | 29 | 21,287 | 24,316 (91.8%) | 168 |
| `split_trial02` | 15,402 | 17,562 (66.3%) | 120 | 14,904 | 16,385 (61.9%) | 28 | 21,789 | 24,809 (93.7%) | 172 |
| `split_trial03` | 15,333 | 17,551 (66.3%) | 120 | 14,834 | 16,366 (61.8%) | 27 | 21,471 | 24,518 (92.6%) | 175 |
| `split_trial04` | 15,438 | 17,606 (66.5%) | 124 | 14,935 | 16,425 (62.0%) | 30 | 21,855 | 24,897 (94.0%) | 171 |
| `split_trial05` | 15,389 | 17,558 (66.3%) | 125 | 14,889 | 16,380 (61.9%) | 30 | 21,715 | 24,743 (93.4%) | 172 |

Merged edges and edge accuracy before and after the joins at capsule splits, means over the
neurons of a brain:

| Brain | % merged edges before | after, declared | after, found rules | Edge accuracy before | after, declared | after, found rules |
|---|---:|---:|---:|---:|---:|---:|
| 754610 | 4.11 | 30.07 | 33.29 to 36.20 | 73.00 | 51.68 | 49.28 to 51.72 |
| 754612 | 2.25 | 17.17 | 24.05 to 28.31 | 64.73 | 52.23 | 45.20 to 48.26 |
| 754613 | 3.97 | 24.87 | 30.81 to 32.89 | 75.91 | 57.06 | 51.07 to 52.88 |
| 802449 | 2.78 | 18.92 | 32.37 to 38.46 | 77.85 | 66.01 | 51.28 to 56.75 |

* **Joined by the labels a found rule removes 1.8 to 2.4 points more of the splits than the
  declared rule, joined at every capsule split 11.0 to 13.2 points more.** There what is reached
  is removed: as a mean of the brains 0.9305 to 0.9440 against 0.8447, where the scores are 0.9286
  to 0.9402 against 0.8448.
* **The joins make as many new merge sites as the declared rule's, or fewer**, in all three
  selections.
* **Merged edges rise and edge accuracy falls with every join, further the more is joined.** A
  found rule's merged edges are above the declared rule's on every brain and its edge accuracy
  below in 19 of the 20 pairs of a rule and a brain. As `candidate/` and `evaluation/` read it for
  the declared rule, and not separated here: the capsule counts as merged every ground-truth edge
  of a fragment with a merge, so a join hands the merges already in the graph to what is joined.
  Whether edge accuracy gains once the merges are cut first, the order of the edit plan of
  `evaluation/`, was not measured. The edge figures also move by points with single joins and do
  not rank the rules.
* **A control.** The 1,689 joins of `split_trial04` on 754610, made between a random node of
  either fragment, give the same splits and edge figures and 53 merges instead of 34. The capsule
  sees the place of a join in its merge count only; the audit measures it directly.

### What these do not show

* **The joins after the merges are cut**, which would say what the gain is worth to edge
  accuracy.
* **Other brains.** The rules were searched on these four. The brains that choose and 794495 were
  not used, and `results/hidden_use.log` has no new line.
* **A policy.** The replays join every kept candidate a truth names: upper estimates of what the
  kept list holds, not of what a policy would pick from it.
* **Differences between the found rules.** One search a rule; two searches of one setting end 0.2
  to 0.5 points apart ("The runs side by side").
* **Merges per neuron.** The capsule loads a brain's neurons in an order that changes from run to
  run. Two runs of one input give the same totals, but merges can move from one neuron to another
  (four on 802449), so this folder uses totals and matches the places of the splits neuron by
  neuron.

## What the trials do not show

What is listed for `split_trial01` holds for the five split trials searched with N kept:
reaching is not repairing
(measured on the search brains on 2026-12-01, section "Where the candidates lie, what the labels
say of them, and what joining them does"), no search for another number of candidates, one model;
one setting has been run twice and the others once. What the merge trials and the eight split
trials of 2026-12-08 and 12-09 do not show is in their eight sections. `split_trial03`, `split_trial04` and `split_trial05` add what their own sections
list. `split_trial02` adds:

* **The search has become a search for an order.** Its rule generates twelve times N, and nine of
  ten splits it misses with N kept have a candidate further down its list (3,324 of 3,729 on the
  nine brains; 2,615 of them are stretches over 100 um). After program 26 the one further gain
  was a change of the order, the exponent of the fusion; deeper cones and wider lists did not
  raise the best score. The rule orders by the graph's geometry alone, without labels or images,
  which is the kind of work the policies of the evolution runs do with both. The user kept the
  form of the task (a ranked list cut at N) on 2026-11-30; the plan they approved on 2026-12-07
  replaced it by a price on a list's length ("The task"). Since 2026-11-30 the evaluator's report
  tells a search which of its misses are a matter of order (section "What a search is told after
  an evaluation"); this trial was made before that, and the two ShinkaEvolve trials made after it
  kept their lists at 4 to 5 N.
* **Nothing about the engine's parts.** Islands, migration, the three kinds of change and the
  summaries were used with one setting each. That the largest step after the first joined the
  two islands' orders through a migrated program is one observation, not a measurement of what
  migration is worth.
* **How much depends on which brains the search sees.** The gain over `split_trial01` lies on
  the brains of one segmentation model, of which the search had one. The score is the mean of
  the brains, so that brain weighs a quarter; no search with other weights or other brains was
  run.
