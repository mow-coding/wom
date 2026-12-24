# SPDX-License-Identifier: Apache-2.0
import csv
import sys
from collections import defaultdict

answers = defaultdict(set)
for row in csv.DictReader(sys.stdin, delimiter="\t"):
    member, adviser = row["member"], row["adviser"]
    if member == adviser:
        raise ValueError("Self-nomination")
    answers[member].add(adviser)

missing = {member for member in answers if "UNKNOWN" in answers[member]}
print("member\toutgoing\tincoming_observed\tincoming_upper")
for member in sorted(answers):
    outgoing = "UNKNOWN" if member in missing else len(answers[member] - {"NONE"})
    observed = sum(member in names for names in answers.values())
    upper = observed + len(missing - {member})
    print(member, outgoing, observed, upper, sep="\t")
