# SPDX-License-Identifier: Apache-2.0
"""Arguments about neighbourhoods, relationships and health. Inputs are synthetic."""
from itertools import combinations, product
from math import exp, sqrt

from domain import (bit, compare, components, distances, graph, jointly, label, mean, minus, number,
                    require, table, varies, whole)


def clustering(people, ties, distance):
    """C12, methods. Do smokers have more smoking contacts than after reallocation?

    The network and the number of smokers stay fixed while their places change. Every
    placement is enumerated here. The article drew random ones. asClustered is the share
    of placements with at least the observed probability.
    """
    table(people, 2, key=True)
    require(1 <= len(people) <= 12 and all(bit(s) for _, s in people))
    require(whole(distance) and distance >= 1)
    names = [p for p, _ in people]
    adjacent = graph(names, ties)
    pairs = [(a, b) for a in names for b, d in distances(adjacent, a).items() if d == distance]

    def chance(smokers):
        contacts = [b in smokers for a, b in pairs if a in smokers]
        return mean(contacts)

    smokers = {p for p, s in people if s}
    observed = chance(smokers)
    if observed is None:
        return dict(observed=None, expected=None, excess=None, asClustered=None)
    placed = [chance(set(c)) for c in combinations(names, len(smokers))]
    placed = [x for x in placed if x is not None]
    expected = mean(placed)
    return dict(observed=observed, expected=expected,
                excess=observed / expected - 1 if expected else None,
                asClustered=mean(x >= observed - 1e-12 for x in placed))


def direction(people, nominations):
    """C12, nominated friends. Quitting by who named whom, in the same or the prior interval.

    Rows are [person, smokes at 0, at 1, at 2]. Tables count [both quit, ego only,
    alter only, neither]. 'same' compares both changes from 1 to 2 when both smoke at 1.
    'prior' compares the alter's change from 0 to 1 with the ego's change from 1 to 2.
    Plain counts. The article fits logistic models of the ego's smoking now on the alter's
    smoking now and before and the ego's before, for ties present at both examinations.
    """
    table(people, 4, key=True)
    require(all(bit(x) for row in people for x in row[1:]))
    state = {row[0]: row[1:] for row in people}
    names = graph(state, nominations, directed=True)
    result = {}
    for role in ("named", "namedBy", "mutual"):
        pairs = []
        for i in names:
            for j in names[i]:
                if i in names[j]:
                    pairs += [(i, j)] if role == "mutual" else []
                elif role != "mutual":
                    pairs.append((i, j) if role == "named" else (j, i))
        tables = {"same": [0] * 4, "prior": [0] * 4}
        for ego, alter in pairs:
            e, a = state[ego], state[alter]
            if e[1] and a[1]:
                tables["same"][int(2 * e[2] + a[2])] += 1
            if e[1] and a[0]:
                tables["prior"][int(2 * e[2] + a[1])] += 1
        # Index 2*ego + alter with 0 meaning quit gives both, ego only, alter only, neither.
        result[role] = {}
        for lag, (both, ego_only, alter_only, neither) in tables.items():
            after_quit = both / (both + alter_only) if both + alter_only else None
            after_none = ego_only / (ego_only + neither) if ego_only + neither else None
            result[role][lag] = dict(table=[both, ego_only, alter_only, neither],
                                     difference=minus(after_quit, after_none))
    return result


def collective(people, before, after):
    """C12, group cessation. Do whole clusters of smokers leave, or their members one by one?"""
    table(people, 3, key=True)
    require(people and all(bit(x) for row in people for x in row[1:]))
    names = [row[0] for row in people]
    waves = []
    for column, ties in ((1, before), (2, after)):
        smokers = [row[0] for row in people if row[column]]
        waves.append(components(smokers, graph(names, ties)))
    still = {row[0] for row in people if row[2]}
    kept = [sum(p in still for p in group) for group in waves[0]]
    return dict(prevalence=[sum(map(len, w)) / len(names) for w in waves],
                sizes=[sorted(map(len, w)) for w in waves],
                meanSize=[mean(map(len, w)) for w in waves],
                whole=sum(k == 0 for k in kept),
                partial=sum(0 < k < len(g) for k, g in zip(kept, waves[0])))


def position(people, ties):
    """C12, centrality. Mean eigenvector centrality of smokers and others, largest value 1."""
    table(people, 2, key=True)
    require(2 <= len(people) <= 12 and all(bit(s) for _, s in people))
    names = [p for p, _ in people]
    adjacent = graph(names, ties)
    require(len(distances(adjacent, names[0])) == len(names))
    score = dict.fromkeys(names, 1.0)
    for _ in range(3000):
        # Adding the person's own score keeps the iteration from alternating.
        fresh = {p: score[p] + sum(score[q] for q in adjacent[p]) for p in names}
        top = max(fresh.values())
        score = {p: x / top for p, x in fresh.items()}
    smokers, others = (mean(score[p] for p, s in people if s == k) for k in (1, 0))
    return dict(smokers=smokers, others=others, difference=minus(smokers, others))


def explanations(mechanism, error):
    """C12, three explanations of clustering, each as our smallest two-person world.

    observed is the share of tied pairs in the same state. assignedTies pairs people at
    random. separateSettings gives each person an independent environment. contactEffect
    changes A's smoking while everything else stays as it was.
    """
    require(mechanism in ("selection", "shared", "influence") and number(error, 0, 0.5))

    def same(random_ties, separate):
        agree = total = 0.0
        for u, v, a0, b0, slip in product((0, 1), repeat=5):
            weight = error if slip else 1 - error
            a, b = a0, b0
            if mechanism == "shared":
                a, b = u, (v if separate else u) ^ slip
            elif mechanism == "influence":
                b = a ^ slip
            elif not random_ties:
                # A tie forms between unlike people only in the exceptional case.
                weight *= (a == b) != bool(slip)
            total += weight
            agree += weight * (a == b)
        return agree / total

    effect = 1 - 2 * error if mechanism == "influence" else 0
    return dict(observed=same(False, False), assignedTies=same(True, False),
                separateSettings=same(False, True), contactEffect=effect)


def composition(people):
    """C09 and C11, 61 note 1 and 80-81. Do places differ beyond the people who live there?

    Rows are [person, lives in place 1 rather than 0, personal group, outcome]. adjusted
    compares people of the same group. What remains is a candidate for a contextual effect.
    It may still come from personal traits that were not measured.
    """
    table(people, 4, key=True)
    require(all(bit(a) and label(g) and bit(y) for _, a, g, y in people))
    return compare([[[y for _, a, g, y in people if g == group and a == k] for k in (1, 0)]
                    for group in sorted({r[2] for r in people})])


def pathway(inequality_distrust, inequality_deaths, distrust_deaths):
    """C22, 1496, cited by the chapter C09. Inequality, distrust and deaths across states.

    Standardized paths from three correlations between places, with distrust in the middle.
    They describe places. Nothing follows about one person in them.
    """
    a, c, b = inequality_distrust, inequality_deaths, distrust_deaths
    require(all(number(r, -1, 1) for r in (a, b, c)) and a * a < 1)
    require(1 + 2 * a * b * c - a * a - b * b - c * c >= -1e-12)
    direct, second = (c - a * b) / (1 - a * a), (b - a * c) / (1 - a * a)
    return dict(direct=direct, second=second, through=a * second)


def control(places):
    """C23, 150-153 and 157. Dense ties are not control, and control needs no dense ties.

    Rows are [place, dense ties, cohesion, shared expectation of control, events]. Efficacy
    is high here only when cohesion and expectation both are. The book uses a scale.
    """
    table(places, 5, key=True)
    require(all(all(map(bit, r[1:4])) and number(r[4], 0) for r in places))
    rows = [(t, c * e, y) for _, t, c, e, y in places]
    return dict(efficacy=compare([[[y for t, e, y in rows if t == s and e == k] for k in (1, 0)] for s in (0, 1)]),
                ties=compare([[[y for t, e, y in rows if e == s and t == k] for k in (1, 0)] for s in (0, 1)]))


def tasks(answers):
    """C23, 153. Shared expectations differ by task. None is no answer.

    Rows are [person, task, expects neighbours to act]. Each result is [task, share, answers].
    """
    require(all(label(p) and label(t) and (x is None or bit(x)) for p, t, x in table(answers, 3)))
    require(len({(p, t) for p, t, _ in answers}) == len(answers))
    result = []
    for task in sorted({r[1] for r in answers}):
        given = [x for _, t, x in answers if t == task and x is not None]
        result.append([task, mean(given), len(given)])
    return result


def places(events, areas):
    """C23, 159. Events by where they happen, and by where those involved live.

    Rows of events are [home, place], those of areas [area, residents]. Efficacy is about the
    first rate. A resident can act elsewhere.
    """
    size = dict(table(areas, 2, key=True))
    require(all(whole(n) and n for n in size.values()))
    require(all(h in size and p in size for h, p in table(events, 2)))
    return [[a, sum(p == a for _, p in events) / n, sum(h == a for h, _ in events) / n]
            for a, n in areas]


def feedback(disadvantage, direct, to_efficacy, from_efficacy, back, periods):
    """C23, Figure 7.1 and 177. Partial mediation, and violence that wears efficacy down.

    A linear sketch of ours. The coefficients are inputs and none is an estimate of the book.
    mediated is the effect through efficacy divided by the whole first effect. It can pass 1
    when the direct effect has the other sign.
    """
    require(all(number(x, -10, 10) for x in (disadvantage, direct, to_efficacy, from_efficacy, back)))
    require(whole(periods, 50) and periods)
    efficacy, violence, last = [], [], 0
    for _ in range(int(periods)):
        efficacy.append(to_efficacy * disadvantage + back * last)
        last = direct * disadvantage + from_efficacy * efficacy[-1]
        violence.append(last)
    through = from_efficacy * efficacy[0]
    return dict(efficacy=efficacy, violence=violence, mediated=through / violence[0] if violence[0] else None)


# C10, Table 5. Community level, log odds of fair or poor health, with standard errors.
COMMUNITY = {
    "bonding": {"alone": (-.127, .032), "together": (-.151, .035), "own ties": (-.101, .036), "race": (-.196, .039)},
    "bridging": {"alone": (.021, .041), "together": (-.053, .039), "own ties": (-.043, .039), "race": (-.070, .043)},
}
BY_RACE = {
    "bonding": {"Black": (.296, .107), "Asian": (-.190, .224), "Native": (-.020, .216), "Other": (.248, .101)},
    "bridging": {"Black": (.153, .096), "Asian": (-.179, .226), "Native": (-.044, .241), "Other": (-.035, .110)},
}


def association(form, model):
    """C10, Table 5. One kind of social capital in one model, per unit of the printed index.

    No difference is 0 on the log-odds scale and 1 as an odds ratio. The models are 2A or 2B
    (alone), 2C (together), 4 (own ties) and 6 (race, where it holds for white respondents).
    """
    require(form in COMMUNITY and model in COMMUNITY[form])
    b, se = COMMUNITY[form][model]
    low, high = b - 1.96 * se, b + 1.96 * se
    return dict(logOdds=b, interval=[low, high], oddsRatio=exp(b), oddsInterval=[exp(low), exp(high)],
                differs=not low <= 0 <= high)


def race(form, group):
    """C10, Table 5 model 6. The association for one group is a sum of two coefficients.

    interaction is the printed difference from white respondents with its standard error.
    """
    require(form in BY_RACE and group in BY_RACE[form])
    b, _ = COMMUNITY[form]["race"]
    extra, extra_se = BY_RACE[form][group]
    return dict(logOdds=b + extra, oddsRatio=exp(b + extra), interaction=[extra, extra_se])


def levels(people):
    """C10, model 4. Living among many bonding ties, and having them oneself.

    Rows are [person, community high, own ties high, poor health]. What disappears at equal
    own ties may be composition or may pass through those ties. The authors leave both open.
    """
    table(people, 4, key=True)
    require(all(all(map(bit, r[1:])) for r in people))
    return jointly(people, ("community", "own"))


def items(people):
    """C16, 477. Loneliness inside its own outcome raises their correlation by construction.

    Rows are [loneliness, sum of the other nine symptoms].
    """
    require(all(number(a) and number(b) for a, b in table(people, 2)))

    def correlation(pairs):
        if not (varies(a for a, _ in pairs) and varies(b for _, b in pairs)):
            return None
        x, y = mean(a for a, _ in pairs), mean(b for _, b in pairs)
        xx, yy, xy = (sum(f(a - x, b - y) for a, b in pairs) for f in
                      (lambda a, b: a * a, lambda a, b: b * b, lambda a, b: a * b))
        return xy / sqrt(xx * yy)
    return dict(included=correlation([(a, a + b) for a, b in people]), excluded=correlation(people))


def apart(people):
    """C16, 481. Contact, loneliness and symptoms of the same people before and after.

    Rows are [person, age group, contact 0, contact 1, loneliness 0, loneliness 1, symptoms 0,
    symptoms 1]. Results are [age group, three mean changes, share with less contact and
    less loneliness]. That share is what the expected chain leaves out.
    """
    table(people, 8, key=True)
    require(all(label(r[1]) and all(map(number, r[2:])) for r in people))
    result = []
    for group in sorted({r[1] for r in people}):
        rows = [r for r in people if r[1] == group]
        result.append([group, *(mean(r[k + 1] - r[k] for r in rows) for k in (2, 4, 6)),
                       mean(r[3] < r[2] and r[5] < r[4] for r in rows)])
    return result


def fixed(observations):
    """C16, Table 4. A slope within persons needs people who were observed more than once.

    Rows are [person, loneliness, symptoms]. With a single wave only the pooled slope exists,
    and it compares different people.
    """
    require(all(label(p) and number(x) and number(y) for p, x, y in table(observations, 3)))

    def slope(groups):
        xy = xx = 0
        for rows in groups:
            if not varies(x for x, _ in rows):
                continue
            mx, my = mean(x for x, _ in rows), mean(y for _, y in rows)
            xy += sum((x - mx) * (y - my) for x, y in rows)
            xx += sum((x - mx) ** 2 for x, _ in rows)
        return xy / xx if xx else None
    persons = [[(x, y) for q, x, y in observations if q == p] for p in sorted({r[0] for r in observations})]
    return dict(within=slope(persons), pooled=slope([[(x, y) for _, x, y in observations]] if observations else []),
                repeated=sum(len(rows) > 1 for rows in persons))


# Table 4, 483. Coefficients on depressive symptoms before and during the pandemic, with
# standard errors. Every coefficient of loneliness has p < .001, none of socializing has p < .05.
PERIODS = {
    "45-64": (((.0042, .0046), (-.0088, .0068)), ((.4092, .0396), (.7054, .1000))),
    "65-74": (((.0107, .0060), (-.0037, .0061)), ((.6332, .0503), (.6074, .0882))),
    "75+": (((.0037, .0070), (-.0002, .0067)), ((.8651, .0480), (.7774, .0692))),
}


def periods(group):
    """C16, 481 and 483. The link with symptoms by age group, before and during the pandemic.

    The authors note that the link of loneliness grew for the youngest group and stayed
    similar or fell for the others. change is during minus before.
    """
    require(isinstance(group, str) and group in PERIODS)
    social, lonely = ([list(x) for x in pair] for pair in PERIODS[group])
    return dict(socializing=social, loneliness=lonely, change=lonely[1][0] - lonely[0][0])


def network(contacts):
    """C15, 4 and 9-10. Three children in contact are a size of three and one role.

    Rows are [role, "tie" or "club", name, times a year]. A tie counts from 24 times and a club
    from 12. None is an unknown frequency, so both results are [lowest, highest]. A spouse,
    and children in the same household, count without a frequency (9-10) and go in as 366.
    """
    require(all(label(r) and k in ("tie", "club") and label(w) and (n is None or number(n, 0, 366))
                for r, k, w, n in table(contacts, 4)))
    require(len({(r, w) for r, _, w, _ in contacts}) == len(contacts))
    regular = [(r, n is not None and n >= (24 if k == "tie" else 12), n is None) for r, k, _, n in contacts]
    sure, possible = [r for r, yes, _ in regular if yes], [r for r, yes, maybe in regular if yes or maybe]
    return dict(size=[len(sure), len(possible)], diversity=[len(set(sure)), len(set(possible))])


def added(people):
    """C15, 6-7. A new kind of role, or more people in the roles one already has.

    Rows are [person, roles 0, roles 1, size 0, size 1, score 0, score 1]. Results are changes
    relative to people whose network stayed the same. One hypothesis expects newRole above
    zero, through intellectual stimulation. The other, through relief of stress, expects a
    negative relation or none. Neither mechanism was measured.
    """
    table(people, 7, key=True)
    require(all(all(whole(x) for x in r[1:5]) and r[1] <= r[3] and r[2] <= r[4]
                and number(r[5]) and number(r[6]) for r in people))
    change = {"newRole": [], "sameRoles": [], "none": [], "other": []}
    for _, d0, d1, s0, s1, y0, y1 in people:
        kind = "newRole" if d1 > d0 else "other" if d1 < d0 or s1 < s0 else "sameRoles" if s1 > s0 else "none"
        change[kind].append(y1 - y0)
    base = mean(change["none"])
    return dict(newRole=minus(mean(change["newRole"]), base), sameRoles=minus(mean(change["sameRoles"]), base),
                other=len(change["other"]))


def trajectory(roles, year):
    """C15, Table 2 model 7. The predicted best number of roles moves up with time.

    againstNone compares with no roles in the same year and yearly is the change per year.
    Both are predictions from printed coefficients inside the observed 0-8 roles and 0-6 years.
    """
    require(number(roles, 0, 8) and number(year, 0, 6))
    slope = .509 + .061 * year
    return dict(turn=slope / (2 * .076), againstNone=slope * roles - .076 * roles ** 2,
                yearly=-.491 + .061 * roles)


def gap(constant, trust, education, interaction, low, high):
    """C11, Table 5 and Figure 1. The gap by education where trust is low and where it is high.

    The gap is between people with one more unit of education and others. Table 5 gives it in
    log odds and Figure 1 in probability, so both scales are returned. The constant and the
    levels of trust are inputs.
    """
    require(all(number(x, -50, 50) for x in (constant, trust, education, interaction, low, high)) and low < high)

    def chance(z):
        # Written for each sign, so that a large value does not overflow.
        return 1 / (1 + exp(-z)) if z > 0 else exp(z) / (1 + exp(z))
    log_odds = [education + interaction * t for t in (low, high)]
    return dict(logOdds=log_odds, probability=[chance(constant + trust * t + g) - chance(constant + trust * t)
                                               for t, g in zip((low, high), log_odds)])


def pooled(answers):
    """C11, 72 note 9. The trust of a place is made of the answers of its own respondents.

    Rows are [person, place, trust or None]. Each result is [person, mean of the place, mean
    without this person]. With few respondents one answer moves both levels.
    """
    table(answers, 3, key=True)
    require(all(label(a) and (t is None or number(t)) for _, a, t in answers))
    result = []
    for person, area, _ in answers:
        rows = [(p, t) for p, a, t in answers if a == area and t is not None]
        result.append([person, mean(t for _, t in rows), mean(t for p, t in rows if p != person)])
    return result


RULES = {"C12.clustering": clustering, "C12.direction": direction,
         "C12.collective": collective, "C12.position": position,
         "C12.explanations": explanations,
         "C09.composition": composition, "C09.pathway": pathway,
         "C23.control": control, "C23.tasks": tasks, "C23.places": places, "C23.feedback": feedback,
         "C10.association": association, "C10.race": race, "C10.levels": levels,
         "C16.items": items, "C16.apart": apart, "C16.fixed": fixed, "C16.periods": periods,
         "C15.network": network, "C15.added": added, "C15.trajectory": trajectory,
         "C11.composition": composition, "C11.gap": gap, "C11.pooled": pooled}
