# SPDX-License-Identifier: Apache-2.0
"""Check declared answers, the conditional bridge claim and a constraint ambiguity."""
from collections import Counter
from itertools import combinations, product
from math import isclose
from pathlib import Path
import json
import sqlite3
import subprocess

from rules import RULES

HERE = Path(__file__).resolve().parent


def python_result(key, args):
    try:
        return RULES[key](*args)
    except ValueError:
        return "invalid"


def javascript_results(inputs):
    output = subprocess.check_output(
        ["node", str(HERE / "rules.mjs")], input=json.dumps(inputs), text=True, timeout=60
    )
    values = json.loads(output)
    if len(values) != len(inputs):
        raise ValueError("wrong output length")
    return values


def compare(label, expected, actual):
    if isinstance(expected, dict) and isinstance(actual, dict) and expected.keys() == actual.keys():
        for key, value in expected.items():
            compare(f"{label}.{key}", value, actual[key])
        return
    if isinstance(expected, list) and isinstance(actual, list) and len(expected) == len(actual):
        for i, value in enumerate(expected):
            compare(f"{label}[{i}]", value, actual[i])
        return
    if type(expected) in (int, float) and type(actual) in (int, float):
        if isclose(expected, actual, rel_tol=0, abs_tol=1e-12):
            return
    elif type(expected) is type(actual) and expected == actual:
        return
    raise ValueError(f"{label}: expected {expected}, got {actual}")


def sql_shares(db, sql, args):
    # The caller validates the count domain before binding SQLite integers.
    params = dict(zip(["same", "other", "tied_same", "tied_other"], map(int, args)))
    return dict(db.execute(sql, params).fetchone())


def fixtures():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    labels = [(key, name) for key, name, _, _ in cases]
    if set(key for key, _ in labels) != set(RULES) or len(labels) != len(set(labels)):
        raise ValueError("rule missing or duplicate case")
    js = javascript_results([(key, args) for key, _, args, _ in cases])
    sql = (HERE / "homophily.sql").read_text(encoding="utf-8")
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    sql_cases = 0
    try:
        for (key, name, args, expected), value in zip(cases, js):
            label = f"{key}/{name}"
            compare(label + "/Python", expected, python_result(key, args))
            compare(label + "/JavaScript", expected, value)
            if key == "R08" and expected != "invalid":
                compare(label + "/SQLite", expected, sql_shares(db, sql, args))
                sql_cases += 1
    finally:
        db.close()
    print(f"{len(cases)} fixtures in Python and JavaScript, {sql_cases} valid R08 cases in SQLite")


def gap_precision():
    # q*q - (q+1)*(q-1) == 1. Swapping the groups reverses the sign.
    # Absolute tolerance alone would allow all these answers to collapse to zero.
    cases = []
    for q in (10**8, 2**52 - 1):
        expected = 100 / (4 * q * q - 1)
        cases.extend([([q+1, q, q, q-1], expected), ([q, q+1, q-1, q], -expected)])
    cases.append(([2.0, 6, 1, 1], 25))
    for bad in ([2.5, 6, 1, 1], [True, 6, 1, 1], [-1, 6, 1, 1], [2**53-1, 1, 0, 0]):
        cases.append((bad, "invalid"))
    js = javascript_results([("R08", args) for args, _ in cases])
    sql = (HERE / "homophily.sql").read_text(encoding="utf-8")
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    try:
        for (args, expected), value in zip(cases, js):
            results = [python_result("R08", args), value]
            if expected == "invalid":
                compare("R08 invalid counts", [expected, expected], results)
                continue
            results.append(sql_shares(db, sql, args))
            for result in results:
                if not isclose(result["gapPP"], expected, rel_tol=1e-15, abs_tol=0):
                    raise ValueError(f"R08: lost difference for {args}: {result}")
    finally:
        db.close()
    print("R08: 4 signed near-zero gaps and 5 count-domain checks")


def four_people():
    # No pair has an alternative simple path longer than three hops on four vertices.
    pairs = list(combinations(range(4), 2))
    inputs = []
    for coding in product(range(3), repeat=len(pairs)):
        edges = [[a, b, w] for (a, b), w in zip(pairs, coding) if w]
        inputs.extend(("F02", [edges, a, b]) for a, b in pairs)
    tested = 0
    for (key, args), js in zip(inputs, javascript_results(inputs)):
        result = python_result(key, args)
        compare(str(args), result, js)
        edges, a, b = args
        ties = {(x, y): w for i, j, w in edges for x, y in ((i, j), (j, i))}
        u, v = set(range(4)) - {a, b}
        common = any((a, x) in ties and (x, b) in ties for x in (u, v))
        detour = any((a, x) in ties and (x, y) in ties and (y, b) in ties
                     for x, y in ((u, v), (v, u)))
        if (a, b) in ties:
            compare("distance", 2 if common else 3 if detour else "infinite", result["span"])
        if result["strength"] == 2 and result["otherStrong"] and not result["openStrong"]:
            tested += 1
            compare("strong closure", False, result["local"])
    if not tested:
        raise ValueError("the conditional claim was never exercised")
    print(f"F02: {len(inputs)} pair checks across 729 graphs, {tested} meet the antecedent")



def overlap_contrast():
    # F02 p. 1362: conditional means are our operationalization of the tendency.
    # Fixed roster and topology. Exchange only the strengths of 23 and 24.
    fixed = [[0, 4, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [3, 4, 2]]
    for strong23, expected in [(True, [1/3, 2/3, 5/6]), (False, [1/3, 11/15, 2/3])]:
        edges = fixed + [[2, 3, 2 if strong23 else 1], [2, 4, 1 if strong23 else 2]]
        inputs = [("F02", [edges, u, v]) for u, v in combinations(range(5), 2)]
        by_strength = [[], [], []]
        for (rule, args), js in zip(inputs, javascript_results(inputs)):
            py = python_result(rule, args)
            compare("overlap", py, js)
            compare("no forbidden triads", 0, py["openStrong"])
            if py["strength"] == 2:
                compare("other strong tie", True, py["otherStrong"])
                compare("strong tie is not a local bridge", False, py["local"])
            by_strength[py["strength"]].append(py["overlap"])
        compare("same tie counts", [3, 5, 2], list(map(len, by_strength)))
        means = [sum(group) / len(group) for group in by_strength]
        compare("average dyadic overlap", expected, means)
        compare("strict order", strong23, means[0] < means[1] < means[2])
    print("F02: same topology and closure, opposite order of mean overlap for weak and strong ties")


def five_contacts():
    star = [[0, j, 1] for j in range(1, 6)]
    possible = list(combinations(range(1, 6), 2))
    inputs = []
    for bits in product((0, 1), repeat=len(possible)):
        links = [[i, j, 1] for (i, j), include in zip(possible, bits) if include]
        inputs.append(("F08", [star + links, 0]))
    matches = Counter()
    for (key, args), js in zip(inputs, javascript_results(inputs)):
        py = python_result(key, args)
        compare(str(args), py, js)
        # Match scores displayed to one decimal, with a half-open rounding interval.
        if 53.55 <= 100 * py < 53.65:
            matches["display"] += 1
        if isclose(py, 1931 / 3600, abs_tol=1e-12, rel_tol=0):
            matches["exact"] += 1
    compare("graphs displaying 53.6", 60, matches["display"])
    print(f"F08: {len(inputs)} labelled graphs, {matches['display']} display 53.6, "
          f"{matches['exact']} match 1931/3600 within tolerance")


if __name__ == "__main__":
    fixtures()
    gap_precision()
    four_people()
    overlap_contrast()
    five_contacts()
