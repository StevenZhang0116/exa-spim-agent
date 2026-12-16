## Findings from an analysis of the four brains

An analysis of the graphs and the merge sites of these four brains, made before this search,
tested families of nodes in 50 experiments. Every family an experiment set out to test is listed
below, whatever came of it, and with it further families and settings that the experiment's own
analysis named afterwards. The order is that of the experiments, a family standing where it was
first tested. Five experiments fitted a model to the merge sites instead of testing a family; of
these only the quantities by which their analyses ranked nodes are listed (items 14 and 45).
Each family can be computed from `graph` alone, and its figures were counted again by code other
than the analysis's own. These are measurements on four brains, not instructions.

An item is a family of nodes with one line for each of its settings, marked "before" when the
experiment fixed the setting before it was run and "after" when its analysis named it afterwards,
with the figures of these four brains in view. A family "outside the rule's list" is measured as
an addition to the present rule: the figures of a line are, for the brains 754610, 754612, 754613
and 802449 in this order, its nodes that the present rule does not return, as a percentage of
the brain's nodes, and the merge sites they reach that the present rule does not. A family
"inside the rule's list" is a part of the nodes the present rule returns: its figures are these
nodes as a percentage of the brain's nodes and the merge sites the present rule reaches through
them alone.

A path node is a node of degree 2. Its run is the unbranched path it lies on, between two nodes
that are not of degree 2. "k nodes before" or "after" a node are counted along its run and stop
at the run's end; its direction over k nodes is that from the node k before it to the node k
after it. The turn over W um at a path node is the angle (0 on a straight course) between the
chords from it to the first node of its run at or past W um of path before it and to the first
at or past W um after it, the run's end where that comes first. A tip's direction over 12 um (or
over k nodes) is that from the first node at or past 12 um of path (or k nodes) inside its
fragment, or from the first node on the way that is no path node, to the tip. A share "along z"
is |dz| over a length. "One per 20 um on a segment" takes the nodes in the order named, a node
taken removing those of its segment within that distance; "one per 20 um of path" does the same
along a run. "One per cube of 20 um" keeps, of each such cube and segment, the first node in the
order named. "Every 20 um along a run" goes along a run and keeps a node when at least 20 um of
path lie between it and the last one kept.

1. Outside the rule's list: path nodes with at least 4 other segments that have a node within
   25 um; one per 20 um on a segment, the most segments first.
   before: 0.18, 0.09, 0.17, 0.03%; 0, 0, 0, 0.
2. Outside the rule's list: path nodes that run along z: more than 0.8 of their direction over
   2 nodes lies along z, and no node within 2 nodes of them has a larger share; one per cube of
   20 um, the largest share first.
   before: 3.47, 3.95, 3.67, 2.40%; 15, 6, 2, 30.
3. Outside the rule's list: path nodes with another segment beside them along z: the nearest
   node of another segment lies within 12 um, no path node within 2 nodes of them has a nearer
   one, and more than c of the offset to it lies along z; one per cube of 20 um, the nearest
   first.
   before, c 0.7: 0.47, 0.33, 0.40, 0.23%; 14, 2, 0, 5.
   after, c 0.6: 0.61, 0.42, 0.51, 0.31%; 14, 3, 0, 7.
4. Outside the rule's list: for every tip, the nearest path node of another segment within r um
   at which the tip aims: the cosine between the tip's direction over 12 um and the direction
   from the tip to the node is above c; one per 20 um on a segment, the node nearest its tip
   first.
   before, r 20, c 0.7: 0.84, 0.59, 0.63, 0.61%; 3, 1, 0, 7.
   before, r 20, c 0.85: 0.70, 0.47, 0.51, 0.54%; 2, 1, 0, 7.
   before, r 30, c 0.7: 1.08, 0.84, 0.88, 0.94%; 4, 3, 0, 11.
   before, r 30, c 0.85: 0.93, 0.69, 0.73, 0.80%; 2, 2, 0, 9.
   before, r 40, c 0.7: 1.28, 1.06, 1.07, 1.25%; 9, 4, 1, 15.
   before, r 40, c 0.85: 1.10, 0.88, 0.90, 1.05%; 2, 5, 0, 11.
5. Inside the rule's list: path nodes with a tip of another segment within 20 um, when every
   such tip aims away from them: the cosine between the tip's direction over 12 um and the
   direction from the tip to the node is below 0 for each.
   before: 0.26, 0.23, 0.25, 0.15%; 25, 7, 6, 14.
6. Outside the rule's list: path nodes with a turn over 12 um above a degrees (at least 6 um of
   the run on either side) that no node of the run within 10 um of path exceeds; one per 20 um
   of path, the largest turn first.
   before, a 40: 2.74, 2.57, 3.42, 0.94%; 25, 12, 3, 36.
   before, a 60: 0.79, 0.70, 1.20, 0.12%; 6, 5, 0, 11.
   before, a 80: 0.24, 0.20, 0.42, 0.02%; 2, 2, 0, 6.
7. Inside the rule's list: nodes on a segment with less than L um of path in all.
   before, L 400: 0.74, 0.73, 0.88, 0.50%; 34, 8, 5, 62.
   before, L 150: 0.34, 0.33, 0.41, 0.20%; 3, 0, 0, 9.
   before, L 200: 0.47, 0.47, 0.58, 0.31%; 11, 1, 0, 19.
   before, L 300: 0.64, 0.63, 0.77, 0.43%; 24, 6, 2, 38.
   before, L 500: 0.81, 0.80, 0.96, 0.53%; 42, 12, 8, 80.
   after, L 100: 0.12, 0.11, 0.14, 0.05%; 0, 0, 0, 0.
8. Inside the rule's list: nodes on a segment whose fragment with the most path has a longest
   path between two tips under 100 um.
   after: 0.18, 0.17, 0.26, 0.06%; 0, 0, 0, 1.
9. Outside the rule's list: path nodes whose nearest node of another segment is a path node
   within r um, the directions of the two over 2 nodes making an angle of 0 to 90 degrees; one
   per 20 um on a segment, the nearest first.
   before, r 6, an angle over 45 degrees: 0.14, 0.10, 0.15, 0.02%; 1, 0, 0, 3.
   after, r 10, an angle under 45 degrees: 0.60, 0.41, 0.54, 0.30%; 11, 5, 0, 1.
   after, r 10, an angle under 30 degrees: 0.43, 0.28, 0.41, 0.25%; 11, 4, 0, 1.
   after, r 10, any angle: 0.93, 0.64, 0.79, 0.41%; 13, 5, 0, 4.
10. Outside the rule's list: path nodes with a turn over W um above a degrees (at least two
    thirds of W of the run on either side) that no node of the run within 10 um of path exceeds;
    one per 20 um on a segment, the largest turn first.
    before, W 12, a 45: 1.76, 1.60, 2.26, 0.53%; 15, 10, 1, 23.
    before, W 12, a 60: 0.70, 0.61, 1.04, 0.12%; 6, 5, 0, 11.
    before, W 12, a 75: 0.28, 0.24, 0.49, 0.03%; 2, 2, 0, 6.
    after, W 6, a 45: 2.26, 2.14, 2.82, 0.40%; 26, 9, 4, 18.
11. Inside the rule's list: path nodes with a tip of another segment within 20 um, when no such
    tip comes end-on: for each the angle between the tip's direction over 5 nodes and the
    direction from the tip to the node is at least 45 degrees.
    before: 0.64, 0.53, 0.55, 0.39%; 62, 10, 11, 37.
12. Inside the rule's list: branch points with a run of less than a um of path from them to a
    tip.
    before, a 30: 0.19, 0.20, 0.31, 0.04%; 2, 4, 1, 22.
    before, a 10: 0.00, 0.00, 0.00, 0.00%; 0, 0, 0, 0.
    before, a 15: 0.00, 0.00, 0.00, 0.00%; 0, 1, 0, 0.
    before, a 25: 0.13, 0.13, 0.21, 0.02%; 1, 2, 1, 15.
13. Outside the rule's list: the ends of edges longer than G um; one per 20 um on a segment, the
    longest edge first.
    before, G 8: 0.03, 0.05, 0.07, 0.01%; 1, 0, 1, 0.
    before, G 12: 0.01, 0.02, 0.03, 0.00%; 0, 0, 0, 0.
    after, G 6: 1.11, 1.30, 1.39, 1.29%; 14, 3, 3, 24.
14. Outside the rule's list: the path nodes whose direction over 3 nodes has the smallest share
    along z; one per 20 um on a segment, the smallest share first, until they are 0.25% of the
    brain's nodes.
    after: 0.25, 0.25, 0.25, 0.25%; 6, 4, 0, 10.
15. Outside the rule's list: nodes at the ends of long edges, all of them: both ends of every
    edge longer than L um; or (line m) both ends of every edge longer than 1.8 times the median
    edge of its segment; or (line h) of every edge longer than 9 um one end, that of the higher
    degree.
    before, L 7: 0.43, 0.60, 0.74, 0.23%; 5, 0, 1, 2.
    before, L 9: 0.04, 0.06, 0.10, 0.00%; 1, 0, 0, 0.
    before, L 12: 0.02, 0.03, 0.05, 0.00%; 0, 0, 0, 0.
    after, m: 0.13, 0.17, 0.23, 0.04%; 2, 0, 1, 0.
    after, h: 0.01, 0.02, 0.04, 0.00%; 1, 0, 0, 0.
16. Outside the rule's list: path nodes where the run comes nearest to the path of another
    segment: the nearest path node of another segment is at most d um away and no node of the
    run within 10 um of path has a nearer one; one per 20 um on a segment, the nearest first. In
    the last line the directions of the two over 1 node differ by more than 30 degrees.
    before, d 6: 0.27, 0.20, 0.27, 0.13%; 3, 1, 0, 3.
    after, d 10: 0.99, 0.71, 0.82, 0.45%; 13, 5, 0, 4.
    after, d 6, the directions differ: 0.19, 0.13, 0.19, 0.03%; 2, 1, 0, 3.
17. Inside the rule's list: branch points whose branches all leave within 140 degrees of each
    other: the largest angle between two of them is under 140 degrees, the direction of a branch
    being that from the branch point to the node 5 nodes along it (the end of its run where that
    comes first).
    before: 0.16, 0.17, 0.25, 0.02%; 4, 8, 0, 17.
18. Outside the rule's list: path nodes where the nodes are unevenly spaced. Over the 5 edges of
    the run before a node and the 5 after it (fewer at the run's end), H is the difference of the
    two mean lengths plus the standard deviation of all these lengths, and V that standard
    deviation over their mean. Nodes with a value among the largest share q of the brain's path
    nodes that no node of the run within 10 um of path exceeds; one per 20 um on a segment, the
    largest value first.
    before, H, q 0.2%: 0.10, 0.08, 0.06, 0.14%; 0, 0, 0, 1.
    after, H, q 1%: 0.49, 0.48, 0.46, 0.55%; 7, 1, 0, 14.
    after, V, q 1%: 0.26, 0.24, 0.23, 0.31%; 1, 0, 1, 10.
19. Inside the rule's list: nodes without which the second largest part of their fragment has
    less than S um of path.
    before, S 50: 0.65, 0.62, 0.75, 0.35%; 6, 3, 2, 16.
    after, S 25: 0.35, 0.33, 0.34, 0.20%; 0, 0, 0, 3.
20. Outside the rule's list: path nodes in the middle of a fragment: the smaller of the two
    parts the fragment falls into without the node has at least 300 um of path and at least 0.2
    of the fragment's path. Line t: of these the nodes with a turn over 12 um above 30 degrees
    that no node within 2 nodes of them exceeds; one per 40 um of path, the largest turn first.
    Line g: of every 100 um of a run the node with the largest share on its smaller side.
    before, t: 0.28, 0.22, 0.26, 0.07%; 5, 2, 1, 4.
    after, g: 0.57, 0.41, 0.47, 0.16%; 5, 2, 1, 6.
21. Inside the rule's list: path nodes with a tip of another segment within 20 um, when the
    nearest such tip is on a fragment of less than 200 um of path and points across them: the
    cosine between the tip's direction over 12 um and the direction from the tip to the node is
    between -0.5 and 0.5.
    before: 0.29, 0.25, 0.25, 0.24%; 26, 6, 2, 15.
22. Inside the rule's list: nodes on a small segment.
    after, a segment of fewer than 25 nodes: 0.16, 0.15, 0.21, 0.08%; 0, 0, 0, 1.
    after, a bounding box with a diagonal under 100 um: 0.27, 0.26, 0.41, 0.08%; 0, 0, 0, 3.
23. Inside the rule's list: path nodes with a tip of another segment within 20 um, when the
    nearest such tip is on a fragment of at most 150 um of path or comes from the side: the
    angle between the tip's direction over 20 um and the direction from the tip to the node is
    over 60 degrees.
    before: 0.69, 0.56, 0.58, 0.44%; 61, 11, 11, 31.
24. Outside the rule's list: nodes where the line of a run jumps. One straight line is fitted to
    the nodes of the run within 30 um of path before a path node and one to those after it (3 to
    30 nodes each, the nodes of both lines within 1.5 um of them, root mean square); the offset
    is the distance from the point of one line nearest the node to the other line, the mean of
    both ways. Line e: path nodes and tips within 10 um of path, on their run, of an edge longer
    than 2.5 times the brain's median edge, and path nodes with an offset over 3 um. The lines
    with o: path nodes with an offset over o um. One per 20 um on a segment, the largest excess
    over the bound first.
    before, e: 8.54, 8.42, 8.37, 7.67%; 47, 18, 7, 99.
    after, o 8: 0.39, 0.35, 0.49, 0.21%; 7, 5, 3, 11.
    after, o 5: 3.33, 3.14, 3.47, 2.42%; 33, 15, 4, 62.
25. Outside the rule's list: path nodes with a turn above a degrees between the chords to the
    points of the run exactly 20 um of path before and after them (points on an edge; the run's
    end where that comes first) that no node of the run within 10 um of path exceeds, at least
    30 um of path from a tip at an end of the run; one per 20 um on a segment, the largest turn
    first.
    before, a 60: 0.43, 0.43, 0.64, 0.13%; 4, 2, 0, 16.
    after, a 45: 1.07, 1.04, 1.38, 0.46%; 15, 8, 0, 29.
26. Inside the rule's list: path nodes with exactly one tip of another segment within 20 um,
    that tip pointing at them: the angle between the tip's direction over 3 nodes and the
    direction from the tip to the node is under 30 degrees.
    before: 0.06, 0.04, 0.04, 0.04%; 0, 0, 0, 5.
27. Outside the rule's list: path nodes whose nearest tip of another segment is more than 20 and
    at most 40 um away and parallel to their path: the cosine between the tip's direction over
    3 nodes and the node's direction over 2 nodes is above 0.8 or below -0.8; one per 20 um on a
    segment, the most parallel first.
    after: 2.09, 1.70, 1.66, 2.36%; 22, 5, 2, 26.
28. Outside the rule's list: path nodes where the shape of the run changes. With at least 8
    nodes of the run on either side, over the 12 nodes before a node and the 12 after it (fewer
    at the run's end), T is the difference of the two logarithms of path length over straight
    distance, and E that of the two logarithms of the mean edge length. Nodes with a value among
    the largest share q of such nodes; one per 20 um on a segment, the largest value first.
    before, T, q 1%: 0.16, 0.15, 0.15, 0.14%; 3, 4, 0, 15.
    after, E, q 2%: 0.36, 0.32, 0.33, 0.33%; 11, 2, 1, 15.
29. Outside the rule's list: path nodes with a turn over 12 um above a degrees (at least 6 um of
    the run on either side) that no node of the run within 8 um of path exceeds; one per 20 um
    of path, the largest turn first.
    before, a 45: 1.99, 1.84, 2.62, 0.55%; 15, 10, 1, 24.
    after, a 30: 5.22, 5.08, 5.87, 2.70%; 43, 15, 6, 67.
30. Outside the rule's list: path nodes where more than c of the chord between the points of the
    run exactly 20 um of path before and after them (the run's end where that comes first) lies
    along z; one per cube of 20 um, the largest share first.
    before, c 0.8: 6.64, 7.82, 6.90, 5.23%; 13, 5, 2, 30.
    before, c 0.9: 3.50, 4.17, 3.59, 2.58%; 7, 3, 0, 18.
    before, c 0.95: 1.91, 2.21, 1.94, 1.35%; 4, 3, 0, 12.
31. Outside the rule's list: nodes of a segment of at least 300 um of path with a node of the
    same segment within 8 um that is more than 150 um of path away or on another fragment. Along
    a run one per 20 um of path, the run's two end nodes first and then the nearest approach; a
    node that is no path node always stays.
    before: 0.00, 0.00, 0.01, 0.00%; 0, 1, 0, 0.
32. Outside the rule's list: path nodes where at least 0.9 of the chord between the first nodes
    at or past 6 um of path before and after them (the run's end where that comes first) lies
    along z, and no node of the run within 10 um of path has a larger share; one per 20 um of
    path, the largest share first.
    before: 2.09, 2.42, 2.20, 1.41%; 8, 3, 0, 22.
33. Outside the rule's list: the two ends of every edge of at least 6 um that has at least 0.8
    of its length along z; along a run one per 20 um of path, the steepest edge first.
    after: 0.24, 0.28, 0.35, 0.13%; 2, 0, 1, 3.
34. Outside the rule's list: path nodes where the texture of the run changes. At a node with at
    least W um of its run on both sides, three quantities are taken of the W um before it and of
    the W um after it: the logarithm of W over the straight distance between the stretch's ends;
    the mean cosine between consecutive steps when the stretch is cut into k equal steps (k 5
    for W 40, 8 for W 60); and W over the stretch's number of edges. Each difference between
    before and after is divided by the standard deviation of its quantity over the brain, and C
    is the largest of the three. Of the nodes with C above the 90th percentile of the brain's
    such nodes that no node of the run within 20 um of path exceeds, one per 20 um on a segment,
    the largest C first; of these the nodes with C above the percentile p.
    before, W 40, p 90: 1.26, 1.21, 1.23, 1.17%; 27, 11, 5, 48.
    before, W 40, p 95: 0.90, 0.68, 0.73, 0.56%; 23, 11, 1, 28.
    before, W 40, p 98: 0.39, 0.35, 0.35, 0.30%; 12, 8, 0, 22.
    before, W 40, p 99: 0.21, 0.19, 0.19, 0.16%; 4, 7, 0, 15.
    after, W 60, p 90: 0.91, 0.75, 0.78, 0.67%; 27, 14, 4, 35.
35. Outside the rule's list: where a stretch beside another segment begins or ends. A path node
    is beside another segment when a node of it lies within 8 um; in the first line that node is
    a path node whose direction over 2 nodes agrees with the node's own (absolute cosine over
    0.85). Along a run the mark is evened to that of most path nodes within 5 um of path. Where
    a stretch beside of at least 10 um of path begins or ends inside a run, its first or last
    node; every 20 um along a run.
    before, a path node of agreeing direction: 0.09, 0.05, 0.08, 0.03%; 7, 1, 0, 1.
    after, any node: 0.25, 0.17, 0.24, 0.07%; 6, 1, 0, 3.
36. Inside the rule's list: branch points whose shortest run is under 30 um of path and ends in
    a tip; the branch points alone, without the rule's other nodes near them.
    before: 0.17, 0.17, 0.27, 0.04%; 2, 3, 1, 19.
37. Outside the rule's list: path nodes with at least k other segments that have a node within
    25 um, no path node within 5 nodes of them having more; along a run the most segments first,
    a node taken removing those within 5 nodes of it. In the lines "no tip" no tip of another
    segment lies within 20 um of the node.
    before, k 3: 0.43, 0.24, 0.39, 0.15%; 0, 0, 0, 0.
    before, k 3, no tip: 0.20, 0.12, 0.16, 0.10%; 0, 1, 0, 1.
    before, k 5: 0.09, 0.04, 0.10, 0.00%; 0, 0, 0, 0.
    before, k 5, no tip: 0.02, 0.01, 0.02, 0.00%; 0, 0, 0, 0.
38. Inside the rule's list: nodes with at most c other segments that have a node within 25 um.
    before, c 1: 0.96, 1.08, 1.14, 0.48%; 64, 38, 20, 197.
    before, c 0: 0.34, 0.52, 0.58, 0.12%; 11, 16, 7, 112.
39. Outside the rule's list: for every tip, on each other segment the nearest path node within
    R um and within a degrees of the tip's direction over 12 um; one per 20 um on a segment, the
    node nearest its tip first.
    before, R 40, a 30: 1.22, 0.93, 0.97, 1.10%; 6, 4, 0, 11.
    before, R 40, any direction: 1.98, 1.66, 1.59, 2.37%; 12, 5, 1, 18.
    after, R 60, a 45: 2.23, 1.86, 1.76, 2.42%; 19, 7, 1, 26.
    after, R 60, a 20: 1.23, 0.96, 0.98, 1.23%; 12, 4, 0, 15.
    after, R 40, a 45: 1.56, 1.23, 1.26, 1.44%; 12, 4, 1, 17.
40. Outside the rule's list: the two ends of a stretch in contact. A path node is in contact
    when a path node of another segment lies within 6 um whose direction over 2 nodes agrees
    with its own (absolute cosine at least 0.9); a stretch is at least 30 um of path of a run in
    contact, a single node out of contact not ending it; one per 20 um of path.
    before: 0.00, 0.00, 0.00, 0.03%; 0, 0, 0, 0.
41. Outside the rule's list: path nodes with a path node of another segment within r um whose
    direction over 2 nodes makes a given angle (0 to 90 degrees) with their own; one per 20 um
    on a segment, the nearest first.
    before, r 6, an angle over 30 degrees: 0.20, 0.14, 0.21, 0.04%; 1, 0, 0, 3.
    after, r 10, an angle under 20 degrees: 0.42, 0.27, 0.40, 0.26%; 10, 3, 0, 1.
    after, r 10, any angle: 1.05, 0.74, 0.88, 0.48%; 13, 5, 0, 4.
    after, r 6, any angle: 0.28, 0.20, 0.27, 0.14%; 3, 1, 0, 3.
42. Outside the rule's list: path nodes with a sharp bend over k nodes: the vectors from the
    node to the nodes k before and k after it make an angle under b degrees (180 on a straight
    course), with k nodes of the run on either side and no edge under 0.5 um among them; one per
    20 um on a segment, the smallest angle first.
    before, k 3, b 120: 0.59, 0.51, 0.90, 0.11%; 7, 3, 0, 9.
    after, k 2, b 135: 1.98, 1.84, 2.54, 0.34%; 25, 9, 4, 18.
    after, k 8, b 120: 0.30, 0.25, 0.37, 0.15%; 5, 4, 0, 14.
43. Outside the rule's list: stretches of a run along an axis: at least 20 um of path whose
    path nodes all have a direction over 3 nodes within 25 degrees of the axis. Line z: the z
    axis; of a stretch its first node, then every node at least 20 um of path after the one
    taken before it, and its last node. Line y: the y axis; the first and the last node of a
    stretch.
    before, z: 2.06, 2.50, 1.97, 1.58%; 3, 2, 0, 14.
    after, y: 0.91, 0.77, 0.86, 1.01%; 8, 4, 1, 17.
44. Outside the rule's list: path nodes with a node of their own segment within 10 um that is
    more than 150 um of path away or on another fragment, no node of the run within 10 um of
    path having a nearer one; one per 20 um on a segment, the nearest first.
    before: 0.00, 0.00, 0.00, 0.00%; 0, 1, 0, 0.
45. Outside the rule's list: path nodes in one of three orders, among those more than 20 um of
    path from a branch point at an end of their run and more than 20 um from every tip of
    another segment; one per 20 um on a segment, the first in the order, until they are 0.25% of
    the brain's nodes. Order v: the largest variance of the lengths of the run's edges within 5
    nodes on either side (its first and last edge left out) first. Order e: the longest edge at
    the node first. Order z: the smallest share along z of the chord between the first nodes at
    or past 12 um of path before and after the node first.
    after, v: 0.25, 0.25, 0.25, 0.25%; 7, 3, 1, 9.
    after, e: 0.25, 0.25, 0.25, 0.25%; 11, 1, 1, 3.
    after, z: 0.25, 0.25, 0.25, 0.25%; 6, 3, 0, 7.
46. Outside the rule's list: path nodes where the slope of the run along an axis changes. The
    slope before a node is its distance along the axis from the first node at or past 20 um of
    path before it (the run's end where that comes first, at least 10 um) over the path to that
    node; the slope after it likewise. Nodes where the two differ by more than j, one of them is
    above s, and the difference is not below that at the node before or after; one per cube of
    20 um, the largest difference first.
    before, the z axis, s 0.8, j 0.5: 0.27, 0.24, 0.34, 0.07%; 3, 1, 0, 5.
    after, the z axis, s 0.6, j 0.5: 0.91, 0.89, 1.16, 0.33%; 13, 5, 1, 20.
    after, the y axis, s 0.6, j 0.3: 1.63, 1.44, 1.72, 1.00%; 11, 5, 2, 38.
47. Outside the rule's list: path nodes where the run is steep along z: the first nodes at or
    past 10 um of path before and after them (the run's end where that comes first, at least
    5 um) lie more than 0.8 of the path between the two apart along z; one per cube of 20 um,
    the steepest first.
    before: 5.63, 6.65, 5.61, 4.61%; 11, 5, 1, 29.
48. Outside the rule's list: path nodes where at least 0.8 of the chord between the first nodes
    at or past 12 um of path before and after them (the run's end where that comes first) lies
    along z; every 20 um along a run. In the second line that share also varies by at least 0.4
    among the nodes of the run within 15 um of path.
    before: 4.64, 5.42, 4.82, 3.52%; 14, 5, 2, 32.
    before, the share varies: 0.24, 0.21, 0.32, 0.07%; 3, 1, 0, 6.
49. Outside the rule's list: path nodes within 4 um of a plane of a period that the positions of
    the tips show along an axis (one axis in 754610, all three in the other brains; the periods
    and the places of the planes are those the experiment found, not found again); one per 20 um
    on a segment, the nearest to a plane first.
    before: 0.24, 6.26, 6.81, 8.58%; 4, 16, 7, 110.
50. Outside the rule's list: the ends of a stretch beside one other segment. Along the stretch
    the nearest path node of another segment stays within D um, on one and the same segment,
    with a direction over 1 node within A degrees of the node's own; a break of up to 12 um of
    path does not end it, and it is at least L um of path long. Its first and its last node, or
    in the last line the node nearest its middle; every 20 um along a run.
    before, D 8, A 25, L 40: 0.02, 0.01, 0.01, 0.04%; 4, 1, 0, 1.
    after, D 12, A 15, L 30: 0.06, 0.03, 0.05, 0.08%; 8, 1, 0, 1.
    after, D 12, A 25, L 30, the middle: 0.06, 0.03, 0.05, 0.05%; 10, 1, 0, 1.
51. Outside the rule's list: the ends of edges longer than 8 um and the nodes of their run
    within 8 um of path of such an end; one per 20 um on a segment, the ends first by the
    longest edge, then the others by nearness.
    after: 0.03, 0.05, 0.08, 0.01%; 1, 0, 1, 0.
52. Outside the rule's list: nodes of a fragment of at least 30 nodes with a node of the same
    fragment within 10 um that is more than 80 um of path away: the path nodes with no node of
    the run within 10 um of path having a nearer one, and every such node that is no path node;
    one per 20 um on a segment, the nearest first.
    before: 0.00, 0.00, 0.01, 0.00%; 0, 1, 0, 0.
