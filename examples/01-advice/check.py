# SPDX-License-Identifier: Apache-2.0
"""Run all four implementations against the same small, hand-checked cases."""
import argparse
import difflib
import sqlite3
import subprocess
import sys
from contextlib import closing
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = (HERE / "responses.tsv").read_text(encoding="utf-8")
SQL = (HERE / "advice.sql").read_text(encoding="utf-8")
HEADER = "member\toutgoing\tincoming_observed\tincoming_upper\n"
OBSERVED = HEADER + "A\t2\t0\t1\nB\t0\t2\t3\nC\tUNKNOWN\t1\t1\nD\t1\t0\t1\n"
COMPLETE = HEADER + "A\t2\t0\t0\nB\t0\t2\t2\nC\t0\t1\t1\nD\t1\t0\t0\n"


def run_sql(data):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE responses(member TEXT, adviser TEXT, CHECK(member <> adviser))")
        rows = [line.split("\t") for line in data.splitlines()[1:]]
        db.executemany("INSERT INTO responses VALUES (?, ?)", rows)
        result = db.execute(SQL)
        header = "\t".join(col[0] for col in result.description) + "\n"
        return header + "".join("\t".join(map(str, row)) + "\n" for row in result)


def run(command, data):
    try:
        return subprocess.run(command, input=data, text=True, capture_output=True,
                              cwd=HERE, check=True).stdout
    except FileNotFoundError:
        raise SystemExit(f"Cannot find {command[0]}. Check PATH or pass --perl PATH.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--perl", default="perl", help="Perl executable")
    args = parser.parse_args()
    programs = {
        "Python": lambda data: run([sys.executable, "advice.py"], data),
        "JavaScript": lambda data: run(["node", "advice.mjs"], data),
        "Perl": lambda data: run([args.perl, "advice.pl"], data),
        "SQLite": run_sql,
    }
    for name, program in programs.items():
        for case, data, expected in [
            ("original", BASE, OBSERVED),
            ("explicit none", BASE.replace("C\tUNKNOWN", "C\tNONE"), COMPLETE),
            ("duplicate", BASE + "A\tB\n", OBSERVED),
        ]:
            actual = program(data)
            if actual != expected:
                diff = difflib.unified_diff(expected.splitlines(), actual.splitlines())
                raise SystemExit(f"{name} failed ({case})\n" + "\n".join(diff))
        try:
            program(BASE + "A\tA\n")
        except sqlite3.IntegrityError:
            pass
        except subprocess.CalledProcessError as error:
            if "Self-nomination" not in error.stderr:
                raise SystemExit(error.stderr)
        else:
            raise SystemExit(f"{name} accepted a self-nomination")
        print(f"{name}: 4 checks passed")
    print(OBSERVED, end="")


if __name__ == "__main__":
    main()
