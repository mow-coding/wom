# SPDX-License-Identifier: Apache-2.0
"""Optional cross-check for R08. Requires rustc with the 2021 edition and a linker."""
from itertools import product
import json
from math import isclose
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CORE = HERE.parent / "core"
sys.path.insert(0, str(CORE))
from rules import homophily


def run():
    entries = json.loads((CORE / "cases.json").read_text(encoding="utf8"))
    checks = [(name, args, target) for ref, name, args, target in entries if ref == "R08"]
    common = len(checks)
    if not common:
        raise ValueError("No shared R08 cases")
    for args in product(range(5), repeat=4):
        try:
            answer = homophily(*args)
        except ValueError:
            answer = "invalid"
        checks.append(("small counts", args, answer))
    for row in [(-1, 1, 0, 0), (2**53 - 1, 1, 0, 0), (2**64 - 1, 1, 0, 0)]:
        checks.append(("outside domain", row, "invalid"))
    for q in (10**8, 2**52 - 1):
        for args in ((q+1, q, q, q-1), (q, q+1, q-1, q)):
            checks.append(("near zero", args, homophily(*args)))
    data = "".join("\t".join(map(str, args)) + "\n" for _, args, _ in checks)
    with TemporaryDirectory() as folder:
        exe = Path(folder) / ("r08.exe" if os.name == "nt" else "r08")
        subprocess.run(["rustc", "--edition=2021", str(HERE / "homophily.rs"), "-o", str(exe)],
                       cwd=folder, check=True, timeout=120)
        results = subprocess.check_output([str(exe)], input=data, text=True, timeout=30).splitlines()
    if len(results) != len(checks):
        raise ValueError("Output size mismatch")
    for (label, args, expected), row in zip(checks, results):
        if expected == "invalid":
            ok = row == "invalid"
        else:
            fields = row.split("\t")
            values = [expected[k] for k in ("baseline", "observed", "gapPP")]
            if label == "near zero" and not isclose(float(fields[-1]), expected["gapPP"],
                                                     abs_tol=0, rel_tol=1e-15):
                raise ValueError(("Lost signed gap", args, row))
            ok = len(fields) == 3 and all(
                v == "null" if t is None else isclose(float(v), t, abs_tol=1e-12, rel_tol=0)
                for v, t in zip(fields, values)
            )
        if not ok:
            raise ValueError((label, args, expected, row))
    print(f"Rust R08: {common} shared cases, 625 Python comparisons, 3 input limits, 4 signed gaps passed")


if __name__ == "__main__":
    run()
