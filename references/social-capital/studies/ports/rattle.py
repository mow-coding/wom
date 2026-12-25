# SPDX-License-Identifier: Apache-2.0
"""Optional check of R08 in Rattle. Usage: rattle.py path/to/rattle [folder for the steps]

It needs Linux and AnTT, built as proofs.py describes, but not the Rattle compiler. The script
reference/stage0/stage0.sh in the Rattle repository compiles a program with AnTT alone. That
proves no contract and checks no borrows. The program uses only the library core, because
the library std needs 17 GB of memory at this step. A folder keeps the steps for another run.
"""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).resolve().parent / "homophily.rt"


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    root = Path(sys.argv[1]).resolve()
    with TemporaryDirectory() as folder:
        folder = Path(folder)
        work = Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else folder / "steps"
        (folder / "app").mkdir()
        (folder / "app/main.rt").write_bytes(SOURCE.read_bytes())
        (folder / "crates").write_text(f"core {root}/rattle/library/core/src/lib.rt\nhomophily app/main.rt\n", "utf8")
        settings = {"ANTT": str(root / "antt/target/release/antt"), "WORK": str(work), "JOBS": "4", "JOB_MEMORY": "2"}
        subprocess.run([str(root / "rattle/reference/stage0/stage0.sh"), "--unproved", "crates", "program"],
                       cwd=folder, env={**settings, **os.environ, "WORK": str(work)}, check=True)
        status = subprocess.run([str(folder / "program")], timeout=30).returncode
    if status:
        raise SystemExit(f"Rattle R08: check {status} failed")
    print("Rattle R08: 5 shared cases, 2 near ties and 625 small counts passed")


if __name__ == "__main__":
    main()
