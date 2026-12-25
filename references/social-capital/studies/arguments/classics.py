# SPDX-License-Identifier: Apache-2.0
"""Arguments of the general works. Inputs are synthetic unless a page is cited."""
from itertools import product
from math import sqrt

from domain import (bit, compare, components, distances, graph, label, mean, minus, number,
                    require, share, table, varies, whole, written)


def sanction(affected, required, ties):
    """F06, S105-S106. Can the people harmed by an action restrain the actor?

    Rows are [person, harmed, capacity]. With numbers, connected capacities add up.
    With lists of tasks, a group needs every required task and duplicates add nothing.
    Neither rule of combination is Coleman's. ties=None means they were not observed.
    The answer is about possibility and never says that a sanction takes place.
    """
    table(affected, 3, key=True)
    by_task = isinstance(required, list)
    if by_task:
        require(required and all(map(label, required)) and len(set(required)) == len(required))
    else:
        require(number(required, 0) and required > 0)
    for _, harmed, capacity in affected:
        require(bit(harmed))
        if by_task:
            require(isinstance(capacity, list) and all(map(label, capacity)))
        else:
            require(number(capacity, 0))
    held = {person: capacity for person, harmed, capacity in affected if harmed}

    def enough(group):
        if by_task:
            return set(required) <= {task for person in group for task in held[person]}
        return sum(held[person] for person in group) >= required

    alone = sorted(person for person in held if enough([person]))
    if ties is None:
        joint = None if len(held) > 1 and enough(held) else False
    else:
        adjacent = graph([row[0] for row in affected], ties)
        joint = any(len(g) > 1 and enough(g) for g in components(held, adjacent))
    return dict(externality=bool(held), alone=alone, joint=joint,
                possible=True if alone else joint)


def credit(slips):
    """F06, S102. Obligations held, and how much can be called in.

    Rows are [debtor, slips, trustworthiness]. The product is our reading of 'depends on
    two elements'. An unknown trustworthiness leaves a range from none to all of the slips.
    """
    table(slips, 3, key=True)
    low = high = outstanding = 0
    for _, n, trust in slips:
        require(number(n, 0) and (trust is None or share(trust)))
        outstanding += n
        low += n * (0 if trust is None else trust)
        high += n * (1 if trust is None else trust)
    return dict(outstanding=outstanding, callable=[low, high])


def family(less, more, relation):
    """F06, S110 and note 4. Gain to a child when parents have more human capital.

    The product and the minimum are two complementary forms. The additive form is
    the one estimated in the article, which its note 4 contrasts with an interaction.
    """
    require(share(relation) and number(less, 0) and number(more, less))
    return dict(product=(more - less) * relation,
                minimum=min(more, relation) - min(less, relation),
                additive=more - less)


def invest(cost, own, others):
    """F06, S116-S118. A person who compares only private cost and benefit.

    An act that just breaks even is not undertaken. Amounts are compared as exact
    decimals, whatever the unit of money, so .3 equals .2 + .1. domain.written tells the limit.
    """
    require(number(cost, 0) and number(own, 0))
    require(isinstance(others, list) and all(number(x, 0) for x in others))
    alone, together = (sum(map(written, gains)) > written(cost) for gains in ([own], [own, *others]))
    return dict(alone=alone, together=together, underinvestment=together and not alone)


def structure(people, ties):
    """F02, 1363-1365 and 1373-1376. Strong ties alone, and the network with weak ties.

    Rows of ties are [person, person, 1 weak or 2 strong]. forbidden counts two strong ties
    whose outer pair has no tie. exceptions lists strong local bridges next to another
    strong tie. Each belongs to a forbidden triad, so there are at most twice as many.
    1374 supposes that every tie is strong or absent. strongForbidden counts the triads in
    that network, where a weak tie no longer closes any. At 0 its groups are cliques.
    """
    require(isinstance(people, list) and all(map(label, people)) and len(set(people)) == len(people))
    require(all(whole(s) and s in (1, 2) for _, _, s in table(ties, 3)))
    everyone = graph(people, [t[:2] for t in ties])
    strong = graph(people, [t[:2] for t in ties if t[2] == 2])
    forbidden, strong_forbidden = (sum(b < c and c not in near[b] for a in people for b in strong[a]
                                       for c in strong[a]) for near in (everyone, strong))
    exceptions = []
    for a, b, s in ties:
        if s == 2 and len(strong[a]) + len(strong[b]) > 2:
            without = {p: everyone[p] - ({b} if p == a else {a} if p == b else set()) for p in people}
            if distances(without, a).get(b, 3) > 2:
                exceptions.append(sorted([a, b]))
    groups = components(people, strong)
    return dict(forbidden=forbidden, strongForbidden=strong_forbidden, exceptions=sorted(exceptions),
                groups=sorted(map(len, components(people, everyone))),
                strongGroups=sorted(map(len, groups)),
                cliques=all(len(strong[p]) == len(g) - 1 for g in groups for p in g))


def transmission(people, ties, chance, steps):
    """F02, 1365-1366. Mean loss of transmission when one weak or one strong tie is removed.

    Every tie passes the message on independently with the same chance. This is one model
    in which more and shorter paths help. The article adopts no specific formula and
    note 8 calls the assumption open. steps=None sets no time limit.
    """
    require(isinstance(people, list) and all(map(label, people)) and len(set(people)) == len(people))
    require(len(table(ties, 3)) <= 12 and all(whole(s) and s in (1, 2) for _, _, s in ties))
    require(number(chance, 0, 1) and 0 < chance < 1 and (steps is None or whole(steps)))
    graph(people, [t[:2] for t in ties])
    total, absent = 0.0, [0.0] * len(ties)
    for state in product((0, 1), repeat=len(ties)):
        weight = 1.0
        for works in state:
            weight *= chance if works else 1 - chance
        open_ties = graph(people, [t[:2] for t, works in zip(ties, state) if works])
        reached = sum(0 < d and (steps is None or d <= steps)
                      for p in people for d in distances(open_ties, p).values()) / 2
        total += weight * reached
        for i, works in enumerate(state):
            if not works:
                absent[i] += weight * reached / (1 - chance)
    loss = [total - x for x in absent]
    return dict(pairs=total, weakLoss=mean(x for x, t in zip(loss, ties) if t[2] == 1),
                strongLoss=mean(x for x, t in zip(loss, ties) if t[2] == 2))


def contingency(categories, few):
    """F08, 345-346. Is the value of brokerage tied to peers, or to what peers indicate?

    Rows are [job category, peers, competitive frame, established legitimacy, value].
    Compares categories with at most 'few' peers with the rest, then only within equal
    competition and legitimacy. The article measured peers and argued for the other two.
    """
    table(categories, 5, key=True)
    require(whole(few))
    for _, peers, frame, legitimate, value in categories:
        require(whole(peers) and bit(frame) and bit(legitimate) and share(value))
    return compare([[[r[4] for r in categories if (r[2], r[3]) == cell and (r[1] <= few) == is_few]
                     for is_few in (True, False)] for cell in product((0, 1), repeat=2)])


def category(managers):
    """F08, 355. Value is a correlation inside a job category, not one person's gain.

    Rows are [manager, human capital, constraint, relative success]. The article holds
    differences in human capital constant. Here it is a label, and deviations are taken from
    the managers who share it. The author expects a negative correlation and calls its
    magnitude the value. slope is the difference in success per point of constraint.
    """
    table(managers, 4, key=True)
    require(all(label(h) and number(x) and number(y) for _, h, x, y in managers))
    groups = [[(x, y) for _, h, x, y in managers if h == kind] for kind in sorted({r[1] for r in managers})]
    xx = yy = xy = 0
    for g in groups:
        mx, my = mean(x for x, _ in g), mean(y for _, y in g)
        xy += sum((x - mx) * (y - my) for x, y in g)
        # Equal values leave no variation, whatever the rounding of their mean.
        xx += sum((x - mx) ** 2 for x, _ in g) if varies(x for x, _ in g) else 0
        yy += sum((y - my) ** 2 for _, y in g) if varies(y for _, y in g) else 0
    r = xy / sqrt(xx * yy) if xx and yy else None
    return dict(correlation=r, value=None if r is None else abs(r), slope=xy / xx if xx else None)


def brokerage(people, ties, ego, used):
    """F08, 342. Opportunities to connect two contacts, and those that were acted on."""
    require(isinstance(people, list) and all(map(label, people)) and len(set(people)) == len(people))
    require(ego in people)
    adjacent = graph(people, ties)
    contacts = sorted(adjacent[ego])
    holes = {(a, b) for i, a in enumerate(contacts) for b in contacts[i + 1:] if b not in adjacent[a]}
    acted = {tuple(sorted(pair)) for pair in table(used, 2)}
    require(len(acted) == len(used) and acted <= holes)
    return dict(opportunities=len(holes), used=len(acted))


def network(contacts, now, lasts):
    """F20, 21-23. Whose capital can be called on after recognition and upkeep?

    Rows are [person, ego recognises them, they recognise ego, last exchange, capital].
    A tie counts when recognition is mutual and the last exchange is at most 'lasts' old.
    That cut-off is ours. Amounts are listed because the author gives no way to add them.
    Capital that a group delegates to its representative (23-24) is not covered.
    """
    table(contacts, 5, key=True)
    require(number(now) and number(lasts, 0))
    ready, unknown = [], []
    for person, gives, gets, last, amount in contacts:
        require(all(x is None or bit(x) for x in (gives, gets)))
        require((last is None or number(last, high=now)) and number(amount, 0))
        checks = [gives, gets, None if last is None else now - last <= lasts]
        if all(checks):
            ready.append((person, amount))
        elif all(x is None or x for x in checks):
            unknown.append(person)
    return dict(ready=sorted(p for p, _ in ready), unknown=sorted(unknown),
                amounts=sorted(x for _, x in ready))


def accumulate(people, keep, rate, returns, periods):
    """F20, 22-23. Two people keep up their connections over time.

    Rows are [person, capital, labour of sociability]. Without labour only the share
    'keep' survives a period. With proportional returns the yield of labour grows with
    capital, as the author states. With equal returns it does not. Both equations are ours.
    At equal labour the gap grows only when keep + rate x labour is above 1. The author says
    that the labour yields more, not that the distance always widens.
    """
    require(len(table(people, 3, key=True)) == 2 and share(keep) and number(rate, 0, 10))
    require(all(number(k, 0) and k > 0 and number(n, 0, 10) for _, k, n in people))
    require(returns in ("proportional", "equal") and whole(periods, 50))
    paths = []
    for _, capital, labour in people:
        path = [capital]
        for _ in range(int(periods)):
            gain = rate * labour * (path[-1] if returns == "proportional" else 1)
            path.append(keep * path[-1] + gain)
        paths.append(path)
    first, second = paths
    ends = [(first[t], second[t]) for t in (0, -1)]
    return dict(paths=paths, gap=[a - b for a, b in ends], ratio=[a / b if b else None for a, b in ends])


def loan(sources, complete, received):
    """F10, 5-6 and note 2. Willing people, available means and a loan that was received.

    Rows are [possible lender, willing, has the means]. When the roster is complete, a loan
    without a listed lender who is willing and able contradicts the record and is rejected.
    """
    table(sources, 3, key=True)
    require(bit(complete) and bit(received) and all(bit(w) and bit(m) for _, w, m in sources))
    listed = any(w and m for _, w, m in sources)
    require(listed or not received or not complete)
    feasible = True if listed or received else False if complete else None
    return dict(willing=sum(w for _, w, _ in sources), feasible=feasible, received=bool(received))


def motives(repaid, guaranteed, bounded, scheduled):
    """F10, 7-9 and Figure 1. Which sources of a transfer fit the record?

    repaid is 'nobody', 'recipient' or 'community'. The other entries are 0 or 1 for a
    community guarantee, help limited to the group, and an agreed schedule. None is
    unknown and keeps every compatible source. Mixed motives are common in practice.
    7 discusses a schedule under market exchange, and 9 a bank loan that the community backs.
    Portes does not say what holds when both are present. Here the guarantee comes first.
    """
    require(repaid in ("nobody", "recipient", "community", None))
    require(all(x is None or bit(x) for x in (guaranteed, bounded, scheduled)))
    found = set()
    for r in (repaid,) if repaid else ("nobody", "recipient", "community"):
        for g, b, s in product(*[(0, 1) if x is None else (x,) for x in (guaranteed, bounded, scheduled)]):
            if r == "nobody":
                found.add("bounded solidarity" if b else "value introjection")
            elif r == "community" or g:
                found.add("enforceable trust")
            else:
                found.add("market exchange" if s else "reciprocity")
    return sorted(found)


def hiring(members, outsiders, jobs, restricted):
    """F10, 15. The same closure that helps members excludes others. Chances of a job."""
    require(whole(members) and whole(outsiders) and whole(jobs) and bit(restricted))
    eligible = members if restricted else members + outsiders
    chance = min(1, jobs / eligible) if eligible else 0
    return dict(members=chance if members else None,
                outsiders=None if not outsiders else 0 if restricted else chance)


def claim(definition, outcomes, measured, rivals, origin):
    """F10, 20-21. Four cautions before social capital can explain an outcome.

    definition and outcomes list what each was measured by. measured holds the times of
    cause and effect. rivals and origin record whether each was examined. The rule compares
    names only. Whether two names stand for one thing is for the reader to judge.
    """
    for items in (definition, outcomes):
        require(isinstance(items, list) and items and all(map(label, items)))
    require(measured is None or isinstance(measured, list) and len(measured) == 2 and all(map(number, measured)))
    require(all(x is None or bit(x) for x in (rivals, origin)))
    checks = [not set(definition) & set(outcomes),
              None if measured is None else measured[0] < measured[1],
              None if rivals is None else bool(rivals), None if origin is None else bool(origin)]
    ready = False if False in checks else None if None in checks else True
    return dict(separate=checks[0], ordered=checks[1], rivals=checks[2], origin=checks[3], ready=ready)


def access(contacts, used):
    """F11, 471-472 and 479. Resources within reach, and the contact who was used."""
    table(contacts, 2, key=True)
    status = dict(contacts)
    require(all(number(x, 0) for x in status.values()) and (used is None or used in status))
    values = status.values()
    return dict(highest=max(values, default=None), count=len(status),
                range=max(values) - min(values) if status else None, used=status.get(used))


# Figure 1, 473. Directed arrows with the printed sign. The two-way link between
# education and origin has no direction and is left out.
FIGURE = [("origin", "network", 1), ("education", "network", 1), ("extensity", "network", 1),
          ("network", "tie", -1), ("network", "contact", 1), ("education", "contact", 1),
          ("tie", "contact", -1), ("education", "attained", 1), ("network", "attained", 1),
          ("contact", "attained", 1)]


def routes(start, end):
    """F11, Figure 1. Directed routes between two variables and the sign of each.

    Signs multiply along a route. The figure gives no sizes, so no total is computed.
    """
    known = {x for a, b, _ in FIGURE for x in (a, b)}
    require(start in known and end in known and start != end)
    found, open_routes = [], [([start], 1)]
    while open_routes:
        path, sign = open_routes.pop()
        for a, b, s in FIGURE:
            if a == path[-1]:
                (found if b == end else open_routes).append((path + [b], sign * s))
    return sorted([">".join(path), sign] for path, sign in found)


def propositions(searches):
    """F11, 470-471 and 481-482. The three propositions, each tested on its own.

    Rows are [person, high origin, weak tie, high-status contact, attained status]. Tie and
    contact are both None when no contact was used. resources and tie compare people of
    equal origin. informal compares users of any contact with the others.
    """
    table(searches, 5, key=True)
    for _, origin, weak, contact, attained in searches:
        require(bit(origin) and number(attained, 0))
        require(weak is None and contact is None or bit(weak) and bit(contact))
    users = [r for r in searches if r[3] is not None]

    def within(split, outcome):
        return compare([[[r[outcome] for r in users if r[1] == o and r[split] == k] for k in (1, 0)]
                        for o in (0, 1)])
    return dict(resources=within(3, 4), tie=within(2, 3),
                position=minus(*(mean(r[3] for r in users if r[1] == o) for o in (1, 0))),
                informal=minus(mean(r[4] for r in users), mean(r[4] for r in searches if r[3] is None)))


def process(resource, invested, mobilized, returned):
    """F12, chapter 1, page 3. Capital is a resource invested and mobilized for a return.

    returned is None when the return was not observed. An expected return is not one that
    was received. Chapter 6 was not available, so its measures are not represented here.
    """
    require(all(map(bit, (resource, invested, mobilized))) and (returned is None or bit(returned)))
    require(resource or not invested)
    require(invested or not mobilized)
    require(mobilized or not returned)
    return dict(capital=bool(invested and mobilized), processed=int(invested + mobilized),
                returned=None if returned is None else bool(returned))


def spillover(people, own, shared):
    """F17, chapter 1. Private and public returns for people who live in the same place.

    Rows are [person, area, ties]. A person receives own x their ties and shared x the ties
    of the others in the area. Both weights are ours. An unknown area with ties leaves
    every shared return undetermined.
    """
    table(people, 3, key=True)
    require(number(own, 0) and number(shared))
    require(all((a is None or label(a)) and whole(n) for _, a, n in people))
    lost = shared != 0 and any(a is None and n for _, a, n in people)
    result = []
    for person, area, n in people:
        others = sum(m for q, a, m in people if a == area and q != person)
        known = not lost and (area is not None or shared == 0)
        result.append([person, own * n + shared * others if known else None])
    return result


def reciprocity(events, person):
    """F17, chapter 1. What a person expects when helping, and who helped them afterwards.

    Events are [giver, receiver, expects] in order of time. expects is "receiver" when a
    return from that person is expected (specific), "anyone" when the giver trusts that
    somebody will help some day (generalized), and None when it was not recorded. The norm
    lies in the expectation. Who came later is a separate fact, and any pair can occur.
    Each result counts [receiver helped later, only somebody else did, nobody yet].
    """
    require(label(person))
    require(all(label(a) and label(b) and a != b and e in ("receiver", "anyone", None)
                for a, b, e in table(events, 3)))
    result = dict(specific=[0, 0, 0], generalized=[0, 0, 0], unknown=[0, 0, 0])
    kinds = {"receiver": "specific", "anyone": "generalized", None: "unknown"}
    for i, (giver, receiver, expects) in enumerate(events):
        if giver == person:
            later = {a for a, b, _ in events[i + 1:] if b == person}
            result[kinds[expects]][0 if receiver in later else 1 if later else 2] += 1
    return result


def membership(start, leaving, joining):
    """F17, chapter 1. Members over time with a constant rate of leaving and given entries."""
    require(number(start, 0) and share(leaving))
    require(isinstance(joining, list) and all(number(x, 0) for x in joining))
    path = [start]
    for new in joining:
        path.append(path[-1] * (1 - leaving) + new)
    peak = next(t for t, x in enumerate(path) if x >= max(path) - 1e-9)
    return dict(path=path, peak=peak)


RULES = {"F06.sanction": sanction, "F06.credit": credit, "F06.family": family, "F06.invest": invest,
         "F02.structure": structure, "F02.transmission": transmission,
         "F08.contingency": contingency, "F08.category": category, "F08.brokerage": brokerage,
         "F20.network": network, "F20.accumulate": accumulate,
         "F10.loan": loan, "F10.motives": motives, "F10.hiring": hiring, "F10.claim": claim,
         "F11.access": access, "F11.routes": routes, "F11.propositions": propositions,
         "F12.process": process,
         "F17.spillover": spillover, "F17.reciprocity": reciprocity, "F17.membership": membership}
