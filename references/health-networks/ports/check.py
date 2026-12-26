# SPDX-License-Identifier: Apache-2.0
"""Check the archived Rattle runs and reconstruct 148 main.rt test inputs.

Optional Linux replay of one program using an existing Rattle checkout and
a built AnTT executable. Example: python -B check.py --stage0 /path/to/rattle
--program main.rt. The stage0 driver uses --unproved. No contracts are proved.
"""
import argparse
import csv
import itertools
import json
import os
import re
import subprocess
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FIXED = {"overlap.rt": 14, "measurement.rt": 59, "households.rt": 194,
         "indicators.rt": 225, "main.rt": 148}
GRIDS = {"overlap.rt": {"H02": 2*7**4}, "measurement.rt": {"H15": 3**6, "H30": 4**5}}


def projections():
    """List the functions used in the 33 integer projections, by study."""
    with (HERE / "coverage.tsv").open(encoding="utf8", newline="") as fp:
        rows = list(csv.DictReader(fp, delimiter="\t"))
    assert [r["study"] for r in rows] == [f"H{i:02d}" for i in range(1, 35) if i != 32]
    result = {}
    for row in rows:
        sources = row["file"].split(",")
        functions = row["functions"].split(",")
        if len(sources) == 1:
            sources *= len(functions)
        assert set(sources) <= FIXED.keys() and row["unit_and_scope"]
        result[row["study"]] = list(zip(sources, functions, strict=True))
    return result


def main_cases():
    # H23 appendix order, H24 complete-case sums, H25 five estimates including
    # zero, H26 outcome orientation, H28 contacts and H29 item direction.
    cases = []
    for i in range(1, 20):
        scores = (1, 2, 3, 4, 5) if i in (7, 9, 11, 12, 15, 19) else (5, 4, 3, 2, 1)
        for j, v in enumerate(scores, 1):
            cases.append(("rest_item", (i, j), v))
    tables = {
        "rest_item": [((0,1),99), ((1,0),99), ((19,6),99), ((20,5),99)],
        "rest_sum": [((16,15,15,25),59), ((32,3,3,5),55), ((24,9,9,15),57),
                     ((40,15,3,25),95), ((8,3,15,5),19), ((7,3,3,5),99)],
        "span": [((79,450,1090,1252,932),1173), ((186,93,341,184,196),248),
                 ((9,9,9,9,9),0), ((10001,0,0,0,0),99999), ((1252,1090,450,932,79),1173)],
        "orientation": [((c,s),v) for c,row in enumerate(((0,1,2),(0,2,1),(0,2,1)))
                        for s,v in enumerate(row)] + [((3,1),99), ((1,3),99)],
        "contact_class": [((k,h,b), (2,0,99)[b] if k == 0 else (1,0,99)[h])
                          for k,h,b in itertools.product(range(2),range(3),range(3))]
                         + [((2,0,0),99), ((1,0,3),99)],
        "adequate": [((i,),v) for i,v in enumerate((99,1,1,1,0,0,99))],
    }
    for name, table in tables.items():
        cases.extend((name, args, v) for args, v in table)
    assert len(cases) == len({(k, a) for k, a, _ in cases}) == 148
    return "\n".join(
        f"    if {k}({', '.join(map(str, args))}) != {v} {{ return {i}; }}"
        for i, (k, args, v) in enumerate(cases, 1)
    ) + "\n    0\n}\n"


def saved_report():
    report = json.loads((HERE / "run.json").read_bytes())
    assert report["driver"] == "stage0 --unproved"
    assert set(report["programs"]) == FIXED.keys()
    sources = {}
    for name, run in report["programs"].items():
        text = (HERE / name).read_text(encoding="utf8")
        sources[name] = text
        assert sha256(text.encode()).hexdigest() == run["source_sha256"], name
        assert run["exit_code"] == run["skipped_project"] == run["backend_uncompiled"] == 0
        assert run["front_skipped_core"] == 101 and run["contracts_verified"] is False
        assert run["fixed"] == FIXED[name] and run["grid"] == GRIDS.get(name, {})
        assert re.fullmatch(r"[a-f0-9]{64}", run["binary_sha256"])
        _, body = text.split("fn main() -> u8 {\n")
        ids = [int(x) for x in re.findall(r"return (\d+);", body)]
        assert ids[:run["fixed"]] == list(range(1, run["fixed"]+1))
        if "cases" in run:
            assert Counter(re.findall(r"^    if (\w+)\(", body, re.M)) == run["cases"]
        if name == "main.rt":
            assert body == main_cases()
    for entries in projections().values():
        for name, fn in entries:
            assert sources[name].count("pub fn " + fn + "(") == 1, (name, fn)
    return report


def replay(root, program, report):
    if not sys.platform.startswith("linux"):
        raise SystemExit("The optional stage0 replay requires Linux.")
    root = root.resolve()
    rev = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    if rev != report["toolchain_commit"]:
        raise SystemExit("Use the Rattle revision listed in run.json.")
    driver = root / "rattle/reference/stage0/stage0.sh"
    antt = root / "antt/target/release/antt"
    if not driver.is_file() or not antt.is_file():
        raise SystemExit("An existing stage0 driver and release build of AnTT are required.")
    # A local rebuild can differ from the compiler binary used in the archived run.
    with antt.open("rb") as f:
        h = sha256()
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    print("AnTT SHA-256", h.hexdigest(), "matches saved build", h.hexdigest() == report["antt_sha256"])
    with TemporaryDirectory() as d:
        tmp = Path(d)
        (tmp / "app").mkdir()
        (tmp / "app/main.rt").write_bytes((HERE / program).read_text(encoding="utf8").encode())
        (tmp / "corelib").symlink_to(root / "rattle/library/core/src", target_is_directory=True)
        (tmp / "crates").write_text("core corelib/lib.rt\nhealth app/main.rt\n", encoding="utf8")
        work = tmp / "steps"
        env = dict(os.environ, ANTT=str(antt), WORK=str(work), JOBS="2", JOB_MEMORY="2")
        subprocess.run([str(driver), "--unproved", "crates", "program"], cwd=tmp, env=env, check=True)
        if "health" in (work / "skipped").read_text() or (work / "uncompiled").stat().st_size:
            raise RuntimeError("stage0 omitted project code")
        status = subprocess.run([str(tmp / "program")], cwd=tmp, timeout=30).returncode
        if status:
            raise SystemExit(f"{program} failed with code {status}")
    print("Rattle stage0 executed", program, "without proof checks")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--stage0", type=Path, help="Local Rattle checkout with a built release AnTT")
    cli.add_argument("--program", choices=sorted(FIXED), help="One program to compile, default main.rt")
    args = cli.parse_args()
    if args.program and not args.stage0:
        cli.error("--program requires --stage0")
    report = saved_report()
    print("Saved Rattle results checked for 5 programs and 33 projections. Reconstructed 148 main.rt cases.")
    if args.stage0:
        replay(args.stage0, args.program or "main.rt", report)
