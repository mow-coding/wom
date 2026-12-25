# SPDX-License-Identifier: Apache-2.0
"""Optional check of the AnTT proofs for F02 and R08. Usage: proofs.py path/to/rattle/antt

AnTT is the proof checker inside https://github.com/anthropics/rattle, which publishes no
binaries. These proofs were checked with commit 3237c1496bb7566637d2bacf51c67d8c984d4e56,
built on Linux by `cargo build --release -p antt` in its folder antt.
"""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

PROJECT = Path(__file__).resolve().parent / "granovetter"
FALSE = {
    # In the network of four people a weak tie closes each triad, so strong closure fails.
    "Clique": ("pub chain-closed : Closed chain", "pub chain-closed : ClosedByStrong chain"),
    # The pool of possible contacts would not matter.
    "Homophily": ("pub above-when-few : Above 1 3 1 1", "pub above-when-few : Above 3 1 1 1"),
}


def check(antt, change=None):
    with TemporaryDirectory() as folder:
        copy = Path(folder) / "granovetter"
        shutil.copytree(PROJECT, copy)
        settings = copy / "antt-project.json"
        settings.write_text(settings.read_text("utf8").replace("ANTT/", f"{antt.as_posix()}/"), "utf8")
        if change:
            name, (old, new) = change
            path = copy / "src" / f"{name}.antt"
            text = path.read_text("utf8")
            if text.count(old) != 1:
                raise SystemExit(f"{name}: the line to change was not found")
            path.write_text(text.replace(old, new), "utf8")
        return subprocess.run([str(antt / "target/release/antt"), "check", "--no-cache", str(copy / "src")],
                              capture_output=True, text=True, encoding="utf8", timeout=300)


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    antt = Path(sys.argv[1]).resolve()
    result = check(antt)
    if result.returncode or "with holes" in result.stdout.replace("0 with holes", ""):
        raise SystemExit(result.stdout + result.stderr)
    for change in FALSE.items():
        if check(antt, change).returncode != 1:
            raise SystemExit(f"{change[0]}: a false statement was not refused")
    print(f"AnTT: the proofs for F02 and R08 were accepted, and {len(FALSE)} false statements refused")


if __name__ == "__main__":
    main()
