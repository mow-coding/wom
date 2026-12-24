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
        lines = data.replace("\r\n", "\n").split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        if not lines or lines[0] != "member\tadviser":
            raise ValueError("Invalid header")
        rows = [line.split("\t") for line in lines[1:]]
        if any(len(row) != 2 for row in rows):
            raise ValueError("Invalid row")
        db.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))
        db.executemany("INSERT INTO responses VALUES (?, ?)", rows)
        db.execute("INSERT INTO validated SELECT valid FROM validation")
        result = db.execute(SQL)
        header = "\t".join(col[0] for col in result.description) + "\n"
        return header + "".join("\t".join(map(str, row)) + "\n" for row in result)


def run(command, data):
    try:
        return subprocess.run(command, input=data.encode("utf-8"), capture_output=True,
                              cwd=HERE, check=True).stdout.decode("utf8").replace("\r\n", "\n")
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
            ("CRLF", BASE.replace("\n", "\r\n"), OBSERVED),
            ("unterminated last row", BASE.rstrip("\n"), OBSERVED),
            ("explicit none", BASE.replace("C\tUNKNOWN", "C\tNONE"), COMPLETE),
            ("duplicate", BASE + "A\tB\n", OBSERVED),
        ]:
            actual = program(data)
            if actual != expected:
                diff = difflib.unified_diff(expected.splitlines(), actual.splitlines())
                raise SystemExit(f"{name} failed ({case})\n" + "\n".join(diff))
        invalid = {
            "Self-nomination": BASE + "A\tA\n",
            "NUL": BASE + "a\x00b\tNONE\n",
            "vertical tab": BASE.replace("B\tNONE\n", "B\tNONE\v"),
            "bare CR": BASE.replace("B\tNONE\n", "B\tNONE\r"),
            "blank row": BASE.replace("A\tC", "\nA\tC"),
            "trailing space": BASE.rstrip("\n") + " \n",
            "outside roster": BASE.replace("A\tB", "A\tZ"),
            "lowercase marker": BASE.replace("B\tNONE", "B\tnone"),
            "mixed unknown": BASE + "C\tA\n",
            "mixed none": BASE + "B\tA\n",
            "conflicting markers": BASE + "C\tNONE\n",
            "extra field": BASE + "A\tB\tC\n",
            "empty field": BASE + "A\t\n",
            "reserved member": BASE + "none\tA\n",
            "header only": "member\tadviser\n",
            "wrong header": BASE.replace("adviser", "id"),
        }
        for case, data in invalid.items():
            try:
                program(data)
            except (sqlite3.IntegrityError, ValueError):
                pass
            except subprocess.CalledProcessError as error:
                if not any(x in error.stderr.decode("utf8", errors="replace") for x in ("Self-nomination", "Invalid", "Outside roster",
                                                       "Mixed response", "Reserved member", "Empty roster")):
                    raise SystemExit(error.stderr)
            else:
                raise SystemExit(f"{name} accepted {case}")
        print(f"{name}: 5 valid cases and {len(invalid)} expected rejections passed")
    print(OBSERVED, end="")


if __name__ == "__main__":
    main()
