# SPDX-License-Identifier: Apache-2.0
"""Conditional models of measurement and identification. No individual records are used."""


def require(condition):
    if not condition:
        raise ValueError("Outside the example's domain")


def count(x):
    return type(x) in (int, float) and 0 <= x <= 1_000_000 and int(x) == x


def rows(data, size):
    require(isinstance(data, list) and 1 <= len(data) <= 1000)
    for row in data:
        require(isinstance(row, list) and len(row) == size)
    return data


def ratio(events, total):
    return events / total if total else None


def nonmembers(population, members, healthy):
    """C09. Sharp range for healthy nonmembers under fixed binary margins."""
    require(all(count(x) for x in (population, members, healthy)))
    require(population > 0 and max(members, healthy) <= population)
    outside = population - members
    return [ratio(max(0, healthy - members), outside),
            ratio(min(outside, healthy), outside)]


def efficacy(reports, opportunities, interventions):
    """C23. A pair of survey proportions and a separate realized event rate."""
    require(count(opportunities) and count(interventions) and interventions <= opportunities)
    for row in rows(reports, 2):
        require(all(count(x) and x <= 1 for x in row))
    return [sum(field) / len(reports) for field in zip(*reports)] + [
        ratio(interventions, opportunities)]


def groups(respondents, threshold, sd_changes):
    """C10. Formal groups, and Table 5 model 2C for each index on its own.

    The coefficients are per unit of the printed indices. The interval of bridging includes no
    difference, so the two are not added. See arguments/ for errors and other models.
    """
    require(count(threshold))
    totals = [0, 0, 0]
    for participation, composition, weight in rows(respondents, 3):
        require(count(participation) and count(weight) and weight > 0)
        require(isinstance(composition, str) and len(composition) == 3
                and set(composition) <= {"S", "D"})
        cell = 2
        if participation >= threshold:
            cell = {"SSS": 0, "DDD": 1}.get(composition, 2)
        totals[cell] += weight
    require(isinstance(sd_changes, list) and len(sd_changes) == 2
            and all(type(x) in (int, float) and -10 <= x <= 10 for x in sd_changes))
    bonding, bridging = sd_changes
    return [[x / sum(totals) for x in totals], [-151*bonding/1000, -53*bridging/1000]]


def cessation(mechanism, environments, reversals, trials):
    """C12. A follows U. B responds to U or A with a common error probability."""
    require(mechanism in ("shared", "influence"))
    require(isinstance(environments, list) and len(environments) == 2)
    require(all(count(x) for x in [*environments, reversals, trials]))
    require(sum(environments) and trials and reversals <= trials)
    table, forced = [0] * 4, [0, 0]
    for u, multiplicity in enumerate(environments):
        for error, n in enumerate([trials - reversals, reversals]):
            weight = multiplicity * n
            def respond(a):
                return (u if mechanism == "shared" else a) ^ error
            table[2 * u + respond(u)] += weight
            for a in (0, 1):
                forced[a] += respond(a) * weight
    return [table, [events / sum(table) for events in forced]]


def ageing(panel, cutoff):
    """C16. Each row links the same person across two complete waves."""
    require(count(cutoff) and cutoff >= 45)
    baseline, current, paired = [], [], []
    less_contact, lonelier = [], []
    for age0, age1, symptom0, symptom1, c0, c1, l0, l1 in rows(panel, 8):
        require(count(c0) and count(c1) and count(l0) and count(l1))
        require(1 <= l0 <= 4 and 1 <= l1 <= 4)
        require(all(count(x) for x in (age0, age1, symptom0, symptom1)))
        require(45 <= age0 <= age1)
        if age0 >= cutoff:
            baseline.append(symptom0)
            paired.append(symptom1 - symptom0)
            if c1 < c0:
                less_contact.append(symptom1 - symptom0)
            if l1 > l0:
                lonelier.append(symptom1 - symptom0)
        if age1 >= cutoff:
            current.append(symptom1)
    if not baseline:
        return [None] * 4
    return [sum(current)/len(current) - sum(baseline)/len(baseline), sum(paired)/len(paired),
            ratio(sum(less_contact), len(less_contact)), ratio(sum(lonelier), len(lonelier))]


def roles(contacts, other_domains, wave):
    """C15. Two role-specific thresholds and a synthetic quadratic trajectory."""
    require(count(other_domains) and other_domains <= 9 and count(wave) and wave <= 1)
    present = set()
    for role, frequency in rows(contacts, 2):
        require(role in ("child", "club") and count(frequency) and frequency <= 2)
        if frequency >= (2 if role == "child" else 1):
            present.add(role)
    d = len(present) + other_domains
    # f(d,t) = (7 + 2t)d - d^2. Do not extrapolate past the 11-domain limit.
    return [d, 6 + 2*wave - 2*d if d < 11 else None]


def community(records):
    """C11. Equal person means and a binary health outcome in two strata."""
    trust, size, poor = [], [0, 0], [0, 0]
    for responses, stratum, outcome in rows(records, 3):
        require(isinstance(responses, list) and len(responses) == 5)
        require(all(count(x) and x <= 1 for x in (stratum, outcome)))
        valid = [x for x in responses if x is not None]
        require(all(count(x) and 1 <= x <= 4 for x in valid))
        if len(valid) < 3:
            continue
        trust.append(sum(valid) / len(valid))
        size[int(stratum)] += 1
        poor[int(stratum)] += outcome
    standardized = sum(p/n for p, n in zip(poor, size))/2 if min(size) else None
    return [ratio(sum(trust), len(trust)), ratio(sum(poor), len(trust)), standardized]


RULES = {"C09": nonmembers, "C23": efficacy, "C10": groups, "C12": cessation,
         "C16": ageing, "C15": roles, "C11": community}
