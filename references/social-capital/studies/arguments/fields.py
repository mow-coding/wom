# SPDX-License-Identifier: Apache-2.0
"""Arguments about brokers, careers, students and migration. Inputs are synthetic."""
from collections import Counter
from decimal import Decimal, localcontext
from itertools import combinations
from math import exp, log

from domain import (bit, compare, distances, graph, label, mean, minus, number, require,
                    share, solve, table, whole)


def act(people, before, after, unseen, broker, flows, introduced):
    """F15, 141 and 145-146. A position between two people, and what the broker does there.

    flows holds [from, to, via] and introduced holds pairs whom the broker introduced,
    whether or not a tie followed. unseen holds pairs whose own tie before the event was not
    observed. before leaves those pairs out. after counts open pairs once the event is over.
    """
    old, new, hidden, met = (graph(people, x) for x in (before, after, unseen, introduced))
    require(broker in old and not hidden[broker] and not met[broker])
    require(all(b not in old[a] for a in people for b in hidden[a] | met[a]))
    require(all(met[a] <= old[broker] for a in people))
    passed = set()
    for a, b, via in table(flows, 3):
        require(via == broker and a != b and a in old[broker] and b in old[broker])
        passed.add(frozenset((a, b)))
    pairs = []
    for a, b in combinations(sorted(old[broker]), 2):
        if b in old[a]:
            continue
        if b in hidden[a]:
            kind = "undetermined"
        elif b in new[a]:
            kind = "catalyst" if b in met[a] else "closed without record"
        else:
            kind = ("introduced, no tie yet" if b in met[a] else "middleman" if frozenset((a, b)) in passed
                    else "position only")
        pairs.append([a, b, kind])
    later = sum(b not in new[a] for a, b in combinations(sorted(new[broker]), 2))
    return dict(pairs=pairs, before=sum(k != "undetermined" for _, _, k in pairs), after=later)


def depend(people, ties, broker):
    """F15, 144 and 149 note 4. Reliance on a broker is weaker when there is a detour.

    through adds the broker's share of the shortest paths between every two other people.
    lost counts pairs that could no longer reach each other without the broker.
    """
    adjacent = graph(people, ties)
    require(broker in adjacent)
    without = {p: adjacent[p] - {broker} for p in people if p != broker}

    def ways(start):
        steps, count = distances(adjacent, start), {start: 1}
        for p in sorted(steps, key=steps.get):
            if p != start:
                count[p] = sum(count[q] for q in adjacent[p] if steps[q] == steps[p] - 1)
        return steps, count
    middle_steps, middle = ways(broker)
    through = lost = 0
    for a, b in combinations(sorted(without), 2):
        steps, count = ways(a)
        if b not in steps:
            continue
        if broker in steps and steps[broker] + middle_steps[b] == steps[b]:
            through += count[broker] * middle[b] / count[b]
        lost += b not in distances(without, a)
    return dict(through=through, lost=lost)


def trust(brokers):
    """F15, 144, 146 and 154. Does a visible gain cost trust, and is it so in every group?

    Rows are [person, gain is visible, cohesive group, trust]. 144 says that cohesive groups
    are wary of outsiders, 146 that a visible gain invites suspicion. Setting the two side by
    side is our arrangement. The authors do not state it as one prediction.
    """
    table(brokers, 4, key=True)
    require(all(bit(g) and bit(c) and number(t) for _, g, c, t in brokers))
    cost = [minus(*(mean(t for _, g, c, t in brokers if c == k and g == v) for v in (1, 0))) for k in (1, 0)]
    return dict(cohesive=cost[0], loose=cost[1], difference=minus(*cost))


def sides(people, ties, flows):
    """F15, 150 and 153. Brokerage can join groups in exchange and keep them apart.

    Rows of people are [person, group]. Each result is [group, group, exchanges through a
    broker, direct ties without one]. Exchange with no direct tie joins two groups and
    leaves them apart.
    """
    group = dict(table(people, 2, key=True))
    require(all(map(label, group.values())))
    adjacent = graph(group, ties)
    for a, b, via in table(flows, 3):
        require(a in group and b in group and a != b and {a, b} <= adjacent.get(via, set()))
    brokers, count = {via for _, _, via in flows}, {}
    for k, pairs in enumerate(([f[:2] for f in flows], [t for t in ties if not set(t) & brokers])):
        for a, b in pairs:
            if group[a] != group[b]:
                count.setdefault(tuple(sorted((group[a], group[b]))), [0, 0])[k] += 1
    return [[*pair, *n] for pair, n in sorted(count.items())]


def leading(m):
    """The leading eigenvector of a connected network, with largest value 1.

    Two strong pairs far apart have eigenvalues that agree in more digits than a float holds.
    None means that 200 digits were not enough either.
    """
    with localcontext() as context:
        context.prec = 200
        x = [Decimal(1)] * len(m)
        for _ in range(500 if m else 0):
            # Collatz and Wielandt: the leading eigenvalue lies between the two ratios. Solving
            # with the upper one moves x toward its vector and keeps every entry positive.
            ratios = [sum(p * q for p, q in zip(row, x)) / y for row, y in zip(m, x)]
            if max(ratios) - min(ratios) <= max(ratios) * Decimal("1e-80"):
                break
            shifted = [[max(ratios) * (i == j) - n for j, n in enumerate(row)] for i, row in enumerate(m)]
            fresh = solve(shifted, x, Decimal, 0)
            if fresh is None or min(fresh) <= 0:
                return None
            x = [y / max(fresh) for y in fresh]
        else:
            if m:
                return None
        return [float(y) for y in x]


def project(credits, year):
    """C01, 264 and 267-268. Companies are linked by the film workers they share.

    Rows are [company, worker, year of the film]. The network of a year holds that year and
    the two before it, and goes with admissions in the next year. A worker who returns to a
    company counts once. centrality is the leading eigenvector with largest value 1, a scale
    the article does not state. A company that shares nobody has 0. It is None when the linked
    companies fall apart, or when 200 digits cannot tell the leading vector from the next.
    """
    table(credits, 3)
    require(all(label(c) and label(w) and whole(y) for c, w, y in credits) and whole(year))
    require(len({tuple(r) for r in credits}) == len(credits))
    crew = {}
    for c, w, y in sorted(credits):
        if year - 2 <= y <= year:
            crew.setdefault(c, set()).add(w)
    require(1 <= len(crew) <= 12)
    shared = [[a, b, len(crew[a] & crew[b])] for a, b in combinations(crew, 2) if crew[a] & crew[b]]
    linked = sorted({c for a, b, _ in shared for c in (a, b)})
    if linked and len(distances(graph(crew, [r[:2] for r in shared]), linked[0])) != len(linked):
        return dict(shared=shared, centrality=None)
    weight = {(a, b): n for x, y, n in shared for a, b in ((x, y), (y, x))}
    m = [[weight.get((a, b), 0) for b in linked] for a in linked]
    x = leading(m)
    if x is None:
        return dict(shared=shared, centrality=None)
    score = dict(zip(linked, x))
    return dict(shared=shared, centrality=[[c, score.get(c, 0)] for c in crew])


def curve(linear, squared, observed):
    """C01, Tables 5-7. Where a quadratic turns, and which observations lie beyond.

    Rows of observed are [company, year, centrality]. beyond counts [companies, company
    years]. In the later stage a few large companies return year after year.
    """
    require(number(linear) and number(squared) and table(observed, 3) and observed)
    require(all(label(c) and whole(y) and share(x) for c, y, x in observed))
    require(len({(c, y) for c, y, _ in observed}) == len(observed))
    turn = -linear / (2 * squared) if squared else None
    past = [] if turn is None else [c for c, _, x in observed if x > turn]
    low, high = (f(x for _, _, x in observed) for f in (min, max))
    return dict(turn=turn, inside=turn is not None and low < turn < high, beyond=[len(set(past)), len(past)],
                slopes=[linear + 2 * squared * x for x in (low, high)])


# Tables 6 and 7, model 3, 277-278. Coefficient and standard error of centrality and its square.
STAGES = {"2007-2011": ((2.58, 1.96), (-1.64, 1.11)), "2012-2017": ((2.15, 1.22), (-2.54, 1.38))}


def stages(period):
    """C01, 277-278. The two stages of the market, as printed.

    The authors read the first stage as an advantage of central companies, and the second
    as an advantage that turns into a burden.
    """
    require(isinstance(period, str) and period in STAGES)
    linear, squared = STAGES[period]
    return dict(linear=list(linear), squared=list(squared), turn=-linear[0] / (2 * squared[0]))


def status(casts, weight):
    """C02, 37-39. Status rises with the status of those billed below, not only their number.

    Each cast is in billing order. Everyone defers to all who are billed above. A pair counts
    once. The article states neither its weight nor the treatment of repeated pairs.
    """
    require(isinstance(casts, list) and number(weight, 0))
    chosen = {}
    for cast in casts:
        require(isinstance(cast, list) and all(map(label, cast)) and len(set(cast)) == len(cast))
        for k, name in enumerate(cast):
            chosen.setdefault(name, set()).update(cast[k + 1:])
    names = sorted(chosen)
    require(1 <= len(names) <= 12)
    # Solve score = 1 + weight * scores of those who defer. Positive scores mean that it converges.
    score = solve([[(a == b) - weight * (b in chosen[a]) for b in names] for a in names], [1] * len(names))
    require(score is not None and min(score) > 0)
    return [[a, x, len(chosen[a])] for a, x in zip(names, score)]


def record(ego, team, nominations, year):
    """C02, 39. Earlier nominations of team members, each in the craft they work in now.

    Rows of team are [person, "actor", "writer" or "director"], those of nominations
    [person, craft, year]. A writer once nominated who now acts is no nominated actor.
    """
    crafts = ("actor", "writer", "director")
    require(label(ego) and number(year))
    require(all(label(p) and c in crafts for p, c in table(team, 2)) and [ego, "actor"] in team)
    require(len({tuple(r) for r in team}) == len(team))
    require(all(label(p) and c in crafts and number(y) for p, c, y in table(nominations, 3)))
    earlier = {(p, c) for p, c, y in nominations if y < year}
    count = Counter(c for p, c in team if p != ego and (p, c) in earlier)
    return dict(actors=count["actor"], writers=count["writer"], director=count["director"] > 0)


def mediated(actors):
    """C02, 43-44. Experience and nomination, before and after comparing equal status.

    Rows are [actor, experienced, high status, nominated]. A difference that disappears fits
    mediation and also confounding by status. The order in time has to decide.
    """
    table(actors, 4, key=True)
    require(all(all(map(bit, r[1:])) for r in actors))
    return compare([[[y for _, e, s, y in actors if s == level and e == k] for k in (1, 0)] for level in (0, 1)])


def within(performances):
    """C02, 46. The same actor with and without an acclaimed team.

    Rows are [actor, acclaimed team, nominated]. raw mixes who gets into such teams with
    what the team adds. adjusted compares each actor only with themselves.
    """
    require(all(label(a) and bit(t) and bit(y) for a, t, y in table(performances, 3)))
    return compare([[[y for b, t, y in performances if b == a and t == k] for k in (1, 0)]
                    for a in sorted({r[0] for r in performances})])


def chances(base, own, team):
    """C02, 45. Status and team add on the log-odds scale and not on that of probability.

    excess is the part of the joint change in probability beyond the two separate ones. The
    model has no interaction term, so excess is no evidence that the two reinforce each other.
    """
    require(number(base, 1e-9, 1 - 1e-9) and number(own, -20, 20) and number(team, -20, 20))
    start = log(base / (1 - base))
    a, b, both = (1 / (1 + exp(-start - x)) for x in (own, team, own + team))
    return dict(own=a, team=b, both=both, excess=both - a - b + base)


def directions(students, absent, answers):
    """C04, 33-34 and 37-38. Being named as close, and naming others, for each student.

    Rows of answers are [from, to, closeness 1-4], at most five from one student. With
    somebody absent, what the others received is only a lower bound.
    """
    names = graph(students, [r[:2] for r in table(answers, 3)], directed=True)
    require(isinstance(absent, list) and set(absent) <= set(names) and len(set(absent)) == len(absent))
    require(all(whole(s) and 1 <= s <= 4 and a not in absent for a, _, s in answers))
    require(all(len(n) <= 5 for n in names.values()))
    return [[p, sum(s for _, b, s in answers if b == p),
             None if p in absent else sum(s for a, _, s in answers if a == p),
             not set(absent) - {p}] for p in students]


# Tables 2-4, 40. Separate Cox models of the first interruption. The first table entered its
# predictors by forward selection and kept one. The others are printed with p only.
FORETOLD = {
    "received closeness": (2, .025), "given closeness": (2, .075), "received consultation": (2, .052),
    "given consultation": (2, .141), "own closeness": (3, .400), "own consultation": (3, .777),
    "conversations": (4, .526), "meetings": (4, .966),
}


def foretell(measure):
    """C04, Tables 2-4. Which measures of friendship went with staying at university?

    Only being named as close was significant. model holds its coefficient, standard error
    and the hazard ratio per point, as printed. The rest has no printed coefficient.
    """
    require(isinstance(measure, str) and measure in FORETOLD)
    table_number, p = FORETOLD[measure]
    model = [-.103, .046, .902] if measure == "received closeness" else None
    return dict(table=table_number, p=p, significant=p < .05, model=model)


def waves(students, asked, answers):
    """C05, 927-937. One directed network for each kind of problem and each wave.

    Rows of asked are [wave, problem], those of answers [wave, problem, helped, helper].
    centre lists who was named most as a helper. A question that nobody answered with a name
    has no ties, and one that was not asked has no row.
    """
    names = graph(students, [])
    require(all(whole(w) and label(k) for w, k in table(asked, 2)))
    require(names and len({tuple(r) for r in asked}) == len(asked))
    require(all(r[:2] in asked for r in table(answers, 4)))
    result = []
    for wave, kind in sorted(asked, key=lambda r: r[::-1]):
        ties = [r[2:] for r in answers if r[:2] == [wave, kind]]
        names = graph(students, ties, directed=True)
        require(all(len(n) <= 5 for n in names.values()))
        received = {p: sum(b == p for _, b in ties) for p in students}
        result.append([kind, wave, len(ties), len(ties) / len(students),
                       mean(a in names[b] for a, b in ties),
                       sorted(p for p, n in received.items() if ties and n == max(received.values()))])
    return result


def alone(students, answers):
    """C05, 935 and 937. Students in no tie, by whether they had the problem at all.

    Rows of students are [student, had the problem or None], those of answers [helped, helper].
    withProblem had a problem and no tie in this class. Help from outside is not recorded.
    The authors told the cases apart in interviews.
    """
    table(students, 2, key=True)
    require(all(w is None or bit(w) for _, w in students))
    names = graph([s for s, _ in students], answers, directed=True)
    require(all(len(n) <= 5 for n in names.values()))
    linked = {p for r in answers for p in r}
    left = [(s, w) for s, w in students if s not in linked]
    return dict(noProblem=[s for s, w in left if w == 0], withProblem=[s for s, w in left if w == 1],
                unknown=[s for s, w in left if w is None])


def moves(flows, age):
    """C07, 98-105. Arrivals, departures and net moves by district, for one age group or all.

    Rows are [from, to, age group, households]. Moves inside a district are left out. age is
    None for the total, which can hide opposite movements.
    """
    require(all(label(a) and label(b) and label(g) and whole(n) for a, b, g, n in table(flows, 4)))
    require(age is None or age in {r[2] for r in flows})
    rows = [(a, b, n) for a, b, g, n in flows if age in (None, g)]
    result = []
    for area in sorted({x for r in flows for x in r[:2]}):
        inward = sum(n for a, b, n in rows if b == area != a)
        outward = sum(n for a, b, n in rows if a == area != b)
        result.append([area, inward, outward, inward - outward])
    return result


def position(areas):
    """C07, 114-115. Where people living alone are many, and where many of them move.

    Rows are [district, households, arrivals, departures]. The first is a stock and the
    others are flows of one year. Table 4 ranks the two directions separately.
    """
    table(areas, 4, key=True)
    require(areas and all(whole(n) for r in areas for n in r[1:]))
    first = {name: sorted(r[0] for r in areas if r[k] == max(x[k] for x in areas))
             for k, name in enumerate(("residents", "arrivals", "departures"), 1)}
    return dict(first, net=[[a, i - o] for a, _, i, o in areas])


RULES = {"F15.act": act, "F15.depend": depend, "F15.trust": trust, "F15.sides": sides,
         "C01.project": project, "C01.curve": curve, "C01.stages": stages,
         "C02.status": status, "C02.record": record, "C02.mediated": mediated, "C02.within": within, "C02.chances": chances,
         "C04.directions": directions, "C04.foretell": foretell,
         "C05.waves": waves, "C05.alone": alone,
         "C07.moves": moves, "C07.position": position}
