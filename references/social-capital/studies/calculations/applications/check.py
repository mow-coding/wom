# SPDX-License-Identifier: Apache-2.0
"""Compare seven Python calculations directly with the JSON from claims.mjs."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import ceil, exp


# F15 - Stovel and Shaw, pp. 141-146. Synthetic requests in strict chronological order.
def open_pairs(contacts, direct):
    """Unordered pairs lacking direct ties among the broker's contacts."""
    available = set(combinations(sorted(set(contacts)), 2))
    return len(available - {tuple(sorted(pair)) for pair in direct})


def brokerage():
    # Fictional introductions. The broker gets two requests. Recipient identities
    # are known, but the linkage from each referral to its request is missing.
    requests = (("X", 1), ("Y", 2))
    later_direct = {(5, "B", "X"), (6, "C", "Y")}

    def possible(referrals):
        counts = []
        for order in permutations(requests):
            pairs = list(zip(order, referrals))
            if all(arrival < sent for (_, arrival), (sent, _) in pairs):
                counts.append(sum(any(t > sent and dest == p and topic == k
                                      for t, dest, topic in later_direct)
                                  for (k, _), (sent, p) in pairs))
        return sorted(counts)

    loose = possible([(3, "B"), (4, "C")])
    early = possible([(2, "B"), (4, "C")])
    assert loose == [0, 2] and early == [2]
    # One direct introduction need not end the broker's other opportunities.
    remaining = [open_pairs("ABCD", links) for links in ([], ["AB"])]
    assert remaining == [6, 5]
    return {"example": {"followups": loose, "open_pairs": remaining}, "earlier": early}


# C01 - Film distributors, pp. 276-277, Table 6, model 3.
def ratio_bounds(coef, se, half_step):
    """Conservative limits when both positive inputs have the same precision."""
    if half_step < 0 or min(coef, se) <= half_step:
        raise ValueError("Positive intervals required")
    return [(coef-half_step)/(se+half_step), (coef+half_step)/(se-half_step)]


def film():
    b, se, t = map(F, ("2.58", "1.96", "2.364"))
    t_range = ratio_bounds(b, se, F(1, 200))
    assert t_range[1] < t-F(1, 2000) and round(float(b/se), 3) == 1.316
    return {"example": {"ratio": b/se, "range": t_range, "reported_t": t}}


# C02 - Rossman et al., pp. 36-39, 43. Synthetic credits and Table 3 log-odds contrast.
def academy():
    # Eight fictional two-person credits within one five-year window.
    # Every string is in billing order. X is billed below A in three films.
    credits = ["AX"] * 3 + ["BY", "BZ", "XU", "XV", "XW"]
    edges = [(later, earlier) for earlier, later in credits]

    def score(alpha, repeat):
        arcs = edges if repeat else set(edges)
        actors = set("".join(credits))
        values = {a: F(1) for a in actors}
        # Only walks of length 0, 1 or 2 exist in this acyclic example.
        for _ in range(3):
            updated = {v: 1 + alpha * sum(values[u] for u, w in arcs if w == v)
                       for v in actors}
            if updated == values:
                return values["A"], values["B"]
            values = updated
        raise AssertionError("Unexpected longer walk")

    once = score(F(1, 4), False)
    repeated = score(F(1, 4), True)
    different = score(F(1, 2), False)
    assert once == (F(23, 16), F(3, 2))
    assert repeated == (F(37, 16), F(3, 2))
    assert different == (F(9, 4), F(2))
    equal = score(F(1, 3), False)
    assert equal == (F(5, 3), F(5, 3))
    # Table 3, model 4. Actor and writer counts each rise by one. The director flag switches on.
    # At fixed other covariates, use a hypothetical baseline probability of 1%.
    shift = sum(map(F, ("0.163", "1.224", "0.359")))
    odds_ratio = exp(shift)
    odds = F(1, 99) * odds_ratio
    pct = 100 * odds / (1 + odds)
    assert shift == F("1.746") and (round(odds_ratio, 2), round(pct, 2)) == (5.73, 5.47)
    return {"example": {"log_odds_change": shift, "odds_ratio": odds_ratio,
                        "new_pct": pct},
            "once": once, "repeated": repeated, "different": different, "equal": equal}


# C04 - Study retention, pp. 36-41. Published counts and coefficient. Unknown overlaps.
def retention():
    # 36, 39, 41. Restrict attention to the 37 people ever interrupted.
    # Before each observation a person has been counted 0, 1 or >=2 times.
    people = 37
    observed = (0, 1, 4, 6, 13, 29)
    states = {(people, 0)}
    final = set()
    for wave, total in enumerate(observed, start=1):
        upcoming = set()
        for never, once in states:
            many = people - never - once
            for new in range(min(never, total) + 1):
                for second in range(min(once, total - new) + 1):
                    again = total - new - second
                    if again > many:
                        continue
                    upcoming.add((never - new, once + new - second))
                    if wave == len(observed) and never == new:
                        final.add((many + second, new))
        states = upcoming
    assert {r for r, _ in final} == set(range(6, 17))
    assert {f for _, f in final} == set(range(13, 25))
    # Page 41 reports all three numbers together. Rounding cannot reconcile them.
    numerator, denominator, printed = 32, 105, F("30.1")
    pct = F(100 * numerator, denominator)
    assert pct > printed + F(".05") and round(pct, 1) == F("30.5")
    hazard = exp(-.103)
    assert round(hazard, 3) == .902
    return {"example": {"calculated_pct": pct, "reported_pct": printed,
                        "hazard_ratio": hazard},
            "source_counts": [numerator, denominator], "pairs": sorted(final)}


# C05 - Help networks, pp. 926-927, 930-931. Synthetic nominations and alternative tie rules.
def help_network():
    # Synthetic group. Directed unweighted paths, distinct endpoints.
    roster = "ABCDEFG"
    ties = {(p, q) for p in "EFG" for q in "ABC"} | {("D", "A"), ("B", "D"), ("C", "D")}

    def top(arcs, dense):
        counts = {v: sum(q == v for _, q in arcs) for v in roster}
        def rank(v):
            higher = [n for n in counts.values() if n > counts[v]]
            return 1 + len(set(higher) if dense else higher)
        return {v for v in roster if counts[v] and rank(v) <= 3}

    def between(v):
        value = F(0)
        for src, dst in permutations(roster, 2):
            if v in (src, dst) or (src, dst) in ties:
                continue
            # All indirect reachable pairs in this graph have distance two.
            mids = {p for p in roster if (src, p) in ties and (p, dst) in ties}
            if mids:
                value += F(int(v in mids), len(mids))
        return value

    rename = dict(zip(roster, "DEFABCG"))
    other = {(rename[p], rename[q]) for p, q in ties}
    assert top(ties, True) == set("ABCD") and top(ties, False) == set("ABC")
    assert top(ties, True) & top(other, True) == set("AD")
    assert not top(ties, False) & top(other, False)
    scores = [between(p) for p in roster]
    assert scores == [0, F(3, 2), F(3, 2), 2, 0, 0, 0]
    def ranking(dense):
        a, b = top(ties, dense), top(other, dense)
        return [sorted(a), sorted(b), sorted(a & b)]
    memberships = [len(top(ties, rule)) for rule in (True, False)]
    incoming = sorted((sum(q == v for p, q in ties) for v in roster), reverse=True)
    assert incoming[:4] == [4, 3, 3, 2] and memberships == [4, 3]
    return {"example": {"incoming": incoming[:4], "top_three_sizes": memberships},
            "dense": ranking(True), "competition": ranking(False), "between": scores}


# C06 - Student flows, pp. 75-76, 82-83. Published cutoff applied to invented flows.
def inflow_bounds(reported, suppressed, threshold=5):
    """Known positive records and cells known to be below the reporting limit."""
    counts = list(reported)
    if (type(threshold) is not int or threshold < 1 or type(suppressed) is not int
            or suppressed < 0 or any(type(n) is not int or n < threshold for n in counts)):
        raise ValueError("Invalid flow or suppression count")
    total = sum(counts)
    return {"origins_at_threshold": len(counts),
            "origins_with_arrivals": [len(counts), len(counts) + (suppressed if threshold > 1 else 0)],
            "students": [total, total + suppressed * (threshold - 1)]}


def student_flow():
    # Percentage threshold from pp. 76, 82-83. Hypothetical total and precision.
    total = 10000
    cutoff = []
    for unit in [F(1), F(1, 10), F(1, 100)]:
        cutoff.append(next(n for n in range(total + 1)
                           if ceil(F(100*n, total) / unit)*unit >= 1))
    assert cutoff == [1, 91, 100]
    # Invented flows. The threshold of five is from p. 75, n. 2.
    flows = {"UP": 5, "VP": 6, "PA": 5, "QB": 9, "UA": 4}
    edges = {k for k, n in flows.items() if n >= 5}

    def score(v, beta, incoming):
        # Illustrative count of one-step and beta-weighted two-step paths.
        arcs = edges if incoming else {s[::-1] for s in edges}
        return (sum(j == v for _, j in arcs) +
                beta * sum(y == i and j == v for x, y in arcs for i, j in arcs))

    pairs = [tuple(score(v, b, True) for v in "AB")
             for b in (F(-1, 4), F(0), F(1, 4))]
    assert pairs == [(F(1, 2), 1), (1, 1), (F(3, 2), 1)]
    outgoing = [score(v, F(1, 4), False) for v in "AB"]
    assert outgoing == [0, 0]
    counts = [sum(n >= 5 for n in row) for row in ([12], [4, 4, 4])]
    assert counts == [1, 0]
    bounds = inflow_bounds([12], 2)
    possibilities = [(12, i, j) for i in range(5) for j in range(5)]
    assert bounds["origins_with_arrivals"] == [1, 3]
    assert bounds["students"] == [12, 20]
    for key, measure in (("students", sum), ("origins_with_arrivals", lambda row: sum(x > 0 for x in row))):
        lo, hi = bounds[key]
        assert {measure(row) for row in possibilities} == set(range(lo, hi+1))
    assert inflow_bounds([], 0)["students"] == [0, 0]
    for args in (([4], 0), ([5], -1), ([], 1, 0)):
        try:
            inflow_bounds(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    return {"example": {"qualifying_origins": counts, "bounds": bounds},
            "minimum": cutoff, "incoming": pairs, "outgoing": outgoing}


# C07 - Residential mobility, pp. 103-105, Table 4. Match by district name.
def net_flow(arrivals, departures):
    if any(type(n) is not int or n < 0 for n in (arrivals, departures)):
        raise ValueError("Expected two nonnegative event counts")
    return arrivals - departures


def mobility():
    net = net_flow(11784, 12397)
    assert net == -613 and net_flow(0, 0) == 0 and net_flow(1, 0) == 1
    try:
        net_flow(None, 1)
    except ValueError:
        pass
    else:
        raise AssertionError("A missing flow was silently counted")
    return {"example": {"net_flow": net}}


CLAIMS = {
    "F15": brokerage,
    "C01": film,
    "C02": academy,
    "C04": retention,
    "C05": help_network,
    "C06": student_flow,
    "C07": mobility,
}


if __name__ == "__main__":
    from pathlib import Path
    from runpy import run_path
    folder = Path(__file__).resolve().parent
    run_path(str(folder.parent / "check.py"))["run_group"](folder.name, CLAIMS)
