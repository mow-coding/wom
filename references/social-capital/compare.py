# SPDX-License-Identifier: Apache-2.0
"""Small checks on the interpretations in readings.md, using Python and SQLite."""
from collections import Counter
from contextlib import closing
from itertools import product
from pathlib import Path
import sqlite3


# The letters encode group equality for three different people, in flow order.
# F15, p. 143, Fig. 2. Never infer intent from a position.
PATTERNS = {
    "000": "coordinator", "001": "representative", "010": "itinerant",
    "011": "gatekeeper", "012": "liaison",
}


def classify(groups):
    labels = {}
    pattern = "".join(str(labels.setdefault(x, len(labels))) for x in groups)
    return PATTERNS[pattern]


def check():
    expected = {}
    for triple in product("XYZ", repeat=3):
        expected["F15", "".join(triple)] = classify(triple)

    # F17. The same two pairs satisfy both conditions.
    pairs = [(("East", "cook"), ("East", "driver")),
             (("West", "artist"), ("West", "cook")),
             (("West", "driver"), ("East", "driver"))]
    expected["F17", "same_area"] = sum(a[0] == b[0] for a, b in pairs) / len(pairs)
    expected["F17", "different_job"] = sum(a[1] != b[1] for a, b in pairs) / len(pairs)

    # R22. Rows name people, columns receive nominations. Order: M, A, B, C.
    nominations = [[0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]
    expected["R22", "M.in"] = sum(row[0] for row in nominations)
    expected["R22", "M.out"] = sum(nominations[0])

    # C23 / C08. A discrepancy asks for investigation, never automatic correction.
    for key, values in {"survey": (8782, 8732, 8782), "complete": (7729,)}.items():
        if len(set(values)) > 1:
            expected["C23", key] = max(values) - min(values)

    sql = Path(__file__).with_name("compare.sql").read_text(encoding="utf8")
    with closing(sqlite3.connect(":memory:")) as db:
        rows = db.execute(sql).fetchall()
    actual = {(topic, item): value for topic, item, value in rows}
    if len(rows) != len(actual) or actual != expected:
        raise ValueError("Different or duplicate results in Python and SQLite")
    role_counts = Counter(v for (topic, _), v in actual.items() if topic == "F15")
    if role_counts != {v: 3 if k == "000" else 6 for k, v in PATTERNS.items()}:
        raise ValueError("Check the 27 group assignments")
    small = {k: v for k, v in actual.items() if k[0] != "F15"}
    if small != {("F17", "same_area"): 2/3, ("F17", "different_job"): 2/3, ("R22", "M.in"): 1,
                 ("R22", "M.out"): 2, ("C23", "survey"): 50}:
        raise ValueError("Unexpected category, direction or sample comparison")
    print(f"{len(actual)} results agree across Python and SQLite")
    print("F15", dict(role_counts))
    for (topic, item), value in small.items():
        print(topic, item, value)


if __name__ == "__main__":
    check()
