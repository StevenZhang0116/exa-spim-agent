## Findings from an analysis of the four brains

An analysis of the graphs and the merge sites of these four brains, made before this search,
tested families of nodes in 30 experiments. Every family an experiment set out to test is listed
below, whatever came of it, and with it further families and settings that the experiment's own
analysis named afterwards. The order is that of the experiments. Each family can be computed from
`graph` alone, and its figures were counted again by code other than the analysis's own. These
are measurements on four brains, not instructions.

An item is a family of nodes with one line for each of its settings, marked "before" when the
experiment fixed the setting before it was run and "after" when its analysis named it afterwards,
with the figures of these four brains in view. A family "outside the rule's list" is measured as
an addition to the present rule: the figures of a line are, for the brains 754610, 754612, 754613
and 802449 in this order, its nodes that the present rule does not return, in N, and the merge
sites they reach that the present rule does not. A family "inside the rule's list" is a part of
the nodes the present rule returns: its figures are these nodes in N and the merge sites the
present rule reaches through them alone.

A path node is a node of degree 2. Its run is the unbranched path it lies on, between two nodes
that are not of degree 2; its direction is that from one of its neighbours to the other; its two
sides are the parts of its fragment beyond either neighbour. An arm of a branch point is all the
path beyond one of its neighbours. "One per 20 um on a segment" takes the nodes in the order
named, a node taken removing those of its segment within that distance; "one per 20 um of path"
does the same along a run. "One for every 20 um of a run" and "one per cube of 20 um" keep, of
each such stretch of a run or of each such cube and segment, the first node in the order named.

1. Outside the rule's list: path nodes with a path node of another segment within 6 um whose
   direction crosses their own at more than 30 degrees; one per 20 um on a segment, the closest
   first.
   before: 0.15, 0.11, 0.14, 0.06 N; 1, 0, 0, 2.
2. Inside the rule's list: nodes on a fragment with less than L um of path in all.
   before, L 200: 0.34, 0.34, 0.39, 0.47 N; 1, 0, 0, 3.
   before, L 150: 0.24, 0.24, 0.27, 0.31 N; 0, 0, 0, 0.
3. Inside the rule's list: nodes on a fragment whose longest path between two tips is under
   150 um.
   before: 0.29, 0.30, 0.36, 0.33 N; 0, 0, 0, 0.
4. Outside the rule's list: path nodes on fragments whose longest path between two tips is over
   1000 um, one for every 50 um of a run.
   before: 1.52, 1.07, 1.03, 0.57 N; 5, 1, 0, 8.
5. Inside the rule's list: nodes on a segment with less than 150 um of path in all, or with less
   than t um of path to the farthest tip of their fragment.
   before, t 100: 0.29, 0.30, 0.36, 0.35 N; 0, 0, 0, 2.
   after, t 50: 0.24, 0.24, 0.28, 0.31 N; 0, 0, 0, 0.
6. Outside the rule's list: path nodes at a sharp turn of the run: the chords from the node to a
   point of the run W um of path before it and to one W um after it make an angle over 60 degrees
   (0 on a straight course). Walk a takes on either side the first node at or past W um, or the
   end of the run where that comes first (at least 6 um of the run on either side), and keeps the
   nodes whose angle no node of the run within 20 um of path exceeds. Walk b takes the points
   exactly W um away (points on an edge, not nodes; the whole W um of the run on either side);
   one per 20 um of path, the largest angle first.
   before, walk a, W 12: 0.56, 0.51, 0.78, 0.19 N; 1, 1, 0, 8.
   before, walk b, W 12: 0.38, 0.34, 0.56, 0.12 N; 1, 1, 0, 7.
   after, walk a, W 25: 0.59, 0.54, 0.78, 0.31 N; 1, 2, 0, 8.
7. Outside the rule's list: the elbow of a run. Of every run of at least L um of path, the one
   path node farthest from the straight line through its two ends, when that distance is over r
   of the distance between the ends.
   before, L 150, r 0.15: 0.17, 0.17, 0.16, 0.29 N; 0, 1, 0, 8.
   after, L 150, r 0.05: 0.50, 0.55, 0.45, 1.15 N; 5, 2, 1, 18.
   after, L 300, r 0.05: 0.15, 0.12, 0.12, 0.22 N; 2, 2, 1, 6.
8. Outside the rule's list: where a run stops running beside another segment. A path node is
   beside another segment when a path node of another segment lies within 10 um and their
   directions agree (absolute cosine over 0.9). On fragments whose longest path between two tips
   is at least 150 um: nodes where at least 0.8 of the run's path nodes within w um of path on
   one side are beside another segment and at most 0.2 of those within w um on the other, the run
   going on for at least w - 2 um on the first side and half of w on the other; one node for each
   stretch of such nodes, that of the largest difference.
   before, w 30: 0.05, 0.02, 0.03, 0.04 N; 2, 1, 0, 1.
   after, w 20: 0.06, 0.04, 0.04, 0.05 N; 3, 1, 0, 1.
9. Outside the rule's list: the ends of the longest 0.1% of the edges and of the edges of at
   least 4 um within 15 degrees of the z axis; one for every 20 um of a run, the ends of the
   longest edges first and then those of the edges nearest to z (an end that is no path node
   stays).
   before: 2.06, 2.25, 1.80, 3.15 N; 3, 1, 0, 10.
10. Outside the rule's list: the 1% of path nodes with the most other segments within 30 um; one
    per 20 um on a segment, the most first.
    before: 0.23, 0.32, 0.19, 0.63 N; 0, 0, 0, 0.
11. Outside the rule's list: path nodes with a path node of another segment within d um: of those
    with one within 10 um one per 20 um of path, the closest first, and of these the nodes with
    one within d um.
    before, d 6: 0.22, 0.16, 0.21, 0.22 N; 1, 0, 0, 2.
    after, d 8: 0.50, 0.36, 0.44, 0.44 N; 4, 1, 0, 2.
12. Outside the rule's list: for every tip, the nearest path node of another segment 20 to 60 um
    away and within 25 degrees of the tip's direction (that from the node 12 um of path behind
    the tip to the tip); one per 20 um on a segment, the node most tips point at first.
    before: 0.86, 0.74, 0.65, 1.97 N; 2, 1, 0, 3.
13. Inside the rule's list: path nodes with a tip of another segment within 20 um, when every
    such tip points away from them: the cosine between the tip's direction and the direction from
    the tip to the node is under c.
    before, c 0: 0.19, 0.17, 0.16, 0.23 N; 6, 3, 2, 7.
    after, c -0.5: 0.05, 0.05, 0.05, 0.05 N; 0, 0, 0, 0.
14. Inside the rule's list: branch points with less than 20 um of path to the next tip or branch
    point along an arm.
    before: 0.09, 0.11, 0.13, 0.03 N; 6, 2, 2, 23.
15. Outside the rule's list: branch points with at least three arms of a um of path or more.
    before, a 100: 0.03, 0.05, 0.03, 0.01 N; 0, 0, 0, 0.
    after, a 50: 0.04, 0.07, 0.05, 0.01 N; 1, 0, 0, 2.
16. Inside the rule's list: nodes with no other segment within 25 um.
    before: 0.25, 0.39, 0.38, 0.18 N; 8, 8, 4, 69.
17. Outside the rule's list: path nodes with at least two other segments within 25 um; one per
    cube of 20 um, the most first.
    before: 1.57, 1.02, 1.07, 1.87 N; 1, 0, 0, 0.
18. Inside the rule's list: branch points with an arm of less than a um of path.
    before, a 30: 0.14, 0.15, 0.20, 0.06 N; 4, 2, 1, 11.
    after, a 20: 0.04, 0.04, 0.05, 0.01 N; 1, 0, 0, 1.
19. Inside the rule's list: branch points with at least two arms of less than a um of path.
    after, a 30: 0.04, 0.05, 0.07, 0.01 N; 0, 0, 0, 0.
    after, a 50: 0.12, 0.14, 0.21, 0.04 N; 0, 0, 0, 2.
20. Outside the rule's list: path nodes with a node of another segment within d um; one per 20 um
    of path, the closest first. In the last line the nearest node of another segment is itself a
    path node.
    before, d 4: 0.06, 0.05, 0.07, 0.11 N; 0, 0, 0, 1.
    after, d 8: 0.58, 0.41, 0.49, 0.61 N; 4, 1, 0, 2.
    after, d 8, the nearest a path node: 0.46, 0.33, 0.41, 0.40 N; 4, 1, 0, 2.
21. Inside the rule's list: branch points with an arm whose farthest tip is less than t um of
    path away.
    before, t 30: 0.14, 0.15, 0.21, 0.06 N; 4, 2, 1, 12.
    after, t 20: 0.04, 0.04, 0.05, 0.01 N; 1, 0, 0, 1.
22. Inside the rule's list: branch points with an arm that goes no further than 25 um from the
    branch point in a straight line (an arm followed for 300 um of path).
    before: 0.13, 0.13, 0.20, 0.04 N; 3, 1, 1, 9.
23. Inside the rule's list: branch points with at least two arms that go no further than e um
    from the branch point in a straight line (an arm followed for 300 um of path).
    after, e 25: 0.05, 0.04, 0.08, 0.00 N; 0, 0, 0, 0.
    after, e 40: 0.12, 0.14, 0.21, 0.03 N; 0, 0, 0, 2.
24. Inside the rule's list: path nodes with less than d um of path to the farthest tip on one of
    their two sides.
    before, d 40: 0.31, 0.28, 0.26, 0.42 N; 0, 0, 0, 3.
    after, d 30: 0.26, 0.24, 0.22, 0.35 N; 0, 0, 0, 1.
    after, d 20: 0.21, 0.20, 0.18, 0.26 N; 0, 0, 0, 0.
25. Outside the rule's list: path nodes with a path node of another segment within 10 um whose
    direction is within 30 degrees of their own; one per 20 um on a segment, the closest first.
    after: 0.43, 0.30, 0.37, 0.48 N; 4, 1, 0, 1.
26. Outside the rule's list: path nodes with a node of another segment within a um across and
    3 a um along z (inside that ellipsoid) and none within a um; one per cube of 20 um, the
    closest first.
    before, a 4: 0.50, 0.36, 0.41, 0.36 N; 3, 1, 0, 2.
    after, a 3: 0.19, 0.16, 0.18, 0.19 N; 2, 1, 0, 1.
27. Outside the rule's list: a path node at an end of an edge longer than g um, one for an edge
    (of two path nodes the one farther from a tip), at least 50 um of path from every tip of its
    fragment; one per cube of 20 um, the longest edge first.
    before, g 8: 0.02, 0.04, 0.04, 0.01 N; 0, 0, 0, 0.
    after, g 6.5: 0.16, 0.23, 0.20, 0.16 N; 2, 0, 0, 4.
28. Outside the rule's list: path nodes where the nodes are unevenly spaced. The standard
    deviation over the mean of the lengths of the run's edges within five edges on either
    side (at least six edges) is among the largest 1% of the brain and not below that of the
    node before or after, and the node is at least 50 um of path from every tip of its
    fragment; one per cube of 20 um, the largest value first.
    after: 0.10, 0.10, 0.08, 0.18 N; 1, 1, 0, 3.
29. Outside the rule's list: path nodes within 4 um of a plane of the period that the positions
    of the tips show most along an axis, with at least 40 um of path to the farthest tip on both
    of their sides; one per 20 um on a segment, the nearest to a plane first.
    before: 0.13, 1.68, 2.13, 6.39 N; 0, 2, 1, 38.
30. Inside the rule's list: nodes on a fragment whose bounding box has a diagonal under 150 um.
    after: 0.35, 0.35, 0.44, 0.37 N; 0, 0, 0, 0.
31. Outside the rule's list: path nodes 20 to 50 um from a tip of another segment whose direction
    points at them within 30 degrees, on fragments whose longest path between two tips is at
    least 150 um; one for every 20 um of a run, the most directly pointed at first.
    before: 1.43, 1.07, 1.01, 2.28 N; 6, 0, 0, 3.
32. Outside the rule's list: the ends of edges longer than 8 um on segments of at least 150 um of
    path; one per 20 um on a segment, the longest edge first.
    before: 0.02, 0.03, 0.04, 0.00 N; 0, 0, 0, 0.
33. Outside the rule's list: path nodes where the straightness of the run changes. With at least
    W um of the run on either side, the straight distance over the path length of the W um before
    the node and that of the W um after differ by more than s; of such nodes, those whose
    difference no node of the run within 20 um of path exceeds.
    before, W 40, s 0.25: 0.07, 0.06, 0.08, 0.05 N; 0, 0, 0, 6.
    after, W 40, s 0.1: 0.59, 0.53, 0.59, 0.53 N; 4, 2, 0, 11.
    after, W 60, s 0.1: 0.34, 0.29, 0.31, 0.37 N; 4, 2, 0, 11.
34. Outside the rule's list: path nodes where the run lies along z: of the chord from the node
    10 um before to the node 10 um after, over 0.8 lies along z; one for every 20 um of a run,
    the largest share first.
    before: 3.74, 4.46, 3.55, 6.20 N; 5, 1, 0, 18.
35. Outside the rule's list: path nodes where the run turns towards or away from the z axis. With
    at least 20 um of the run on either side, the share of a chord that lies along z (|dz| over
    its length) differs by more than 0.5 between the chord to the node 20 um before and the chord
    to the node 20 um after; one for every 20 um of a run, the largest difference first.
    after: 0.73, 0.70, 0.79, 0.74 N; 3, 0, 1, 13.
36. Outside the rule's list: path nodes where the course of the path turns. From the node walk
    W um of path to either side (through a branch point along its longest other run; no value
    where a tip comes first); the angle is that between the chords from the node to the two
    points reached, 0 on a straight course. Nodes with an angle over a degrees that no node
    within two steps along the run exceeds; one per 40 um on a segment, the largest angle first.
    before, W 50, a 45: 0.49, 0.54, 0.55, 0.57 N; 4, 2, 0, 11.
    after, W 50, a 30: 0.96, 1.00, 0.96, 1.42 N; 5, 2, 2, 21.
    after, W 100, a 30: 0.40, 0.40, 0.38, 0.43 N; 2, 2, 2, 13.
