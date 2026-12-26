# SPDX-License-Identifier: Apache-2.0
"""H34. Chapter 10 on household changes. Synthetic inputs and reported aggregates."""
from math import expm1, floor
from fractions import Fraction


def integer(x, lo, hi):
    return type(x) in (int, float) and lo <= x <= hi and x == int(x)


def living(partner, child, other):
    """Living Arrangements, a..h mapped to 1..8. Inputs are presence, not counts."""
    if any(type(item) is not bool for item in (partner, child, other)):
        return 0
    return 1 + 4 * int(not partner) + int(child) + 2 * int(other)


def change(before, after):
    """Strict four bullets. Stable 0, increase 1, decrease 2, unspecified 3, invalid 4."""
    if not integer(before, 1, 8) or not integer(after, 1, 8):
        return 4
    if before not in (1, 5):
        return 3
    if before == after:
        return 0
    return 2 if before == 1 and after == 5 else 1


def numbers(v, ranges):
    if not isinstance(v, list) or len(v) != len(ranges):
        raise ValueError("invalid length")
    if not all(integer(x, lo, hi) for x, (lo, hi) in zip(v, ranges)):
        raise ValueError("invalid counts or codes")
    return list(map(int, v))


def roster(v):
    """Counts excluding the index person. 'Other' includes grandchildren."""
    partner, child, grandchild, other = numbers(v, [(0, 1)] + [(0, 10000)] * 3)
    return [1 + partner + child + grandchild + other, living(bool(partner), bool(child), bool(grandchild or other))]


def observed(before, after):
    """Report size separately. Notes 5 and Methods examples supplement the four bullets."""
    n1, a = roster(before)
    n2, b = roster(after)
    strict = change(a, b)
    supported = strict
    if a == b:
        supported = 0
    elif a == 2 and b == 1:
        supported = 2
    elif (a, b) in ((2, 4), (6, 8)) and after[2] > 0 and after[3] == 0:
        supported = 1
    return [n2 - n1, a, b, strict, supported]


def panel(first, second):
    """Match by respondent key, never by row number or address. Retain attrition."""
    def index(rows):
        if not isinstance(rows, list):
            raise ValueError("expected array")
        lookup = {}
        for row in rows:
            if not isinstance(row, list) or len(row) != 2:
                raise ValueError("invalid panel row")
            key, data = row
            if not isinstance(key, str) or not key or key in lookup:
                raise ValueError("missing or duplicate respondent")
            roster(data)
            lookup[key] = data
        return lookup

    a, b = index(first), index(second)
    matched = [[key, observed(a[key], b[key])] for key in a if key in b]
    return [matched, [key for key in a if key not in b], [key for key in b if key not in a]]


def needs(wave1, wave2):
    """Money and applicable threshold in the same currency/year per wave."""
    records = []
    for wave in (wave1, wave2):
        if not isinstance(wave, list) or len(wave) != 2:
            raise ValueError("invalid wave")
        if any(z is None for z in wave):
            records.append(None)
        else:
            income, threshold = numbers(wave, [(-10**7, 10**7), (1, 10**7)])
            records.append(Fraction(income, threshold))

    def ratio(x):
        return None if x is None else [x.numerator, x.denominator]

    start, end = records
    delta = None if None in records else end - start
    return [ratio(start), ratio(end), ratio(delta),
            *[None if x is None else x < 1 for x in records]]


def trend(values):
    """Nominal, price-adjusted baseline and follow-up medians. Tenths of one percent."""
    nominal, constant, later = numbers(values, [(1, 10**7)]*3)
    pct = lambda initial: floor(Fraction(1000*(later-initial), initial) + Fraction(1, 2))
    return [pct(nominal), pct(constant), 100*constant-112*nominal]


def totals(counts, rates):
    """Order stable, lower, higher. Rates in tenths of percentage points."""
    n, lower, higher = numbers(counts, [(0, 10**6)]*3)
    shares = numbers(rates, [(0, 1000)]*3)
    total = n + lower + higher
    if not total:
        raise ValueError("empty sample")
    return [total, lower + higher, (2000*(lower+higher)+total)//(2*total),
            shares[1]+shares[2], sum(shares) - 1000]


def relative_deltas(values):
    """Table 10.3 raw mean changes by exposure, in hundredths of ratio units."""
    stable, lower, higher = numbers(values, [(-10000, 10000)]*3)
    return [(lower>0)-(lower<0), lower-stable, higher-stable]


# Table 10.4, printed coefficients in hundredths, by specification.
# Entries in each list: no change / increase / decrease. Group: white / Black / Hispanic.
def coefficients(axis, model):
    if axis not in ("complexity", "size") or not integer(model, 1, 2):
        raise ValueError("unknown specification")
    plots = {
        ("complexity", 1): ([0,-2,4], [0,-9,22], [0,-8,-29], [0,0,0], [0,0,0]),
        ("complexity", 2): ([0,1,11], [0,-11,23], [0,0,-19], [0,-16,-12], [0,-23,-42]),
        ("size", 1): ([0,-3,3], [0,-8,22], [0,-8,-29], [0,0,0], [0,0,0]),
        ("size", 2): ([0,0,9], [0,-11,22], [0,1,-18], [0,-15,-17], [0,-24,-36]),
    }
    return plots[axis, int(model)]


def linear(axis, model, covariates):
    """Illustrative X beta using printed coefficients. Returns log income times 10,000."""
    movement, marital, ethnicity, age, female, college, base, health, worse, size = numbers(
        covariates, [(0,2)]*3 + [(0,130),(0,1),(0,1),(-10000,10000),(-100,100),(0,1),(1,10000)])
    differences, status, groups, up, down = coefficients(axis, model)
    interaction = (0, up[ethnicity], down[ethnicity])[movement]
    constant, baseline_size = (674,2) if model == 1 else (671,3)
    estimate = (constant + differences[movement] + status[marital] + groups[ethnicity] +
                interaction - age - 9*female + 32*college + 9*health - 9*worse + baseline_size*size)
    return 100*estimate + 39*base


def comparisons(axis, model, group, movement):
    """Fixed marriage and controls. Keep the interaction apart from the actual contrasts."""
    group, movement = numbers([group, movement], [(0,2),(1,2)])
    changes, _, groups, up, down = coefficients(axis, model)
    interaction = (up if movement == 1 else down)[group]
    within = changes[movement] + interaction
    return [interaction if model == 2 and group else None, within,
            groups[group] + within, groups[group] + interaction]


def percentage(log_hundredths):
    """Signed relative contrast in tenths of one percent."""
    value, = numbers([log_hundredths], [(-500,500)])
    return floor(1000*expm1(value/100) + 0.5)


RULES = {fn.__name__: fn for fn in (
    living, change, roster, observed, panel, needs, trend, totals, relative_deltas,
    linear, comparisons, percentage
)}


def evaluate(case):
    name, args = case
    try:
        return RULES[name](*args)
    except ValueError:
        return "invalid"
