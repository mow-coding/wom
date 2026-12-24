# SPDX-License-Identifier: Apache-2.0
"""Synthetic, conditional comparisons. See the guide for evidence and limitations."""
from collections import Counter
from math import exp, isfinite


def require(condition):
    if not condition:
        raise ValueError("outside the case domain")


def count(value):
    return type(value) in (int, float) and 0 <= value < 2**53 and value == int(value)


def names(items):
    require(isinstance(items, list) and all(isinstance(x, str) and x for x in items))
    require(len(set(items)) == len(items))


def opportunities(tasks, direct_before, direct_after, introductions):
    """F15. Same two parties and intermediary. A task is a purpose, not a person."""
    for labels in (tasks, direct_before, direct_after, introductions):
        names(labels)
        require(set(labels) <= set(tasks))
    before = set(tasks) - set(direct_before)
    after = set(tasks) - set(direct_after)
    closed = before - after
    return dict(openBefore=len(before), openAfter=len(after),
                closed=len(closed), introducedAndClosed=len(closed & set(introductions)))


def support(linear, squared, low, high, lag):
    """C01. Classify an assumed quadratic on the observed interval."""
    require(all(type(v) in (int, float) and isfinite(v) for v in [linear, squared, low, high]))
    require(0 <= low < high and squared <= 0 and count(lag))
    if lag != 1:
        return None
    left, right = (linear + 2 * squared * x for x in (low, high))
    require(isfinite(left) and isfinite(right))
    if left > 0 > right:
        return "interior peak"
    if left > 0:
        return "increasing"
    return "decreasing" if right < 0 else "flat"


def billing(actor, history, current, peers, writers, director):
    """C02. Historical rows are [years ago, ordered billing]. One arc per film-pair."""
    names(current)
    require(actor in current and all(count(x) for x in (peers, writers)))
    require(peers < len(current) and isinstance(director, bool))
    incoming = 0
    for years, cast in history:
        require(count(years))
        names(cast)
        if 1 <= years <= 5 and actor in cast:
            incoming += len(cast) - cast.index(actor) - 1
    eligible = current.index(actor) < 10
    shift = 0.163 * peers + 0.359 * writers + 1.224 * director
    return dict(incoming=incoming, eligible=eligible, teamLogOdds=shift if eligible else None)


def retention(incoming, terms):
    """C04. At most one row per nominator. True means enrolled at that follow-up."""
    names([who for who, _ in incoming])
    weights = [rating for _, rating in incoming]
    require(all(x is None or (count(x) and 1 <= x <= 4) for x in weights))
    require(all(isinstance(t, bool) for t in terms))
    score = None if None in weights else sum(weights)
    event = False in terms
    return dict(n=len(weights), score=score,
                relativeHazard=None if score is None else exp(-0.103 * score),
                time=terms.index(False) + 1 if event else len(terms), event=event)


def nominations(study, friendship, ranks):
    """C05. Row i lists recipients named by student i. Both layers share a roster."""
    require(count(ranks) and ranks > 0 and len(study) == len(friendship))

    def top(layer):
        received = Counter()
        for i, nominees in enumerate(layer):
            require(isinstance(nominees, list) and len(nominees) <= 5)
            require(all(count(j) and j < len(layer) and j != i for j in nominees))
            require(len(nominees) == len(set(nominees)))
            received.update(nominees)
        levels = sorted(set(received.values()), reverse=True)[:int(ranks)]
        return {j for j in received if received[j] in levels}

    a, b = top(study), top(friendship)
    return dict(study=sorted(a), friendship=sorted(b), overlap=sorted(a & b))


def destinations(flows, threshold):
    """C06. Fully observed matrix, rows are origins. Two-step paths omit returns."""
    require(count(threshold) and threshold > 0)
    for i, row in enumerate(flows):
        require(len(row) == len(flows) and all(map(count, row)) and row[i] == 0)
    ids = range(len(flows))
    origins = [{i for i in ids if flows[i][j] >= threshold} for j in ids]
    totals = [sum(col) for col in zip(*flows)]
    require(all(map(count, totals)))
    return [dict(students=totals[j], origins=len(origins[j]),
                 paths=sum(len(origins[k] - {j}) for k in origins[j])) for j in ids]


def moves(city, focal, rows, include_external):
    """C07. Aggregated [from, to, head-only filing, count] records."""
    names(city)
    require(focal in city and isinstance(include_external, bool))
    arrivals = departures = 0
    for origin, destination, head_only, n in rows:
        require(all(isinstance(x, str) and x for x in (origin, destination)))
        require(isinstance(head_only, bool) and count(n))
        if not head_only or origin == destination:
            continue
        if not include_external and (origin not in city or destination not in city):
            continue
        if destination == focal:
            arrivals += n
        if origin == focal:
            departures += n
    require(count(arrivals) and count(departures))
    return dict(inbound=arrivals, outbound=departures, net=arrivals - departures)


RULES = {"F15": opportunities, "C01": support, "C02": billing, "C04": retention,
         "C05": nominations, "C06": destinations, "C07": moves}
