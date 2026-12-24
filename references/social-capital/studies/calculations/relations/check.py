# SPDX-License-Identifier: Apache-2.0
"""Ties, survey measures and interpretations. Synthetic examples and printed aggregates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import exp, sqrt
from statistics import mean


def require(actual, expected):
    if actual != expected:
        raise AssertionError(f"got {actual!r}, expected {expected!r}")


# F12 - Lin, chapter 6, p. 93. Synthetic job positions and mixed search routes.
def lin():
    # Fictional employed people. A formal application need not exclude help.
    formal_only = [45, 55]
    known_helpers = {"low": [30], "high": [60]}
    mixed = 85  # a formal application and a high-status helper
    results = []
    for include_mixed in (False, True):
        low = known_helpers["low"]
        high = known_helpers["high"] + ([mixed] if include_mixed else [])
        route_gap = Q(sum(low + high), len(low + high)) - mean(formal_only)
        helper_gap = Q(sum(high), len(high)) - mean(low)
        results.append((route_gap, helper_gap))
    require(results, [(-5, 30), (Q(25, 3), Q(85, 2))])
    return {"example": {"route_gaps": [r for r, h in results]},
            "helper_gaps": [h for r, h in results]}


# R05 - Wellman and Wortley, pp. 562-567, 577. Published support rates, possible tables.
def support():
    # Published integer percentages. No assumed nesting of the three bases.
    def matches(k, n, printed):
        return (200 * k + n) // (2 * n) == printed  # half up

    def possibilities(n, pct):
        return [k for k in range(n + 1) if matches(k, n, pct)]

    report, candidates = {}, {}
    for n in (328, 334, 344):
        tables = []
        for strong in range(1, n):
            for a, b in product(possibilities(strong, 72), possibilities(n - strong, 50)):
                if matches(a + b, n, 62) and matches(a, a + b, 63):
                    tables.append((strong, a, b))
        counts = Counter(s for s, _, _ in tables)
        report[n] = (len(tables), min(counts), max(counts), counts[177])
        candidates[n] = sorted(tables)
    require(report, {328: (10, 176, 179, 4), 334: (10, 179, 183, 0),
                     344: (10, 185, 188, 0)})
    # Sum of role counts, not an imputation for either printed denominator.
    role_sum = sum([31, 74, 40, 143, 40])
    require(role_sum, 328)
    return {"example": {"role_sum": role_sum, "feasible_by_base": report},
            "candidates": candidates}


# R07 - Desmond, pp. 1316-1321. Fictional events. A stay is distinct from a promise.
def resource_flows(events, resources, sender, recipient):
    return sum(action == "transfer" and resource in resources and
               (source, target) == (sender, recipient)
               for action, resource, source, target in events)


def desmond():
    # Fictional. A retrospective report refers to event time, not receipt time.
    # Last confirmed conversation was day 3. Claim covers days 4 through 6.
    def status(first, last):
        if not 3 < first <= last:
            raise ValueError("Use an ordered interval after the last conversation")
        clashes = {day <= 6 for day in range(first, last + 1)}
        return {frozenset({True}): "conflict", frozenset({False}): "compatible",
                frozenset({False, True}): "unknown"}[frozenset(clashes)]

    states = [status(*span) for span in ((4, 6), (6, 7), (7, 8))]
    require(states, ["conflict", "unknown", "compatible"])

    # A had hosted B. A later pays an expense for B. B agrees to host A
    # but withdraws the commitment. A request or a promise is not a transfer.
    later = [("transfer", "expenses", "A", "B"), ("request", "stay", "A", "B"),
             ("promise", "stay", "B", "A"), ("withdraw", "stay", "B", "A")]
    outcomes = []
    for extra in ([], [("transfer", "stay", "B", "A")], [("transfer", "stay", "A", "B")]):
        outcomes.append(tuple(resource_flows(later + extra, {"stay"}, u, v) > 0
                              for u, v in [("A", "B"), ("B", "A")]))
    require(outcomes, [(False, False), (False, True), (True, False)])
    specific = resource_flows(later, {"stay"}, "A", "B")
    broad = resource_flows(later, {"stay", "expenses"}, "A", "B")
    require((specific, broad), (0, 1))
    return {"example": {"original_direction_stays": specific,
                        "original_direction_all_resources": broad,
                        "new_stays_if_reciprocated": sum(outcomes[1])},
            "fictional_intervals": states, "stays_by_direction": outcomes}


# R08 - McPherson et al., p. 436. Synthetic nominations and R09, Table 1, reported transitions.
def homophily():
    # Synthetic group of six. One same-group and one other-group
    # nomination per sender AND per recipient, at both waves.
    left, right = (0, 1, 2), (3, 4, 5)

    def assignments(group):
        return [p for p in permutations(group) if all(i != j for i, j in zip(group, p))]

    def arrows(destinations):
        return frozenset(enumerate(destinations))

    within = [arrows(a + b) for a, b in product(assignments(left), assignments(right))]
    cross = [arrows(a + b) for a, b in product(permutations(right), permutations(left))]
    old_w, old_c = within[0], cross[0]
    outcomes = Counter()
    for w, c in product(within, cross):
        require(len(w | c), 12)
        require(Counter(j for _, j in w | c), Counter({i: 2 for i in range(6)}))
        outcomes[(len(old_w - w), len(old_c - c))] += 1
    require((len(within), len(cross), sum(outcomes.values())), (4, 36, 144))
    require((outcomes[0, 6], outcomes[6, 0], outcomes[0, 0]), (4, 1, 1))
    # R09 Table 1. Best friend, friend and nonfriend counts consistent with rounding.
    choices = []
    for rate in (697, 257, 46):
        choices.append([x for x in range(2141) if (2000*x + 2140)//4280 == rate])
    fits = [row for row in product(*choices) if sum(row) == 2140]
    require(fits, [(1491, 550, 99), (1491, 551, 98), (1492, 549, 99), (1492, 550, 98)])
    hist = {f"{same},{other}": count for (same, other), count in outcomes.items()}
    return {"example": {"compatible_counts": fits}, "fictional_losses": hist}


# R13 - Vaisey and Lizardo, Table 1 and note 6. Model contrast and conditional agreement.
def adjusted_agreement(observed, chance):
    if not (0 <= observed <= 1 and 0 <= chance < 1):
        raise ValueError("Expected probabilities with chance agreement below one")
    return (observed - chance) / (1 - chance)


def worldview():
    # Conditional reconstruction from published margins, not survey counts.
    p1, chance = Q(26 + 11, 100), Q(526, 1000)
    p2 = (chance - (1 - p1)) / (2*p1 - 1)
    require(p2, Q(2, 5))

    def transition(agreement):
        both = (agreement - 1 + p1 + p2) / 2
        table = (both, p1 - both, p2 - both, agreement - both)
        require((sum(table), table[0]+table[1], table[0]+table[2]), (1, p1, p2))
        if min(table) < 0:
            raise AssertionError("Infeasible transition table")
        return tuple(100000*x for x in table)

    a = transition(Q(66, 100))
    b = transition(chance + Q(32, 100)*(1-chance))
    require(a, (21500, 15500, 18500, 44500))
    require(b, (22384, 14616, 17616, 45384))
    moved = sum(abs(x-y) for x, y in zip(a, b))/2
    require(moved, 1768)
    # Even the most favorable rounding cannot give 31.5% from 66 and 52.6.
    kappa_upper = (Q(665, 1000) - Q(5255, 10000))/(1 - Q(5255, 10000))
    require(kappa_upper < Q(315, 1000), True)
    adjusted = adjusted_agreement(Q(66, 100), chance)
    alternative = adjusted_agreement(1 - Q(33, 100), chance)
    require(round(float(100 * alternative), 1), 30.4)
    # Table 1, p. 1606. Model columns for substance use, trouble, volunteering.
    # Count printed significance marks across the four non-reference rows.
    marked = [(1, 1, 1), (0, 0, 1), (1, 1, 0), (0, 0, 0)]
    require((sum(map(sum, marked)), sum(marked[-1])), (6, 0))
    change = 100 * (exp(-.305) - 1)
    require(round(float(100 * adjusted), 2), 28.27)
    require(round(change, 1), -26.3)
    return {"example": {"adjusted_agreement_pct": 100 * adjusted,
                        "from_33_pct_changed": 100 * alternative,
                        "marked_contrasts": sum(map(sum, marked)),
                        "volunteer_count_change_pct": change},
            "conditional_mass": [a, b], "shifted": moved, "p2": p2,
            "max_adjusted_pct": round(kappa_upper*100, 6)}


# R22 - Selden and Goodie, article in press, pp. 6-8, 10, 14. Hypothetical direction swap.
def direction():
    # Table 2 p. 6 and note c p. 7. Out-degree / openness / 8T is ns.
    # Only the prose lacks that outgoing cell. For the comparison 'ns' groups
    # non-significance and no support for an increase. It is not a zero effect.
    table = [("+", "ns"), ("+", "ns"), ("-", "+"), ("-", "ns")]
    prose = [("ns", "+"), ("ns", "+"), ("+", "-"), ("+", "?")]
    checks = compare_directions(table, prose)
    require(checks, {(False, False): (0, 7, 0), (False, True): (3, 4, 0),
                     (True, False): (6, 1, 0), (True, True): (2, 5, 0)})
    return {"example": {"matches_conflicts_unknown_after_swap": checks[True, False]},
            "source_out_openness_task": table[-1][1],
            "hypothetical_reversal_sign": list(checks.values())}


def compare_directions(table, prose):
    if len(table) != len(prose) or any(len(r) != 2 for seq in (table, prose) for r in seq):
        raise ValueError("Expected aligned pairs of incoming and outgoing entries")
    flipped = {"+": "-", "-": "+", "ns": "ns", "?": "?"}
    checks = {}
    for reverse, invert in product((False, True), repeat=2):
        counts = Counter()
        for pair, target in zip(table, prose):
            for x, y in zip(pair[::-1] if reverse else pair, target):
                if invert:
                    x = flipped[x]
                if y != "?":
                    counts["unknown" if x == "?" else "match" if x == y else "conflict"] += 1
        checks[reverse, invert] = tuple(counts[k] for k in ("match", "conflict", "unknown"))
    return checks


# R03 - Brashears et al., pp. 367-369, 375. Published weights applied to synthetic lists.
def ego():
    # Fictional missing ratings. The four numerical weights come from the study.
    levels = (Q(0), Q(1, 2), Q(3, 4), Q(1))
    b = mean((levels[1], levels[1], levels[2]))
    a = [mean((Q(1), x, y)) for x, y in product(levels, repeat=2)]
    require((min(a), max(a), b), (Q(1, 3), 1, Q(7, 12)))
    counts = tuple(sum((v > b) - (v < b) == sign for v in a) for sign in (-1, 0, 1))
    require(counts, (3, 2, 11))

    def variances(ages):
        n = len(ages)
        center = Q(sum(ages), n)
        ss = sum((x-center)**2 for x in ages)
        return ss/n, ss/(n-1)

    x, y = variances([20, 30]), variances([20, 20, 30, 30, 32])
    require((x, y), ((25, 50), (Q(696, 25), Q(174, 5))))
    require((x[0] < y[0], x[1] > y[1]), (True, True))
    sd = [tuple(Q(round(sqrt(v)*1000), 1000) for v in row) for row in (x, y)]
    return {"example": {"density_range": [min(a), max(a)]},
            "fictional_density": counts, "sd": sd, "variances": [x, y]}


CLAIMS = {
    "F12": lin,
    "R05": support,
    "R07": desmond,
    "R08": homophily,
    "R13": worldview,
    "R22": direction,
    "R03": ego,
}


if __name__ == "__main__":
    from pathlib import Path
    from runpy import run_path
    folder = Path(__file__).resolve().parent
    run_path(str(folder.parent / "check.py"))["run_group"](folder.name, CLAIMS)
