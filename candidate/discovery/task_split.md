# Task: a rule that proposes split candidates on a neuron fragment graph

[[only aide]]
## Read this first

This is not a machine-learning competition with a training table and a test set. You write ONE
function, `propose(graph)`, that reads the skeleton graph of the automatic segmentation of a brain
and returns candidate pairs of segments that may belong to the same neuron. There is no model to
train, no hold-out split to make and no `submission.csv`. A fixed evaluator scores your function;
your program only has to define `propose` and call the evaluator (see "The program you write").
Wherever your other instructions speak of a validation metric, a hold-out set, cross-validation,
test predictions or a submission file, this section and "The program you write" take their place.

[[end]]
[[only shinka]]
## Read this first

You improve ONE Python program. It defines `propose(graph)`, which reads the skeleton graph of the
automatic segmentation of a brain and returns candidate pairs of segments that may belong to the
same neuron. There is no model to train and no data file to read. A fixed evaluator runs `propose`
on four brains and gives back a score and a short report (see "The report").

[[end]]
## Background

An automatic segmentation of a whole mouse brain (light-sheet microscopy of sparsely labelled
neurons, axons and dendrites) cuts each neuron into many pieces. Every piece is a *segment*. The
skeleton of a segment is one or more *fragments*: connected, tree-shaped paths of nodes sampled
about every 4 um. Only fragments of at least 100 um are in the graph. A *split error* is a place
where a neuron continues from one segment into another. A proofreading pipeline first lists
*candidates*, pairs of segments that may have to be joined, and judges them later. You design the
rule that lists the candidates.

For a few neurons per brain a human tracing exists. A split error is counted wherever a traced
neuron passes from one fragment to another: either the two fragments abut along the tracing (an
"edge"), or a stretch of the tracing between them is covered by no fragment (an "unlabeled
stretch", with its length in um). A split error is *reached* when one of your candidates pairs two
of the segments at its sides.

## The graph

`propose(graph)` receives an object with numpy arrays (N nodes, E edges):

- `graph.xyz` (N, 3) float64: position in um;
- `graph.segment` (N,) int64: the segment id of a node; a node with a value <= 0 takes no part;
- `graph.fragment` (N,) int64: the fragment (connected piece) a node belongs to; a segment has one or more fragments;
- `graph.degree` (N,) int64: 1 is the tip of a fragment, 2 a node along a path, 3 or more a branch point;
- `graph.edges` (E, 2) int64: pairs of node indices; an edge joins two nodes of one fragment.

Fragments of different segments are never joined by an edge. Most of the graph belongs to neurons
without a tracing, and you cannot tell which. The four brains:

<<BRAIN_TABLE>>

## What propose returns

An integer array of shape (M, 2) of node indices. A row (a, b) proposes the pair of segments
(`graph.segment[a]`, `graph.segment[b]`); the two nodes say where the pieces come close. The
first row of each unordered pair of segments counts and repeats are ignored, and every distinct
pair you return is a candidate: nothing is cut, you decide how many there are, and each has a
price (see "Score"). N, the number of candidates the present rule returns on a brain (table
above), has no part in the score; the report uses it as a mark of a list's length. Put first the
pairs you believe in most: the score does not read the order, but the report says what the score
would be if the list ended earlier, which shows whether its tail is worth its price. At most as
many rows as half the number of a brain's nodes are read.

## Score

The recall of a brain is the number of its split errors reached by the pairs you return, divided
by the number of its split errors. The score of a brain is its recall less 0.02 for every pair
you return per 100 nodes of the brain, `recall - 2 x (distinct pairs returned) / (nodes of the
brain)`, and `SEARCH_SCORE` is the mean score of the four brains; higher is better. The price is
the same on every brain, also on the brains you never see: it counts the pairs against the size
of a brain's graph, not against N, which is a different number for every 100 nodes on each brain
(table above). The aim is a list that reaches as many split errors as it can and is not padded:
one more pair for every 100 nodes of a brain is worth returning only when it raises the recall
by more than 0.02, a pair that reaches no new error only costs, and as many pairs as half of a
brain's nodes cost as much as reaching every error earns. The evaluator also prints the
precision (of the pairs returned between traced segments, the share that is at a split error);
it is not part of the score.

## The report

Every evaluation gives a short report: a line per brain, then lines for the four brains together.

- A brain's line: the pairs returned, their number in N and for every 100 nodes of the brain,
  the split errors reached, the recall and the score, each beside the present rule's, the
  precision and the seconds `propose` took.
[[only shinka]]
- "against the program this one was made from" sets a program beside the program it was changed
  from, brain by brain: the split errors it reaches that the other did not, and the errors the
  other reached that it no longer reaches. A small change of the score can hide many errors won
  and as many lost. The program the search started from has no such line.
[[end]]
[[only aide]]
- "against the best solution so far" sets a solution beside the best-scoring solution before it,
  brain by brain: the split errors it reaches that the other did not, and the errors the other
  reached that it no longer reaches. A small change of the score can hide many errors won and as
  many lost. The first solution has no such line.
[[end]]
- "still without a candidate" counts, by class, the split errors that no pair of your list
  reaches. The number after a count is what the class costs of the mean recall: it would rise by
  that much if every error of the class were reached. The counts are summed over the four
  brains, but the recall is the mean of four recalls, so an error of a brain with few errors
  costs more than an error of a brain with many (one error is worth 1 / (4 x the brain's
  errors)); judge a class by its cost.
- "if the list ended earlier" gives the mean recall and the mean score of the four brains if
  only the first 0.25 N, 0.5 N, N, 2 N or 4 N pairs of your list had been returned (a brain whose
  list is shorter counts with all of it), and then of the whole list, whose length is given in
  N. Where a shorter list scores higher than the whole list, the pairs after that length cost
  more than they reach.
- "score" gives `SEARCH_SCORE` as the mean recall of the four brains less the price of the pairs
  returned.

## The present rule and the lines to beat

The present rule is a hand-made heuristic: from every fragment tip, the nearest node of each other
segment within 80 um is found, and the 2 nearest segments are kept. It returns N pairs on a brain
and pays for them as any list does, more on a brain where N is a larger number for every 100
nodes; its `SEARCH_SCORE` is <<DECLARED_SCORE>>. By brain: <<DECLARED_BY_BRAIN>>.

<<REFERENCE_LINES>>

What the present rule leaves without a candidate on the four brains: <<MISSED>>.

Most of what it misses are long unlabeled stretches: the next piece of the neuron lies farther
than 80 um from the tip, or other segments lie nearer to the tip than the right one.

## Limits

[[only aide]]
- `propose` runs in a closed process. It sees only `graph`: it cannot read files, use the network
  or start processes. It may use numpy, scipy and networkx and the standard library. Ignore any
  list of packages in your other instructions: torch, scikit-learn, xgboost, lightgbm and the like
  are NOT installed.
[[end]]
[[only shinka]]
- `propose` runs in a closed process. It sees only `graph`: it cannot read files, use the network
  or start processes. It may use numpy, scipy and networkx and the standard library; nothing else
  is installed for it.
[[end]]
- Per brain <<TIME_LIMIT>> minutes of wall time and 48 GB of memory; the four brains run side by
  side. The present rule takes about one minute on the largest brain. Vectorise: a Python loop
  over all nodes is too slow, and a loop over the fragment tips (several hundred thousand) is
  affordable only when each step is cheap. The number of nodes within a radius grows with its
  cube: at 80 um a tip has tens to hundreds of neighbours, so query in chunks.
- The rule must be deterministic and must hold no constant fitted to one brain. In the end it is
  judged on brains you never see.

[[only shinka]]
## The program you edit

One Python module. Everything the rule needs stands between the lines `# EVOLVE-BLOCK-START` and
`# EVOLVE-BLOCK-END`: the imports, the constants, the helper functions and `propose(graph)`, which
the module must define. The module has no main block, and nothing in it may read a file: the whole
module is executed inside the closed process, and only what `propose` returns is used. The program
you start from is the present rule.

With a program you are shown its `combined_score`, which is `SEARCH_SCORE` in percent (times 100),
a few figures of the same evaluation (each brain's score in percent, of which `combined_score` is
the mean; the mean recall in percent and the mean number of pairs returned for every 100 nodes
of a brain, of which the score is made; the precision; the number of errors without a candidate
by class; the seconds of the slowest brain), and the evaluator's report as text feedback (see
"The report"). A program that fails on a brain (an exception, the time limit, the memory limit)
has no score, and the report holds the error instead.
[[end]]
[[only aide]]
## The program you write

One Python file. It defines `propose(graph)` with the helpers it needs and ends with exactly this:

```python
if __name__ == "__main__":
    import rule_evaluator
    rule_evaluator.run(propose, kind="split")
```

`rule_evaluator.run` reads your file again, runs `propose` on the four brains in closed processes,
prints the report (see "The report") and, as its last line, `SEARCH_SCORE: <number>`. That number
is the validation metric of the solution. Do not compute or print another metric, do not write a
submission file, do not cross-validate. The module-level code of your file is executed inside the
closed process as well, so nothing outside the `if __name__ == "__main__":` block may read a file.

Optional analysis. `./input/<brain>/truth/split_places.csv` lists the split errors of the four
brains (columns `neuron`, `kind` (edge or stretch), `x_um`, `y_um`, `z_um`, `length_um`, `nodes`,
`segments`, the ids of the segments at the sides joined by ";"), and `./input/<brain>/graph/`
holds the arrays as `xyz.npy`, `segment.npy`, `fragment.npy`, `degree.npy`, `edges.npy`. Inside the
`if __name__ == "__main__":` block and BEFORE the call of `rule_evaluator.run`, your program may
load them and print a short analysis, at most 1,500 characters, that helps to design the next
rule. `propose` itself can never read them.

## When you review an execution

The metric is the number after `SEARCH_SCORE:` and it is maximized (`lower_is_better` is false).
A run without that line has failed. In your summary repeat the pairs returned, the recall and the
score of each brain, the line "against the best solution so far" with both numbers for every
brain, the line "still without a candidate" with the cost for every class, the line "if the list
ended earlier" with every number, and the main finding of any analysis the program printed.

## A working example: the present rule

```python
<<EXAMPLE>>
```
[[end]]
