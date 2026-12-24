# SPDX-License-Identifier: Apache-2.0
"""Check each implementation against the same hand-specified contrasts."""
import json
from math import isclose
from pathlib import Path
import subprocess

from rules import RULES

HERE = Path(__file__).resolve().parent


def match(actual, expected):
    if type(expected) is float:
        return type(actual) in (int, float) and isclose(actual, expected, abs_tol=1e-12, rel_tol=0)
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(match(a, b) for a, b in zip(actual, expected))
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(match(actual[k], v) for k, v in expected.items())
    return actual == expected


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf8"))
    labels = {(key, label) for key, label, _, _ in cases}
    if len(labels) != len(cases) or {k for k, _ in labels} != set(RULES):
        raise ValueError("duplicate case or missing rule")
    inputs = [(key, args) for key, _, args, _ in cases]
    js = json.loads(subprocess.check_output(
        ["node", str(HERE / "rules.mjs")], input=json.dumps(inputs), text=True, timeout=60))
    if len(js) != len(cases):
        raise ValueError("missing JavaScript output")
    for (key, label, args, expected), result in zip(cases, js):
        try:
            py = RULES[key](*args)
        except ValueError:
            py = "invalid"
        for language, actual in (("Python", py), ("JavaScript", result)):
            if not match(actual, expected):
                raise ValueError((key, label, language, actual, expected))
    print(f"{len(RULES)} works, {len(cases)} cases in Python and JavaScript.")


if __name__ == "__main__":
    main()
