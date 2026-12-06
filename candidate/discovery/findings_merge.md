## Findings from an analysis of the four brains

An analysis of the graphs and the merge sites of these four brains, made before this search,
tested families of nodes in 30 experiments. Every family an experiment set out to test is listed
below, whether it gained or not, and every other family one found to gain; none is left out for
its result. They stand in two groups, the families that raised the score and those that did
not. A family that raised it stands at the setting that gained most among those the analysis
fixed beforehand or found to gain, a family that did not at the setting fixed beforehand. The
order in each group is that of the change of `SEARCH_SCORE` when the family alone is added to
the present rule or left out of it, the largest gain first. Each can be computed from `graph`
alone. These are measurements on four brains, not instructions: a family is worth its place
only if it pays its price.

"Add" is a family to return beside the present rule's nodes, "Leave out" a family of the present
rule's nodes not to return. The figures after a family are, for the brains 754610, 754612, 754613
and 802449 in this order: its nodes in N (of a family to add, those the present rule does not
return); the merge sites they reach that the present rule does not (of a family to leave out, the
sites the present rule loses without them); and last the change of `SEARCH_SCORE`.

A path node is a node of degree 2. Its run is the unbranched path it lies on, between two nodes
that are not of degree 2; its direction is that from one of its neighbours to the other; its two
sides are the parts of its fragment beyond either neighbour. An arm of a branch point is all the
path beyond one of its neighbours. "One per 20 um on a segment" takes the nodes in the order
named, a node taken removing those of its segment within that distance; "one per 20 um of path"
does the same along a run. "One for every 20 um of a run" and "one per cube of 20 um" keep, of
each such stretch of a run or of each such cube and segment, the first node in the order named.

Families that raised the score on at least two of the four brains and on their mean:

1. Add: the elbow of a run and the elbows of its two parts. Of every run of at least 300 um of
   path, the one path node farthest from the straight line through its two ends, when that
   distance is over 0.05 of the distance between the ends; and of each of the two parts the elbow
   divides the run into, the path node farthest from the straight line through the elbow and
   that end of the run, when that distance is over 0.05 of the distance between these two.
   0.41, 0.32, 0.31, 0.58 N; 4, 2, 2, 9; +0.059.
2. Add: path nodes where the course of the path turns. From the node walk 100 um of path to
   either side (through a branch point along its longest other run; no value where a tip comes
   first); the angle is that between the chords from the node to the two points reached, 0 on a
   straight course. Nodes with an angle over 30 degrees that no node within two steps along the
   run exceeds; one per 40 um on a segment, the largest angle first.
   0.40, 0.40, 0.38, 0.43 N; 2, 2, 2, 13; +0.056.
3. Add: path nodes at a sharp turn. With at least 8 um of the run on either side, the chords
   from the node to the two points of the run 8 um of path before and after it (points on an
   edge, not nodes) make an angle over 45 degrees (0 on a straight course); one per 20 um of
   path, the largest angle first. 1.28, 1.21, 1.59, 0.38 N; 6, 3, 2, 8; +0.040.
4. Add: path nodes where the straightness of the run changes. With at least 60 um of the run on
   either side, the straight distance over the path length of the 60 um before the node and that
   of the 60 um after differ by more than 0.1; of such nodes within 20 um of path, the one with
   the largest difference. 0.34, 0.29, 0.31, 0.37 N; 4, 2, 0, 11; +0.036.
5. Add: where a run stops running beside another segment. A path node is beside another segment
   when a path node of another segment lies within 10 um and their directions agree (absolute
   cosine over 0.9). On fragments whose longest path between two tips is at least 150 um: nodes
   where at least 0.7 of the run's path nodes within 30 um of path on one side are beside another
   segment and at most 0.3 of those within 30 um on the other, the run going on for at least
   28 um on the first side and 15 um on the other; one node for each stretch of such nodes, that
   of the largest difference. 0.05, 0.03, 0.04, 0.04 N; 3, 1, 0, 1; +0.022.
6. Leave out: the present rule's nodes on a fragment whose bounding box has a diagonal under
   150 um. 0.35, 0.35, 0.44, 0.37 N; 0, 0, 0, 0; +0.019.
7. Leave out: the present rule's nodes on a fragment whose longest path between two tips is
   under 150 um. 0.29, 0.30, 0.36, 0.33 N; 0, 0, 0, 0; +0.016.
8. Leave out: the present rule's nodes on a segment with less than 150 um of path in all, or
   with less than 50 um of path to the farthest tip of their fragment.
   0.24, 0.24, 0.28, 0.31 N; 0, 0, 0, 0; +0.013.
9. Leave out: the present rule's nodes on a fragment with less than 150 um of path in all.
   0.24, 0.24, 0.27, 0.31 N; 0, 0, 0, 0; +0.013.
10. Add: path nodes where the nodes are unevenly spaced. The standard deviation over the mean
    of the lengths of the run's edges within five edges on either side (at least six edges) is
    among the largest 1% of the brain and not below that of the node before or after, and the
    node is at least 50 um of path from every tip of its fragment; one per cube of 20 um, the
    largest value first. 0.10, 0.10, 0.08, 0.18 N; 1, 1, 0, 3; +0.012.
11. Leave out: the present rule's path nodes with less than 30 um of path to the farthest tip on
    one of their two sides. 0.26, 0.24, 0.22, 0.35 N; 0, 0, 0, 1; +0.012.
12. Add: path nodes where the run turns towards or away from the z axis. With at least 20 um of
    the run on either side, the share of a chord that lies along z (|dz| over its length) differs
    by more than 0.5 between the chord to the node 20 um before and the chord to the node 20 um
    after; one for every 20 um of a run, the largest difference first.
    0.73, 0.70, 0.79, 0.74 N; 3, 0, 1, 13; +0.012.
13. Add: path nodes with a node of another segment within 3 um across and 9 um along z (inside
    that ellipsoid) and none within 3 um; one per cube of 20 um, the closest first.
    0.19, 0.16, 0.18, 0.19 N; 2, 1, 0, 1; +0.010.
14. Add: path nodes whose nearest node of another segment is a path node within 8 um; one per
    20 um of path, the closest first. 0.46, 0.33, 0.41, 0.40 N; 4, 1, 0, 2; +0.010.
15. Add: path nodes with a path node of another segment within 10 um whose direction is within
    30 degrees of their own; one per 20 um on a segment, the closest first.
    0.43, 0.30, 0.37, 0.48 N; 4, 1, 0, 1; +0.009.
16. Add: path nodes with a path node of another segment within 8 um: of those with one within
    10 um one per 20 um of path, the closest first, and of these the nodes with one within 8 um.
    0.50, 0.36, 0.44, 0.44 N; 4, 1, 0, 2; +0.008.
17. Add: a path node at an end of an edge longer than 6.5 um, one for an edge (of two path nodes
    the one farther from a tip), at least 50 um of path from every tip of its fragment; one per
    cube of 20 um, the longest edge first. 0.16, 0.23, 0.20, 0.16 N; 2, 0, 0, 4; +0.006.
18. Add: branch points with at least three arms of 50 um of path or more.
    0.04, 0.07, 0.05, 0.01 N; 1, 0, 0, 2; +0.005.
19. Leave out: the present rule's branch points with at least two arms of less than 50 um of
    path. 0.12, 0.14, 0.21, 0.04 N; 0, 0, 0, 2; +0.003.
20. Leave out: the present rule's branch points with at least two arms that go no further than
    40 um from the branch point in a straight line (an arm followed for 300 um of path).
    0.12, 0.14, 0.21, 0.03 N; 0, 0, 0, 2; +0.003.
21. Leave out: the present rule's path nodes with a tip of another segment within 20 um, when
    every such tip points away from them: the cosine between the tip's direction (from the node
    12 um of path behind the tip to the tip) and the direction from the tip to the node is under
    -0.5. 0.05, 0.05, 0.05, 0.05 N; 0, 0, 0, 0; +0.002.
22. Add: path nodes with a path node of another segment within 6 um whose direction crosses
    their own at more than 30 degrees; one per 20 um on a segment, the closest first.
    0.15, 0.11, 0.14, 0.06 N; 1, 0, 0, 2; +0.002.

Families that did not:

23. Add: the ends of edges longer than 8 um on segments of at least 150 um of path; one per 20 um
    on a segment, the longest edge first. 0.02, 0.03, 0.04, 0.00 N; 0, 0, 0, 0; -0.001.
24. Add: path nodes on fragments whose longest path between two tips is over 1000 um, one for
    every 50 um of a run. 1.52, 1.07, 1.03, 0.57 N; 5, 1, 0, 8; -0.008.
25. Add: the 1% of path nodes with the most other segments within 30 um; one per 20 um on a
    segment, the most first. 0.23, 0.32, 0.19, 0.63 N; 0, 0, 0, 0; -0.017.
26. Add: for every tip, the nearest path node of another segment 20 to 60 um away and within
    25 degrees of the tip's direction; one per 20 um on a segment.
    0.86, 0.74, 0.65, 1.97 N; 2, 1, 0, 3; -0.030.
27. Add: path nodes within 4 um of a plane of the period that the positions of the tips show most
    along an axis, with at least 40 um of path to the farthest tip on both of their sides; one
    per 20 um on a segment. 0.13, 1.68, 2.13, 6.39 N; 0, 2, 1, 38; -0.038.
28. Add: path nodes 20 to 50 um from a tip of another segment whose direction points at them
    within 30 degrees, on fragments whose longest path between two tips is at least 150 um; one
    for every 20 um of a run. 1.43, 1.07, 1.01, 2.28 N; 6, 0, 0, 3; -0.040.
29. Leave out: the present rule's branch points with an arm that goes no further than 25 um from
    the branch point in a straight line. 0.13, 0.13, 0.20, 0.04 N; 3, 1, 1, 9; -0.045.
30. Leave out: the present rule's branch points with an arm of less than 30 um of path.
    0.14, 0.15, 0.20, 0.06 N; 4, 2, 1, 11; -0.061.
31. Leave out: the present rule's branch points with an arm whose farthest tip is less than 30 um
    of path away. 0.14, 0.15, 0.21, 0.06 N; 4, 2, 1, 12; -0.062.
32. Add: path nodes with at least two other segments within 25 um; one per cube of 20 um.
    1.57, 1.02, 1.07, 1.87 N; 1, 0, 0, 0; -0.064.
33. Add: the ends of the longest 0.1% of the edges and of the edges of at least 4 um within
    15 degrees of the z axis; one for every 20 um of a run.
    2.06, 2.25, 1.80, 3.15 N; 3, 1, 0, 10; -0.078.
34. Leave out: the present rule's branch points with less than 20 um of path to the next tip or
    branch point along an arm. 0.09, 0.11, 0.13, 0.03 N; 6, 2, 2, 23; -0.105.
35. Add: path nodes where the run lies along z: of the chord from the node 10 um before to the
    node 10 um after, over 0.8 lies along z; one for every 20 um of a run.
    3.74, 4.46, 3.55, 6.20 N; 5, 1, 0, 18; -0.165.
36. Leave out: the present rule's nodes with no other segment within 25 um.
    0.25, 0.39, 0.38, 0.18 N; 8, 8, 4, 69; -0.256.
