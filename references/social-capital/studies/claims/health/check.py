# SPDX-License-Identifier: Apache-2.0
"""Each implementation must match the same hand-calculated cases."""
from collections import Counter
import json
from math import isclose
from pathlib import Path
import subprocess

from rules import RULES


ROOT = Path(__file__).resolve().parent


def python_result(key, args):
    try:
        return RULES[key](*args)
    except ValueError:
        return "invalid"


def compare(label, expected, actual):
    if isinstance(expected, list):
        if not isinstance(actual, list) or len(expected) != len(actual):
            raise ValueError((label, expected, actual))
        for a, b in zip(expected, actual):
            compare(label, a, b)
        return
    if type(expected) in (int, float):
        if type(actual) in (int, float) and isclose(expected, actual, abs_tol=1e-12, rel_tol=0):
            return
    elif actual == expected:
        return
    raise ValueError((label, expected, actual))


def check():
    examples = json.loads((ROOT / "cases.json").read_text(encoding="utf8"))
    if Counter(k for k, *_ in examples) != Counter({k: 5 for k in RULES}):
        raise ValueError("Expected five examples per work")
    if len(set((k, label) for k, label, *_ in examples)) != len(examples):
        raise ValueError("Duplicate example")
    # Enumerate small joint tables to check both nonmember bounds.
    for total in range(1, 10):
        for members in range(total+1):
            for healthy in range(total+1):
                fractions = [h / (total-members) for h in range(total-members+1)
                             if total > members and 0 <= healthy-h <= members]
                bounds = [min(fractions), max(fractions)] if fractions else [None, None]
                examples.append(["C09", "enumerated", [total, members, healthy], bounds])
    result = subprocess.check_output(["node", str(ROOT / "rules.mjs")],
                                     input=json.dumps([[k, a] for k, _, a, _ in examples]),
                                     timeout=30, text=True)
    values = json.loads(result)
    if len(examples) != len(values):
        raise ValueError("Missing responses")
    for (key, label, args, target), js in zip(examples, values):
        compare((key, label, args, "Python"), target, python_result(key, args))
        compare((key, label, args, "JavaScript"), target, js)
    print(f"{len(RULES)} works, 35 shared cases and {len(examples)-35} margin checks per language")


if __name__ == "__main__":
    check()
