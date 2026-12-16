# Merge sites on neuron fragment graphs: what tells them from other places?

You analyse data. You do not write the rule described below. The four sections that follow are
quoted from the task of a search that writes such a rule, `propose(graph)`; "you" in them is that
search.

<<TASK_SECTIONS>>

## The files

For each of the four brains, `<brain>/graph/` holds the arrays of "The graph" as `xyz.npy`,
`segment.npy`, `fragment.npy`, `degree.npy`, `edges.npy`, and `<brain>/truth/` holds
`merge_sites.csv` (the merge sites; columns `neuron`, `segment_id`, `x_um`, `y_um`, `z_um`),
`merge_reach.csv` (the nodes that reach each site; columns `site`, the row of the site in
`merge_sites.csv` counted from 0, `node_id`, `path_um`), `declared_merge.npy` (the nodes the
present rule returns) and `evaluated_segments.txt` (the segments that carry a traced neuron; a
merge site is known only on these). There is no image and no radius: the graph is all a rule can
read. A graph has millions of nodes; load one brain at a time.

## What is asked

Quantities computed from the graph arrays alone that tell the nodes which reach a merge site from
the other nodes of the evaluated segments. Of most interest: (a) the sites the present rule
misses, 157 of the 189 on an unbranched path with no tip of another segment within 20 um; (b) which
of the present rule's nodes are least likely to reach a site, so that a list can be shorter.

State every result as a family of nodes defined from the graph alone (the quantity, its
threshold, the code), and give for each of the four brains the number of nodes of the family,
that number in N and as a share of the brain's nodes, the merge sites it reaches and how many of
those the present rule does not reach. A family pays in a rule when it gains more than 0.04 of a
brain's recall for every 1% of the brain's nodes. Set it beside as many nodes drawn at random
from the evaluated segments. Use the truth tables to measure a family, never to define it.
Report a quantity that fails as well.
