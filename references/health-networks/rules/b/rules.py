# SPDX-License-Identifier: Apache-2.0
"""Selected claims H11–H20. None is unknown, not a negative answer."""
from math import isfinite


def require(ok):
    if not ok:
        raise ValueError("invalid observation")


def integer(v):
    return type(v) in (float, int) and abs(v) <= 2**53 - 1 and int(v) == v


def number(v):
    return type(v) in (float, int) and isfinite(v)


def vector(xs, length, valid):
    require(isinstance(xs, list) and len(xs) == length)
    require(all(v is None or valid(v) for v in xs))


def binary(v):
    return integer(v) and v in (0, 1)


# H11: one provider label per positive function is a synthetic witness only.
def h11_support(helpers, institutions):
    vector(helpers, 6, lambda x: isinstance(x, str))
    vector(institutions, 7, lambda x: x in ("recent", "past", "aware", "unknown"))
    roles = None if None in helpers else sum(bool(x) for x in helpers)
    use = None if None in institutions else sum(x in ("past", "recent") for x in institutions)
    return [roles, use]


def h11_slope(kind, children, discrimination):
    require(kind in ("roles", "use"))
    vector([children, discrimination], 2, binary)
    if children is None or discrimination is None:
        return None
    # Rows: childless, with children. Columns: no discrimination, reported.
    pairs = ([[112, 232], [93, 69]] if kind == "roles" else [[30, -21], [48, 24]])
    row = pairs[int(children)]
    changes = [yes - no for no, yes in pairs]
    return [row[int(discrimination)], changes[int(children)], changes[0] - changes[1]]


# H12 and H13: one person, observations ordered by wave, no invented non-visits.
VISITS = ("none", "in", "out", "both")


def visit(pair):
    if pair is None:
        return None
    vector(pair, 2, binary)
    return None if None in pair else VISITS[int(pair[0] + 2 * pair[1])]


def h12_panel(waves, target):
    require(isinstance(waves, list) and 1 <= len(waves) <= 3 and target in VISITS[1:])
    classes = [visit(row) for row in waves]
    if None in classes:
        return [classes, None, None]
    mean = classes.count(target) / len(classes)
    return [classes, mean, [int(c == target) - mean for c in classes]]


def h12_count(events):
    vector(events, 12, lambda x: integer(x) and x >= 0)
    if None in events:
        return None
    raw = sum(x > 0 for x in events)
    return [raw, None if raw == 7 else min(raw, 6)]


def h12_model(pair, component):
    require(component in ("within", "between"))
    c = visit(pair)
    if c is None:
        return None
    if c == "none":
        return "reference"
    # M1 visit IRR, M2 visit IRR, M3 visit x esteem IRR. Different models.
    table = {
        "in": ([1.406, 1.419, .871], [2.175, 2.205, .717]),
        "out": ([1.222, 1.241, 1.244], [1.488, 1.455, 1.659]),
        "both": ([1.327, 1.313, 1.060], [1.690, 1.612, .555]),
    }
    a, b, interaction = table[c][component == "between"]
    return [a, b, interaction, b < a]


def h13_contrast(pair, sex, component):
    require(sex in ("M", "F") and component in ("within", "between"))
    c = visit(pair)
    if c is None:
        return None
    if c == "none":
        return "reference"
    # M1 count IRR and withdrawal difference, not interchangeable.
    rows = {
        "M": {"in": (1.516, .030, 2.143, .107), "out": (1.182, .002, 1.028, .313),
              "both": (1.441, .181, 1.286, .292)},
        "F": {"in": (1.171, .066, 2.245, .031), "out": (1.217, .106, 2.041, -.041),
              "both": (1.266, .142, 2.340, .112)},
    }
    pos = 2 if component == "between" else 0
    return list(rows[sex][c][pos:pos + 2])


def h13_moderation(pair, model):
    require(model in ("M_count", "F_withdrawal"))
    c = visit(pair)
    if c is None:
        return None
    # Arithmetic counterfactual under a SIMPLE product, not fitted marginal effects.
    if model == "M_count":
        ratio = {"none": 1, "in": .941, "out": 1.379, "both": .912}[c]
        return [ratio, .787 * ratio, c == "out"]
    shift = {"none": 0, "in": .055, "out": .004, "both": .240}[c]
    return [shift, -.291 + shift, c == "both"]


def h13_order(pairs, z):
    require(isinstance(pairs, list) and 1 <= len(pairs) <= 3)
    vector(z, len(pairs), number)
    cats = [visit(row) for row in pairs]
    if None in z or None in cats:
        return None
    x = [int(c == "both") for c in cats]

    def center(a):
        return [u - sum(a) / len(a) for u in a]

    def product(a, b):
        return [i * j for i, j in zip(a, b)]

    return [center(product(x, z)), product(center(x), center(z))]


# H14: expose intercept-free contrasts, not absolute scores.
def h14_path(female, direction):
    require(number(direction) and direction in (-1, 1))
    if female is None:
        return None
    require(binary(female))
    slope = -.423 + .363 * female
    indirect = slope * (-.135)
    ci = [-.016, .037] if female else [.015, .109]
    return [slope * direction, indirect * direction, (.213 + indirect) * direction, ci[0] <= 0 <= ci[1]]


def h14_gap(conflict, order):
    require(order in ("F-M", "M-F"))
    if conflict is None:
        return None
    require(number(conflict) and 1 <= conflict <= 5)
    capability = -.940 + .363 * conflict
    # Table 5 difference is arithmetically M-F. Reverse the endpoints too.
    if order == "M-F":
        return [-capability, .049, .009, .104]
    return [capability, -.049, -.104, -.009]


# H15: distinct activities, explicit negatives, and pair-level sufficient evidence.
def h15_types(yes, no):
    for xs in (yes, no):
        require(isinstance(xs, list) and all(t in tuple("ABCDEF") for t in xs))
    require(not set(yes).intersection(no))
    lo, hi = len(set(yes)), 6 - len(set(no))
    return [lo, hi, True if lo >= 3 else False if hi < 3 else None]


def h15_pair(events, target):
    def pair(ab):
        require(isinstance(ab, str) and len(ab) == 2 and ab.isascii()
                and ab.isalpha() and ab[0] != ab[1])
        return frozenset(ab)
    wanted = pair(target)
    require(isinstance(events, list))
    group, dyad = [], []
    for event in events:
        if event is None:
            continue
        require(isinstance(event, list) and len(event) == 2)
        ab, act = event
        linked = ab is not None and pair(ab) == wanted
        if act is None:
            continue
        if linked:
            dyad.append(act)
        group.append(act)
    return [h15_types(group, [])[2], h15_types(dyad, [])[2]]


def h15_place(mobility, chosen, adjusted, gathering):
    # Hypothetical temporal prerequisites only. Simultaneous observations lack order.
    vector([mobility, chosen, adjusted, gathering], 4, integer)
    def precedes(a, b):
        return None if a is None or b is None or a == b else a < b
    return [precedes(mobility, chosen), precedes(adjusted, gathering)]


# H16: the running variable is age in months relative to the 26th birthday.
def h16_edge(months, recall_months):
    require(recall_months == 12)
    if months is None:
        return None
    require(integer(months))
    return [months >= 0, 0 <= months < recall_months]


def h16_stage(first, second, observed, coding, comparable):
    require(coding in ("uninsured", "insured") and (comparable is None or type(comparable) is bool))
    vector([first, second, observed], 3, number)
    if comparable is not True or first in (0, None) or second is None:
        return None
    sign = 1 if coding == "uninsured" else -1
    a, b = sign * first, sign * second
    fit = None if observed is None else abs(a * b - observed) < .00005
    return [a, b, a * b, fit]


def h16_group(items, bandwidth):
    require(bandwidth in ("CCT", "IK"))
    vector(items, 6, lambda x: integer(x) and x >= 0)
    distress = any(x is not None and x > 0 for x in items)
    if not distress and None in items:
        return None
    row = ({"CCT": [.1215, -.4780, "*"], "IK": [.1308, -.3492, "*"]} if distress else
           {"CCT": [.0532, -.3093, ""], "IK": [.0562, -.3520, ""]})
    return [distress, *row[bandwidth]]


# H17: hypothetical comparisons only; no reconstruction of the chapter's classes.
def h17_dimensions(a, b):
    for row in (a, b):
        vector(row, 3, number)
    return [None if x is None or y is None else (y > x) - (y < x)
            for x, y in zip(a, b)]


def h17_implies(before, after):
    for row in (before, after):
        require(isinstance(row, list) and len(row) == 4)
        require(row[0] is None or integer(row[0]) and row[0] >= 0)
    support, demand, joint = h17_dimensions(before[1:], after[1:])
    if before[0] is None or after[0] is None:
        return None
    if after[0] >= before[0]:
        return "no_decrease"
    # Deliberately strong rival: all three must move favourably.
    checks = (support, None if demand is None else -demand, joint)
    return "counterexample" if any(x in (-1, 0) for x in checks) else (
        None if None in checks else "consistent")


# H18: count bins are ordinal and the three domains can overlap.
def h18_support(counts):
    vector(counts, 3, lambda x: integer(x) and x >= 0)
    if None in counts:
        return None
    return sum(1 + sum(x >= n for n in (1, 3, 5, 10)) for x in counts)


def h18_rest(usual, preferred):
    vector([usual, preferred], 2, binary)
    if usual == 0:
        return "with"
    if usual is None or preferred is None:
        return None
    return "voluntary" if preferred else "involuntary"


def h18_gap(age, usual, preferred, counts, center):
    score = h18_support(counts)
    group = h18_rest(usual, preferred)
    if None in (age, score, group, center):
        return None
    require(integer(age) and age >= 20 and number(center) and 3 <= center <= 15)
    row = ([-.046, 1.542, -.845, .626, -1.092] if age < 40 else
           [-.658, .564, -.084, 1.252, -.165] if age < 60 else
           [-.535, .562, .048, .947, .430])
    if group == "with":
        return [0, row[0], None]
    i = 1 if group == "voluntary" else 3
    return [row[i] + row[i + 1] * (score - center), row[0] + row[i + 1], age < 40]


# H19: presentation only. Spouse denotes co-residence in these examples.
def h19_home(age, spouse, children, others):
    vector([spouse, children, others], 3, binary)
    if age is None:
        return None
    require(integer(age) and age >= 0)
    if not 20 <= age < 65:
        return "excluded"
    if None in (spouse, children, others):
        return None
    if children and others:
        return "mixed"
    base = "couple" if spouse else "single"
    return base + ("_children" if children else "_others" if others else "")


def h19_report(age, spouse, children, others, sex):
    require(sex in ("M", "F", None))
    group = h19_home(age, spouse, children, others)
    if group in (None, "mixed", "excluded"):
        return None
    # First item is access, second is a narrative comparison on depression.
    return {
        "couple": ["reference", "reference"],
        "couple_children": ["lower", "linked_in_women" if sex == "F" else None],
        "single_children": ["lower", "attenuated" if sex == "M" else None],
        "couple_others": ["different", "attenuated"],
        "single_others": [None, "higher"],
        "single": [None, "higher"],
    }[group]


def h19_abstract(age, sex, parent, dimension):
    """Published p.29: having children is not the same input as co-residence."""
    require(sex in ("F", "M", None))
    require(parent is None or binary(parent))
    require(dimension in ("autonomy", "access", "overall", "skill"))
    if age is None:
        return None
    require(integer(age) and age >= 0)
    if age == 65:
        return "age_boundary"
    if not 20 <= age < 65 or sex != "F" or parent != 1:
        return None
    return None if dimension == "skill" else ["negative", "contrast_unknown"]


# H20: months positive after bereavement; stable couples have no event date.
def h20_period(transition, months):
    require(transition is None or type(transition) is bool)
    if transition is None:
        return None
    if not transition:
        require(months is None)
        return "stable"
    if months is None or months == 0:
        require(type(months) is not bool)
        return None
    require(integer(months))
    distance = abs(months)
    return ("pre_" if months < 0 else "post_") + (
        "le1" if distance <= 12 else "1_3" if distance <= 36 else "3_7" if distance <= 84 else "gt7")


def h20_score(items):
    vector(items, 7, lambda x: integer(x) and 1 <= x <= 4)
    if None in items:
        return None
    return sum((x >= 3) != (j in (4, 5)) for j, x in enumerate(items, 1))


def h20_contrast(reference, target):
    points = {
        "stable": (0, 0), "pre_gt7": (197, 5), "pre_3_7": (84, 103),
        "pre_1_3": (32, 127), "pre_le1": (-40, 442), "post_le1": (502, 448),
        "post_1_3": (422, 13), "post_3_7": (358, -251), "post_gt7": (339, -515),
    }
    def period(record):
        if record is None:
            return None
        require(isinstance(record, list) and len(record) == 2)
        return h20_period(*record)
    ref, end = period(reference), period(target)
    if ref is None or end is None:
        return None
    men, interaction = (b - a for a, b in zip(points[ref], points[end]))
    return [men, men + interaction, interaction, -15 + points[end][1]]
