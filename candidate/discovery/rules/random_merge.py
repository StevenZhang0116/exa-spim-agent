"""Chance, for merge: nodes of the graph in random order. The evaluator keeps as many as the declared
rule produces, so this is what the same number of candidates reaches without looking at anything."""
import numpy as np


def propose(graph):
    nodes = np.flatnonzero(graph.segment > 0)
    return np.random.default_rng(0).permutation(nodes)
