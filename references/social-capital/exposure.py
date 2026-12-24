# SPDX-License-Identifier: Apache-2.0
"""Check six fictional single-group examples from exposure.sql against Python.

twice_p describes one person's friends in one group. It does not estimate
economic connectedness for a region. Undefined values appear as JSON null.
"""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys


def measures(members, high_members, friends, high_friends):
    # The focal low-SES member counts toward the group but cannot be a friend.
    counts = (members, high_members, friends, high_friends)
    if not all(type(n) is int and n >= 0 for n in counts):
        raise ValueError("Counts must be nonnegative integers")
    if not (high_friends <= high_members
            and 0 <= friends - high_friends <= members - high_members - 1):
        raise ValueError("These friends cannot fit in the group")
    p = high_friends / friends if friends else None
    e = high_members / members
    twice_p = 2 * p if p is not None else None
    bias = 1 - p / e if p is not None and e > 0 else None
    return p, e, twice_p, bias


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python exposure.py")
    # All expected fractions are exact in binary, so equality is sufficient.
    fields = ("p", "e", "twice_p", "bias")
    expected = {
        "quarter":         (0.25, 0.25, 0.5, 0.0),
        "half":            (0.25, 0.50, 0.5, 0.5),
        "no_high_members": (0.0,  0.0,  0.0, None),
        "no_friends":      (None, 0.25, None, None),
        "above_exposure":  (0.5,  0.25, 1.0, -1.0),
        "no_high_friends": (0.0,  0.25, 0.0, 1.0),
    }
    sql = Path(__file__).with_name("exposure.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(sql).fetchall()
    if sorted(row["scenario"] for row in rows) != sorted(expected):
        raise SystemExit("Missing, duplicate or unexpected scenario")
    for row in rows:
        name = row["scenario"]
        python = measures(row["members"], row["high_members"],
                          row["friends"], row["high_friends"])
        sqlite = tuple(row[key] for key in fields)
        if python != expected[name] or sqlite != expected[name]:
            raise SystemExit(f"{name}: Python {python}, SQLite {sqlite}, expected {expected[name]}")
    print(json.dumps([dict(row) for row in rows], separators=(",", ":"), allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error) as error:
        raise SystemExit(f"Exposure check failed: {error}") from error
