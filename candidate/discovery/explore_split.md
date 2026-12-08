# Split errors on neuron fragment graphs: what tells the pairs that reach them from other pairs?

You analyse data. You do not write the rule described below. The five sections that follow are
quoted from the task of a search that writes such a rule, `propose(graph)`; "you" in them is that
search.

<<TASK_SECTIONS>>

## The files

For each of the four brains, `<brain>/graph/` holds the arrays of "The graph" as `xyz.npy`,
`segment.npy`, `fragment.npy`, `degree.npy`, `edges.npy`, and `<brain>/truth/` holds
`split_places.csv` (the split errors, one a row; columns `neuron`, `kind`, which is `edge` or
`stretch`, `x_um`, `y_um`, `z_um`, the centre of the place, `length_um`, the length of an
unlabeled stretch and 0 for an edge, `nodes`, the nodes of the tracing in the stretch, and
`segments`, the ids of the segments at its sides joined by `;`: a pair of two of them reaches the
error), `declared_split.npy` (the N pairs of nodes the present rule returns) and
`evaluated_segments.txt` (the segments that carry a traced neuron; whether a pair is at a split
error is known only when both its segments are among these). The other files of `truth/` are of
another question, the merge sites, and take no part here. There is no image and no radius: the
graph is all a rule can read. A graph has millions of nodes and hundreds of thousands of tips;
load one brain at a time, and bound a family of pairs (a distance, a number of partners for a
tip) before building it.

## What is asked

Quantities computed from the graph arrays alone that tell the pairs of segments which reach a
split error from the other pairs of evaluated segments. Of most interest: (a) the split errors
the present rule misses, most of them unlabeled stretches of over 100 um: which pairs reach them,
and what tells such a pair from the other pairs as far apart; (b) which of the present rule's
pairs are least likely to reach a split error, so that the first N of a list can hold more pairs
that do.

State every result as a family of pairs defined from the graph alone (the quantity, its
threshold, the code), each pair as two nodes, the way a rule returns it. Give for each of the
four brains the number of distinct pairs of segments in the family, that number in N, how many of
them are between two evaluated segments and how many of those reach a split error, the split
errors the family reaches, and how many of those the present rule does not reach. A list is cut
at N, so what counts is how many split errors a family reaches for its number of pairs: set it
beside the present rule (its N pairs and the errors they reach, in the table above) and beside as
many pairs drawn at random from the pairs of a tip and another segment within the same distance.
Use the truth tables to measure a family, never to define it. Report a quantity that fails as
well.
