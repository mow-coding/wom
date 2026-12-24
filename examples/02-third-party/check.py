# SPDX-License-Identifier: Apache-2.0
"""Compare a proposed equivalence with every synthetic triad and report.

AB, AC, BC indicate mutual acquaintance during the 30 days before a dispute.
The separate report concerns C's attempt to mediate that A-B dispute.
These combinations are logical possibilities, not sampled observations.
"""
import json
import sqlite3
import subprocess
import sys
from collections import Counter
from contextlib import closing
from itertools import product
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
CASES = list(product((0, 1), (0, 1), (0, 1), ("no", "unknown", "yes")))


def reference(ab, ac, bc, report):
    graph = nx.Graph()
    graph.add_nodes_from("ABC")
    for pair, present in zip(("AB", "AC", "BC"), (ab, ac, bc)):
        if present:
            graph.add_edge(*pair)
    try:
        path = "".join(nx.shortest_path(graph, "A", "B"))
    except nx.NetworkXNoPath:
        path = "unreachable"
    score = nx.betweenness_centrality(
        graph, normalized=False, weight=None, endpoints=False
    )["C"]
    prediction = "yes" if score > 0 else "no"
    if report == "unknown":
        verdict = "undetermined"
    else:
        verdict = "agreement" if prediction == report else "counterexample"
    return [ab, ac, bc, report, path, score, verdict]


def run_script(command):
    result = subprocess.run(command, cwd=HERE, input=json.dumps(CASES),
                            text=True, stdout=subprocess.PIPE, check=True)
    return json.loads(result.stdout)


def run_sql():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE cases(ab INTEGER, ac INTEGER, bc INTEGER, report TEXT)")
        db.executemany("INSERT INTO cases VALUES (?, ?, ?, ?)", CASES)
        return [list(row) for row in db.execute((HERE / "triad.sql").read_text("utf-8"))]


def check_information_limit(rows):
    """Keep only known reports where C knows both parties. No isolates."""
    known = [r for r in rows if r[1] and r[2] and r[3] != "unknown"]
    if len(known) != 4:
        raise SystemExit("Expected two report states for each of two graphs")
    # A deterministic binary classifier maps the open and closed networks
    # to two bits. All four possible mappings include at least one mistake.
    for predictions in product(("no", "yes"), repeat=2):
        hits = sum(predictions[r[0]] == r[3] for r in known)
        if hits != 2:
            raise SystemExit("Unexpected result for graph-only classifier")
    print("C knows both parties: each of 4 deterministic rules fails on 2 of 4 cases")


def check_distances():
    # Optional sensitivity analysis. Positive lengths are hypothetical traversal
    # costs, not relationship strengths. Keep the report fixed in each case.
    print("Sensitivity: distances AC = BC = 1")
    for ab, report in ((1, "yes"), (1, "no"), (0, "no")):
        graph = nx.Graph()
        graph.add_weighted_edges_from([("A", "C", 1), ("B", "C", 1)])
        # AB costs 1, 2 or 3 against a detour of 2. At equality, C is on
        # one of two shortest paths. An absent AB leaves only the detour.
        scenarios = [(1, 0), (2, 0.5), (3, 1)] if ab else [(None, 1)]
        for distance, expected in scenarios:
            if ab:
                graph.add_edge("A", "B", weight=distance)
            score = nx.betweenness_centrality(
                graph, normalized=False, weight="weight", endpoints=False
            )["C"]
            if score != expected:
                raise SystemExit(f"AB cost {distance}: got {score}, expected {expected}")
            print(f"AB cost={distance if ab else 'absent'} report={report} score={score}")


def main():
    expected = [reference(*case) for case in CASES]
    print("NetworkX", nx.__version__)
    for name, rows in [
        ("Python", run_script([sys.executable, "triad.py"])),
        ("JavaScript", run_script(["node", "triad.mjs"])),
        ("SQLite", run_sql()),
    ]:
        if len(rows) != 24:
            raise SystemExit(f"{name} returned {len(rows)} rows, expected 24")
        for actual, target in zip(rows, expected):
            if actual != target:
                raise SystemExit(f"{name}: got {actual}, expected {target}")
        print(f"{name}: all 24 cases match")
    print("AB", "AC", "BC", "report", "path", "score", "verdict", sep="\t")
    for row in expected:
        print(*row, sep="\t")
    totals = Counter(row[-1] for row in expected)
    if totals != Counter(agreement=8, counterexample=8, undetermined=8):
        raise SystemExit(f"Unexpected verdicts: {totals}")
    print(dict(totals))
    check_information_limit(expected)
    check_distances()


if __name__ == "__main__":
    main()
