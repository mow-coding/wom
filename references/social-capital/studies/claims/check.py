# SPDX-License-Identifier: Apache-2.0
"""Validate the claim-to-source map, then run each group in an isolated process."""
import csv
import json
from pathlib import Path
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
GROUPS = ("../core", "theory", "networks", "health")


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    entries = read(HERE / "index.tsv")
    sources = read(HERE.parent / "review-05.tsv")
    expected = {r["id"] for r in sources if r["scope"] == "core"}
    if (len(entries) != 28 or {r["id"] for r in entries} != expected or
            {r["module"] for r in entries} != set(GROUPS)):
        raise ValueError("Expected exactly one entry for each of the 28 core works")
    for group in GROUPS:
        folder = HERE / group
        cases = json.loads((folder / "cases.json").read_text(encoding="utf8"))
        rules = runpy.run_path(str(folder / "rules.py"))["RULES"]
        records = [r for r in entries if r["module"] == group]
        if {r["id"] for r in records} != {key.split(".")[0] for key in rules}:
            raise ValueError(f"{group}: index and implemented works differ")
        for row in records:
            ref = row["id"]
            if not all(row.values()) or rules[ref].__name__ != row["rule"]:
                raise ValueError(f"{ref}: missing field or wrong rule")
            valid = [args for key, _, args, answer in cases if key == ref and answer != "invalid"]
            if len({json.dumps(args, sort_keys=True) for args in valid}) < 2:
                raise ValueError(f"{ref}: include a contrast between distinct valid inputs")
        subprocess.run([sys.executable, "-B", str(folder / "check.py")],
                       check=True, timeout=120)
    print("28 works mapped to runnable contrasts. No empirical study was replicated.")


if __name__ == "__main__":
    main()
