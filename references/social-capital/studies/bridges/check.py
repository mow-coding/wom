"""Check selected arithmetic and synthetic counterexamples against claims.mjs."""
from collections import Counter
from itertools import combinations, product
from math import isclose
from pathlib import Path
import json
import subprocess


def leadership():
    # R23 abstract, coded as (change in trait, change in nominations).
    # Order: directed nominations received for tasks and relationships,
    # then relationship nominations made. No outgoing extraversion claim.
    reported = [(1, 1), (1, 1), None, (1, 1), (1, 1), (-1, -1)]
    signs = [None if pair is None else pair[0] * pair[1] for pair in reported]
    # R22 article in press, Table 2 and pp. 10/14. 0 means the review gives no
    # positive association there. It does not represent an estimated zero.
    def compare(row):
        return [None if actual is None else actual == code
                for actual, code in zip(signs, row)]

    # Hypothetical task nominations in successive surveys.
    waves = [["AE", "BE", "EC"], ["AE", "BE", "EC"], ["AE", "CE", "EB"]]
    def tally(waves):
        incoming = [src for wave in waves for src, dst in wave if dst == "E"]
        outgoing = [dst for wave in waves for src, dst in wave if src == "E"]
        return [len(incoming), len(outgoing), len(set(incoming)), len(set(outgoing))]

    return {
        "table": compare([1, 1, 0, -1, -1, 1]),
        "prose": compare([0, 0, 1, 1, 1, -1]),
        "received_sent_uniqueReceived_uniqueSent": tally(waves),
        "reversed": tally([[pair[::-1] for pair in wave] for wave in waves]),
    }


def friend(value):
    if value is None:
        return None
    if type(value) is not int or value not in range(1, 7):
        raise ValueError("a rating must be an integer from 1 through 6")
    return value >= 4


def friendship():
    # R24 Table 2, ordered ego then alter. Treat printed estimates as exact
    # only for this exercise. No fit or significance test is reproduced.
    data = {"extraversion": ((.10, .01), (.01, .03)),
            "agreeableness": ((.07, .04), (.14, .01))}
    result = {"ratings": [friend(x) for x in [1, 2, 3, 4, 5, 6, None]]}
    for trait, ((ego, a), (alter, b)) in data.items():
        delta = ego - alter
        lo, hi = abs(a-b), a+b  # possible SEs when correlation is unknown
        result[trait] = {"egoMinusAlter": delta, "se": [lo, hi],
                         "absRatio": [abs(delta)/hi, abs(delta)/lo]}
    return result


def turnover():
    # R25 S79. No assertion that all 2,261 were equally observable.
    total, complete, same_size, changed_same = 2261, 2213, 780, 627
    stable = same_size - changed_same
    changed = complete - stable
    # Hypothetical two-name rosters. The first contains A and B.
    overlaps = Counter(len({"A", "B"}.intersection(names))
                       for names in combinations("ABCD", 2))
    return {
        "sameNames": stable, "differentSize": complete - same_size,
        "changed": changed, "sameSizePct": 100*changed_same/same_size,
        "completePct": 100*changed/complete,
        "missing": total - complete,
        "allPctIfMissingBinary": [100*changed/total,
                                  100*(changed+total-complete)/total],
        "listsBySharedNames": [overlaps[i] for i in range(3)],
    }


def capped():
    # R26 i49, Table 1. Respondents are the denominator for the percentage.
    counts = [73, 334, 498, 570, 501, 1029]
    people = sum(counts)
    nominations = sum(i*n for i, n in enumerate(counts))
    crude = 100*counts[5]/people
    # Each period has exactly six possible people. Assume truthful reporting
    # of the five highest-ranked names and of the extra-name flag.
    def possible(roster, more):
        shown = set(roster)
        hidden = set("ABCDEF") - shown
        return [shown | extras for extras in (set(), hidden)
                if more is None or bool(extras) == more]

    flags = [(None, None), (True, True), (False, False), (False, True)]
    changes = []
    for before, after in flags:
        pairs = product(possible("ABCDE", before), possible("BCDEF", after))
        changes.append(sorted({len(x ^ y) for x, y in pairs}))
    return {"people": people, "nominations": nominations, "unweightedPct": crude,
            "weightedMinusUnweightedPp": 36.8-crude, "changedMemberships": changes}


def compare(expected, actual, path="root"):
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"{path}: different fields")
        for key in expected:
            compare(expected[key], actual[key], path + "." + key)
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"{path}: list length or type differs")
        for i, (x, y) in enumerate(zip(expected, actual)):
            compare(x, y, f"{path}[{i}]")
    elif type(expected) is float:
        if type(actual) not in (float, int) or not isclose(
                expected, actual, rel_tol=0, abs_tol=1e-12):
            raise ValueError(f"{path}: {expected} != {actual}")
    elif type(expected) is not type(actual) or expected != actual:
        raise ValueError(f"{path}: {expected!r} != {actual!r}")


def main():
    for invalid in (0, 7, 3.5, "4", True):
        try:
            friend(invalid)
        except ValueError:
            continue
        raise ValueError("accepted an invalid rating")
    py = {"R23": leadership(), "R24": friendship(),
          "R25": turnover(), "R26": capped()}
    compare([True, True, None, False, False, True], py["R23"]["table"])
    compare([False, False, None, True, True, False], py["R23"]["prose"])
    compare([6, 3, 3, 2], py["R23"]["received_sent_uniqueReceived_uniqueSent"])
    compare([3, 6, 2, 3], py["R23"]["reversed"])
    compare([False]*3 + [True]*3 + [None], py["R24"]["ratings"])
    compare([2.25, 4.5], py["R24"]["extraversion"]["absRatio"])
    compare([1.4, 7/3], py["R24"]["agreeableness"]["absRatio"])
    compare(2060, py["R25"]["changed"])
    compare([80.4, 93.1], [round(py["R25"][k], 1)
                          for k in ("sameSizePct", "completePct")])
    compare([1, 4, 1], py["R25"]["listsBySharedNames"])
    compare([3005, 10189], [py["R26"]["people"], py["R26"]["nominations"]])
    compare([[0, 1, 2], [0], [2], [1]], py["R26"]["changedMemberships"])
    runner = Path(__file__).resolve().with_name("claims.mjs")
    child = subprocess.run(["node", str(runner)], check=True,
                           stdout=subprocess.PIPE, encoding="utf-8", timeout=15)
    compare(py, json.loads(child.stdout))
    for id_, result in py.items():
        print(id_, "OK", json.dumps(result, sort_keys=True))
    print("4 paired checks passed. The source readings and model estimates were not retested.")


if __name__ == "__main__":
    main()
