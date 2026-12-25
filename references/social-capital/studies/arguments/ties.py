# SPDX-License-Identifier: Apache-2.0
"""Arguments about how relationships form, differ and end. Inputs are synthetic."""
from math import exp

from domain import (bit, compare, graph, jointly, label, mean, minus, number, require, share, table,
                    whole, written)


def forward(rows, view, reference):
    """R13, 1603-1608. Earlier worldview and later friends, given the earlier friends.

    Rows are [person, worldview at 1, friends at 1, friends at 2], friends counted from
    0 to 5. The article fits a Poisson model with a lagged outcome and other controls.
    Here people with the same earlier count are compared directly. A person who was not
    followed up has None and is reported as missing.
    """
    table(rows, 4, key=True)
    require(label(view) and label(reference) and view != reference)
    for _, w, y1, y2 in rows:
        require(label(w) and whole(y1, 5) and (y2 is None or whole(y2, 5)))
    groups = [[[y2 for _, w, y1, y2 in rows if w == v and y1 == level and y2 is not None]
               for v in (view, reference)] for level in range(6)]
    return dict(compare(groups), missing=sum(r[3] is None for r in rows))


def reverse(rows, view):
    """R13, 1608-1610. Earlier friends and later worldview, given the earlier worldview.

    Rows are [person, worldview at 1, friends at 1, worldview at 2]. The difference is in
    the share that later reports the view, between people with and without such friends.
    """
    table(rows, 4, key=True)
    require(label(view))
    for _, w1, y1, w2 in rows:
        require(label(w1) and whole(y1, 5) and (w2 is None or label(w2)))
    groups = [[[w2 == view for _, w1, y1, w2 in rows
                if w1 == earlier and (y1 > 0) == some and w2 is not None]
               for some in (True, False)] for earlier in sorted({r[1] for r in rows})]
    return dict(compare(groups), missing=sum(r[3] is None for r in rows))


# Table 1, 1606. Coefficient and whether p < .05 against the community response.
WORLDVIEW = {
    "substances": {"expressive": (.129, True), "utilitarian": (.080, False), "theistic": (-.211, True)},
    "trouble": {"expressive": (.203, True), "utilitarian": (.077, False), "theistic": (-.226, True)},
    "volunteering": {"expressive": (-.305, True), "utilitarian": (-.303, True), "theistic": (.027, False)},
}


def published(outcome, view, other):
    """R13, Table 1. Ratio of expected counts between two worldviews.

    The article tests each response against the community response. For any other pair
    the standard error of the difference was not published, so differs is None.
    """
    require(outcome in WORLDVIEW and view != other)
    row = dict(WORLDVIEW[outcome], community=(0, None))
    require(view in row and other in row)
    differs = row[view][1] if other == "community" else row[other][1] if view == "community" else None
    return dict(ratio=exp(row[view][0] - row[other][0]), differs=differs)


# Table 2, 1610. Multinomial logit for worldview at wave 2 against the community response.
# Coefficients for the expressive, utilitarian and theistic responses with their asterisks,
# then the joint Wald test of the three. An empty mark is not significant at .05.
WAVE2 = {
    "expressivist": (1.106, "***", .876, "***", .025, "", "***"),
    "utilitarian": (.534, "**", .848, "***", .205, "", "**"),
    "theistic": (.553, "**", .733, "**", 1.242, "***", "***"),
    "moral relativist": (.225, "", -.120, "", -.391, "**", "***"),
    "friends using substances": (-.009, "", -.081, "", .015, "", ""),
    "friends in trouble": (-.006, "", -.172, "", -.067, "", ""),
    "friends volunteering": (.049, "", -.020, "", .082, "", ""),
    "friends of the same religion": (.018, "", -.040, "", .058, "", ""),
    "adult network closure": (-.162, "**", -.168, "*", .061, "", "**"),
    "dating": (.035, "", .034, "", -.150, "", ""),
    "number of friends": (.177, "", .270, "*", -.028, "", ""),
}


def second(predictor):
    """R13, 1608-1610 and Table 2. What went with the later worldview.

    The three measures of what friends do were not significant. Dense ties among the adults
    around a teenager went with fewer individualist responses.
    """
    require(isinstance(predictor, str) and predictor in WAVE2)
    row = WAVE2[predictor]
    return dict(expressive=[row[0], row[1]], utilitarian=[row[2], row[3]], theistic=[row[4], row[5]], joint=row[6])


def together(people):
    """R03, 356-359. Opportunity, preference and ability for one outcome at a time.

    Rows are [person, opportunity, preference, ability, outcome], the first three high or low.
    """
    table(people, 5, key=True)
    require(all(all(map(bit, r[1:4])) and number(r[4]) for r in people))
    return jointly(people, ("opportunity", "preference", "ability"))


# Table 2, 370. Coefficients with p < .05 in the three groups of predictors.
RELATED = {
    "known": (["black", -1], ["hispanic", -1], ["extroversion", 1]),
    "discuss": (["black", -1], ["female", -1], ["hispanic", -1], ["extroversion", 1]),
    "density": (["asian", -1], ["extroversion", 1], ["quality", 1]),
    "sex": (["age squared", 1], ["female", -1]),
    "race": (["asian", 1], ["black", 1], ["hispanic", 1], ["native", -1], ["other", 1],
             ["openness", 1], ["accuracy", 1]),
    "age": (["asian", -1], ["extroversion", -1]),
}
PREFERENCE, ABILITY = {"extroversion", "openness"}, {"quality", "accuracy"}


def related(outcome):
    """R03, Table 2. Which predictors were significant for one of six outcomes, with sign.

    A predictor that is absent was not significant. unmarked holds a coefficient printed
    without an asterisk although it is many times its standard error, -0.05 (0.007).
    """
    require(isinstance(outcome, str) and outcome in RELATED)
    groups = dict(opportunity=[], preference=[], ability=[])
    for name, sign in RELATED[outcome]:
        kind = "preference" if name in PREFERENCE else "ability" if name in ABILITY else "opportunity"
        groups[kind].append([name, sign])
    return dict(groups, unmarked=[["openness", -1]] if outcome == "density" else [])


CLOSENESS = {"friends": 1, "family": .75, "acquaintances": .5, "strangers": 0, "dislike": 0}


def density(pairs):
    """R03, 368. Closeness among a person's contacts. None means that ego does not know."""
    require(isinstance(pairs, list) and all(p is None or p in CLOSENESS for p in pairs))
    known = [CLOSENESS[p] for p in pairs if p is not None]
    return dict(density=mean(known), missing=len(pairs) - len(known),
                ifZero=sum(known) / len(pairs) if pairs else None)


def order(people):
    """R03, 367 and 371. A treatment cannot change an answer given before it.

    Rows are [person, treated, network asked first, outcome]. before is the difference when
    the network was reported first. It shows chance or imbalance. Only the difference
    between the two orders can speak for an effect of the treatment.
    """
    table(people, 4, key=True)
    require(all(bit(t) and bit(first) and number(y) for _, t, first, y in people))

    def gap(asked):
        return minus(*(mean(y for _, t, first, y in people if first == asked and t == k) for k in (1, 0)))
    before, after = gap(1), gap(0)
    return dict(before=before, after=after, interaction=minus(after, before))


def available(population, own, contacts):
    """R03, 371 and note 21. Diversity expected from who is there to be met.

    population holds [group, size] and includes the person. The expectation is for contacts
    drawn at random from everyone else. Nobody can name more members than a group has.
    """
    table(population, 2, key=True)
    sizes = dict(population)
    require(all(whole(n) for n in sizes.values()) and sizes.get(own, 0) >= 1 and sum(sizes.values()) > 1)
    require(isinstance(contacts, list) and all(isinstance(c, str) and c in sizes for c in contacts))
    require(all(contacts.count(g) <= n - (g == own) for g, n in sizes.items()))
    observed = mean(c != own for c in contacts)
    expected = (sum(sizes.values()) - sizes[own]) / (sum(sizes.values()) - 1)
    return dict(observed=observed, expected=expected, excess=minus(observed, expected))


def explain(relations):
    """R05, 559-560 and 573. Strength, parent-child ties and women, compared together.

    Rows are [tie, strong, parent and adult child, woman, helps] for one kind of support.
    The first two describe the relationship and the third the network member.
    """
    table(relations, 5, key=True)
    require(all(all(map(bit, r[1:])) for r in relations))
    return jointly(relations, ("strength", "parentChild", "woman"))


def supply(kinds):
    """R05, 580. Supporters of each kind are the number of ties times the share who help.

    50 ties of which .58 help equal 29 of which all do. Both are then named as largest.
    The two rankings compare exact decimals. supply and total are ordinary floats.
    """
    table(kinds, 3, key=True)
    require(kinds and all(whole(n) and share(p) for _, n, p in kinds))
    amounts = [[kind, n * p] for kind, n, p in kinds]
    exact = [(kind, written(p), written(n) * written(p)) for kind, n, p in kinds]
    likeliest, largest = (sorted(r[0] for r in exact if r[k] == max(e[k] for e in exact)) for k in (1, 2))
    return dict(supply=amounts, total=sum(x for _, x in amounts), likeliest=likeliest, largest=largest)


KIN = ("none", "not asked", "refused", "helped")


def kin(requests):
    """R07, 1306-1311. Why help from kin did not come. None means nothing was recorded.

    'none' is no such relative. Counting 'not asked' as a refusal would hide the shame and
    the expected lecture that keep people from asking.
    """
    table(requests, 2, key=True)
    require(all(s is None or s in KIN for _, s in requests))
    count = {k: sum(s == k for _, s in requests) for k in KIN}
    asked = count["refused"] + count["helped"]
    return dict(none=count["none"], notAsked=count["not asked"], refused=count["refused"],
                helped=count["helped"], unknown=sum(s is None for _, s in requests),
                helpedIfAsked=count["helped"] / asked if asked else None)


def disposable(new, intimacy, copresence, exchange, trust, start, end, seen):
    """R07, 1311 and 1328-1329. Attributes that usually move together, kept apart.

    The first five entries are field judgements, 1 high, 0 low, None unknown. candidate uses
    the author's description. A short life is usual and not required, so it is reported
    separately. Times are in days and seen is the last day of observation. apart is None
    while an attribute is unknown and the others agree.
    """
    require(all(x is None or bit(x) for x in (new, intimacy, copresence, exchange, trust)))
    require(number(start) and number(seen, start) and (end is None or number(end, start, seen)))
    needed = [new, intimacy, copresence, exchange]
    candidate = False if 0 in needed else None if None in needed else True
    four = {intimacy, copresence, exchange, trust}
    return dict(candidate=candidate, days=(seen if end is None else end) - start,
                ended=end is not None, apart=True if {0, 1} <= four else None if None in four else False)


def baselines(people, ties):
    """R08, 419 and note 5. Similar ties beyond chance, for two sets of possible contacts.

    Rows are [person, category, unit]. whole allows every pair. within allows pairs in one
    unit, all with the same chance of a tie whichever unit they are in, and leaves out the
    ties between units, which crossing counts.
    """
    table(people, 3, key=True)
    require(all(label(c) and label(u) for _, c, u in people))
    who = {p: (c, u) for p, c, u in people}
    adjacent = graph(who, ties)
    pairs = [(a, b) for i, (a, _, _) in enumerate(people) for b, _, _ in people[i + 1:]]
    result = {}
    for name, allowed in (("whole", pairs), ("within", [p for p in pairs if who[p[0]][1] == who[p[1]][1]])):
        tied = [p for p in allowed if p[1] in adjacent[p[0]]]
        observed, expected = (mean(who[a][0] == who[b][0] for a, b in x) for x in (tied, allowed))
        result[name] = dict(observed=observed, expected=expected, excess=minus(observed, expected))
    crossing = sum(who[a][1] != who[b][1] for a, b in ties)
    return dict(result, crossing=crossing)


def turnover(ties):
    """R08, 435-438. Every tie ever formed, as [same category, has ended].

    A cross-section shows only 'remaining'. Different values of formed and of the two rates
    of ending can produce the same one.
    """
    require(all(bit(s) and bit(e) for s, e in table(ties, 2)))
    return dict(formed=mean(s for s, _ in ties), remaining=mean(s for s, e in ties if not e),
                endedSame=mean(e for s, e in ties if s), endedDifferent=mean(e for s, e in ties if not s))


def consolidation(pairs):
    """R08, 419 note 5 and 431. Similarity on one attribute that comes from another.

    Rows are [same on A, same on B, tied] for possible pairs. The difference is in the share
    of pairs with a tie. adjusted compares pairs that are equal on B.
    """
    require(all(all(map(bit, r)) for r in table(pairs, 3)))
    return compare([[[t for a, b, t in pairs if a == k and b == same] for k in (1, 0)] for same in (0, 1)])


def synthesis(findings, trait, measure):
    """R22, Table 2 and its notes. Results for one trait and one network measure.

    Rows are [study, part, trait, measure, '+', '-' or 'ns']. One study can report more than
    one result, for other kinds of contact or another design, and part names which. Study 4
    has both '+' and 'ns' for extroversion and the make-up of the personal network. Studies
    are not pooled. For the whole table, no row means that nobody assessed the pair.
    """
    table(findings, 5)
    require(all(all(map(label, f)) and f[4] in ("+", "-", "ns") for f in findings))
    require(len({tuple(f[:4]) for f in findings}) == len(findings) and label(trait) and label(measure))
    rows = [f for f in findings if (f[2], f[3]) == (trait, measure)]
    found = [f[4] for f in rows]
    plus, minus_, ns = (found.count(x) for x in ("+", "-", "ns"))
    reading = ("not assessed" if not found else "conflicting" if plus and minus_
               else "not significant" if ns == len(found) else "mixed" if ns
               else "positive" if plus else "negative")
    return dict(studies=len({f[0] for f in rows}), positive=plus, negative=minus_, ns=ns, reading=reading)


def formation(people, before, after):
    """R22, 8 and 16. New nominations and nominations that last, by level of a trait.

    Rows of people are [person, high on the trait]. formed is the share of absent
    nominations that appear, kept the share of earlier ones that remain.
    """
    table(people, 2, key=True)
    require(all(bit(h) for _, h in people))
    waves = [graph([p for p, _ in people], w, directed=True) for w in (before, after)]
    result = {}
    for name, level in (("high", 1), ("low", 0)):
        pairs = [(a, b) for a, h in people if h == level for b, _ in people if a != b]
        result[name] = dict(formed=mean(b in waves[1][a] for a, b in pairs if b not in waves[0][a]),
                            kept=mean(b in waves[1][a] for a, b in pairs if b in waves[0][a]))
    return result


RULES = {"R13.forward": forward, "R13.reverse": reverse, "R13.published": published,
         "R13.second": second,
         "R03.together": together, "R03.related": related, "R03.density": density,
         "R03.order": order, "R03.available": available,
         "R05.explain": explain, "R05.supply": supply,
         "R07.kin": kin, "R07.disposable": disposable,
         "R08.baselines": baselines, "R08.turnover": turnover, "R08.consolidation": consolidation,
         "R22.synthesis": synthesis, "R22.formation": formation}
