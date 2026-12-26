# SPDX-License-Identifier: Apache-2.0
"""H31. Discrete checks on reported quantities and synthetic responses."""
from math import isfinite


def integer(x, lo, hi):
    if type(x) not in (int, float) or not isfinite(x) or not lo <= x <= hi or x != int(x):
        raise ValueError("invalid code or quantity")
    return int(x)


def seq(v, n):
    if not isinstance(v, list) or len(v) != n:
        raise ValueError("invalid response length")
    return v


def codes(v, n, maxcode):
    return [None if z is None else integer(z, 1, maxcode) for z in seq(v, n)]


def flip(v, maximum):
    return None if v is None else maximum + 1 - v


def flag(v, target):
    return None if v is None else v == target


def rates(v):
    """Table I-2 and pp.144–145. Unit of final pair = tenths of a percent."""
    invited, participated, main, solo, child, other = [integer(z, 0, 10**7) for z in seq(v, 6)]
    extra = solo + child + other
    complete = main + extra
    if not 0 < complete <= participated <= invited:
        raise ValueError("impossible survey flow")
    def tenths(n):
        return (2000 * complete + n) // (2 * n)
    return [extra, complete, tenths(invited), tenths(participated)]


def age(v):
    """H31 p.21, pp.22/51, H19 p.36, H19 p.38, in this order."""
    n = integer(v, 0, 130)
    return [19 <= n < 80, 18 <= n < 80, 20 <= n < 65, 19 <= n < 65]


def screening(v):
    """Table III-1, not the A02 risk group. Positive answer = True."""
    society, structural, personal = seq(v, 3)
    if any(z is not None and type(z) is not bool for z in v):
        raise ValueError("expected boolean or missing")
    if structural is None or personal is None:
        return None
    return 1 + 2 * int(not structural) + int(not personal)


def a02(v):
    """Capacity, know-how, access, then H31 survey risk marker (p.133)."""
    a, k, r = codes(v, 3, 5)
    return [flip(a, 5), flip(k, 5), flip(r, 5),
            None if a is None or r is None else a >= 4 and r >= 4]


def ranking(v, maximum):
    if not isinstance(v, list) or not 1 <= len(v) <= maximum:
        raise ValueError("empty or overlong ranking")
    values = [integer(z, 1, maximum) for z in v]
    if len(values) != len(set(values)):
        raise ValueError("repeated response")
    return values


def companions(v):
    """One respondent, A03-1. Group codes 2 and 8 for figures IV-1/2 only."""
    ranked = ranking(v, 12)
    grouped = [2 if z == 8 else z for z in ranked]
    return [grouped[0], sorted(set(grouped))]


def concordance(v):
    """A03 vs A05. Ordinal illustration 0/1/2; the report does not specify spacing."""
    scores = []
    for i, (pair, maximum) in enumerate(zip(seq(v, 3), (12, 20, 25))):
        row, ideal = seq(pair, 2)
        ranked = ranking(row, maximum)
        wanted = integer(ideal, 1, maximum + int(i == 0))
        # A05-1 adds family at 6. A03-1 does not have that category.
        if (i == 0 and wanted == 6) or wanted == maximum + int(i == 0):
            scores.append(None)  # no mapping, or unspecified "other"
            continue
        if i == 0 and wanted > 6:
            wanted -= 1
        scores.append(2 if ranked[0] == wanted else int(wanted in ranked))
    return scores + [None if None in scores else sum(scores)]


def gap(v):
    """Men, women, claimed absolute gap, in tenths of a percentage point."""
    men, women, stated = (integer(z, 0, 1000) for z in seq(v, 3))
    return [women - men, abs(women - men) == stated]


def a11(v):
    """A06 routing and the seven *separate* predictors from pp.169–170."""
    reason, responses = seq(v, 2)
    if integer(reason, 1, 9) == 9:
        if responses is not None:
            raise ValueError("response contradicts printed skip instruction")
        return None
    items = codes(responses, 9, 5)
    favourable = [flip(items[i-1], 5) if i in (1, 3, 4, 6) else items[i-1]
                  for i in (1, 2, 3, 4, 6, 7, 8)]
    return [favourable, flag(items[4], 2)]


def chronic(v):
    """C2. With missing items give attainable interval under 4+ top coding."""
    rows = codes(v, 13, 2)
    n = rows.count(2)
    return [min(n, 4), min(n + rows.count(None), 4)]


def c3(v):
    """Raw and oriented sums, then attention marker. No case deletion."""
    vals = codes(v, 11, 4)
    check = flag(vals[5], 3)
    scored = {i: z for i, z in enumerate(vals, 1) if i != 6}
    if None in scored.values():
        return [None, None, check]
    aligned = [flip(z, 4) if i in (5, 9) else z for i, z in scored.items()]
    return [sum(scored.values()), sum(aligned), check]


def loneliness(v):
    return [flip(z, 4) for z in codes(v, 3, 4)]


def support(v):
    """D05 and D02. Intervals by item. No inference of unique persons."""
    bounds = ((0, 1, 3, 5, 10),) * 3 + ((0, 1, 3, 6, 11, 21),)
    out = []
    for z, lower in zip(seq(v, 4), bounds):
        if z is None:
            out.append(None)
        else:
            k = integer(z, 1, len(lower))
            out.append([lower[k-1], None if k == len(lower) else lower[k] - 1])
    return out


def indicators(v):
    """Fourteen item codes in measurements.tsv order, oriented but never summed."""
    maxima = (5, 5, 5, 5, 10, 4, 4, 5, 5, 5, 5, 6, 10, 5)
    out = []
    for i, (z, high) in enumerate(zip(seq(v, 14), maxima), 1):
        val = None if z is None else integer(z, 0 if high == 10 else 1, high)
        out.append(flip(val, high) if i in (1, 2, 3, 4, 6, 8, 14) else val)
    return out


def external(v):
    """A12 phrased as attitudes to resting, in the order of figures IV-73–75."""
    listen, institutions, social_acceptance = codes(v, 3, 5)
    return [flip(z, 5) for z in (social_acceptance, listen, institutions)]


def directions(v):
    """Check signs against the prose about agreement, not the raw item values."""
    expected = [1, -1, 1, 1, 1, -1, -1]
    out = []
    for outcome, row in enumerate(seq(v, 4)):
        signs = [integer(z, -1, 1) for z in seq(row, 7)]
        for j, z in enumerate(signs):
            if z != expected[j] * (1 if outcome == 0 else -1):
                out.append([outcome + 1, (1, 2, 3, 4, 6, 7, 8)[j]])
    return out


def targeted(v):
    """Supplemental groups ordered as plotted in figure V-11. Unit = 0.1 pp."""
    solo, other, child, main = [integer(z, 0, 1000) for z in seq(v, 4)]
    return [solo - main, other - main, child - main, child > 200]


def paths(v):
    """Coefficients in hundredths. All outputs in ten-thousandths."""
    direct, rs, sh, rn, nh = [integer(z, -10000, 10000) for z in seq(v, 5)]
    via_stress, via_social = rs * sh, rn * nh
    indirect = via_stress + via_social
    return [100 * direct, via_stress, via_social, indirect, 100 * direct + indirect]


RULES = {f.__name__: f for f in (
    rates, age, screening, a02, companions, concordance, gap, a11,
    chronic, c3, loneliness, support, indicators, external, directions, targeted, paths
)}


def evaluate(case):
    name, data = case
    if name not in RULES:
        raise KeyError(name)
    try:
        return RULES[name](data)
    except ValueError:
        return "invalid"
