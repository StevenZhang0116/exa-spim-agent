## Findings from an analysis of the four brains

An analysis of the graphs and the split errors of these four brains, made before this search,
tested families of pairs in 30 experiments. The families the experiments set out to test are
listed below, whatever came of them, and with them further families and settings that an
experiment's own analysis named afterwards. The order is that of the experiments. Each family can
be computed from `graph` alone, and its figures were counted again by code other than the
analysis's own. These are measurements on four brains, not instructions.

An item is a family of pairs with one line for each of its settings, marked "before" when the
experiment fixed the setting before it was run and "after" when its analysis named it afterwards,
with the figures of these four brains in view. A family "outside the rule's list" is measured as
an addition to the present rule: the figures of a line are, for the brains 754610, 754612, 754613
and 802449 in this order, its pairs that the present rule does not return, in N, and the split
errors they reach that the present rule does not. A family "inside the rule's list" is a part of
the pairs the present rule returns: its figures are these pairs in N and the split errors the
present rule reaches through them alone.

A pair is two segments and the two nodes that join them; where a family joins two segments more
than once, the pair has its smallest gap, the distance between the two nodes. A row is one of the
N pairs of the present rule: a tip, the nearest node of another segment (the row's other node) and
the gap between them; a tip has up to two rows, to its nearest and to its second nearest segment.
The depth of a row is the path along the other node's fragment from that node to the nearest tip.
A tip's direction over h hops is that from the node h hops back along its fragment to the tip, and
a place lies within a degrees of it when the line from the tip to the place makes less than that
angle with it. An orphan tip has no node of another segment within 80 um: the present rule has no
row for it. A segment's cable is the summed length of its edges. A line "the first K N by" an
order, or "the first by" an order "as many as" some rows or pairs, holds the first pairs of a
family in that order; its figures are those of the pairs among them that the rule's list does not
hold, at most K N or at most that many (where they are fewer, some of the first pairs are the
list's own or the family holds no more). To bound the work the experiments mostly read a tip's
nearest 16 to 256 tips or nodes and, of the other segments, often one node in two to six: the
figures are those of that reading.

1. Outside the rule's list: the present rule with another distance: x is divided by s before a
   distance is taken, a tip keeps its two nearest other segments within 80 um by that distance,
   and the N pairs of smallest such distance make a list. Of that list, the pairs the present rule
   does not return. The experiment set out with z and took x after it had measured along which
   axis the gaps at the split errors of these four brains lie.
   after, s 1.5: 0.077, 0.079, 0.063, 0.102 N; 22, 16, 13, 238.
   after, s 2: 0.127, 0.131, 0.102, 0.169 N; 30, 24, 20, 324.
   after, s 3: 0.193, 0.200, 0.154, 0.258 N; 32, 26, 25, 361.
2. Inside the rule's list: the rows that are not in that list.
   after, s 1.5: 0.077, 0.079, 0.063, 0.102 N; 26, 29, 9, 218.
   after, s 2: 0.127, 0.131, 0.102, 0.169 N; 48, 58, 19, 462.
   after, s 3: 0.193, 0.200, 0.154, 0.258 N; 87, 96, 38, 870.
3. Outside the rule's list: two tips of different segments, each among the other's m nearest tips
   of other segments (of a tip's 16 nearest tips within 250 um).
   before, m 1, gap up to 80 um: 0.004, 0.002, 0.002, 0.002 N; 0, 0, 0, 6.
   before, m 1, gap 80 to 250 um: 0.028, 0.055, 0.075, 0.042 N; 102, 91, 58, 722.
   before, m 2, gap up to 80 um: 0.032, 0.023, 0.019, 0.022 N; 1, 2, 2, 40.
   before, m 2, gap 80 to 250 um: 0.089, 0.140, 0.175, 0.127 N; 168, 138, 98, 1188.
4. Inside the rule's list: rows by their depth.
   before, depth up to 20 um: 0.435, 0.472, 0.508, 0.499 N; 1576, 1216, 1052, 11700.
   before, depth over 60 um and a gap over 15 um: 0.221, 0.186, 0.149, 0.178 N; 119, 176, 108,
     545.
5. Outside the rule's list: a tip's third and fourth nearest other segments within 120 um.
   before: 0.677, 0.641, 0.514, 0.795 N; 58, 74, 39, 789.
   before, the first by gap x (1 + depth / 40), the depth that of the pair's node on the other
     segment, as many as the rows of depth over 60 um and a gap over 15 um: 0.221, 0.186, 0.149,
     0.178 N; 14, 18, 8, 174.
6. Inside the rule's list: rows of a tip by the number c of other segments with a node within r um
   of the tip.
   before, r 30, c 6 or more: 0.020, 0.009, 0.026, 0.001 N; 4, 1, 0, 0.
   after, r 30, c 0: 0.299, 0.369, 0.299, 0.471 N; 317, 300, 237, 3409.
   after, r 30, c 1: 0.412, 0.404, 0.424, 0.359 N; 1799, 1422, 1160, 9246.
   after, r 60, c 6 or more: 0.148, 0.127, 0.146, 0.133 N; 46, 124, 61, 162.
   after, r 60, c 10 or more: 0.055, 0.039, 0.063, 0.026 N; 4, 18, 5, 2.
7. Outside the rule's list: from a tip with at most one other segment within 30 um, its nearest
   tip of another segment (of its 16 nearest tips), when that tip is 80 to 200 um away. The pairs
   stand in the order of the gap.
   before: 0.127, 0.182, 0.218, 0.172 N; 171, 145, 95, 1298.
   before, the first by gap, as many as the rows of r 30, c 6 or more: 0.020, 0.009, 0.026, 0.001
     N; 42, 9, 16, 17.
   after, the first by gap, as many as the rows of r 60, c 6 or more: 0.127, 0.126, 0.144, 0.132
     N; 171, 111, 80, 1083.
   after, the first by gap, as many as the rows of r 60, c 10 or more: 0.055, 0.039, 0.063, 0.026
     N; 101, 38, 41, 300.
8. Outside the rule's list: a tip's partner ahead. A partner is a tip of another segment 80 to 300
   um away (of the 96 tips nearest the point 150 um ahead of the tip) with both tips' directions
   over 12 hops within 30 degrees of the line between them (angles a1 and a2) and within 45
   degrees of opposite to each other. A tip keeps the partner of smallest gap x (1 + sin a1 + sin
   a2), and the pairs stand in the order of that product.
   before: 0.265, 0.268, 0.260, 0.344 N; 154, 176, 94, 1991.
   before, nothing asked of the partner's direction (the product without sin a2): 0.671, 0.725,
     0.684, 0.784 N; 245, 253, 148, 2686.
   before, the same with a node of another segment in place of the partner tip: 0.564, 0.636,
     0.620, 0.701 N; 263, 269, 161, 2675.
   after, the first tenth of the first line's pairs by that order: 0.026, 0.027, 0.026, 0.034 N;
     53, 45, 31, 747.
   after, their first quarter: 0.066, 0.067, 0.065, 0.086 N; 92, 102, 60, 1272.
   after, their first half: 0.132, 0.134, 0.130, 0.172 N; 132, 135, 86, 1698.
9. Inside the rule's list: the list's rows of largest gap, K N of them: the rows that this
   experiment and later ones take out of the list where they put the first pairs of a family in.
   before, as many as the pairs of the first line of the item before: 0.265, 0.268, 0.260, 0.344
     N; 186, 152, 128, 1815.
   before, K 0.02: 0.020, 0.020, 0.020, 0.020 N; 14, 15, 13, 95.
   before, K 0.05: 0.050, 0.050, 0.050, 0.050 N; 33, 30, 18, 242.
   before, K 0.1: 0.100, 0.100, 0.100, 0.100 N; 72, 55, 40, 487.
   before, K 0.2: 0.200, 0.200, 0.200, 0.200 N; 134, 117, 86, 1006.
10. Outside the rule's list: two tips of different segments 80 to 400 um apart that point at each
    other: each tip's direction over 10 hops lies within 30 degrees of the line to the other tip
    (of a tip's 64 nearest tips). The pairs stand in the order of the larger of the two angles
    times the gap.
    before: 0.351, 0.358, 0.420, 0.454 N; 164, 198, 97, 2137.
    before, one of the two tips pointing at the other is enough: 3.370, 3.477, 3.000, 4.087 N;
      288, 346, 168, 3322.
    before, the first 0.03 N by that order: 0.030, 0.030, 0.030, 0.030 N; 46, 55, 29, 517.
    before, the first 0.1 N by that order: 0.100, 0.100, 0.100, 0.100 N; 100, 128, 66, 1286.
11. Outside the rule's list: a tip's tangent is the tip less the centre of the nodes of its own
    segment within 40 um; its band is the other segments whose nearest node is 80 to 250 um from
    it. Of the band, a tip's two segments of largest cosine between the tangent and the line to
    that node, the cosine at least c. The pairs stand in the order of that node's distance from
    the tangent's line.
    before, the whole band: 4.458, 4.743, 3.392, 6.925 N; 300, 337, 184, 3121.
    before, c 0.7: 1.022, 1.136, 1.054, 1.322 N; 248, 274, 153, 2725.
    before, c 0.85: 0.666, 0.753, 0.715, 0.880 N; 228, 245, 139, 2593.
    before, c 0.85, the first 0.05 N by that order: 0.050, 0.050, 0.050, 0.050 N; 46, 46, 25, 541.
    before, c 0.85, the first 0.1 N by that order: 0.100, 0.100, 0.100, 0.100 N; 83, 72, 45, 1002.
    before, c 0.85, the first 0.2 N by that order: 0.200, 0.200, 0.200, 0.200 N; 132, 126, 86,
      1561.
12. Outside the rule's list: a tip's node of another segment along a fit carried ahead. A straight
    line, or a curve (quadratic in the path length, its bend capped), is fitted to the last 25
    nodes before a tip (tips with at least 12) and carried 80 to 300 um ahead in steps of 10 um;
    the tip's node is the node of another segment within 20 um of one of these points for which
    that distance plus 0.1 of the point's place ahead is smallest. The pairs stand in the order of
    that sum; the larger of the two families is cut to the number of the smaller.
    before, a curve: 0.298, 0.307, 0.194, 0.382 N; 42, 57, 25, 621.
    before, a straight line: 0.256, 0.267, 0.150, 0.355 N; 119, 131, 63, 1465.
    before, a curve, the first 0.05 N by that sum: 0.048, 0.048, 0.047, 0.049 N; 11, 14, 6, 114.
    before, a curve, the first 0.1 N by that sum: 0.093, 0.093, 0.089, 0.095 N; 20, 21, 17, 204.
    before, a straight line, the first 0.05 N by that sum: 0.047, 0.047, 0.046, 0.048 N; 25, 26,
      20, 256.
    before, a straight line, the first 0.1 N by that sum: 0.091, 0.091, 0.086, 0.094 N; 51, 51,
      39, 501.
13. Outside the rule's list: of a tip's five nearest other segments over 80 um away (up to 250
    um), the pairs by the axis of their gap: along an axis when the gap's part along it is over
    0.85 of its length, along none otherwise.
    before, along x: 0.419, 0.412, 0.402, 0.440 N; 50, 48, 38, 670.
    before, along y: 0.388, 0.402, 0.395, 0.427 N; 48, 52, 28, 383.
    before, along z: 0.370, 0.378, 0.362, 0.453 N; 41, 23, 16, 361.
    before, along none: 1.421, 1.439, 1.377, 1.636 N; 146, 184, 98, 1383.
    before, along x, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 6, 4, 3, 65.
    before, along x, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 12, 9, 8, 118.
    before, along y, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 8, 4, 4, 40.
    before, along y, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 15, 14, 9, 71.
    before, along z, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 4, 1, 2, 35.
    before, along z, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 10, 3, 4, 68.
    before, along none, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 2, 5, 2, 34.
    before, along none, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 6, 13, 5, 59.
14. Inside the rule's list: rows by the contact of their two segments. A contact is a node of each
    within 12 um of the other. The overlap of a pair is the path of one segment, the one with more
    of it, whose nodes are in a contact where the two nodes' directions have |cos| of 0.8 or more
    (a node's direction is that between its two neighbours). A pair crosses when |cos| is under
    0.5 at its nearest contact.
    before, an overlap of 20 um or more: 0.060, 0.048, 0.080, 0.019 N; 551, 495, 452, 2032.
    before, an overlap of 40 um or more: 0.022, 0.015, 0.033, 0.008 N; 309, 217, 218, 1256.
    before, an overlap of 80 um or more: 0.006, 0.003, 0.008, 0.004 N; 134, 79, 137, 999.
    before, crossing: 0.100, 0.083, 0.106, 0.031 N; 551, 473, 312, 987.
15. Outside the rule's list: a tip's nearest other segment 80 to 200 um away among those whose
    pair the list lacks, the pairs in the order of the gap.
    before, the first by gap, as many as the rows with an overlap of 40 um or more: 0.022, 0.015,
      0.033, 0.008 N; 3, 0, 1, 7.
16. Outside the rule's list: two tips of different segments 80 to 300 um apart, each among the
    other's five nearest tips of other segments (of its 20 nearest tips), by the corridor between
    them: the other segments with a node within 15 um of the straight line between the two tips,
    10 um at either end left out.
    before, an empty corridor: 0.291, 0.445, 0.475, 0.508 N; 225, 213, 134, 1925.
    before, a corridor that holds a segment: 0.171, 0.146, 0.188, 0.106 N; 9, 9, 10, 142.
    before, one of the two among the other's five is enough, whatever the corridor holds: 1.139,
      1.290, 1.359, 1.388 N; 270, 278, 165, 2508.
17. Inside the rule's list: rows to a tip's second nearest segment whose gap is at least 30 um and
    at least t times the gap of the tip's row to its nearest segment.
    before, t 2: 0.132, 0.115, 0.106, 0.111 N; 22, 20, 13, 260.
    before, t 3: 0.100, 0.079, 0.076, 0.067 N; 10, 12, 10, 151.
    before, t 5: 0.071, 0.052, 0.050, 0.039 N; 5, 4, 9, 84.
18. Outside the rule's list: a tip's third to sixth nearest other segments within 80 um. Ahead:
    the line from the tip to the segment's nearest node has a cosine of at least 0.7 with the
    tip's direction (over about 20 um of path). At a tip: that node is within 10 um of one of its
    own segment's tips.
    before, all: 0.545, 0.480, 0.384, 0.625 N; 32, 45, 22, 295.
    before, ahead and at a tip: 0.078, 0.067, 0.065, 0.079 N; 4, 13, 3, 205.
    before, ahead: 0.149, 0.127, 0.116, 0.136 N; 7, 21, 4, 243.
    before, at a tip: 0.272, 0.249, 0.222, 0.309 N; 15, 19, 13, 238.
19. Outside the rule's list: a tip's nearest tip of another segment (of its 31 nearest tips), when
    that tip is 80 to 250 um away, by the number of nodes of the pair's smaller segment.
    before, all: 0.139, 0.207, 0.255, 0.186 N; 180, 162, 99, 1342.
    before, under 30 nodes: 0.093, 0.129, 0.161, 0.146 N; 104, 80, 47, 477.
    before, 60 nodes or more: 0.009, 0.014, 0.017, 0.005 N; 13, 22, 12, 326.
    before, all, the first 0.03 N by gap / sqrt(the smaller of the two cables): 0.027, 0.027,
      0.028, 0.027 N; 56, 36, 23, 652.
    before, all, the first 0.1 N by gap / sqrt(the smaller of the two cables): 0.085, 0.083,
      0.082, 0.084 N; 136, 84, 51, 1007.
    before, all, the first 0.03 N by gap: 0.026, 0.026, 0.026, 0.026 N; 52, 23, 16, 305.
    before, all, the first 0.1 N by gap: 0.084, 0.083, 0.081, 0.084 N; 131, 82, 51, 769.
20. Inside the rule's list: rows whose smaller segment has under 30 nodes.
    before: 0.544, 0.570, 0.555, 0.632 N; 1069, 882, 627, 4806.
21. Outside the rule's list: an orphan tip and its nearest tip of another segment within 400 um.
    before: 0.127, 0.221, 0.290, 0.182 N; 182, 186, 97, 1267.
    before, its nearest node of another segment in place of that tip: 0.129, 0.221, 0.290, 0.183
      N; 180, 179, 99, 1143.
    before, from the tips with no node of another segment within 40 um in place of 80 um: 0.146,
      0.236, 0.302, 0.198 N; 187, 192, 100, 1361.
22. Inside the rule's list: rows by their other node.
    before, a tip: 0.254, 0.275, 0.299, 0.327 N; 886, 600, 601, 10277.
    before, a node along a path at a depth over 100 um: 0.204, 0.137, 0.129, 0.086 N; 436, 446,
      314, 1030.
23. Outside the rule's list: a tip's nearest tips of two other segments (of its 16 nearest tips),
    each when it is 80 to 200 um away. The pairs stand in the order of the gap.
    before: 0.365, 0.452, 0.512, 0.446 N; 215, 173, 122, 1752.
    before, the first by gap, as many as the rows to a node along a path at a depth over 100 um:
      0.204, 0.137, 0.129, 0.086 N; 136, 62, 47, 483.
24. Outside the rule's list: from a tip whose two rows both go to the side of a segment (the other
    node along a path and over 5 hops from every tip), its nearest tip of a segment that is
    neither of its two partners, within 150 um and within 60 degrees of its direction over 12
    hops.
    before: 0.061, 0.051, 0.036, 0.055 N; 1, 8, 9, 120.
25. Inside the rule's list: the rows of such tips.
    before: 0.148, 0.123, 0.094, 0.123 N; 145, 219, 131, 552.
    before, of them the rows of largest gap, as many as the pairs of the item before: 0.061,
      0.051, 0.036, 0.055 N; 10, 7, 6, 75.
26. Inside the rule's list: rows at a depth over 30 um. Across: the gap is over 20 um and lies
    across the other node's fragment (|cos| under 0.3 between the gap and the line through the
    nodes two hops to either side of that node). c is the cosine between the tip's direction over
    10 hops and the gap.
    before, all: 0.491, 0.448, 0.409, 0.416 N; 946, 910, 603, 2638.
    before, across: 0.299, 0.293, 0.221, 0.342 N; 122, 143, 85, 569.
    after, gap over 20 um, c -1 to 0: 0.115, 0.105, 0.079, 0.130 N; 42, 54, 24, 140.
    after, gap over 20 um, c 0 to 0.5: 0.107, 0.105, 0.079, 0.138 N; 41, 39, 28, 127.
    after, gap over 20 um, c 0.5 to 0.8: 0.051, 0.055, 0.042, 0.050 N; 24, 29, 20, 130.
    after, gap over 20 um, c 0.8 to 1: 0.033, 0.035, 0.030, 0.025 N; 24, 26, 20, 202.
27. Outside the rule's list: an orphan tip and the nearest node of another segment within 400 um
    and within 45 degrees of its direction over 12 hops. The pairs stand in the order of the gap.
    before: 0.192, 0.308, 0.387, 0.257 N; 229, 220, 126, 1641.
    before, the first 0.01 N by gap: 0.010, 0.010, 0.010, 0.010 N; 43, 16, 14, 256.
    before, the first 0.02 N by gap: 0.020, 0.020, 0.020, 0.020 N; 80, 33, 21, 455.
    before, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 129, 82, 50, 805.
    before, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 188, 116, 85, 1178.
28. Inside the rule's list: rows by their depth: end-on up to 25 um, side-on over 50 um.
    before, end-on: 0.473, 0.513, 0.551, 0.542 N; 1670, 1287, 1093, 11937.
    before, side-on: 0.363, 0.305, 0.276, 0.256 N; 682, 720, 503, 1955.
    before, side-on with a gap over 40 um: 0.129, 0.112, 0.087, 0.121 N; 28, 40, 29, 229.
    before, side-on with a gap over 60 um: 0.053, 0.045, 0.037, 0.048 N; 7, 20, 11, 76.
29. Outside the rule's list: of a tip's three nearest other segments over 80 um away (up to 200
    um), the pairs the list lacks, in the order of the gap.
    before, the first by gap, as many as the side-on rows with a gap over 40 um: 0.129, 0.112,
      0.087, 0.121 N; 10, 9, 5, 87.
    before, the first by gap, as many as the side-on rows with a gap over 60 um: 0.053, 0.045,
      0.037, 0.048 N; 4, 4, 1, 35.
30. Inside the rule's list: rows by the cable of their two segments: short under 150 um, long 300
    um or more.
    before, one segment short or both: 0.665, 0.697, 0.674, 0.750 N; 1415, 1110, 825, 6200.
    before, both long: 0.095, 0.070, 0.080, 0.038 N; 456, 428, 395, 3249.
    before, both short and the other node at the side of its segment (along a path, over 5 hops
      from every tip): 0.024, 0.030, 0.024, 0.045 N; 21, 15, 3, 20.
31. Outside the rule's list: from a tip of a long segment, the nearest node of another segment 80
    to 300 um away and within 45 degrees of the tip's direction over 12 hops. The pairs stand in
    the order of the gap.
    before, a node of a long segment: 0.095, 0.081, 0.075, 0.053 N; 17, 25, 18, 440.
    before, a node of any segment: 0.119, 0.132, 0.141, 0.061 N; 80, 90, 56, 1137.
    before, a node of a long segment, the first by gap, as many as the rows of both short at the
      side: 0.024, 0.030, 0.024, 0.045 N; 10, 18, 8, 422.
    before, a node of any segment, the first by gap, as many as the rows of both short at the
      side: 0.024, 0.030, 0.024, 0.045 N; 9, 15, 7, 892.
32. Outside the rule's list: two tips of different segments 80 to 500 um apart, each within 30
    degrees of the other's direction over 12 hops; a tip keeps the nearest such tip (of its 200
    nearest tips). The pairs stand in the order of the gap.
    before: 0.437, 0.447, 0.461, 0.511 N; 178, 216, 102, 2165.
    before, the first by gap, as many as the family of an orphan tip and the nearest node ahead of
      it, above, holds: 0.194, 0.311, 0.391, 0.258 N; 144, 189, 99, 1831.
    before, the first 0.01 N by gap: 0.010, 0.010, 0.010, 0.010 N; 25, 6, 11, 243.
    before, the first 0.02 N by gap: 0.020, 0.020, 0.020, 0.020 N; 44, 25, 17, 443.
    before, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 75, 73, 43, 862.
    before, the first 0.1 N by gap: 0.100, 0.100, 0.099, 0.100 N; 117, 101, 71, 1269.
    before, the first 0.2 N by gap: 0.199, 0.199, 0.198, 0.200 N; 144, 154, 90, 1684.
33. Inside the rule's list: rows with a gap over 30 um by their corridor: the other segments with
    a node within 10 um of the straight line between the row's two nodes.
    before, three or more segments in the corridor: 0.000, 0.000, 0.000, 0.000 N; 0, 0, 0, 0.
    after, an empty corridor: 0.347, 0.425, 0.340, 0.557 N; 332, 328, 240, 3631.
    after, one segment or more in the corridor: 0.118, 0.095, 0.093, 0.078 N; 18, 14, 18, 186.
34. Outside the rule's list: for a tip its three nearest other segments over 80 um away (up to 200
    um), each pair with the corridor between its two nodes.
    before, for a tip the nearest of the three whose pair the list lacks and whose corridor is
      empty: 0.530, 0.653, 0.613, 0.760 N; 213, 189, 127, 1751.
    before, all three: 1.629, 1.664, 1.582, 1.865 N; 254, 241, 148, 2342.
35. Inside the rule's list: pairs that the present rule holds only as a tip's second nearest
    segment, when for every such tip the gap to them is at least k times the gap to the tip's
    nearest segment.
    before, k 2: 0.135, 0.104, 0.096, 0.093 N; 27, 20, 14, 181.
    before, k 3: 0.092, 0.065, 0.061, 0.053 N; 15, 7, 7, 96.
    before, k 4: 0.070, 0.047, 0.044, 0.038 N; 10, 2, 6, 62.
    before, k 6: 0.046, 0.029, 0.027, 0.023 N; 5, 0, 3, 41.
    before, k 10: 0.022, 0.013, 0.012, 0.013 N; 1, 0, 1, 13.
    before, a gap over 40 um in place of the ratio: 0.193, 0.193, 0.150, 0.238 N; 23, 51, 25, 520.
36. Outside the rule's list: for a tip with fewer than two other segments within 80 um, its
    nearest other segment 80 to 200 um away. The pairs stand in the order of the gap.
    before: 0.340, 0.439, 0.523, 0.392 N; 212, 165, 119, 1572.
    before, the first by gap, as many as the pairs of k 2 in the item before: 0.135, 0.104, 0.096,
      0.093 N; 105, 44, 31, 464.
    before, the first by gap, as many as the pairs of k 3 in the item before: 0.092, 0.065, 0.061,
      0.053 N; 70, 27, 17, 267.
    before, the first by gap, as many as the pairs of k 4 in the item before: 0.070, 0.047, 0.044,
      0.038 N; 58, 18, 14, 192.
    before, the first by gap, as many as the pairs of k 6 in the item before: 0.046, 0.029, 0.027,
      0.023 N; 39, 13, 8, 121.
    before, the first by gap, as many as the pairs of k 10 in the item before: 0.022, 0.013,
      0.012, 0.013 N; 17, 6, 5, 74.
    before, the first by gap, as many as the pairs of a gap over 40 um in the item before: 0.193,
      0.193, 0.150, 0.238 N; 132, 87, 49, 1042.
37. Outside the rule's list: a tip with at most m other segments within 80 um and its nearest
    other segment beyond 80 um, up to R um away.
    before, m 0, R 150: 0.087, 0.130, 0.151, 0.133 N; 146, 107, 81, 969.
    before, m 0, R 250: 0.118, 0.190, 0.242, 0.173 N; 173, 150, 97, 1159.
    before, m 1, R 150: 0.203, 0.261, 0.294, 0.263 N; 166, 122, 96, 1234.
    before, m 1, R 250: 0.262, 0.362, 0.454, 0.325 N; 196, 169, 116, 1454.
38. Outside the rule's list: tips matched one to one. A tip and each of its 8 nearest tips of
    other segments (of its 20 nearest tips within 300 um) make a possible pair, with the cost gap
    x (2 - cos a - cos b) / 2 + 5 um, the cosines between each tip's direction over 5 hops and the
    line to the other tip. The possible pairs are taken in the order of the cost, a pair only
    while neither of its tips is taken. Of the pairs taken, those with a gap over g um, in the
    order of the cost.
    before, g 50: 0.245, 0.334, 0.378, 0.303 N; 207, 241, 131, 2402.
    before, g 80: 0.215, 0.303, 0.356, 0.264 N; 205, 233, 129, 2255.
    before, g 50, taken in the order of the gap in place of the cost: 0.145, 0.205, 0.252, 0.177
      N; 181, 161, 97, 1178.
    after, g 50, the first 0.02 N by cost: 0.020, 0.020, 0.020, 0.020 N; 38, 42, 15, 595.
    before, g 50, the first 0.05 N by cost: 0.050, 0.050, 0.050, 0.050 N; 120, 109, 52, 1506.
    before, g 50, the first 0.1 N by cost: 0.100, 0.100, 0.100, 0.100 N; 179, 181, 85, 2133.
    before, g 50, the first 0.2 N by cost: 0.200, 0.200, 0.200, 0.200 N; 200, 219, 122, 2344.
    before, g 50, the same pairs, the first 0.05 N by gap: 0.050, 0.050, 0.050, 0.050 N; 35, 26,
      18, 290.
    before, g 50, the same pairs, the first 0.1 N by gap: 0.100, 0.100, 0.100, 0.100 N; 98, 75,
      54, 899.
    before, g 50, the same pairs, the first 0.2 N by gap: 0.200, 0.200, 0.200, 0.200 N; 178, 154,
      96, 1764.
39. Outside the rule's list: a tip's two nearest tips of other segments (of its 20 nearest tips
    within 300 um).
    before, of the two, those over 50 um away: 0.416, 0.518, 0.579, 0.508 N; 229, 207, 132, 1906.
    before, the two nearest among the tips over 50 um away: 0.690, 0.780, 0.825, 0.835 N; 245,
      224, 144, 2110.
40. Inside the rule's list: rows by their size, the number of nodes of the smaller of their two
    segments.
    before, 60 nodes or more: 0.129, 0.098, 0.112, 0.057 N; 594, 536, 503, 4139.
    before, the 0.2 N rows of smallest size: 0.200, 0.200, 0.200, 0.200 N; 316, 233, 245, 1004.
    before, the 0.2 N rows of largest size: 0.200, 0.200, 0.200, 0.200 N; 842, 904, 726, 7672.
41. Outside the rule's list: a tip's line is the principal direction of its fragment's nodes
    within 40 um of path of the tip, pointing out. Its hit is the other segment with a node within
    12 um of the first place on that line, every 5 um from 10 to 300 um ahead, that has such a
    node.
    before, hits 80 to 300 um ahead: 0.102, 0.120, 0.090, 0.157 N; 55, 63, 38, 742.
    before, hits under 80 um ahead: 0.022, 0.022, 0.020, 0.028 N; 4, 9, 7, 128.
    before, in place of the hit, for every tip the nearest of the tips of other segments 80 to 300
      um away: 0.482, 0.562, 0.592, 0.597 N; 207, 210, 119, 1738.
    before, the same from the tips with a hit 80 to 300 um ahead: 0.066, 0.083, 0.062, 0.113 N;
      51, 51, 27, 553.
    after, hits 80 to 300 um ahead, under 120 um from the tip to the node hit: 0.022, 0.029,
      0.023, 0.035 N; 33, 26, 14, 359.
    after, hits 80 to 300 um ahead, 120 um or more from the tip to the node hit: 0.080, 0.091,
      0.067, 0.122 N; 22, 38, 24, 384.
42. Outside the rule's list: of a tip's third to sixth nearest other segments within 80 um, those
    whose nearest node is within 8 um of one of their own tips, the two tips' directions over 10
    hops opposed (the cosine of one with the reverse of the other over 0.7).
    before: 0.074, 0.072, 0.062, 0.096 N; 4, 10, 2, 188.
43. Inside the rule's list: pairs of the present rule by the contact at their smallest gap: at an
    aligned tip (the other node within 8 um of a tip of its segment and the two tips' directions
    opposed, as in the item before), at another tip (within 8 um of a tip, the directions not
    opposed) or at the side (no tip of that segment within 8 um).
    before, an aligned tip: 0.186, 0.197, 0.220, 0.194 N; 999, 746, 701, 9547.
    before, another tip: 0.148, 0.166, 0.171, 0.201 N; 244, 186, 134, 1339.
    before, the side: 0.666, 0.637, 0.609, 0.605 N; 1443, 1325, 899, 3740.
    after, an aligned tip, gap over 40 um: 0.050, 0.068, 0.069, 0.075 N; 144, 143, 106, 1978.
    after, another tip, gap over 40 um: 0.070, 0.087, 0.073, 0.111 N; 42, 34, 18, 309.
    after, the side, gap over 40 um: 0.228, 0.236, 0.182, 0.289 N; 67, 66, 48, 358.
44. Outside the rule's list: planes of the tips. Along an axis the tips per um, over the nodes per
    um, rise and fall with a period (that of the tallest peak of the spectrum, between 50 and
    2,000 um); planes stand at that period where the tips are densest. An axis is used when that
    peak has at least 10 times the median power and twice the tallest peak of as many nodes drawn
    at random (all three axes on three brains, x and z on 754610). Two tips of different segments,
    each within 10 um of the same plane and on its two sides, up to 300 um apart (a tip's two
    nearest such tips).
    before, up to 80 um apart: 0.016, 0.030, 0.030, 0.057 N; 0, 3, 0, 42.
    before, over 80 um apart: 0.135, 0.320, 0.196, 0.628 N; 7, 18, 8, 388.
    before, the planes moved by half a period, up to 80 um apart: 0.015, 0.023, 0.026, 0.036 N; 1,
      1, 0, 9.
    before, the planes moved by half a period, over 80 um apart: 0.131, 0.256, 0.158, 0.492 N; 9,
      13, 6, 183.
