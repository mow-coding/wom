# SPDX-License-Identifier: Apache-2.0
"""Optional check of the four-member example with NetworkX. No downloads."""
import csv
import itertools
from pathlib import Path

import networkx as nx

with Path(__file__).with_name("responses.tsv").open(encoding="utf-8", newline="") as source:
    responses = list(csv.DictReader(source, delimiter="\t"))

# Draw an arrow from the respondent to the person named.
members = sorted({r["member"] for r in responses})
observed = nx.DiGraph()
observed.add_nodes_from(members)
observed.add_edges_from((r["member"], r["adviser"]) for r in responses
                        if r["adviser"] not in {"NONE", "UNKNOWN"})
missing = [r["member"] for r in responses if r["adviser"] == "UNKNOWN"]
if members != list("ABCD") or missing != ["C"]:
    raise ValueError("This comparison expects the original four members and C missing.")

# C's row in the observed graph is empty. Its zeros do not mean C answered.
print("NetworkX", nx.__version__)
print("    A B C D")
for person in members:
    cells = ["-" if person == other else "?" if person in missing
             else str(int(observed.has_edge(person, other))) for other in members]
    print(person, " ", *cells)

# Enumerate possible answers without assigning probabilities.
counts = {p: [] for p in members}
for choices in itertools.product([False, True], repeat=3):
    graph = observed.copy()
    graph.add_edges_from(("C", p) for p, chosen in zip("ABD", choices) if chosen)
    for person, degree in graph.in_degree():
        counts[person].append(degree)

ranges = {p: (min(values), max(values)) for p, values in counts.items()}
if ranges != {"A": (0, 1), "B": (2, 3), "C": (1, 1), "D": (0, 1)}:
    raise ValueError(ranges)
print("Incoming ranges over 8 possible answers:", ranges)
