# SPDX-License-Identifier: Apache-2.0
"""Study-specific mappings. All inputs are synthetic JSON, never questionnaires."""
from collections import Counter
from math import isfinite
import re


def check(condition):
    if not condition:
        raise ValueError("invalid")


def numbers(values, lo=-1e9, hi=1e9, integer=False):
    for v in values:
        check(type(v) in (int, float) and isfinite(v) and lo <= v <= hi)
        check(not integer or int(v) == v)


def binary(*values):
    numbers(values, 0, 1, True)


def roles(spouse, children, contact, clubs, work):
    """H01. Each child has a coresidence flag and annual contact frequency.
    Each participating group carries its domain code and annual frequency.
    """
    binary(spouse, work)
    numbers([contact], 0, 365)
    for rows in (children, clubs):
        check(isinstance(rows, list) and all(isinstance(row, list) and len(row) == 2 for row in rows))
    child_n = 0
    for together, freq in children:
        binary(together)
        if freq is not None:
            numbers([freq], 0, 365)
        if not together and freq is None:
            return None
        child_n += int(together == 1 or freq >= 24)
    active = []
    for domain, freq in clubs:
        numbers([domain], 1, 7, True)
        if freq is None:
            return None
        numbers([freq], 0, 365)
        if freq >= 12:
            active.append(domain)
    common = spouse + (contact >= 24)
    size = common + child_n + len(active)
    diversity = common + (child_n > 0) + len(set(active)) + work
    return [size, diversity]


def curves(d, other, years):
    """M6 and M7, higher input minus first input. M7 permits plotted fractional d."""
    numbers([d, other], 0, 8)
    numbers([years], 0, 6, True)
    check(years in (0, 2, 4, 6))
    def part(x, a, b):
        return a * x - b * x * x
    a = 509 + 61 * years
    delta6 = part(other, 788, 89) - part(d, 788, 89)
    delta7 = part(other, a, 76) - part(d, a, 76)
    maxima = [max(range(9), key=lambda x: part(x, c, b)) for c, b in [(788, 89), (a, 76)]]
    return [delta6 / 1000, delta7 / 1000, *maxima]


def band(age):
    numbers([age], 45, integer=True)
    return int(age >= 65) + int(age >= 75)


def symptoms(age, contact, lonely, other):
    """H02 simulation only: nine pre-binarized items, not a raw-response key."""
    group = band(age)
    numbers([contact], 0)
    numbers([lonely], 1, 4, True)
    check(isinstance(other, list) and len(other) == 9)
    binary(*(x for x in other if x is not None))
    if None in other:
        return None
    return [group, contact, lonely, sum(other)]


def changes(age):
    # Table 2 and S1. Period effects and age interactions, 2014 to 2020.
    i = band(age)
    base = (4819, -1977, 199)
    extra = [(0, 0, 0), (-1578, -5476, -1067), (-4440, -17030, -1381)][i]
    before, during = [(4092, 7054), (6332, 6074), (8651, 7774)][i]
    return [[(a + b) / 10000 for a, b in zip(base, extra)],
            extra[0] / 10000, (during - before) / 10000]


def screen(scale, score):
    """H03. No mapping supplied from 20-point survey score to estimated MoCA."""
    if scale == 'SA':
        numbers([score], 0, 20)
        return None
    check(scale == 'estimated')
    numbers([score], 0, 30)
    return 'D+' if score < 18 else ('M+' if score <= 22 else 'ref')


def ties(scale, score, sex):
    group = screen(scale, score)
    if group is None:
        return None
    check(sex in ('F', 'M'))
    size, density, support, interaction, social, modifier = {
        'D+': (-56, 8, 0, -74, 53, -66),
        'M+': (-23, 3, 2, -48, 30, -36),
        'ref': (0, 0, 0, 0, 0, 0)
    }[group]
    return [x / 100 for x in (size, density, support + (sex == 'F') * interaction,
                                social + (sex == 'F') * modifier)]


def resources(partner, support, strain):
    binary(partner)
    def prorate(items, per_source):
        check(len(items) == (2 + partner) * per_source)
        if None in items:
            return None
        numbers(items, 0, 3, True)
        return sum(items) * 3 / (2 + partner)
    return [prorate(support, 2), prorate(strain, 3)]


def marital(sex, events):
    """H04. Continuous marriage is the baseline in the fully adjusted columns."""
    check(sex in ('M', 'F') and isinstance(events, str))
    check(events == 'N' or re.fullmatch(r'M(?:[DW]M)*[DW]?', events))
    endings = events.count('W') + events.count('D')
    if endings >= 2:
        key = 'repeat' + ('+' if events[-1] == 'M' else '-')
    else:
        key = events
    ratios = {'M': (1, 1), 'N': (.903, .963), 'MDM': (.918, 1.123), 'MD': (1.054, .954),
              'MWM': (.914, 1.504), 'MW': (1.134, 1.103),
              'repeat+': (.848, 1.411), 'repeat-': (1.180, 1.017)}
    return [key, ratios[key][sex == 'F']]



def adjustment(sex, events):
    """H04. Table 2 model contrasts and Table 3 paths on separate scales."""
    group, full = marital(sex, events)
    # ORs from the first three specifications. The last column is in marital().
    by_sex = {
        'M': {'M': (1,1,1), 'MDM': (.931,.943,.908), 'MWM': (.893,.905,.904),
              'repeat+': (.929,.904,.861), 'MD': (1.269,1.102,1.172), 'MW': (1.279,1.184,1.203),
              'repeat-': (1.471,1.292,1.297), 'N': (1.047,.925,1)},
        'F': {'M': (1,1,1), 'MDM': (1.146,1.160,1.109), 'MWM': (1.493,1.489,1.504),
              'repeat+': (1.479,1.504,1.384), 'MD': (1.236,1.026,1.098), 'MW': (1.273,1.110,1.224),
              'repeat-': (1.261,1.094,1.129), 'N': (1.259,1.051,1.105)}
    }
    # Printed asterisks for the continuous-marriage contrast only.
    marks = {('M','MW'):[2,0,1,0], ('M','repeat-'):[2,0,0,0],
             ('F','MWM'):[2,2,2,2], ('F','repeat+'):[3,3,2,2],
             ('F','MW'):[3,0,3,0], ('F','repeat-'):[2,0,0,0]}
    # Combined direct, indirect, total, star flags; two single-model indirects.
    paths = {('M','MW'):[.126,.358,.484, [False,True,True], .059,.429],
             ('M','repeat-'):[.166,.538,.703, [False,True,True], .114,.607],
             ('F','MWM'):[.408,.019,.427, [True,False,True], .005,.047],
             ('F','repeat+'):[.344,.232,.576, [True,True,True], -.002,.250],
             ('F','MW'):[.098,.166,.264, [False,True,True], .113,.143],
             ('F','repeat-'):[.017,.258,.275, [False,True,True], .129,.235]}
    stars = None if group=='M' else marks.get((sex, group),[0]*4)
    status = ('reference' if stars is None else
              ('marked' if stars[0] else 'unmarked')+'_'+('marked' if stars[3] else 'unmarked'))
    return [group, [*by_sex[sex][group], full], stars, status, paths.get((sex,group))]

def incidence(sex, waves):
    """Complete successive interviews only. Stop at first event."""
    check(len(waves) in range(2, 10))
    intervals = []
    previous = None
    for j, row in enumerate(waves):
        kind, total, events = row
        if kind is None or total is None:
            return None
        check(kind in ('self', 'proxy'))
        numbers([total], 0, 27 if kind == 'self' else 11, True)
        impaired = total <= 11 if kind == 'self' else total >= 3
        if j == 0 and impaired:
            return 'baseline_excluded'
        if previous is not None:
            intervals.append([2004 + 2 * j, *marital(sex, previous), impaired])
        if impaired or j == len(waves) - 1:
            return intervals
        if events is None:
            return None
        marital(sex, events)
        check(previous in (None, 'N') or events.startswith(previous))
        previous = events


def predicted(sex, events, comparison):
    """H04. Restrict to rounded Fig 1/2 contrasts actually reported."""
    key, odds = marital(sex, events)
    check(comparison in ('continuous', 'same_end'))
    estimates = {('F', 'MWM'): (117, 91), ('F', 'repeat+'): (111, 85),
                 ('M', 'repeat+'): (83, 109)}
    if (sex, key) not in estimates:
        return None
    target, peer = estimates[sex, key]
    if comparison == 'continuous':
        if sex != 'F':
            return None
        return [odds, (target - 84) / 10, target / 84]
    return [None, (target - peer) / 10, target / peer]


def ratio(first, reduced):
    """H05. [coefficient, row count, sample key, design key]."""
    for row in (first, reduced):
        check(len(row) == 4)
        if None in row:
            return None
        numbers(row[:1])
        numbers(row[1:2], 1, integer=True)
        check(all(type(key) is str and key for key in row[2:]))
    if first[1:] != reduced[1:] or first[0] == 0:
        return None
    return reduced[0] / first[0]


def paths(before, after, direct):
    # Hypothetical two-period structural model, apart from direct shift.
    for contact, score in (before, after):
        if contact is None or score is None:
            return None
        numbers([contact], 0)
        numbers([score], 0, 30)
    numbers([direct])
    dx, dy = [b - a for a, b in zip(before, after)]
    if dx == 0:
        return None
    return [dx, dy, dy / dx, (dy - direct) / dx]


def visit(inbound, outbound):
    """H06. Youth reports visits. The mother reports the two outcomes."""
    binary(inbound, outbound)
    mode = ('none', 'in', 'out', 'both')[inbound + 2 * outbound]
    mood, ideation, p_mood, p_idea = {
        'none': (1, 1, 163, 27), 'in': (.842, .790, 147, 22),
        'out': (1.003, .853, 164, 24), 'both': (.954, .749, 159, 21)
    }[mode]
    return [mode, [mood, ideation], [(p_mood - 163) / 10, (p_idea - 27) / 10]]


def time_contrast(inbound, outbound, year):
    mode = visit(inbound, outbound)[0]
    numbers([year], 2011, 2018, True)
    interaction = {'none': 0, 'in': -96, 'out': 9, 'both': -22}[mode]
    gap = {'none': 0, 'in': 46 - 96 * (year - 2011)}.get(mode)
    return [(231 + interaction) / 1000, interaction / 1000,
            None if gap is None else gap / 1000]


def roster(before, after, confirmed):
    """H07. D-only and not nominated are outside A–C."""
    binary(confirmed)
    if not confirmed:
        return None
    def lookup(wave):
        check(isinstance(wave, list))
        by_id = {}
        for row in wave:
            check(isinstance(row, list) and len(row) == 2)
            person, name = row
            check(isinstance(person, str) and person and person == person.strip() and person not in by_id)
            check(name in ('A', 'B', 'C', 'D'))
            by_id[person] = 'x' if name == 'D' else name
        counts = Counter(by_id.values())
        check(counts['A'] <= 5 and counts['B'] <= 1 and counts['C'] <= 1)
        return by_id
    old, new = map(lookup, [before, after])
    flows = Counter((old.get(k, 'x'), new.get(k, 'x')) for k in old.keys() | new.keys())
    moved_out = flows['A', 'B'] + flows['A', 'C']
    moved_in = flows['B', 'A'] + flows['C', 'A']
    return [flows['A', 'A'], moved_out, moved_in, flows['A', 'x'], flows['x', 'A']]


def turnover(people):
    """Unweighted A-list membership. Sum all five flows but condition rates on same size."""
    check(isinstance(people, list))
    valid = unchanged = replaced = net = 0
    for person in people:
        if person is None:
            continue
        check(isinstance(person, list) and len(person) == 3)
        if None in person:
            continue
        flows = roster(*person)
        if flows is None:
            continue
        valid += 1
        _, away, into, exits, entries = flows
        delta = into + entries - away - exits
        net += delta
        if delta == 0:
            unchanged += 1
            replaced += int(exits + away > 0)
    return [valid, len(people) - valid, net, unchanged, replaced,
            replaced / unchanged if unchanged else None]


def flow_total(kept, to_bc, from_bc, left, entered):
    numbers([kept, to_bc, from_bc, left, entered], 0, integer=True)
    w1 = kept + to_bc + left
    w2 = kept + from_bc + entered
    return [w1, w2, entered - left, from_bc - to_bc, w2 - w1]


def item_stage(interview, returned, finance, attitude):
    """H08. A whole missing booklet never contributes a missing item count."""
    if interview is None:
        return None
    binary(interview)
    if not interview:
        check(returned is None and finance is None and attitude is None)
        return [None, None, None]
    def missing(items, n):
        if items is None:
            return None
        check(len(items) == n)
        check(all(i in ('answer', 'refused', 'blank', 'unknown') for i in items))
        if 'unknown' in items:
            return None
        return n - items.count('answer')
    if returned is not None:
        binary(returned)
    if not returned:
        check(attitude is None)
    return [None if returned is None else 1 - returned, missing(finance, 7), missing(attitude, 10)]


def weighted(rows):
    """[interview weight, returned, binary item]. Bounds allow arbitrary nonresponse."""
    total = sent = observed = positives = 0
    for weight, returned, value in rows:
        if weight is None or returned is None:
            return None
        numbers([weight], 0)
        check(weight > 0)
        binary(returned)
        total += weight
        sent += returned * weight
        if value is not None:
            check(returned == 1)
            binary(value)
            observed += weight
            positives += weight * value
    if total == 0:
        return None
    return [sent / total, positives / observed if observed else None,
            positives / total, (positives + total - observed) / total]


def selection(stage, points):
    """H08. Partner vs W1 respondent, with a contrast in cognition score."""
    numbers([points], -20, 20)
    check(isinstance(stage, str) and stage in ('return_loss', 'finance', 'attitude'))
    intercept, cognitive = {'return_loss': (-41, -11), 'finance': (14, -7),
                             'attitude': (-47, -6)}[stage]
    return ['log_odds' if stage == 'return_loss' else 'log_count',
            (intercept + cognitive * points) / 100]


def household(partner, own_child, extra):
    """H09. Extra is an annotated survey group, not inferred from actual ages."""
    binary(partner, own_child)
    check(extra in ('none', 'young', 'adult', 'mixed'))
    if extra == 'mixed':
        return None
    if not partner and not own_child and extra != 'none':
        extra = 'pooled'
    reference = 'P' if partner else 'S'
    return [reference, 'child' if own_child else 'no-child', extra]


def portfolio(partner, own_child, extra):
    h = household(partner, own_child, extra)
    if h is None:
        return None
    if extra == 'none':
        return ['outside', [], [], None]
    # Selected p<.05 contrasts from the two adjusted tables, never summed.
    contrasts = {
        ('P', 'no-child', 'adult'): {'support': .22, 'income': -.36},
        ('P', 'no-child', 'young'): {},
        ('P', 'child', 'adult'): {'demand': .56, 'income': -.74},
        ('P', 'child', 'young'): {'demand': -.86},
        ('S', 'no-child', 'pooled'): {'demand': .40, 'disorder': .20, 'income': -.30},
        ('S', 'child', 'adult'): {'support': .54, 'income': -.59},
        ('S', 'child', 'young'): {'network': -.96, 'support': -.90, 'disorder': .48}
    }
    gains, losses = [], []
    for measure, diff in contrasts[tuple(h)].items():
        good = -diff if measure in ('demand', 'disorder') else diff
        (gains if good > 0 else losses).append(measure)
    h1 = h[-1] == 'young'
    # A strict mixed profile is a separate check, not the authors' "compensation" label.
    supports = len(losses) >= 2 and not gains if h1 else bool(gains)
    return ['H1' if h1 else 'H2', sorted(gains), sorted(losses), supports]


def scales(linked, z):
    """H10. Already oriented item z-scores. 3 requires the same named partner."""
    check(len(z) == 13)
    binary(linked)
    result = []
    for start, end in ((0, 5), (5, 8), (8, 13)):
        valid = [z[i] for i in range(start, end) if z[i] is not None and (i != 2 or linked)]
        numbers(valid)
        result.append([sum(valid) / len(valid) if valid else None, len(valid)])
    return result


def dyad(left, right, same_pair):
    binary(same_pair)
    if not same_pair or None in left or None in right:
        return None
    a, b = scales(*left), scales(*right)
    gap = [None if None in (x, y) else x - y for (x, _), (y, _) in zip(a, b)]
    return [gap, [[x, y] for (_, x), (_, y) in zip(a, b)]]


def pair_profile(frame, domain):
    """Male minus female means. No couple-specific inference."""
    check(frame in ('partnered', 'paired') and domain in ('positive', 'negative', 'shared'))
    pairs = {'partnered': [(6, -7), (5, -12), (8, -2)],
             'paired': [(7, -5), (7, -6), (8, -1)]}
    j = ['positive', 'negative', 'shared'].index(domain)
    m, f = pairs[frame][j]
    return [2487 if frame == 'partnered' else 1900, (m - f) / 100, 'individual_mean']


RULES = {f'H{i:02}.{f.__name__}': f for i, group in enumerate([
    (roles, curves), (symptoms, changes), (screen, ties, resources),
    (marital, incidence, predicted, adjustment), (ratio, paths), (visit, time_contrast),
    (roster, turnover, flow_total), (item_stage, weighted, selection), (household, portfolio),
    (scales, dyad, pair_profile)
], start=1) for f in group}


def evaluate(rule, args):
    fn = RULES[rule]
    if rule != 'H08.item_stage' and None in args:
        return None
    try:
        return fn(*args)
    except (ValueError, TypeError):
        return 'invalid'
