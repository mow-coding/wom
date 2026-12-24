# SPDX-License-Identifier: Apache-2.0
"""Seven conditional checks. Printed aggregates are identified below.

All individual patterns and all alternative assumptions are hypothetical.
Compare selected arithmetic, not the original individual data.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import exp, isclose, log


def expect(actual, expected):
    if actual != expected:
        raise AssertionError(f"got {actual!r}, expected {expected!r}")


# F06 - Coleman, pp. S111-S115, S119. Printed predictions and synthetic calibrations.
def coleman(intercept=-2.305, slope=0.407):
    # S119 Table A1. Link S113, S114 n. 6 and S115 Table 2 only as a hypothesis.
    def mean_risk(center, spread, transfers):
        eta = intercept + center + slope * transfers
        return sum(1 / (1 + exp(-eta - d)) for d in (-spread, spread)) / 2

    profiles = []
    for spread, target in [(0, (11.8, 16.7, 23.1)), (.20, (11.8, 16.7, 23.1)),
                           (.25, (11.8, 16.7, 23.0))]:
        # Two equally weighted hypothetical profiles. Calibrate separately at
        # the (fractional) mean exposure, never claiming such a pupil exists.
        lo, hi = -2., 2.
        for _ in range(65):
            center = (lo + hi) / 2
            if mean_risk(center, spread, .57) < .144:
                lo = center
            else:
                hi = center
        expect(isclose(mean_risk(center, spread, .57), .144, abs_tol=1e-13), True)
        rates = [100 * mean_risk(center, spread, m) for m in range(3)]
        expect(tuple(round(v, 1) for v in rates), target)
        if spread == .20:
            expect(round(100 * mean_risk(center, 0, 0), 1), 11.6)
        profiles.append([spread, center, rates, 100 * mean_risk(center, 0, 0)])

    # S113 gives rounded probabilities in percent. Take their first differences.
    printed = [118, 167, 231]
    steps = [(b-a)/10 for a, b in zip(printed, printed[1:])]
    expect(steps, [4.9, 6.4])
    return {"example": {"changes_pp": steps}, "profiles": profiles,
            "logit_intercept": intercept, "move_coefficient": slope}


# F02 - Granovetter, pp. 1371-1372. Rounded shares and hypothetical pairings.
def granovetter():
    # pp. 1371-72. Reconstruct marginal counts under integer, unweighted,
    # one-decimal rounding. Pairing the respondents is a new assumption.
    def recover(n, tenths):
        possible = [k for k in range(n + 1) if abs(Q(1000*k, n) - tenths) < Q(1, 2)]
        # Neither of these denominators places any target on a tie boundary.
        expect(any(abs(Q(1000*k, n) - tenths) == Q(1, 2) for k in range(n + 1)), False)
        expect(len(possible), 1)
        return possible[0]

    freq = tuple(recover(54, t) for t in (167, 556, 278))
    steps = tuple(recover(64, t) for t in (391, 453, 125, 31))
    expect((freq, steps), ((9, 30, 15), (25, 29, 8, 2)))
    long = sum(steps[2:])
    # All ten long paths are assumed to belong to the 54 frequency reports.
    # Split them into often / sometimes / rarely and preserve every margin.
    splits = [row for row in product(*(range(k + 1) for k in freq)) if sum(row) == long]
    gaps = {Q(r, freq[2]) - Q(a+b, sum(freq[:2])) for a, b, r in splits}
    expect((len(splits), len(gaps), min(gaps), max(gaps)), (65, 11, -Q(10, 39), Q(2, 3)))
    expect((0 in gaps, sum(g < 0 for g in gaps)), (False, 3))

    return {"example": {"rare": freq[-1], "frequency_n": sum(freq), "path_n": sum(steps)},
            "details": [freq, steps, splits, sorted(map(float, gaps))]}


# F08 - Burt, pp. 358-361. Two printed exponents. Hypothetical rounding bounds.
def burt():
    # Fig. 6 (p. 358), pp. 359 and 361. Conditional on approximation being
    # rounding to two decimals. Intervals include endpoints conservatively.
    targets = ((24, .75), (276, .12))
    bounds = [(log(8.395/(y+.005))/log(n), log(8.405/(y-.005))/log(n))
              for n, y in targets]
    low, high = max(a for a, b in bounds), min(b for a, b in bounds)
    expect((round(low, 6), round(high, 6)), (.757908, .762479))
    expect(high < .775, True)
    for n, y in targets:
        expect(8.405 * n**(-.775) < y-.005, True)
    # Same exponent and same hidden coefficient for BOTH points and cutoff.
    curves = []
    for coeff, cutoff in [(8.40, 16.4), (8.401, 16.5)]:
        expect(round(coeff, 2), 8.40)
        expect([round(coeff * n**(-.76), 2) for n, _ in targets], [.75, .12])
        expect(round(coeff**(1/.76), 1), cutoff)
        curves.append([coeff, [coeff * n**(-.76) for n, _ in targets], coeff**(1/.76)])

    points = [[8.4 * n**(-b) for n, _ in targets] for b in (.76, .78)]
    expect([[round(y, 2) for y in row] for row in points], [[.75, .12], [.70, .10]])
    # Figure 6 at N=50,100,150,200. Approximate digitization, not observations.
    readings = [(50, .4289), (100, .2554), (150, .1880), (200, .1506)]
    deviations = [[abs(v - 8.4*n**(-b)) for b in (.76, .78)] for n, v in readings]
    expect(all(x < y for x, y in deviations), True)
    return {"example": {"power_minus_076": points[0], "power_minus_078": points[1]},
            "bounds": [bounds, low, high], "curves": curves,
            "figure_6_absolute_deviations": deviations}


# F20 - Bourdieu, 2004 reprint, pp. 21-22. Synthetic job openings and recognition rules.
def bourdieu():
    # Synthetic binary reports by A and B about acquaintance and recognition.
    def rules(ka, ra, kb, rb):
        return (ka and ra and kb and rb,
                (ka and kb) or (ra and rb),
                (ka or ra) and (kb or rb))

    rows = list(product((False, True), repeat=4))
    counts = tuple(map(sum, zip(*(rules(*r) for r in rows))))
    expect(counts, (1, 7, 9))
    diff = [r for r in rows if rules(*r)[1] != rules(*r)[2]]
    expect(diff, [(False, True, True, False), (True, False, False, True)])
    # Rival wording: one cannot recognize the other as eligible unless known.
    nested = [r for r in rows if r[0] >= r[1] and r[2] >= r[3]]
    expect((len(nested), sum(rules(*r)[1] != rules(*r)[2] for r in nested)), (9, 0))
    # Missing B's acquaintance report. Consensus on one dimension is unknown.
    possible = {rules(True, False, k, True) for k in (False, True)}
    expect(possible, {(False, False, True), (False, True, True)})

    vacancies = [len(set(pair)) for pair in (("X", "X"), ("X", "Y"))]
    expect(vacancies, [1, 2])
    return {"example": {"distinct_openings": vacancies},
            "reports": [[rules(*r) for r in rows], counts, diff, nested, sorted(possible)]}


# F17 - Putnam, chapter 1. Synthetic contacts. Each person has one occupation.
def within_area_across_jobs(edges, jobs, areas):
    if len(jobs) != len(areas) or None in jobs or None in areas:
        raise ValueError("Supply one known occupation and area per person")
    return sum(areas[i] == areas[j] and jobs[i] != jobs[j] for i, j in edges)


def putnam():
    edges = ((0, 2), (2, 1), (2, 3), (3, 0))
    # Order A, B, X, Y. Jobs of X and Y are unknown but consistent across ties.
    def count_assignments(categories, areas):
        return [within_area_across_jobs(edges, (0, 1, x, y), areas)
                for x, y in product(range(categories), repeat=2)]

    results = [count_assignments(k, (0, 0, 0, 0)) for k in (2, 3)]
    possibilities = [sorted(set(xs)) for xs in results]
    expect(possibilities, [[1, 2, 3], [1, 2, 3, 4]])
    separate = count_assignments(2, (0, 0, 1, 2))
    expect(set(separate), {0})
    return {"example": {"two_jobs": possibilities[0], "three_jobs": possibilities[1],
                        "separate_areas": sorted(set(separate))},
            "assignments": results}


# F10 - Portes, pp. 15-21. Synthetic approvals with changing applicant shares.
def portes():
    # Synthetic approvals / applications, first insiders then outsiders.
    base = ((8, 10), (4, 10))
    divergent, improving = ((15, 16), (1, 4)), ((10, 10), (6, 10))

    def aggregate(rows, weights_from):
        return sum(n * Q(a, b) for (a, b), (_, n) in zip(rows, weights_from)) / sum(
            n for _, n in weights_from)

    expect(aggregate(base, base), Q(3, 5))
    expect([aggregate(r, r) for r in (divergent, improving)], [Q(4, 5)] * 2)
    expect([aggregate(r, base) for r in (divergent, improving)], [Q(19, 32), Q(4, 5)])
    expect(aggregate(divergent, base) - aggregate(base, base), -Q(1, 160))
    rates = [[float(aggregate(r, r)), float(aggregate(r, base)),
              float(aggregate(r, base) - aggregate(base, base))]
             for r in (base, divergent, improving)]

    outsiders = [Q(*r[1]) for r in (base, divergent)]
    expect(outsiders, [Q(2, 5), Q(1, 4)])
    return {"example": {"overall": [r[0] for r in rates[:2]], "outsiders": outsiders,
                        "standardized": rates[1][1]}, "alternatives": rates}


# F11 - Lin, p. 474 Table 1. Entries numbered in reading order.
def joint_support(pairs):
    return (sum(x == y == "yes" for x, y in pairs),
            sum(x in {"yes", "yes*"} and y in {"yes", "yes*"} for x, y in pairs))



def lin1999():
    # Only rows that report both results. The asterisk denotes conditional support.
    paired = {1: ("yes", "yes"), 2: ("yes", "no"), 10: ("yes", "no"),
              12: ("yes*", "no"), 15: ("yes", "yes*"), 21: ("yes", "yes*"),
              23: ("yes", "yes"), 31: ("yes", "yes")}
    observed = joint_support(paired.values())
    # Conditional change only. The prose on p. 479 cites 1996, the table 1997.
    alternate = joint_support({**paired, 23: ("yes", "no")}.values())
    expect((observed, alternate), ((3, 5), (2, 4)))
    # Margins counted from the 31 printed rows. What if only the margins
    # and the number of jointly reported results per block survived?
    groups = [(13, (5, 1, 0), (1, 1, 4), 4), (7, (2, 0, 0), (0, 1, 0), 1),
              (7, (2, 0, 1), (1, 2, 0), 2), (4, (1, 0, 0), (1, 0, 0), 1)]
    expect(sum(n for n, *_ in groups), 31)
    expect(sum(k for *_, k in groups), 8)

    def statuses(counts):
        return [s for s, count in zip((2, 1, 0), counts) for _ in range(count)]

    # Select k co-reported rows from each margin. Fix the first order;
    # combinations plus permutations of the second cover all pairings.
    totals, blocks = {(0, 0)}, []
    for n, position, tie, k in groups:
        expect(sum(position) + sum(tie) - k <= n, True)
        pairs = set()
        for left in combinations(statuses(position), k):
            for right in permutations(statuses(tie), k):
                weakest = [min(x, y) for x, y in zip(left, right)]
                pairs.add((weakest.count(2), k - weakest.count(0)))
        blocks.append(sorted(pairs))
        totals = {(a+c, b+d) for a, b in totals for c, d in pairs}
    strict = {s for s, _ in totals}
    inclusive = {q for _, q in totals}
    expect(strict, {1, 2, 3})
    expect(inclusive, {3, 4, 5, 6})
    expect(totals, set(product(strict, inclusive)) - {(3, 3)})
    count = sum(k for *_, k in groups)

    expect(observed in totals and count == len(paired), True)
    return {"example": {"both_reported": count, "observed": observed,
                        "row_23_as_no": alternate, "strict": sorted(strict),
                        "inclusive": sorted(inclusive)},
            "blocks": blocks, "totals": sorted(totals)}


CLAIMS = {
    "F06": coleman,
    "F02": granovetter,
    "F08": burt,
    "F20": bourdieu,
    "F17": putnam,
    "F10": portes,
    "F11": lin1999,
}


if __name__ == "__main__":
    from pathlib import Path
    from runpy import run_path
    folder = Path(__file__).resolve().parent
    run_path(str(folder.parent / "check.py"))["run_group"](folder.name, CLAIMS)
