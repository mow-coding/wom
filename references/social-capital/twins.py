# SPDX-License-Identifier: Apache-2.0
"""Two fictional attendance rules. Run this file to check both languages."""
import json
from pathlib import Path
from statistics import mean
import subprocess
import sys


def world(second_day):
    # Each invitation state has probability 1/2. Fixing A leaves U unchanged.
    invitations = (0, 1)

    def attendance(u, fixed_a=None):
        a = u if fixed_a is None else fixed_a
        return [a, second_day(u, a)]

    observed = [attendance(u) for u in invitations]
    pairs = [(attendance(u, 0)[1], attendance(u, 1)[1]) for u in invitations]
    return {
        "observed_AB": observed,
        "B_rate_if_A_0": mean(absent for absent, present in pairs),
        "B_rate_if_A_1": mean(present for absent, present in pairs),
        "difference": mean(present - absent for absent, present in pairs),
    }


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python twins.py")
    result = {
        "common_cause": world(lambda u, a: u),
        "influence": world(lambda u, a: a),
    }
    expected = {
        "common_cause": {"observed_AB": [[0, 0], [1, 1]], "B_rate_if_A_0": 0.5,
                         "B_rate_if_A_1": 0.5, "difference": 0},
        "influence": {"observed_AB": [[0, 0], [1, 1]], "B_rate_if_A_0": 0,
                      "B_rate_if_A_1": 1, "difference": 1},
    }
    if result != expected:
        raise SystemExit(f"Unexpected Python result: {result!r}")

    script = Path(__file__).resolve().with_name("twins.mjs")
    try:
        other = subprocess.run(["node", str(script)], stdout=subprocess.PIPE,
                               check=True, timeout=15)
        node_result = json.loads(other.stdout)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Node.js check failed: {error}") from error
    if node_result != result:
        raise SystemExit(f"Python and JavaScript differ: {node_result!r}")
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
