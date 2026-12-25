# SPDX-License-Identifier: Apache-2.0
"""Plant misreadings in memory and see whether the checks of each work notice them.

Someone who misreads a work writes the same mistake in Python, in JavaScript and in the
expected results, and all three then agree. So neither the cases nor JavaScript are consulted
here. A planted mistake counts as found only when a check in properties.py contradicts it.
"""
from importlib import import_module

import check  # noqa: F401  puts this folder on the path
import properties

# work, file, original text, misreading, what it means
MISTAKES = [
    ("F06", "classics", "len(g) > 1 and enough(g) for g in components(held, adjacent)", "enough(held) for g in [0]", "closure is not needed"),
    ("F06", "classics", "product=(more - less) * relation", "product=more - less", "human capital arrives without a relation"),
    ("F06", "claims/theory", "    eligible = pairs(friend_parents)\n", "    eligible = pairs(friend_parents)\n    return dict(rows=len(friend_parents))\n", "counts rows"),
    ("F02", "classics", "c not in near[b]", "c in near[b]", "a closed triad is forbidden"),
    ("F02", "classics", "for near in (everyone, strong))", "for near in (everyone, everyone))", "a weak tie keeps a group of strong ties whole"),
    ("F02", "classics", "zip(loss, ties) if t[2] == 1", "zip(loss, ties) if t[2] != 1", "weak and strong ties exchanged"),
    ("F02", "core", "y not in adj[x]", "y in adj[x]", "a closed triad is forbidden"),
    ("F08", "classics", "(r[2], r[3]) == cell", "cell == (0, 0)", "competition and legitimacy ignored"),
    ("F08", "classics", "value=None if r is None else abs(r)", "value=None if r is None else abs(xy / xx)", "value is a gain"),
    ("F08", "classics", "for _, h, x, y in managers if h == kind]", "for _, h, x, y in managers]", "human capital is not held constant"),
    ("F20", "classics", "checks = [gives, gets,", "checks = [gives, 1,", "recognition by one side is enough"),
    ("F20", "classics", 'if returns == "proportional"', 'if returns != "proportional"', "returns exchanged"),
    ("F20", "classics", "keep * ", "1 * ", "capital is never used up"),
    ("F10", "classics", "else 0 if restricted else chance)", "else chance)", "closure costs outsiders nothing"),
    ("F10", "classics", "not set(definition) & set(outcomes)", "True", "a result may define its cause"),
    ("F10", "claims/theory", "bool(received) and not", "bool(received) and", "gap in the list misread"),
    ("F11", "classics", '("tie", "contact", -1)', '("tie", "contact", 1)', "strong ties reach better contacts"),
    ("F11", "classics", "used=status.get(used)", "used=max(values, default=None)", "access is mobilization"),
    ("F12", "classics", "capital=bool(invested and mobilized)", "capital=bool(returned)", "capital is a return"),
    ("F17", "classics", '{"receiver": "specific", "anyone": "generalized", None: "unknown"}', '{"receiver": "generalized", "anyone": "specific", None: "unknown"}', "reciprocities exchanged"),
    ("F17", "classics", "result[kinds[expects]]", 'result["specific" if receiver in later else "generalized"]', "the norm is read from who helped"),
    ("F17", "classics", "own * n + shared * others", "own * n + own * others * 0", "private returns only"),
    ("R13", "ties", "if w == v and y1 == level", "if w == v", "earlier friends ignored"),
    ("R13", "ties", "exp(row[view][0] - row[other][0])", "exp(row[other][0] - row[view][0])", "reference exchanged"),
    ("R13", "ties", '"adult network closure": (-.162,', '"adult network closure": (.162,', "sign of closure"),
    ("R13", "ties", '"friends in trouble": (-.006, "", -.172, "", -.067, "", "")', '"friends in trouble": (-.006, "", -.172, "", -.067, "", "***")', "friends predict the later worldview"),
    ("R03", "ties", "if p is not None]", "] if None not in pairs else [CLOSENESS.get(p, 0) for p in pairs]", "not knowing is no tie"),
    ("R03", "ties", 'minus(after, before)', 'after', "a difference before the treatment is ignored"),
    ("R05", "ties", '("strength", "parentChild", "woman")', '("parentChild", "strength", "woman")', "strength and kinship exchanged"),
    ("R05", "ties", "written(n) * written(p)) for kind", "n * p) for kind", "equal supply told apart by rounding"),
    ("R07", "ties", 'asked = count["refused"] + count["helped"]', 'asked = count["refused"] + count["helped"] + count["not asked"]', "not asking is a refusal"),
    ("R08", "ties", "if who[p[0]][1] == who[p[1]][1]", "if True", "opportunity inside units ignored"),
    ("R08", "ties", "remaining=mean(s for s, e in ties if not e)", "remaining=mean(s for s, e in ties)", "ended ties still seen"),
    ("R22", "ties", '"not assessed" if not found', '"not significant" if not found', "nobody looked, so no effect"),
    ("R22", "ties", "kept=mean(b in waves[1][a] for a, b in pairs if b in waves[0][a])", "kept=mean(b in waves[1][a] for a, b in pairs)", "keeping mixed with forming"),
    ("F15", "fields", '"catalyst" if b in met[a]', '"middleman" if b in met[a]', "an introduction is a flow"),
    ("F15", "fields", "[t for t in ties if not set(t) & brokers]", "ties", "ties to the broker are direct ties"),
    ("C01", "fields", "turn = -linear / (2 * squared)", "turn = linear / (2 * squared)", "sign of the turn"),
    ("C01", "fields", "year - 2 <= y <= year", "y == year", "one year makes a network"),
    ("C01", "fields", "year - 2 <= y <= year", "year - 2 <= y", "later films count"),
    ("C01", "fields", "[len(set(past)), len(past)]", "[len(past), len(past)]", "companies and company years are one count"),
    ("C01", "claims/networks", "if left > 0 > right:", "if left < 0 < right:", "a U and not an inverted U"),
    ("C02", "fields", "if y < year}", "if y <= year}", "the outcome of this year is a cause"),
    ("C02", "fields", "update(cast[k + 1:])", "update(cast[:k])", "higher billing defers"),
    ("C02", "claims/networks", "1.224 * director", "2.124 * director", "digits exchanged"),
    ("C04", "claims/networks", "-0.103 * score", "0.103 * score", "closeness raises the risk"),
    ("C04", "fields", "for _, b, s in answers if b == p", "for b, _, s in answers if b == p", "named and naming exchanged"),
    ("C04", "fields", '"given closeness": (2, .075)', '"given closeness": (2, .025)', "naming others goes with staying"),
    ("C05", "fields", "sum(b == p for _, b in ties)", "sum(b == p for b, _ in ties)", "who asks is the helper"),
    ("C05", "fields", "if w == 0], withProblem", "if w == 1], withProblem", "no problem is no tie"),
    ("C06", "claims/networks", "flows[i][j] >= threshold", "flows[i][j] > 0", "small flows are ties"),
    ("C06", "claims/networks", "origins=len(origins[j])", "origins=totals[j]", "number is position"),
    ("C07", "fields", "inward - outward", "inward + outward", "net is total"),
    ("C07", "fields", '("residents", "arrivals", "departures")', '("residents", "departures", "arrivals")', "arrivals and departures exchanged"),
    ("C07", "claims/networks", "or origin == destination", "", "moves inside count"),
    ("C09", "health", "(c - a * b) / (1 - a * a), (b", "c / (1 - a * a), (b", "the middle step ignored"),
    ("C23", "health", "[(t, c * e, y)", "[(t, t, y)", "ties are control"),
    ("C23", "health", "sum(p == a for _, p in events)", "sum(p == a for p, _ in events)", "acts of residents"),
    ("C10", "claims/health", "-151*bonding", "151*bonding", "bonding harms health"),
    ("C10", "claims/health", "[-151*bonding/1000, -53*bridging/1000]", "[-53*bonding/1000, -151*bridging/1000]", "forms exchanged"),
    ("C10", "health", "differs=not low <= 0 <= high", "differs=not low <= 1 <= high", "no difference is 1 in log odds"),
    ("C10", "health", "logOdds=b + extra", "logOdds=extra", "the interaction is the association"),
    ("C12", "claims/health", 'mechanism == "shared" else', 'mechanism == "influence" else', "mechanisms exchanged"),
    ("C12", "health", 'if mechanism == "influence" else 0', 'if mechanism == "shared" else 0', "a shared setting is contagion"),
    ("C12", "health", '(i, j) if role == "named" else (j, i)', '(j, i) if role == "named" else (i, j)', "who named whom exchanged"),
    ("C16", "health", "excluded=correlation(people)", "excluded=correlation([(a, a + b) for a, b in people])", "the shared item stays"),
    ("C16", "health", "r[3] < r[2] and r[5] < r[4]", "r[3] < r[2] and r[5] > r[4]", "less contact is more loneliness"),
    ("C16", "health", "change=lonely[1][0] - lonely[0][0]", "change=lonely[0][0] - lonely[1][0]", "before and during exchanged"),
    ("C15", "claims/health", "6 + 2*wave", "6 - 2*wave", "the best diversity falls"),
    ("C15", "health", 'kind = "newRole" if d1 > d0', 'kind = "newRole" if s1 > s0', "size is diversity"),
    ("C11", "health", "education + interaction * t", "education - interaction * t", "sign of the interaction"),
    ("C11", "health", "if g == group and a == k", "if a == k", "composition ignored"),
]


def load(name, change=None):
    """The rules of one file, with a misreading if given, and the table the checks use."""
    folder = check.HERE.parent / name
    path = folder / "rules.py" if folder.is_dir() else check.HERE / f"{name}.py"
    source = path.read_text(encoding="utf8")
    if change:
        if source.count(change[0]) != 1:
            raise SystemExit(f"{name}: {change[0]!r} occurs {source.count(change[0])} times")
        source = source.replace(*change)
    space = {"__name__": f"copy of {name}"}
    exec(compile(source, str(path), "exec"), space)
    table = import_module(name).RULES if not folder.is_dir() else properties.CORE if name == "core" else properties.CLAIMS
    return space["RULES"], table


def main():
    for ref in properties.CHECKS:
        if properties.attempt(ref):
            raise SystemExit(f"Without a mistake: {properties.attempt(ref)}")
    missed = []
    for ref, name, old, new, meaning in MISTAKES:
        rules, table = load(name, (old, new))
        kept = dict(table)
        table.update(rules)
        try:
            properties.CHECKS[ref](properties.random.Random(ref))
            missed.append(f"{ref} {name}: {meaning}: not found")
        except properties.Broken:
            pass
        except Exception as error:
            missed.append(f"{ref} {name}: {meaning}: stopped by {type(error).__name__} {error}")
        finally:
            table.clear()
            table.update(kept)
    works = {m[0] for m in MISTAKES}
    if missed or works != set(properties.CHECKS):
        raise SystemExit("\n".join(missed) or f"No mistake planted for {set(properties.CHECKS) - works}")
    print(f"{len(MISTAKES)} planted misreadings in {len(works)} works, each contradicted by a check of that work")


if __name__ == "__main__":
    main()
