# SPDX-License-Identifier: Apache-2.0
"""Repeat three common-mode transcription errors in disposable copies only."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
ERRORS = [
    ("foundations", "F06.logit_intercept", r"-2\.305\b", "-3.205"),
    ("health", "C12.source_spouse_pct", r"(67,\s*)59(,\s*73)", r"\g<1>95\2"),
    ("health", "C23.source_sizes", r"\b3105\b", "3501"),
]


def run(root):
    return subprocess.run([sys.executable, "-B", "check.py"], cwd=root,
                          timeout=90, capture_output=True, text=True)


def main():
    with TemporaryDirectory() as tmp:
        copy = Path(tmp) / "calculations"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        baseline = run(copy)
        if baseline.returncode or "PASS: 28 works" not in baseline.stdout:
            raise SystemExit(f"Baseline failed: {baseline.stderr}")
        for folder, key, pattern, bad in ERRORS:
            for name in ("check.py", "claims.mjs"):
                original = (ROOT / folder / name).read_text(encoding="utf-8")
                changed, count = re.subn(pattern, bad, original)
                if count != 1:
                    raise SystemExit(f"{key}: expected exactly one match in {name}, got {count}")
                (copy / folder / name).write_bytes(changed.encode("utf-8"))
            result = run(copy)
            if not result.returncode or f"Source mismatch {key}:" not in result.stderr:
                raise SystemExit(f"{key}: expected a specific source failure. {result.stderr}")
            print(f"{key}: same change in both languages detected")
            for name in ("check.py", "claims.mjs"):
                shutil.copyfile(ROOT / folder / name, copy / folder / name)


if __name__ == "__main__":
    main()
