# Task: a rule that proposes merge candidates on a neuron fragment graph

[[only aide]]
## Read this first

This is not a machine-learning competition with a training table and a test set. You write ONE
function, `propose(graph)`, that reads the skeleton graph of the automatic segmentation of a brain
and returns candidate nodes where a segment may wrongly join two neurons. There is no model to
train, no hold-out split to make and no `submission.csv`. A fixed evaluator scores your function;
your program only has to define `propose` and call the evaluator (see "The program you write").
Wherever your other instructions speak of a validation metric, a hold-out set, cross-validation,
test predictions or a submission file, this section and "The program you write" take their place.

[[end]]
[[only shinka]]
## Read this first

You improve ONE Python program. It defines `propose(graph)`, which reads the skeleton graph of the
automatic segmentation of a brain and returns candidate nodes where a segment may wrongly join two
neurons. There is no model to train and no data file to read. A fixed evaluator runs `propose` on
four brains and gives back a score and a short report (see "The report").

[[end]]
## Background

An automatic segmentation of a whole mouse brain (light-sheet microscopy of sparsely labelled
neurons, axons and dendrites) cuts each neuron into pieces and sometimes joins pieces of two
neurons. Every piece is a *segment*. The skeleton of a segment is one or more *fragments*:
connected, tree-shaped paths of nodes sampled about every 4 um. Only fragments of at least 100 um
are in the graph. A *merge error* is a place where one segment covers two different neurons. A
proofreading pipeline first lists *candidates*, places on a segment where it may have to be cut,
and judges them later. You design the rule that lists the candidates.

For a few neurons per brain a human tracing exists. A merge site is reported where a fragment
that follows a traced neuron for at least 50 um leaves it and runs on to a tip more than 100 um
away from it; the site is the node where it leaves, or a branch point of the fragment when one
lies within 40 um. A cut at a candidate removes the nodes within 12 um of path around it, and a
merge site is *reached* when such a cut would part the two sides: when the site is a branch
point, by a candidate within 12 um of path of it; otherwise by a candidate on the same unbranched
path within 50 um of path of the site, up to the first branch point on either side, that node
included.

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

An integer array of shape (M,) of node indices. A node proposes a merge at its position on its
segment. The nodes are read in order and repeats are ignored. N is the number of candidates the
present rule produces on that brain (table above). The score reads your list at four lengths, the
first 0.25 N, 0.5 N, N and 2 N distinct nodes (see "Score"), so the order is your ranking: put
first the nodes you believe in most. Nothing after the first 2 N distinct nodes counts. Fewer
nodes are allowed. At most 20 x N entries are read.

## Score

The recall of a brain with k nodes kept is the number of its merge sites reached by the first k
distinct nodes of your list, divided by the number of its merge sites. The score of a brain is
the mean of its recalls with 0.25 N, 0.5 N, N and 2 N nodes kept, and `SEARCH_SCORE` is the mean
score of the four brains; higher is better. A site therefore counts in full when it is reached
within the first 0.25 N nodes, three quarters within 0.5 N, half within N, a quarter within 2 N,
and not at all after that. The evaluator also prints the precision (of the first N nodes on
traced segments, the share that is at a merge site); it is not part of the score.

## The report

Every evaluation gives a short report: a line per brain, then lines for the four brains together.

- A brain's line, with N nodes kept: the merge sites reached, the recall beside the present
  rule's, the candidates kept of the entries returned, the precision and the seconds `propose`
  took.
[[only shinka]]
- "against the program this one was made from" sets a program beside the program it was changed
  from, brain by brain and with N nodes kept: the merge sites it reaches that the other did not,
  and the sites the other reached that it no longer reaches. A small change of the score can hide
  many sites won and as many lost. A change of the order alone inside the first N nodes shows
  0 / 0 here while the score moves. The program the search started from has no such line.
[[end]]
[[only aide]]
- "against the best solution so far" sets a solution beside the best-scoring solution before it,
  brain by brain and with N nodes kept: the merge sites it reaches that the other did not, and
  the sites the other reached that it no longer reaches. A small change of the score can hide
  many sites won and as many lost. A change of the order alone inside the first N nodes shows
  0 / 0 here while the score moves. The first solution has no such line.
[[end]]
- "still without a candidate" counts the merge sites that none of the first N nodes reaches. The
  two numbers in brackets divide the count: the sites that a node further down your list reaches
  (the right node is in the list, after the first N: a matter of order), and the sites that no
  node of your list reaches (a matter of what the rule generates). Your list is what `propose`
  returned, as far as it is read. A site of the first kind still counts a quarter in the score
  when a node within the first 2 N reaches it. The number after the brackets is what these sites
  cost of the mean recall with N kept: it would rise by that much if every one of them were
  reached. The count is summed over the four brains, but that recall is the mean of four recalls,
  so a site of a brain with few sites costs more than a site of a brain with many (one site is
  worth 1 / (4 x the brain's sites)). The end of the line divides the cost as the brackets divide
  the count.
- "recall with another number of candidates kept" is the mean recall of the four brains if the
  first 0.25 N, 0.5 N, N, 2 N or 4 N nodes of your list were kept, and with the whole list, whose
  length is given in N. `SEARCH_SCORE` is the mean of the values at 0.25 N, 0.5 N, N and 2 N; the
  value at 4 N and the whole list are for information.
- "score by brain" gives each brain's score and, in brackets, the four recalls it is the mean of
  (with 0.25 N, 0.5 N, N and 2 N nodes kept); the line ends with `SEARCH_SCORE`, the mean of the
  four scores. It shows on which brain and at which length a rule gains or loses.

## The present rule and the lines to beat

The present rule is a hand-made heuristic with two families of nodes: every branch point (degree 3
or more), and every node along a path that lies within 20 um of the tip of a fragment of another
segment; both thinned to one node per 20 um on a segment. Its `SEARCH_SCORE` is <<DECLARED_SCORE>>.
It returns exactly N nodes, the branch points first and then the nodes at a tip, so its recall
with 2 N kept is its recall with N kept. Its line "score by brain": <<DECLARED_BY_BRAIN>>.

<<REFERENCE_LINES>>

What the present rule leaves without a candidate on the four brains: <<MISSED>>.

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
  over all nodes is too slow, and a loop over branch points or fragment tips (several hundred
  thousand) is affordable only when each step is cheap.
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
the mean; the precision and the number of sites without a candidate, both with N nodes kept; the
seconds of the slowest brain), and the evaluator's report as text feedback (see "The report"). A
program that fails on a brain (an exception, the time limit, the memory limit) has no score, and
the report holds the error instead.
[[end]]
[[only aide]]
## The program you write

One Python file. It defines `propose(graph)` with the helpers it needs and ends with exactly this:

```python
if __name__ == "__main__":
    import rule_evaluator
    rule_evaluator.run(propose, kind="merge")
```

`rule_evaluator.run` reads your file again, runs `propose` on the four brains in closed processes,
prints the report (see "The report") and, as its last line, `SEARCH_SCORE: <number>`. That number
is the validation metric of the solution. Do not compute or print another metric, do not write a
submission file, do not cross-validate. The module-level code of your file is executed inside the
closed process as well, so nothing outside the `if __name__ == "__main__":` block may read a file.

Optional analysis. `./input/<brain>/truth/merge_sites.csv` lists the merge sites of the four
brains (columns `neuron`, `segment_id`, `x_um`, `y_um`, `z_um`), `merge_reach.csv` beside it lists
the nodes that reach each site (columns `site`, the row of the site in `merge_sites.csv` counted
from 0, `node_id`, `path_um`), and `./input/<brain>/graph/` holds
the arrays as `xyz.npy`, `segment.npy`, `fragment.npy`, `degree.npy`, `edges.npy`. Inside the
`if __name__ == "__main__":` block and BEFORE the call of `rule_evaluator.run`, your program may
load them and print a short analysis, at most 1,500 characters, that helps to design the next
rule. `propose` itself can never read them.

## When you review an execution

The metric is the number after `SEARCH_SCORE:` and it is maximized (`lower_is_better` is false).
A run without that line has failed. In your summary repeat the recall of each brain, the line
"against the best solution so far" with both numbers for every brain, the line "still without a
candidate" with both numbers in brackets, the cost and the costs at its end, the line "recall
with another number of candidates kept", the line "score by brain" with every number, and the
main finding of any analysis the program printed.

## A working example: the present rule

```python
<<EXAMPLE>>
```
[[end]]
