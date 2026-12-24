# SPDX-License-Identifier: Apache-2.0
import re
import sys
from collections import defaultdict

answers = defaultdict(set)
header, *lines = sys.stdin.buffer.read().decode("utf-8").replace("\r\n", "\n").split("\n")
if header != "member\tadviser":
    raise ValueError("Invalid header")
if lines and lines[-1] == "":
    lines.pop()
for line in lines:
    row = line.split("\t")
    if len(row) != 2 or not all(re.fullmatch(r"[A-Za-z0-9_-]+", x) for x in row):
        raise ValueError("Invalid row")
    member, adviser = row
    if member.upper() in {"UNKNOWN", "NONE"}:
        raise ValueError("Reserved member ID")
    if member == adviser:
        raise ValueError("Self-nomination")
    answers[member].add(adviser)

if not answers:
    raise ValueError("Empty roster")
for names in answers.values():
    if names & {"UNKNOWN", "NONE"}:
        if len(names) != 1:
            raise ValueError("Mixed response")
    elif names.difference(answers):
        raise ValueError("Outside roster")

missing = {member for member in answers if "UNKNOWN" in answers[member]}
print("member\toutgoing\tincoming_observed\tincoming_upper")
for member in sorted(answers):
    outgoing = "UNKNOWN" if member in missing else len(answers[member] - {"NONE"})
    observed = sum(member in names for names in answers.values())
    upper = observed + len(missing - {member})
    print(member, outgoing, observed, upper, sep="\t")
