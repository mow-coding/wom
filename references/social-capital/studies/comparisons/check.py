# SPDX-License-Identifier: Apache-2.0
"""Compare four conditional arguments on invented data, including undefined inputs."""
from fractions import Fraction
from itertools import permutations
import json
from math import isclose, isfinite
from pathlib import Path
import subprocess
from statistics import mean


def union_sizes(a, b):
    # Unknown overlap, no restriction on the size of the population.
    return [a + b - shared for shared in range(min(a, b), -1, -1)]


def histories():
    # Two single changes strictly between waves, without simultaneous events.
    paths = []
    for first, second in permutations([0, 1]):
        state = [0, 0]
        path = [state.copy()]
        for event in (first, second):
            state[event] = 1
            path.append(state.copy())
        paths.append(path)
    return paths


def concentration(incomes):
    """Q for two or more income units. All-zero income has no reference total."""
    if len(incomes) < 2 or any(type(x) not in (int, float) or not isfinite(x) or x < 0
                               for x in incomes):
        raise ValueError("Need at least two finite nonnegative incomes")
    if not any(incomes):
        return None
    values = list(map(Fraction, incomes))
    # A zero earner contributes zero. Omitting a 0/0 pair gives the same
    # mean when any income is positive. See the single-earner case in R29.
    shares = [mean(x / (x + y) for j, y in enumerate(values) if i != j and x + y)
              for i, x in enumerate(values)]
    return float(mean((s - Fraction(1, 2)) ** 2 for s in shares))


def losses(errors):
    return [sum(map(abs, errors)), sum(e * e for e in errors)]


def compare(expected, result):
    if isinstance(expected, list):
        if type(result) is not list or len(expected) != len(result):
            raise ValueError("different arrays")
        for x, y in zip(expected, result):
            compare(x, y)
    elif expected is None:
        if result is not None:
            raise ValueError("undefined value became a number")
    elif type(result) not in (int, float) or not isclose(expected, result, rel_tol=0, abs_tol=1e-12):
        raise ValueError((expected, result))


def main():
    for row in ([0], [-1, 2], [False, 1], [1, float("nan")], [0, float("inf")]):
        try:
            concentration(row)
        except ValueError:
            continue
        raise AssertionError(f"R29 accepted invalid incomes {row!r}")
    py = {
        "F04": [union_sizes(399, 399), union_sizes(0, 2)],
        "R28": histories(),
        "R29": [concentration(row) for row in
                ([10, 20, 40], [20, 40, 80], [0, 0, 10], [0, 0, 0, 10],
                 [0, 0, 0], [0, 0, 10, 20], [1, 1], [0, 1])],
        "R30": [losses(row) for row in ([1, -1, 1], [0, 0, 2.5])],
    }
    expected = {
        "F04": [list(range(399, 799)), [2]],
        "R28": [[[0, 0], [1, 0], [1, 1]], [[0, 0], [0, 1], [1, 1]]],
        "R29": [49 / 1350, 49 / 1350, 0.25, 0.25, None, 59 / 324, 0, 0.25],
        "R30": [[3, 3], [2.5, 6.25]],
    }
    js = json.loads(subprocess.check_output(
        ["node", str(Path(__file__).with_name("claims.mjs"))], timeout=15))
    if js.keys() != py.keys():
        raise ValueError("unexpected study identifiers")
    for key in py:
        compare(expected[key], py[key])
        compare(expected[key], js[key])
        print(key, "OK", [min(py[key][0]), max(py[key][0])] if key == "F04" else py[key])


if __name__ == "__main__":
    main()
