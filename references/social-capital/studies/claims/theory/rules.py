# SPDX-License-Identifier: Apache-2.0
"""Selected implications of ten arguments. Each input describes a synthetic case."""
from itertools import combinations
from statistics import mean


def require(condition):
    if not condition:
        raise ValueError("Outside the model domain")


def label(x):
    return isinstance(x, str) and bool(x)


def bit(x):
    return type(x) in (int, float) and x in (0, 1)


def score(x):
    return type(x) in (int, float) and 0 <= x <= 100 and x == int(x)


def fields(rows, size):
    require(isinstance(rows, list) and all(isinstance(row, list) and len(row) == size for row in rows))


def unique(rows):
    ids = [row[0] for row in rows]
    require(all(map(label, ids)) and len(set(ids)) == len(ids))


def pairs(rows, directed=False):
    fields(rows, 2)
    result = set()
    for a, b in rows:
        require(label(a) and label(b) and a != b)
        result.add((a, b) if directed else frozenset((a, b)))
    return result


def closure(friend_parents, contacts):
    """F06. Project each friendship onto one parent per child. Count distinct dyads."""
    eligible = pairs(friend_parents)
    closed = None if contacts is None else len(eligible & pairs(contacts))
    return dict(eligible=len(eligible), closed=closed)


def support(ties):
    """R05. Complete observations. One row per tie, one chosen support type."""
    fields(ties, 4)
    strong = providers = both = 0
    for intimate, voluntary, contexts, helps in ties:
        require(bit(intimate) and bit(voluntary) and bit(helps))
        require(score(contexts) and contexts <= 9)
        qualifies = intimate + voluntary + (contexts >= 3) >= 2
        strong += qualifies
        providers += helps
        both += qualifies * helps
    return dict(strong=strong, providers=providers, joint=both,
                helpGivenStrong=both / strong if strong else None,
                strongGivenHelp=both / providers if providers else None)


def loan(sources, received):
    """F10. Each potential lender has its own willingness and means to cover the loan.

    unlisted marks a loan that nobody on the list could have made. The list is then incomplete.
    """
    require(bit(received))
    fields(sources, 3)
    unique(sources)
    for _, willing, means in sources:
        require(bit(willing) and bit(means))
    willing_n = sum(w for _, w, _ in sources)
    can_fund = any(w and m for _, w, m in sources)
    return dict(willing=willing_n, feasible=can_fund, received=bool(received),
                unlisted=bool(received) and not can_fund)


def resources(contacts, used):
    """F11. One job search. Our status scale and maximum are illustrative."""
    fields(contacts, 2)
    unique(contacts)
    require(all(score(rank) for _, rank in contacts))
    roster = dict(contacts)
    require(used is None or label(used) and used in roster)
    return dict(reachable=max(roster.values(), default=None), mobilized=roster.get(used))


def attainment(rows):
    """F12. Exclusive routes among employed people. Descriptive contrasts only."""
    fields(rows, 2)
    groups = {"formal": [], "low": [], "high": []}
    for route, rank in rows:
        require(label(route) and route in groups and score(rank))
        groups[route].append(rank)

    def gap(left, right):
        return mean(left) - mean(right) if left and right else None

    high, low = groups["high"], groups["low"]
    return dict(between=gap(high + low, groups["formal"]), within=gap(high, low))


def dimensions(edges):
    """F17. A tie may meet both criteria. The pairs themselves are the units."""
    fields(edges, 2)
    for same_area, cross_job in edges:
        require(bit(same_area) and bit(cross_job))
    return dict(n=len(edges), local=sum(a for a, _ in edges),
                across=sum(b for _, b in edges), joint=sum(a * b for a, b in edges))


def change(before, after):
    """R13. A hypothetical panel adds identities and behavior to ego reports."""
    for wave in (before, after):
        fields(wave, 3)
        unique(wave)
        require(len(wave) <= 5 and all(bit(x) and bit(y) for _, x, y in wave))
    a, b = ({k: (x, y) for k, x, y in wave} for wave in (before, after))
    shared = a.keys() & b.keys()
    return dict(reports=[sum(y for _, y in m.values()) for m in (a, b)],
                exits=len(a.keys() - shared), entries=len(b.keys() - shared),
                behavior=sum(a[k][0] != b[k][0] for k in shared),
                reportsOnly=sum(a[k][0] == b[k][0] and a[k][1] != b[k][1] for k in shared))


def exchange(events):
    """R07. Ordered field codes for a newly met pair. No deadline defines a short tie."""
    require(isinstance(events, list))
    directions = set()
    phases = []
    ended = False
    for event in events:
        require(not ended)
        if event == "withdraw":
            require("promise" in phases and phases.count("promise") > phases.count("withdraw"))
        if event in ("A>B", "B>A"):
            directions.add(event)
            phases.append(event)
        else:
            require(event in ("close", "time", "promise", "withdraw", "end"))
            ended = event == "end"
            phases.append(event)
    return dict(phases=phases, reciprocal=len(directions) == 2,
                intensive="close" in phases and "time" in phases,
                endpoint="observed" if ended else "censored")


def perception(ego, nominations, perceived):
    """R22. Distinct directed nominations in the same bounded group and time window."""
    require(label(ego))
    recorded = pairs(nominations, True)
    reported = pairs(perceived, True)
    return dict(outgoing=sum(a == ego for a, _ in recorded),
                incoming=sum(b == ego for _, b in recorded),
                added=len(reported - recorded), omitted=len(recorded - reported))


def composition(ego, alters):
    """R03. One categorical attribute. Each alter appears once, ego excluded."""
    require(label(ego) and isinstance(alters, list) and len(alters) <= 5 and all(map(label, alters)))
    dyads = list(combinations(alters, 2))
    return dict(egoDifference=sum(x != ego for x in alters) / len(alters) if alters else None,
                pairDifference=sum(x != y for x, y in dyads) / len(dyads) if dyads else None)


RULES = {"F06": closure, "R05": support, "F10": loan, "F11": resources,
         "F12": attainment, "F17": dimensions, "R13": change, "R07": exchange,
         "R22": perception, "R03": composition}
