# SPDX-License-Identifier: Apache-2.0
"""What each work says must change, and what must stay the same.

These checks do not read the case files. Each states a relation with its page and tests it on
varied inputs in both languages, so a shared misreading in code and cases can still fail here.
They also cover the older rules in core and claims, and the printed numbers used in several places.
"""
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import combinations, product
from math import isclose, log
import random
from runpy import run_path

from check import HERE, both, javascript, python

ROOT = HERE.parent
CORE = run_path(str(ROOT / "core/rules.py"))["RULES"]
CLAIMS = {}
for part in ("theory", "networks", "health"):
    CLAIMS.update(run_path(str(ROOT / f"claims/{part}/rules.py"))["RULES"])
MODULE = {"F15": "fields", "C01": "fields", "C02": "fields", "C04": "fields", "C05": "fields", "C07": "fields",
          "R03": "ties", "R05": "ties", "R07": "ties", "R08": "ties", "R13": "ties", "R22": "ties",
          "C09": "health", "C23": "health", "C10": "health", "C12": "health", "C16": "health",
          "C15": "health", "C11": "health"}
CHECKS = {}
ASKED = {}


def ask(key, *inputs):
    """Results for several inputs of one rule. run() compares every one with JavaScript."""
    module, calls = MODULE.get(key[:3], "classics"), [[key, list(args)] for args in inputs]
    ASKED.setdefault(module, []).extend(calls)
    return python(module, calls)


def same(a, b):
    return a is b if a is None or b is None else isclose(a, b, rel_tol=0, abs_tol=1e-9)


class Broken(ValueError):
    """A result contradicts the argument named in the message."""


def says(ok, text):
    if not ok:
        raise Broken(text)


def work(ref):
    def keep(function):
        CHECKS[ref] = function
        return function
    return keep


@work("F06")
def coleman(rng):
    for _ in range(15):
        n, need = rng.randint(2, 5), 10
        power = [rng.randint(1, 9) for _ in range(n)]
        people = [[str(i), 1, x] for i, x in enumerate(power)]
        everyone = [list(p) for p in combinations([r[0] for r in people], 2)]
        apart, tied = ask("F06.sanction", (people, need, []), (people, need, everyone))
        says(not apart["possible"], "S105-S106: nobody is able alone and nobody can combine")
        says(tied["possible"] == (sum(power) >= need), "S105-S106: closure helps when the joint power suffices")
        strong = [["s", 1, need]] + people
        says(all(r["possible"] for r in ask("F06.sanction", (strong, need, []), (strong, need, None))),
             "S105-S106: one able person needs no closure")
    none, some = ask("F06.family", (2, 10, 0), (2, 10, .5))
    says(same(none["product"], 0) and same(none["minimum"], 0) and none["additive"] > 0,
         "S110: without a relation the parents' human capital does not reach the child, unless effects add")
    says(some["product"] > 0, "S110: with a relation it does")
    held = ask("F06.credit", ([["a", 4, 0]],), ([["a", 4, 1]],), ([["a", 8, 1]],))
    says([r["callable"][0] for r in held] == [0, 4, 8], "S102: both trust and the number of slips matter")
    says(ask("F06.invest", (3, 2, [1] * 5))[0] == dict(alone=False, together=True, underinvestment=True),
         "S116-S118: benefits to others do not enter a private decision")
    closure = CLAIMS["F06"]
    twice = [["P", "Q"], ["Q", "P"]]
    says(closure(twice, [["P", "Q"]]) == dict(eligible=1, closed=1) == closure(twice[:1], [["P", "Q"]]),
         "S106-S107: closure is about pairs of parents, not rows")
    says(closure(twice, []) == dict(eligible=1, closed=0), "S106-S107: parents need not know each other")


@work("F02")
def granovetter(rng):
    for sizes in ((3, 3), (4, 3), (3, 3, 3)):
        groups, ties = [], []
        for g, size in enumerate(sizes):
            groups.append([f"{g}{i}" for i in range(size)])
            ties += [[a, b, 2] for a, b in combinations(groups[-1], 2)]
        people = [p for g in groups for p in g]
        weak = [[g[0], h[0], 1] for g, h in zip(groups, groups[1:])]
        strong = [[a, b, 2] for a, b, _ in weak]
        good, bad = ask("F02.structure", (people, ties + weak), (people, ties + strong))
        says(good["forbidden"] == 0 and not good["exceptions"], "1363: closed triads allow no strong bridge")
        says(good["groups"] == [len(people)] and good["strongGroups"] == sorted(sizes) and good["cliques"],
             "1373-1376: closed groups of strong ties are cliques")
        says(good["strongForbidden"] == 0, "1374: no forbidden triad among the strong ties alone")
        says(bad["forbidden"] > 0 and bad["exceptions"], "1364: a strong bridge implies a forbidden triad")
    for _ in range(12):
        ties = [[a, b, rng.choice((1, 2))] for a, b in combinations("abcde", 2) if rng.random() < .7]
        both_kinds, only = ask("F02.structure", (list("abcde"), ties), (list("abcde"), [t for t in ties if t[2] == 2]))
        says(both_kinds["cliques"] == (both_kinds["strongForbidden"] == 0), "1374: cliques need closure without weak ties")
        says(only["forbidden"] == both_kinds["strongForbidden"], "1374: the condition holds for strong ties only")
    triad = ask("F02.structure", (list("abc"), [["a", "b", 2], ["b", "c", 2], ["a", "c", 1]]))[0]
    says(triad["forbidden"] == 0 and not triad["cliques"], "1363 and 1374: a weak third tie closes a triad but makes no clique")
    a, b = ("abc", "def")
    inside = [[x, y, 2] for g in (a, b) for x, y in combinations(g, 2)]
    for chance in (.2, .5, .8):
        loss = ask("F02.transmission", (list(a + b), inside + [["a", "d", 1], ["b", "e", 1]], chance, None))[0]
        says(loss["weakLoss"] > loss["strongLoss"], "1365-1366: these weak ties carry more than a strong one")
    loss = ask("F02.transmission", (list("abcd"), [["a", "b", 1], ["b", "c", 1], ["a", "c", 1], ["c", "d", 2]], .5, None))[0]
    says(loss["weakLoss"] < loss["strongLoss"], "The result follows from position. A strong bridge reverses it")
    open_triad = [[0, 1, 2], [0, 2, 2]]
    says(CORE["F02"](open_triad, 0, 1)["openStrong"] > 0, "1363: two strong ties and no third tie are forbidden")
    says(CORE["F02"](open_triad + [[1, 2, 1]], 0, 1)["openStrong"] == 0, "1363: any third tie is enough")
    says(sum(CORE["F02.reach"]([[0, 1, 1], [1, 2, 1]], 2)["losses"]) == 4, "1364: a bridge is the only path")


@work("F08")
def burt(rng):
    for _ in range(10):
        # Competition lowers the value. Peers only go along with it.
        rows = []
        for i in range(12):
            frame, peers = i % 2, rng.randint(1, 5) if rng.random() < .5 else rng.randint(20, 90)
            rows.append([str(i), peers, frame, 0, .2 if frame else .7])
        rows += [["x", 2, 1, 0, .2], ["y", 50, 1, 0, .2], ["z", 50, 0, 0, .7], ["w", 60, 0, 0, .7], ["v", 3, 0, 0, .7]]
        says(same(ask("F08.contingency", (rows, 10))[0]["adjusted"], 0),
             "345-346: peers indicate competition and legitimacy and are not themselves the cause")
        moved = [[a, b, c, d, .8 if b <= 10 else .3] for a, b, c, d, _ in rows]
        says(same(ask("F08.contingency", (moved, 10))[0]["adjusted"], .5), "The rival reading is not excluded")
    data = [[str(i), "ab"[i % 2], rng.random(), rng.random()] for i in range(8)]
    first, second, skilled = ask("F08.category", (data,), ([[p, h, x, 5 * y] for p, h, x, y in data],),
                                 ([[p, h, x, y + 9 * (h == "a")] for p, h, x, y in data],))
    says(same(first["value"], skilled["value"]), "355: differences in human capital are held constant")
    says(same(first["value"], second["value"]) and same(5 * first["slope"], second["slope"]),
         "355: value is a correlation and not the size of a gain")
    peers = [CORE["F08.peers"](n, 8.4, -.76)["raw"] for n in (24, 100, 276)]
    says(peers[0] > peers[1] > peers[2], "355-356: value falls with peers")
    star = [[0, x, 1] for x in (1, 2, 3)]
    says(CORE["F08"](star, 0) < CORE["F08"](star + [[1, 2, 1]], 0), "347: ties among contacts raise constraint")


@work("F20")
def bourdieu(rng):
    base = [["a", 1, 1, 9, 5], ["b", 1, 1, 8, 7]]
    for gives, gets, last in ((1, 0, 9), (0, 1, 9), (1, 1, 0)):
        old, new = ask("F20.network", (base, 10, 5), (base + [["c", gives, gets, last, 100]], 10, 5))
        says(old == new, "21-23: capital of someone who is not a maintained mutual contact cannot be used")
    for _ in range(8):
        rich, poor = rng.uniform(5, 9), rng.uniform(1, 4)
        people = [["r", rich, 1], ["p", poor, 1]]
        more, level = ask("F20.accumulate", (people, .9, .2, "proportional", 5), (people, .9, .2, "equal", 5))
        gains = [[b - .9 * a for a, b in zip(path, path[1:])] for path in more["paths"]]
        says(all(r > p for r, p in zip(*gains)), "23: the same labour yields more to those with more")
        for keep, rate in ((.5, .2), (.8, .2), (.9, .2)):
            before, later = ask("F20.accumulate", (people, keep, rate, "proportional", 1))[0]["gap"]
            says(same(later, (keep + rate) * before), "22-23: whether the gap grows depends on what is kept as well")
        says(level["gap"][1] < level["gap"][0], "Equal returns remove the accumulation")
        idle = ask("F20.accumulate", ([["r", rich, 0], ["p", poor, 1]], .5, .2, "proportional", 5))[0]
        says(idle["paths"][0][-1] < rich / 30, "22: connections need unceasing effort")
    says(CORE["F20"]([[1, True, 1], [2, True, 9]])["additive"] == CORE["F20"]([[1, True, 5], [2, True, 5]])["additive"],
         "21: the amount held by each contact counts too")


@work("F10")
def portes(rng):
    rows = ask("F10.loan", ([["a", 1, 0]], 1, 0), ([["a", 1, 1]], 1, 0), ([["a", 1, 0]], 1, 1), ([["a", 1, 0]], 0, 1))
    says(rows[0]["feasible"] is False and rows[1]["feasible"] and not rows[1]["received"],
         "5: the ability to get a loan is neither the means of others nor the loan")
    says(rows[2] == "invalid" and rows[3]["feasible"], "A loan nobody could give shows a gap in the list")
    says(CLAIMS["F10"]([["a", 1, 0]], 1)["unlisted"] and not CLAIMS["F10"]([["a", 1, 1]], 1)["unlisted"],
         "The older rule marks the same gap")
    for _ in range(10):
        m, o = rng.randint(2, 9), rng.randint(1, 9)
        free, closed = ask("F10.hiring", (m, o, 2, 0), (m, o, 2, 1))
        says(closed["members"] >= free["members"] and closed["outsiders"] == 0 < free["outsiders"],
             "15: the closure that helps members excludes the rest")
    says(ask("F10.motives", ("nobody", 0, 1, 0), ("nobody", 0, 0, 0), ("recipient", 0, 0, 0), ("community", 1, 1, 0))
         == [["bounded solidarity"], ["value introjection"], ["reciprocity"], ["enforceable trust"]],
         "7-9: four sources")
    circular, sound = ask("F10.claim", (["success"], ["success"], [0, 1], 1, 1), (["ties"], ["success"], [0, 1], 1, 1))
    says(circular["ready"] is False and sound["ready"] is True, "5 and 19-21: a result cannot define its own cause")


@work("F11")
def lin_1999(rng):
    contacts = [["a", 40], ["b", 80]]
    low, high = ask("F11.access", (contacts, "a"), (contacts, "b"))
    says(low["highest"] == high["highest"] and low["used"] < high["used"], "471-472: access is not mobilization")
    signs = dict(ask("F11.routes", ("network", "attained"))[0])
    says(signs["network>attained"] == signs["network>tie>contact>attained"] == 1 and all(x == 1 for x in signs.values()),
         "473: richer networks lead to weaker ties, and weaker ties to better contacts")
    says(dict(ask("F11.routes", ("tie", "attained"))[0]) == {"tie>contact>attained": -1},
         "473: tie strength works through the status of the contact")
    rows = [["a", 1, 1, 1, 9], ["b", 1, 0, 1, 9], ["c", 1, 1, 0, 5], ["d", 0, 0, 0, 5], ["e", 0, 1, 1, 9], ["f", 0, 0, 0, 5]]
    says(same(ask("F11.propositions", (rows,))[0]["resources"]["adjusted"], 4),
         "470-471: resources matter at equal origin")


@work("F17")
def putnam(rng):
    for _ in range(8):
        n = rng.randint(1, 9)
        quiet, busy = ask("F17.spillover", ([["me", "x", 0], ["you", "x", 0], ["far", "y", 3]], 1, .5),
                          ([["me", "x", 0], ["you", "x", n], ["far", "y", 3]], 1, .5))
        says(busy[0][1] > quiet[0][1] == 0, "ch. 1: a poorly connected person gains from a connected neighbourhood")
        says(busy[2] == quiet[2], "The benefit stays in the place")
    for back, place in (([["a", "me", None]], 0), ([["b", "me", None]], 1), ([], 2)):
        for expects, kind in (("receiver", "specific"), ("anyone", "generalized"), (None, "unknown")):
            r = ask("F17.reciprocity", ([["me", "a", expects]] + back, "me"))[0]
            says(r[kind][place] == 1 and sum(map(sum, r.values())) == 1, "ch. 1: the norm is in what the giver expects")
    path = ask("F17.membership", (100, .1, [30, 30, 0, 0, 0]))[0]
    says(0 < path["peak"] < 5 and path["path"][-1] < path["path"][path["peak"]], "ch. 1: a rise can turn without a new rate of leaving")
    says(CLAIMS["F17"]([[1, 0], [1, 1]])["local"] == 2, "ch. 1: both dimensions are matters of degree")


@work("F12")
def lin_2001(rng):
    plain, held, used = ask("F12.process", (1, 0, 0, None), (1, 1, 0, None), (1, 1, 1, 0))
    says(not plain["capital"] and not held["capital"] and used["capital"] and used["returned"] is False,
         "ch. 1, 3: capital is a resource processed twice, whatever comes back")
    routes = [["formal", 50], ["low", 30], ["high", 60]]
    says(CLAIMS["F12"](routes)["within"] == CLAIMS["F12"](routes + routes[2:])["within"], "The two contrasts are separate")


@work("R05")
def wellman(rng):
    for _ in range(10):
        # Only parent-child ties help. Strength goes along with them.
        rows = [[str(i), s, k, 0, k] for i, (s, k) in enumerate([(1, 1), (1, 0), (0, 1), (0, 0)]
                + [(1, 1)] * rng.randint(1, 5) + [(0, 0)] * rng.randint(1, 5))]
        r = ask("R05.explain", (rows,))[0]
        says(r["strength"]["raw"] > 0 and same(r["strength"]["adjusted"], 0) and same(r["parentChild"]["adjusted"], 1),
             "559-560: compare kinds of relationship with strength held equal")
    r = ask("R05.supply", ([["friend", 50, .8], ["parent", 10, .9]],))[0]
    says(r["likeliest"] == ["parent"] and r["largest"] == ["friend"], "580: many ties can supply more than willing ones")
    near = ask("R05.supply", ([["a", 1, .5], ["b", 1, .5000000001]],))[0]
    says(near["likeliest"] == near["largest"] == ["b"], "580: a small difference is still a difference")
    r = ask("R05.supply", ([["a", 100, .29], ["b", 58, .5], ["c", 29, 1]],))[0]
    says(r["largest"] == ["a", "b", "c"], "580: equal supply is equal, whatever the rounding")


@work("R07")
def desmond(rng):
    silent, refused = ask("R07.kin", ([["a", "not asked"], ["b", "helped"]],), ([["a", "refused"], ["b", "helped"]],))
    says(silent["helpedIfAsked"] == 1 and refused["helpedIfAsked"] == .5 and silent["refused"] == 0,
         "1306-1311: not asking is not a refusal")
    short, long, old = ask("R07.disposable", (1, 1, 1, 1, 0, 0, 20, 400), (1, 1, 1, 1, 0, 0, 330, 400), (0, 1, 1, 1, 0, 0, 20, 400))
    says(short["candidate"] and long["candidate"] and not old["candidate"], "1311, 1328: new and intense, and usually short")
    says(short["apart"], "1328-1329: intimacy can come without trust")


@work("R08")
def mcpherson(rng):
    for n in (2, 3, 4):
        people = [[f"{u}{i}", u, u] for u in "XY" for i in range(n)]
        ties = [[f"{u}{a}", f"{u}{b}"] for u in "XY" for a, b in combinations(range(n), 2)]
        r = ask("R08.baselines", (people, ties))[0]
        says(r["whole"]["excess"] > 0 and same(r["within"]["excess"], 0), "419 n. 5: excess is no evidence of preference")
    formed, ended = ask("R08.turnover", ([[1, 0]] * 4 + [[0, 0]],), ([[1, 0]] * 4 + [[0, 0]] + [[0, 1]] * 3,))
    says(same(formed["remaining"], ended["remaining"]) and formed["formed"] > ended["formed"],
         "435-438: formation and ending can leave the same cross-section")
    wide, narrow = CORE["R08"](90, 10, 5, 5), CORE["R08"](10, 90, 5, 5)
    says(wide["observed"] == narrow["observed"] and wide["gapPP"] < 0 < narrow["gapPP"], "419: the pool sets the baseline")


@work("R13")
def vaisey(rng):
    for _ in range(8):
        rows = [[f"{w}{i}", w, y, y] for i in range(6) for w, y in (("e", rng.randint(1, 5)), ("t", rng.randint(0, 3)))]
        rows += [[f"{w}s", w, 2, 2] for w in "et"]
        there, back = ask("R13.forward", (rows, "e", "t"), (rows, "t", "e"))
        says(same(there["adjusted"], 0), "1602-1605: a stable gap between friends is no change")
        says(same(there["raw"], -back["raw"]), "1605: coefficients are relative to a reference")
    pairs = {"substances": 1, "trouble": 1, "volunteering": -1}
    for outcome, sign in pairs.items():
        r, back = ask("R13.published", (outcome, "expressive", "theistic"), (outcome, "theistic", "expressive"))
        says((r["ratio"] - 1) * sign > 0 and same(r["ratio"] * back["ratio"], 1) and r["differs"] is None,
             "1606 Table 1: direction between worldviews, without a printed test")
    for k in ("using substances", "in trouble", "volunteering"):
        says(ask("R13.second", (f"friends {k}",))[0]["joint"] == "", "1609: friends did not predict the later worldview")
    closure = ask("R13.second", ("adult network closure",))[0]
    says(closure["joint"] and closure["expressive"][0] < 0 and closure["utilitarian"][0] < 0,
         "1609: ties among adults went with fewer individualist responses")
    past = CLAIMS["R13"]([["f", 1, 1]], [["g", 0, 0]]), CLAIMS["R13"]([["f", 1, 1]], [["f", 0, 0]])
    says(past[0]["reports"] == past[1]["reports"] and past[0]["exits"] != past[1]["exits"], "The same report, two histories")


@work("R22")
def selden(rng):
    rows = [["1", "all", "N", "size", "ns"], ["2", "all", "N", "size", "ns"], ["3", "all", "E", "size", "+"]]
    seen, unseen, conflict = ask("R22.synthesis", (rows, "N", "size"), (rows, "O", "size"),
                                 (rows + [["4", "all", "E", "size", "-"]], "E", "size"))
    says(len({seen["reading"], unseen["reading"], conflict["reading"]}) == 3, "Table 2: four states and no vote")
    people, before = [["a", 1], ["b", 0], ["c", 0]], [["a", "b"]]
    more, less = ask("R22.formation", (people, before, [["a", "b"], ["a", "c"]]), (people, before, [["a", "c"]]))
    says(more["high"]["formed"] == less["high"]["formed"] and (more["high"]["kept"], less["high"]["kept"]) == (1, 0),
         "8 and 16: making a tie and keeping it are two outcomes")
    out, inward = CLAIMS["R22"]("a", [["a", "b"]], []), CLAIMS["R22"]("a", [["b", "a"]], [])
    says(out["outgoing"] == inward["incoming"] == 1 and out["incoming"] == 0, "7: naming is not being named")


@work("R03")
def brashears(rng):
    for k, name in enumerate(("opportunity", "preference", "ability")):
        rows = [[str(i), *f, 5 * f[k]] for i, f in enumerate(product((0, 1), repeat=3))]
        r = ask("R03.together", (rows,))[0]
        says(all(same(x["adjusted"], 5 * (n == name)) for n, x in r.items()), "356-359: three explanations in one design")
    known, race = ask("R03.related", ("known",), ("race",))
    says(["extroversion", 1] in known["preference"] and not known["ability"] and race["ability"] == [["accuracy", 1]],
         "370 Table 2: outcomes have different predictors")
    says(CLOSE(ask("R03.density", (["friends", "acquaintances"],), (["friends", "acquaintances", None],))),
         "368: a pair ego cannot judge is missing")
    early = [["a", 1, 1, 5], ["b", 0, 1, 3], ["c", 1, 0, 5], ["d", 0, 0, 3]]
    says(same(ask("R03.order", (early,))[0]["interaction"], 0), "371: a gap before the treatment is not its effect")
    major, minor = ask("R03.available", ([["M", 90], ["m", 10]], "M", ["m"]), ([["M", 90], ["m", 10]], "m", ["M"]))
    says(major["excess"] > minor["excess"] > 0, "371 n. 21: the same diversity is less expected in a majority")
    one, two = CLAIMS["R03"]("X", ["X", "Y"]), CLAIMS["R03"]("Z", ["X", "Y"])
    says(one["pairDifference"] == two["pairDifference"] and one["egoDifference"] != two["egoDifference"], "Two kinds of diversity")


def CLOSE(results):
    return same(results[0]["density"], results[1]["density"]) and results[1]["missing"] == 1


@work("F15")
def stovel(rng):
    base = [["B", "A"], ["B", "C"]]
    idle, passed, joined = ask("F15.act", (["A", "B", "C"], base, base, [], "B", [], []),
                               (["A", "B", "C"], base, base, [], "B", [["A", "C", "B"]], []),
                               (["A", "B", "C"], base, base + [["A", "C"]], [], "B", [], [["A", "C"]]))
    says([r["pairs"][0][2] for r in (idle, passed, joined)] == ["position only", "middleman", "catalyst"],
         "141 and 145-146: a gap, a flow across it and a tie that closes it")
    says(passed["after"] == 1 and joined["after"] == 0, "145-146: only the catalyst uses up the opportunity")
    alone, detour = ask("F15.depend", (["A", "B", "C"], base, "B"),
                        (["A", "B", "C", "D"], base + [["A", "D"], ["C", "D"]], "B"))
    says(alone["lost"] == 1 and detour["lost"] == 0 and detour["through"] < alone["through"], "149 n. 4: detours weaken")
    crossing = [["a", "X"], ["m", "X"], ["c", "Y"]]
    r = ask("F15.sides", (crossing, [["a", "m"], ["m", "c"]], [["a", "c", "m"]]))[0]
    says(r == [["X", "Y", 1, 0]], "150 and 153: exchange can leave the boundary in place")
    for sign in (-1, 1):
        rows = [["a", 1, 1, 5 + sign], ["b", 0, 1, 5], ["c", 1, 0, 5], ["d", 0, 0, 5]]
        says(same(ask("F15.trust", (rows,))[0]["cohesive"], sign), "146: the rule reports the data whichever way they point")


@work("C01")
def noh(rng):
    top, recent = PRINTED["C01", "highest centrality, all years"], PRINTED["C01", "highest centrality, 2011-2016"]
    late = ask("C01.curve", (PRINTED["C01", "late linear"], PRINTED["C01", "late squared"],
                             [["a", 2012, 0], ["a", 2013, .3], ["b", 2012, recent], ["b", 2013, recent]]))[0]
    says(late["inside"] and late["slopes"][0] > 0 > late["slopes"][1] and late["beyond"] == [1, 2],
         "278 Table 7 and 287-288: the turn lies inside the range of the later stage")
    says(CLAIMS["C01"](2.15, -2.54, 0, top, 1) == "interior peak" and CLAIMS["C01"](2.15, -2.54, 0, top, 0) is None,
         "264-268: centrality of the year before")
    alone = ask("C01.project", ([["A", "x", 5], ["B", "x", 5], ["C", "z", 5]], 5))[0]
    says(dict(alone["centrality"])["C"] == 0 and alone["shared"] == [["A", "B", 1]], "264: companies meet in shared workers")
    old, now, gone = ask("C01.project", *(([["A", "x", 1], ["B", "x", 3]], y) for y in (3, 2, 4)))
    says(old["shared"] and not now["shared"] and not gone["shared"], "268 and 272: three years make one network")
    for _ in range(6):
        # Centrality is a fixed point: each company gets the weighted sum of the others.
        n = rng.randint(3, 8)
        credits = [[f"c{i}", f"w{i}-{k}", 1] for i in range(n - 1) for k in range(rng.choice((1, 1, 60)))]
        credits += [[f"c{i + 1}", w, 1] for c, w, _ in credits for i in [int(c[1:])]]
        r = ask("C01.project", (credits, 1))[0]
        x = dict(r["centrality"])
        pull = {c: sum(k * x[b if c == a else a] for a, b, k in r["shared"] if c in (a, b)) for c in x}
        says(all(abs(pull[c] / max(pull.values()) - x[c]) < 1e-8 for c in x), "267: centrality comes from the partners")
    for ends in (20, 60, 100):
        # The network reads the same from both ends, so mirrored companies are equally central.
        chain = [[c, f"w{i}-{k}", 1] for i in range(11) for k in range(ends if i in (0, 10) else 1)
                 for c in (f"c{i:02}", f"c{i + 1:02}")]
        flipped = [[f"c{11 - int(c[1:]):02}", w, y] for c, w, y in chain]
        for r in ask("C01.project", (chain, 1), (flipped, 1)):
            x = [v for _, v in r["centrality"]]
            says(all(same(a, b) for a, b in zip(x, reversed(x))) and max(x) == 1, "267: a mirrored network, mirrored scores")
    far = []
    for first in (30, 1200):
        # However far from the strong pair, a company that shares workers is not isolated.
        chain = [[c, f"w{i}-{k}", 1] for i in range(11) for k in range(first if i == 0 else 1)
                 for c in (f"c{i:02}", f"c{i + 1:02}")]
        x = [v for _, v in ask("C01.project", (chain, 1))[0]["centrality"]]
        says(min(x) > 0 and x[1:] == sorted(x[1:], reverse=True), "267: a linked company keeps a positive score")
        far.append(chain)
    js = javascript("fields", [["C01.project", [chain, 1]] for chain in far])
    says(all(v > 0 for r in js for _, v in r["centrality"]), "267: the same in the other language")


@work("C02")
def rossman(rng):
    low, high = ask("C02.status", ([["A", "X"], ["Z", "Y"]], .4), ([["A", "X"], ["X", "Y"]], .4))
    says(dict((a, (s, n)) for a, s, n in low)["A"][1] == dict((a, (s, n)) for a, s, n in high)["A"][1] == 1
         and high[0][1] > low[0][1], "37-39: who defers matters, not only how many")
    talent = [[a, t, a == "good"] for a, teams in (("good", (1, 1, 0)), ("poor", (1, 0, 0))) for t in teams]
    r = ask("C02.within", ([[a, t, int(y)] for a, t, y in talent],))[0]
    says(r["raw"] > 0 and same(r["adjusted"], 0), "46: sorting alone leaves nothing within an actor")
    rare, common = ask("C02.chances", (.01, 1, 1), (.99, 1, 1))
    says(rare["excess"] > 0 > common["excess"], "45: the joint gain in probability comes from the scale")
    crew = [["E", "actor"], ["P", "actor"]]
    r = ask("C02.record", *(("E", crew, [["P", craft, y]], 5) for craft, y in (("actor", 4), ("actor", 5), ("writer", 4))))
    says([x["actors"] for x in r] == [1, 0, 0], "39: earlier nominations in the same craft")
    bill = CLAIMS["C02"]
    for name, args in (("fellow actor", (1, 0, False)), ("writer", (0, 1, False)), ("director", (0, 0, True))):
        says(same(bill("A", [], ["A", "B"], *args)["teamLogOdds"], PRINTED["C02", name]), f"43 model 4: {name}")


@work("C04")
def lee(rng):
    names = list("ABCDE")
    for _ in range(6):
        answers = [[a, b, rng.randint(1, 4)] for a, b in combinations(names, 2) if rng.random() < .7]
        there, back = ask("C04.directions", (names, [], answers), (names, [], [[b, a, s] for a, b, s in answers]))
        says([r[1] for r in there] == [r[2] for r in back], "33-34: being named and naming are reversed roles")
    named, naming = ask("C04.foretell", ("received closeness",), ("given closeness",))
    says(named["significant"] and named["model"][0] < 0 and named["model"][2] < 1 and not naming["significant"],
         "40 Table 2: being named as close went with staying, and naming others did not")
    risk = [CLAIMS["C04"]([["x", s]], [True])["relativeHazard"] for s in (1, 4)]
    says(1 > risk[0] > risk[1] and same(log(risk[0]), PRINTED["C04", "received closeness"]), "40 Table 2: lower risk")
    left, lost = (CLAIMS["C04"]([["x", 1]], t) for t in ([True, False], [True, True]))
    says(left["event"] and not lost["event"] and left["time"] == lost["time"], "38: the end of observation is no event")


@work("C05")
def kim_lee(rng):
    asked = [[w, k] for w in (1, 2) for k in ("study", "love")]
    rows = [[w, k, a, b] for w in (1, 2) for k, b in (("study", "a"), ("love", "abc"[w])) for a in "abc" if a != b]
    result = {(k, w): centre for k, w, *_, centre in ask("C05.waves", (list("abc"), asked, rows))[0]}
    says(result["study", 1] == result["study", 2] and result["love", 1] != result["love", 2],
         "931-937: problems have different centres and change separately")
    reverse = ask("C05.waves", (list("abc"), asked, [[w, k, b, a] for w, k, a, b in rows]))[0]
    says(all(r[-1] != result[r[0], r[1]] for r in reverse) and result["study", 1] == ["a"],
         "931-932: an arrow points to the helper")
    r = ask("C05.alone", ([["a", 0], ["b", 1], ["c", None]], []))[0]
    says(r == dict(noProblem=["a"], withProblem=["b"], unknown=["c"]), "935: two meanings of being alone")
    says(CLAIMS["C05"]([[1], [], [1]], [[2], [2], []], 1)["overlap"] == [], "938: centres need not overlap")


@work("C06")
def kim_ham(rng):
    rule = CLAIMS["C06"]
    many = rule([[0, 0, 0], [30, 0, 0], [0, 0, 0]], 5)[0]
    wide = rule([[0, 0, 0], [6, 0, 0], [6, 0, 0]], 5)[0]
    says(many["students"] > wide["students"] and many["origins"] < wide["origins"], "77-79: numbers are not position")
    says(rule([[0, 4], [0, 0]], 5)[1] == dict(students=4, origins=0, paths=0), "75 n. 2: a small flow is no tie")
    near, far = rule([[0, 9, 0], [0, 0, 9], [0, 0, 0]], 5)[2], rule([[0, 0, 0], [0, 0, 9], [0, 0, 0]], 5)[2]
    says(near["origins"] == far["origins"] and near["paths"] > far["paths"], "77: neighbours of neighbours count")


@work("C07")
def byun(rng):
    for _ in range(8):
        flows = [[a, b, g, rng.randint(0, 50)] for a in "PQR" for b in "PQR" for g in ("young", "old")]
        total, young, old = ask("C07.moves", (flows, None), (flows, "young"), (flows, "old"))
        says(sum(r[3] for r in total) == 0, "105 Table 4: a closed network has no net move")
        says([y[1] + o[1] for y, o in zip(young, old)] == [t[1] for t in total], "93: the total is a sum of ages")
    first, second = ask("C07.position", ([["P", 100, 9, 9], ["Q", 50, 10, 10]],), ([["P", 50, 9, 9], ["Q", 100, 10, 10]],))
    says(first["arrivals"] == second["arrivals"] == ["Q"] and first["residents"] != second["residents"],
         "114-115: where they live is not where they move")
    r = ask("C07.position", ([["P", 100, 9, 2], ["Q", 100, 3, 8]],))[0]
    says(r["arrivals"] == ["P"] and r["departures"] == ["Q"] and r["net"] == [["P", 7], ["Q", -5]],
         "107 Table 4: arrivals and departures have separate ranks")
    says(CLAIMS["C07"](["P", "Q"], "P", [["P", "P", True, 9], ["Q", "P", True, 3]], False)["inbound"] == 3, "98: no moves inside")


@work("C09")
def kawachi(rng):
    for _ in range(10):
        a, b = rng.uniform(-.8, .8), rng.uniform(-.8, .8)
        r = ask("C09.pathway", (a, a * b, b))[0]
        says(same(r["direct"], 0) and same(r["second"], b), "C22, 1496: a route wholly through distrust")
        n, members = rng.randint(3, 9), rng.randint(0, 2)
        inside, outside = rng.randint(0, members), rng.randint(0, n - members)
        low, high = CLAIMS["C09"](n, members, inside + outside)
        says(low - 1e-9 <= outside / (n - members) <= high + 1e-9, "Margins leave a range that holds the truth")
    composition_of("C09.composition")


def composition_of(key):
    """The same rule serves two works. Who lives there, and what remains."""
    people = [[str(i), p, "poor" if q else "rich", q] for i, (p, q) in enumerate([(1, 1)] * 3 + [(1, 0), (0, 1)] + [(0, 0)] * 3)]
    who, place = ask(key, (people,), ([[a, p, g, p] for a, p, g, _ in people],))
    says(who["raw"] > 0 and same(who["adjusted"], 0), "Composition: equal people are equally ill")
    says(same(place["adjusted"], 1), "Context: equal people differ by place")


@work("C23")
def sampson(rng):
    rows = [[str(i), t, c, e, 2 if c and e else 8] for i, (t, c, e) in enumerate(product((0, 1), repeat=3))]
    r = ask("C23.control", (rows,))[0]
    says(same(r["efficacy"]["adjusted"], -6) and same(r["ties"]["adjusted"], 0), "150-153: dense ties are not control")
    asked = [["a", "school", 1], ["a", "street", 0]]
    says([x[1] for x in ask("C23.tasks", (asked,))[0]] == [1, 0], "153: efficacy belongs to a task")
    away = ask("C23.places", ([["A", "B"]] * 3, [["A", 10], ["B", 10]]))[0]
    says(away[0][1] == 0 < away[1][1] and away[0][2] > 0 == away[1][2], "159: events there, not acts of residents")
    once, again = ask("C23.feedback", (1, .2, -.5, -.6, 0, 4), (1, .2, -.5, -.6, -.5, 4))
    says(0 < once["mediated"] < 1 and again["violence"][-1] > once["violence"][-1], "155-161: partial, with feedback")
    rate = CLAIMS["C23"]
    says(rate([[1, 1]], 0, 0)[2] is None and rate([[1, 1]], 4, 0)[2] == 0, "156: no occasion is not a failure to act")


@work("C10")
def kim_2006(rng):
    for form, model, name in (("bonding", "together", "bonding together"), ("bridging", "together", "bridging together"),
                              ("bonding", "alone", "bonding alone"), ("bridging", "alone", "bridging alone")):
        r = ask("C10.association", (form, model))[0]
        low, high = r["interval"]
        odds_low, odds_high = r["oddsInterval"]
        says(same(r["logOdds"], PRINTED["C10", name]), f"Table 5: {name}")
        says((low <= 0 <= high) == (odds_low <= 1 <= odds_high) == (not r["differs"]), "0 in log odds is 1 as an odds ratio")
        says(r["differs"] == (form == "bonding"), "Table 5: only bonding can be told from no difference")
    for form, name in product(("bonding", "bridging"), ("Black", "Asian", "Native", "Other")):
        r = ask("C10.race", (form, name))[0]
        says(same(r["logOdds"], PRINTED["C10", f"{form}, white respondents"] + PRINTED["C10", f"{form} by {name}"]),
             f"Table 5 model 6: {form}, {name}")
    group = [[2, "SSS", 1]]
    for step in (1, 2):
        shares, (bonding, bridging) = CLAIMS["C10"](group, 2, [step, step])
        says(same(bonding, step * PRINTED["C10", "bonding together"]) and same(bridging, step * PRINTED["C10", "bridging together"]),
             "Table 5 model 2C: each index has its own coefficient")
    says(CLAIMS["C10"]([[2, "SSD", 1]], 2, [0, 0])[0] == [0, 0, 1], "Methods: alike or unlike in all three respects")
    rows = [[str(i), c, o, 1 - o] for i, (c, o) in enumerate([(1, 1), (1, 1), (1, 0), (0, 1), (0, 0), (0, 0)])]
    says(same(ask("C10.levels", (rows,))[0]["community"]["adjusted"], 0), "Discussion: composition or a path through own ties")


@work("C12")
def christakis(rng):
    people = [[x, int(x in "abc")] for x in "abcdef"]
    ties = [list(p) for g in ("abc", "def") for p in combinations(g, 2)]
    names = dict(zip("abcdef", rng.sample("abcdef", 6)))
    first, renamed = ask("C12.clustering", (people, ties, 1), ([[names[p], s] for p, s in people],
                                                               [[names[a], names[b]] for a, b in ties], 1))
    says(first["excess"] > 0 and same(first["excess"], renamed["excess"]), "Methods: more than after random placement")
    says(same(first["expected"], 2 / 5), "Methods: the baseline keeps the network and the number of smokers")
    data = {m: ask("C12.explanations", (m, .1))[0] for m in ("selection", "shared", "influence")}
    says(all(same(r["observed"], .9) for r in data.values()), "Three explanations fit one cluster")
    says(data["selection"]["assignedTies"] < data["shared"]["assignedTies"]
         and data["shared"]["separateSettings"] < data["influence"]["separateSettings"]
         and data["influence"]["contactEffect"] > 0 == data["shared"]["contactEffect"], "Each fails in its own test")
    for name, effect in (("shared", False), ("influence", True)):
        (_, forced), = [CLAIMS["C12"](name, [1, 1], 1, 10)]
        says((abs(forced[1] - forced[0]) > .5) == effect, "The older rule names the same two mechanisms")
    whole, scattered = ask("C12.collective", ([[x, 1, int(x in "def")] for x in "abcdef"], ties, ties),
                           ([[x, 1, int(x not in "ad")] for x in "abcdef"], ties, ties))
    says(whole["meanSize"][1] == 3 > scattered["meanSize"][1] and whole["whole"] == 1, "Results: groups quit together")
    story = [["e", 1, 1, 0], ["a", 1, 0, 0]]
    named, by = ask("C12.direction", (story, [["e", "a"]]), (story, [["a", "e"]]))
    says(named["named"]["prior"]["table"] == by["namedBy"]["prior"]["table"] == [1, 0, 0, 0]
         and by["named"]["prior"]["table"] == [0] * 4, "Results: a friend one named stopped first")


@work("C16")
def kim_lee_2024(rng):
    for _ in range(8):
        rows = [[rng.randint(1, 4), rng.randint(0, 9)] for _ in range(12)] + [[1, 3], [4, 3]]
        r = ask("C16.items", (rows,))[0]
        says(r["included"] > r["excluded"], "477: the shared item adds to the correlation")
    both_fall = ask("C16.apart", ([["a", "75+", 9, 6, 3, 2, 4, 4]],))[0][0]
    says(both_fall[1] < 0 and both_fall[2] < 0 and both_fall[4] == 1, "481: less contact and less loneliness")
    wave = ask("C16.fixed", ([["a", 1, 2], ["b", 2, 4]],))[0]
    says(wave["within"] is None and wave["pooled"] == 2, "Table 4: one wave has no change within persons")
    middle, older, oldest = ask("C16.periods", ("45-64",), ("65-74",), ("75+",))
    says(middle["change"] > 0 > older["change"] > oldest["change"], "481: a stronger link for the youngest group only")
    panel = [[76, 78, 5, 5, 9, 6, 3, 2]]
    says(CLAIMS["C16"](panel, 75)[2:] == [0, None], "481: two dimensions, separately observed")


@work("C15")
def kim_2017(rng):
    child = ["child", "tie", "a", 52]
    one, more, other = ask("C15.network", ([child],), ([child, ["child", "tie", "b", 52]],), ([child, ["friend", "tie", "b", 52]],))
    says(one["diversity"] == more["diversity"] and more["size"] == other["size"] and other["diversity"] == [2, 2],
         "4 and 9-10: size and diversity")
    grow = [["a", 1, 2, 1, 2, 0], ["b", 1, 1, 1, 2, 0], ["c", 1, 1, 1, 1, 0]]
    stimulated, relieved = ask("C15.added", ([r + [int(r[0] == "a")] for r in grow],), ([r + [int(r[0] == "b")] for r in grow],))
    says(stimulated["newRole"] > 0 == stimulated["sameRoles"] and relieved["sameRoles"] > 0 == relieved["newRole"],
         "6-7: the two mechanisms expect opposite results")
    turns = [r["turn"] for r in ask("C15.trajectory", (3, 0), (3, 3), (3, 6))]
    says(turns[0] < turns[1] < turns[2], "15-17: the best number of roles rises with time")
    now, later = (CLAIMS["C15"]([["child", 2]], 3, w)[1] for w in (0, 1))
    says(later > now, "The synthetic curve in claims moves the same way")
    curves = calculations("health", "C15")["synthetic_curves"]
    says(curves[1][1] > curves[0][1] and curves[1][0] > curves[0][0], "The synthetic curve in calculations moves the same way")


@work("C11")
def kim_2010(rng):
    composition_of("C11.composition")
    slope, by_trust = PRINTED["C11", "education"], PRINTED["C11", "education by trust"]
    for t in (-.4, .2, .5):
        r = ask("C11.gap", (-2, -2, slope, by_trust, -.5, t))[0] if t > -.5 else None
        says(same(r["logOdds"][1], slope + by_trust * t) and r["probability"][1] < 0,
             "83 Table 5: the association with education depends on the trust of the place")
    r = ask("C11.pooled", ([["a", "X", 1], ["b", "X", 4]],))[0]
    says(r[0][1] != r[0][2] and r[0][1] == r[1][1], "72 n. 9: places are made of their respondents")
    sick, well = [[[4] * 5, 0, 1], [[1] * 5, 1, 0]], [[[1] * 5, 0, 1], [[4] * 5, 1, 0]]
    says(CLAIMS["C11"](sick) == CLAIMS["C11"](well), "Averages for a place do not show who is ill")


def printed():
    with (HERE / "constants.tsv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    says(all(all(r.values()) for r in rows) and len({(r["work"], r["name"]) for r in rows}) == len(rows),
         "constants.tsv: incomplete or repeated")
    says(all(r["read"] in ("both", "implementer", "reviewer") and r["use"] in ("code", "record") for r in rows),
         "constants.tsv: unknown reader or use")
    global RECORDED
    RECORDED = {(r["work"], r["name"]) for r in rows if r["use"] == "record"}
    return {(r["work"], r["name"]): float(r["value"]) for r in rows}


PRINTED = printed()
CACHE = {}


def calculations(group, ref):
    if group not in CACHE:
        CACHE[group] = run_path(str(ROOT / f"calculations/{group}/check.py"))["CLAIMS"]
    return CACHE[group][ref]()


def shared():
    """The same printed number wherever it is used. Returns the number of comparisons."""
    p, seen = PRINTED, []

    def equal(ref, name, value):
        says(isclose(float(value), p[ref, name], rel_tol=0, abs_tol=1e-9),
             f"{ref} {name}: {float(value)} in use, {p[ref, name]} in constants.tsv")
        seen.append((ref, name))
    coleman_1988 = calculations("foundations", "F06")
    equal("F06", "logit intercept", coleman_1988["logit_intercept"])
    equal("F06", "logit moves", coleman_1988["move_coefficient"])
    for outcome, view in (("substances", "expressive"), ("substances", "theistic"), ("trouble", "expressive"),
                          ("trouble", "theistic"), ("volunteering", "expressive"), ("volunteering", "utilitarian")):
        equal("R13", f"{outcome} {view}", log(ask("R13.published", (outcome, view, "community"))[0]["ratio"]))
    equal("R13", "volunteering expressive", log(1 + calculations("relations", "R13")["example"]["volunteer_count_change_pct"] / 100))
    for outcome, kind, name in (("known", "opportunity", "hispanic"), ("density", "preference", "extroversion"),
                                ("race", "opportunity", "native")):
        equal("R03", f"{outcome} {name} sign", dict(ask("R03.related", (outcome,))[0][kind])[name])
    for predictor in ("friends using substances", "friends in trouble", "friends volunteering", "adult network closure"):
        r = ask("R13.second", (predictor,))[0]
        for view in ("expressive", "utilitarian", "theistic"):
            equal("R13", f"{predictor}, {view}", r[view][0])
    for name, period in (("early", "2007-2011"), ("late", "2012-2017")):
        r = ask("C01.stages", (period,))[0]
        for term in ("linear", "squared"):
            equal("C01", f"{name} {term}", r[term][0])
            equal("C01", f"{name} {term} error", r[term][1])
    seen.append(("C01", "highest centrality, all years"))  # in the check of C01
    for measure in ("received closeness", "given closeness", "received consultation", "given consultation",
                    "own closeness", "own consultation", "conversations", "meetings"):
        equal("C04", f"{measure} p", ask("C04.foretell", (measure,))[0]["p"])
    for name, value in zip(("", " error", " hazard ratio"), ask("C04.foretell", ("received closeness",))[0]["model"]):
        equal("C04", f"received closeness{name}", value)
    equal("C02", "director", calculations("applications", "C02")["example"]["log_odds_change"]
          - p["C02", "fellow actor"] - p["C02", "writer"])
    seen += [("C02", "fellow actor"), ("C02", "writer")]  # one by one in the check of C02
    equal("C04", "received closeness", log(calculations("applications", "C04")["example"]["hazard_ratio"]))
    equal("C07", "Gwanak net moves", calculations("applications", "C07")["example"]["net_flow"])
    for name, value in zip(("respondents 1995 first", "respondents 1995 second", "respondents 2002"),
                           calculations("health", "C23")["source_sizes"]):
        equal("C23", name, value)
    for form, model in product(("bonding", "bridging"), ("together", "alone")):
        r = ask("C10.association", (form, model))[0]
        equal("C10", f"{form} {model}", r["logOdds"])
        if model == "together":
            equal("C10", f"{form} error", (r["interval"][1] - r["logOdds"]) / 1.96)
    says(same(calculations("health", "C10")["example"]["difference"],
              p["C10", "bonding together"] - p["C10", "bridging together"]), "C10: calculations use other coefficients")
    for form in ("bonding", "bridging"):
        equal("C10", f"{form}, white respondents", ask("C10.association", (form, "race"))[0]["logOdds"])
        for name in ("Black", "Asian", "Native", "Other"):
            equal("C10", f"{form} by {name}", ask("C10.race", (form, name))[0]["interaction"][0])
    for group in ("45-64", "65-74", "75+"):
        for when, (slope, _) in zip(("before", "during"), ask("C16.periods", (group,))[0]["loneliness"]):
            equal("C16", f"loneliness {group} {when}", slope)
    equal("C12", "spouse reduction", 100 - calculations("health", "C12")["example"]["remaining"])
    oldest = calculations("health", "C16")["example"]["within_group_change"]
    says(same(oldest, p["C16", "reference group change"] + p["C16", "oldest group interaction"]), "C16: other coefficients")
    seen += [("C16", "reference group change"), ("C16", "oldest group interaction")]
    at = {(d, t): r for (d, t), r in zip(((0, 0), (1, 0), (2, 0), (1, 1)), ask("C15.trajectory", (0, 0), (1, 0), (2, 0), (1, 1)))}
    squared = (at[2, 0]["againstNone"] - 2 * at[1, 0]["againstNone"]) / 2
    equal("C15", "roles squared", squared)
    equal("C15", "roles", at[1, 0]["againstNone"] - squared)
    equal("C15", "roles by year", at[1, 1]["againstNone"] - at[1, 0]["againstNone"])
    equal("C15", "year", at[0, 0]["yearly"])
    equal("C11", "constant model 4", log(calculations("health", "C11")["example"]["values"][1]) - 1.894)
    seen += [("C11", "education"), ("C11", "education by trust")]  # in the check of C11
    says(set(seen) == set(PRINTED) - RECORDED, f"constants.tsv: use {set(seen) ^ (set(PRINTED) - RECORDED)}")
    return len(seen)


def attempt(ref):
    try:
        CHECKS[ref](random.Random(ref))
    except Exception as error:
        return f"{ref}: {error}"


def run():
    if len(CHECKS) != 28:
        raise ValueError(f"{len(CHECKS)} works checked instead of 28")
    failures = [x for x in map(attempt, CHECKS) if x]
    if failures:
        raise ValueError("\n".join(failures))
    numbers = shared()
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda m: both(m, ASKED[m]), ASKED))
    return len(CHECKS), numbers


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    works, numbers = run()
    print(f"{works} works keep what their arguments require. {numbers} uses of printed numbers agree")
