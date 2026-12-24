# SPDX-License-Identifier: Apache-2.0
"""Optional check against NetworkX. The baseline check.py has no package dependency."""
from itertools import combinations, product
from math import isclose
import networkx as nx

from rules import bridge, constraint


def edges_for(vertices, labels):
    pairs = list(combinations(vertices, 2))
    for coding in product(labels, repeat=len(pairs)):
        yield [[u, v, w] for (u, v), w in zip(pairs, coding) if w]


def check_bridges():
    checked = 0
    for edges in edges_for(range(4), (0, 1, 2)):
        graph = nx.Graph()
        graph.add_nodes_from(range(4))
        graph.add_weighted_edges_from(edges)
        bridges = {frozenset(pair) for pair in nx.bridges(graph)}
        local = {frozenset(pair) for pair in nx.local_bridges(graph, with_span=False)}
        for i, j, _ in edges:
            result = bridge(edges, i, j)
            pair = frozenset((i, j))
            if result["bridge"] != (pair in bridges) or result["local"] != (pair in local):
                raise ValueError(f"F02: {edges} at {i}, {j}")
            checked += 1
    return checked


def check_constraint():
    star = [[0, j, 1] for j in range(1, 6)]
    checked = 0
    for extra in edges_for(range(1, 6), (0, 1)):
        graph = nx.Graph()
        graph.add_weighted_edges_from(star + extra)
        package = nx.constraint(graph, nodes=[0], weight="weight")[0]
        if not isclose(constraint(star + extra, 0), package, abs_tol=1e-12, rel_tol=0):
            raise ValueError(f"F08: {extra}")
        checked += 1
    return checked


if __name__ == "__main__":
    print(f"NetworkX {nx.__version__}: {check_bridges()} F02 edges, {check_constraint()} F08 graphs")
