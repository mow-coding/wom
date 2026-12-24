# SPDX-License-Identifier: Apache-2.0
"""Evaluate the proposed equivalence on a fully observed three-person graph."""
import json
import sys


def evaluate(ab, ac, bc, report):
    # Only A and B can be endpoints. The only possible detour goes through C.
    paths = []
    if ab:
        paths.append("AB")
    if ac and bc:
        paths.append("ACB")
    shortest = min(paths, key=len, default="")
    score = int("C" in shortest)  # No path contributes zero.
    if report == "unknown":
        verdict = "undetermined"
    elif bool(score) == (report == "yes"):
        verdict = "agreement"
    else:
        verdict = "counterexample"
    return [ab, ac, bc, report, shortest or "unreachable", score, verdict]


if __name__ == "__main__":
    json.dump([evaluate(*case) for case in json.load(sys.stdin)], sys.stdout)
