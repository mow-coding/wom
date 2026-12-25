# SPDX-License-Identifier: Apache-2.0
"""Run the example pairs and perturbations. No packages or external data required."""
from collections import Counter
from itertools import product
from math import isclose
from pathlib import Path
import json
import subprocess

from rules import RULES

HERE = Path(__file__).resolve().parent


def match(x, y):
    if isinstance(x, dict):
        return isinstance(y, dict) and x.keys() == y.keys() and all(match(x[k], y[k]) for k in x)
    if isinstance(x, list):
        return isinstance(y, list) and len(x) == len(y) and all(match(a, b) for a, b in zip(x, y))
    if type(x) in (float, int):
        return type(y) in (float, int) and isclose(x, y, rel_tol=0, abs_tol=1e-12)
    return type(x) is type(y) and x == y


def run(cases):
    payload = json.dumps([[key, args] for key, _, args, _ in cases])
    result = subprocess.check_output(["node", str(HERE / "rules.mjs")],
                                     input=payload, text=True, timeout=60)
    answers = json.loads(result)
    if len(answers) != len(cases):
        raise ValueError("Missing or extra results")
    outputs = {}
    for (key, name, args, expected), js in zip(cases, answers):
        if (key, name) in outputs:
            raise ValueError(f"Repeated case: {key} {name}")
        try:
            py = RULES[key](*args)
        except ValueError:
            py = "invalid"
        if not (match(expected, py) and match(expected, js) and match(py, js)):
            raise ValueError((key, name, args, expected, py, js))
        outputs[key, name] = py
    return outputs


def perturbations():
    # R05. Test every complete single-tie profile against an explicit truth table.
    strong_profiles = {(1, 1, 0), (1, 1, 1), (0, 1, 1), (1, 0, 1)}
    for i, (a, b, contexts, gives) in enumerate(product((0, 1), (0, 1), range(10), (0, 1))):
        strong = int((a, b, int(contexts >= 3)) in strong_profiles)
        yield ("R05", i, [[[a, b, contexts, gives]]],
               dict(strong=strong, providers=gives, joint=min(strong, gives),
                    helpGivenStrong=gives if strong else None, strongGivenHelp=strong if gives else None))

    # F12. Keep within-route means fixed while changing the mix of helpers.
    for high in range(1, 10):
        rows = [["formal", 50]] + [["low", 30]] * (10 - high) + [["high", 60]] * high
        yield "F12", high, [rows], dict(between=3 * high - 20, within=30)

    # F10. Receipt without a listed lender reveals a gap in the list, not a means to lend.
    for means, received in product((0, 1), (0, 1)):
        yield ("F10", (means, received), [[["A", 1, means]], received],
               dict(willing=1, feasible=bool(means), received=bool(received),
                    unlisted=(means, received) == (0, 1)))

    # R22. The same group with high trait level for A and low levels for B and C.
    # Reversing the arrows exchanges the two degree contrasts. The perceived
    # graph is held fixed, so changes in its overlap have a separate meaning.
    graph = [["B", "A"], ["C", "A"]]
    for reverse in (False, True):
        nominations = [edge[::-1] if reverse else edge for edge in graph]
        for ego, degree in zip("ABC", [(0, 2), (1, 0), (1, 0)]):
            out, inc = degree[::-1] if reverse else degree
            yield ("R22", (reverse, ego), [ego, nominations, graph],
                   dict(outgoing=out, incoming=inc, added=2 if reverse else 0, omitted=2 if reverse else 0))


def pattern_of_exits(worldview_matches, result):
    """Test the directional hypothesis only with observed friend-level exits.

    'Match' is a scenario input, never inferred from a response category.
    Friend IDs are synthetic and were not available in the source's aggregate outcome.
    """
    lost = [result[key]["exits"] for key in worldview_matches]
    aligned = [n for n, ok in zip(lost, worldview_matches.values()) if ok]
    other = [n for n, ok in zip(lost, worldview_matches.values()) if not ok]
    return sum(other) / len(other) - sum(aligned) / len(aligned)


def main():
    fixtures = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if (Counter(row[0] for row in fixtures) != {k: 4 for k in RULES}
            or Counter(row[0] for row in fixtures if row[3] == "invalid") != {k: 1 for k in RULES}):
        raise ValueError("Each paper needs three scenarios and a rejection")
    examples = run(fixtures)
    # The ego's report alone cannot distinguish these synthetic histories.
    if {tuple(examples["R13", k]["reports"]) for k in ("replacement", "behavior", "reporting")} != {(1, 0)}:
        raise ValueError("The matched histories no longer have the same reports")
    # Both youths report 1 -> 0. Their latent histories support either sign of
    # the difference in roster exits by compatibility under our one-friend design.
    selection = ("R13", "replacement")
    behavior = ("R13", "behavior")
    if (pattern_of_exits({selection: False, behavior: True}, examples) != 1
            or pattern_of_exits({selection: True, behavior: False}, examples) != -1):
        raise ValueError("Lost the compatibility contrast")
    checks = run(list(perturbations()))
    for reverse in (False, True):
        a, b, c = [checks["R22", (reverse, ego)] for ego in "ABC"]
        contrast = [a[k] - (b[k] + c[k]) / 2 for k in ("outgoing", "incoming")]
        if contrast != ([2, -1] if reverse else [-1, 2]):
            raise ValueError("Incorrect trait group contrast")
    print(f"{len(RULES)} works, {len(examples)} scenarios including 10 rejected inputs, "
          f"{len(checks)} additional checks in Python and JavaScript")


if __name__ == "__main__":
    main()
