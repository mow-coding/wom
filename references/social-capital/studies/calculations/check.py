# SPDX-License-Identifier: Apache-2.0
"""Run all four suites with Python and Node.js. No network or packages required."""
from fractions import Fraction
import csv
import json
from math import isclose, isfinite
from pathlib import Path
from runpy import run_path
import subprocess


ROOT = Path(__file__).resolve().parent
GROUPS = {
    "foundations": "F06 F02 F08 F20 F17 F10 F11".split(),
    "relations": "F12 R05 R07 R08 R13 R22 R03".split(),
    "applications": "F15 C01 C02 C04 C05 C06 C07".split(),
    "health": "C09 C23 C10 C12 C16 C15 C11".split(),
}


def compare(a, b, path):
    """Compare keys, ordering, scalar types and values. JSON object keys are strings."""
    if isinstance(a, dict):
        if not isinstance(b, dict) or {str(k) for k in a} != set(b) or len(a) != len(b):
            raise ValueError(f"{path}: different keys")
        return sum(compare(v, b[str(k)], f"{path}.{k}") for k, v in a.items())
    if isinstance(a, (tuple, list)):
        if not isinstance(b, list) or len(a) != len(b):
            raise ValueError(f"{path}: different list lengths or types")
        return sum(compare(x, y, f"{path}[{i}]") for i, (x, y) in enumerate(zip(a, b)))
    if isinstance(a, (float, Fraction)):
        ok = type(b) in (int, float) and isfinite(b) and isclose(a, b, rel_tol=0, abs_tol=1e-10)
    else:
        ok = type(a) is type(b) and a == b
    if not ok:
        raise ValueError(f"{path}: Python {a!r}, JavaScript {b!r}")
    return 1



# These values are a small, deliberately separate body of source evidence.
# A changed transcription must be reconciled before updating the expected result.
def reference_values():
    required = {
        "F06": {"logit_intercept", "move_coefficient"},
        "R22": {"source_out_openness_task"},
        "C04": {"source_counts", "example.reported_pct"},
        "C23": {"source_sizes"},
        "C12": {"source_spouse_pct"},
    }
    evidence = {}
    with (ROOT / "source-values.tsv").open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        if rows.fieldnames != "id key edition locator codex claude".split():
            raise ValueError("Changed source schema")
        for row in rows:
            ref, key = row["id"], row["key"]
            if None in row or not all(row.values()) or key in evidence.get(ref, {}):
                raise ValueError(f"Incomplete or duplicate reading for {ref} {key}")
            path = f"source {ref}.{key} ({row['locator']})"
            first, second = json.loads(row["codex"]), json.loads(row["claude"])
            compare(first, second, path)
            evidence.setdefault(ref, {})[key] = first
    if {ref: set(group) for ref, group in evidence.items()} != required:
        raise ValueError("Missing or unexpected source fields")
    return evidence


def check_evidence(ref, result, evidence):
    for key, expected in evidence.get(ref, {}).items():
        actual = result
        for component in key.split("."):
            actual = actual[component]
        try:
            compare(actual, expected, key)
        except ValueError as exc:
            raise ValueError(f"Source mismatch {ref}.{key}: got {actual!r}, "
                             f"expected {expected!r} from source-values.tsv") from exc


def run_group(group, checks):
    if not __debug__:
        raise SystemExit("Run without Python -O so expectations remain enabled.")
    script = ROOT / group / "claims.mjs"
    try:
        js = json.loads(subprocess.check_output(["node", str(script)], timeout=60))
    except FileNotFoundError as exc:
        raise SystemExit("Node.js is required. Check that node is on PATH.") from exc
    if list(checks) != GROUPS[group] or list(js) != GROUPS[group]:
        raise ValueError(f"{group}: missing, extra or out-of-order reference IDs")
    evidence = reference_values()
    count = 0
    for ref, calculate in checks.items():
        py = calculate()
        count += compare(py, js[ref], ref)
        # The two outputs now agree. Check their interpretation separately.
        check_evidence(ref, py, evidence)
        # Display the result used by the guide. Additional scenarios are checked too.
        result = json.dumps(py["example"], default=float, allow_nan=False, separators=(",", ":"))
        print(ref, "OK", result)
    print(f"{group}: {len(checks)} works, {count} scalar comparisons")
    return count


if __name__ == "__main__":
    ids = [ref for group in GROUPS.values() for ref in group]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate reference ID")
    total = 0
    for name in GROUPS:
        module = run_path(str(ROOT / name / "check.py"))
        total += run_group(name, module["CLAIMS"])
    print(f"PASS: {len(ids)} works in {len(GROUPS)} groups. {total} scalar comparisons.")
    print("Cross-language comparisons only. Source checks cover 7 fields in 5 works.")
