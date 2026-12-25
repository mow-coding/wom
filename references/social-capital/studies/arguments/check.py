# SPDX-License-Identifier: Apache-2.0
"""Compare hand-written expectations with Python and JavaScript. No packages required."""
import ast
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from importlib import import_module
import json
from math import isclose
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
MODULES = ("classics", "ties", "fields", "health")


def match(x, y):
    if isinstance(x, dict):
        return isinstance(y, dict) and x.keys() == y.keys() and all(match(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)):
        return isinstance(y, (list, tuple)) and len(x) == len(y) and all(map(match, x, y))
    if type(x) in (int, float):
        return type(y) in (int, float) and isclose(x, y, rel_tol=1e-11, abs_tol=1e-9)
    return type(x) is type(y) and x == y


def python(module, calls):
    rules, answers = import_module(module).RULES, []
    for key, args in calls:
        try:
            answers.append(rules[key](*args))
        except ValueError:
            answers.append("invalid")
    return answers


def javascript(module, calls):
    done = subprocess.run(["node", str(HERE / f"{module}.mjs")], input=json.dumps(calls),
                          capture_output=True, text=True, encoding="utf8", timeout=60)
    if done.returncode:
        raise ValueError(done.stderr[-600:])
    answers = json.loads(done.stdout)
    if len(answers) != len(calls):
        raise ValueError(f"{module}: missing or extra results")
    return answers


def both(module, calls):
    """Results that the two languages agree on."""
    py, js = python(module, calls), javascript(module, calls)
    for call, a, b in zip(calls, py, js):
        if not match(a, b):
            raise ValueError(f"{module}: languages differ on {call}: {a} / {b}")
    return py


def cases(module):
    return json.loads((HERE / f"{module}.json").read_text(encoding="utf8"))


def fixtures(module):
    rows = cases(module)
    names = [(key, name) for key, name, _, _ in rows]
    if len(set(names)) != len(names):
        raise ValueError(f"{module}: repeated case")
    if {key for key, _ in names} != set(import_module(module).RULES):
        raise ValueError(f"{module}: rules and cases differ")
    for (key, name, _, expected), got in zip(rows, both(module, [[r[0], r[2]] for r in rows])):
        if not match(expected, got):
            raise ValueError(f"{key} / {name}: expected {expected}, got {got}")
    return len(rows)


# How many arguments each work contributes to items.tsv.
ITEMS = dict(F02=5, F20=4, F06=5, R05=4, F08=4, F10=4, F11=4, F17=4, F12=2, R08=4, R13=4, R07=4, R22=4, R03=5,
             F15=4, C01=4, C02=5, C04=5, C05=5, C06=5, C07=3, C09=2, C23=6, C10=6, C12=5, C16=4, C15=5, C11=4)
# Rules that support an argument without being its main form.
SUPPORT = {"F10.loan", "F11.access", "R13.reverse", "F15.depend", "C02.chances", "C16.fixed"}
# Rules and tests outside this folder that the kept items rely on.
OLDER = {"core": ("F02 F02.reach F08 F08.peers F20 R08", "fixtures gap_precision four_people overlap_contrast five_contacts"),
         "claims/theory": ("F06 R05 F10 F11 F12 F17 R13 R07 R22 R03", "main"),
         "claims/networks": ("F15 C01 C02 C04 C05 C06 C07", ""),
         "claims/health": ("C09 C23 C10 C12 C16 C15 C11", "check")}


def called(path):
    """Names of functions called when a script is run directly."""
    tree = ast.parse(path.read_text(encoding="utf8"))
    main = [n for n in tree.body if isinstance(n, ast.If)]
    return {c.func.id for n in main for c in ast.walk(n) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}


def items():
    """Each argument leads to a rule and to cases that exist. Nothing required has gone."""
    known = {}
    for module in MODULES:
        for key, name, *_ in cases(module):
            known.setdefault(key, set()).add(name)
    own = set(known)
    for folder, (rules, tests) in OLDER.items():
        found = {}
        for key, name, *_ in json.loads((HERE.parent / folder / "cases.json").read_text(encoding="utf8")):
            found.setdefault(key, set()).add(name)
        if set(found) != set(rules.split()) or not set(tests.split()) <= called(HERE.parent / folder / "check.py"):
            raise ValueError(f"{folder}: a rule or a test is missing")
        known.update(found)
    with (HERE / "items.tsv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if Counter(r["work"] for r in rows) != ITEMS or len({(r["work"], r["item"]) for r in rows}) != len(rows):
        raise ValueError("items.tsv: an argument is missing or repeated")
    for r in rows:
        where = f"items.tsv {r['work']} {r['item']}"
        if (None in r or not all(r.values()) or r["status"] not in ("new", "kept", "explained", "held", "rejected")
                or r["standing"] not in ("definition", "assumption", "finding", "interpretation", "operational")):
            raise ValueError(f"{where}: incomplete")
        if r["status"] in ("new", "kept") and (r["rule"] == "-" or r["case"] == "-"):
            raise ValueError(f"{where}: no rule or case")
        if r["rule"] != "-" and (not r["rule"].startswith(r["work"]) or (r["rule"] in own) == (r["status"] == "kept")
                                 or not {r["case"], r["contrast"]} - {"-"} <= known.get(r["rule"], set())):
            raise ValueError(f"{where}: unknown rule or case")
    unused = own - {r["rule"] for r in rows}
    if unused != SUPPORT:
        raise ValueError(f"Rules without an argument: {sorted(unused ^ SUPPORT)}")
    return Counter(r["status"] for r in rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    chosen = sys.argv[1:] or MODULES
    with ThreadPoolExecutor(4) as pool:
        for module, n in zip(chosen, pool.map(fixtures, chosen)):
            print(f"{module}: {n} cases agree with the hand-written results")
    if chosen is MODULES:
        print("Arguments:", ", ".join(f"{n} {status}" for status, n in items().items()))
        works, numbers = import_module("properties").run()
        print(f"{works} works keep what their arguments require. {numbers} uses of printed numbers agree")
