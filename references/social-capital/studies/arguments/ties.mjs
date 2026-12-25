// SPDX-License-Identifier: Apache-2.0
import { bit, byText, compare, jointly, label, matrix, mean, minus, need, number, serve, share, sum, table,
         whole, written } from "./domain.mjs";

const ratio = (x, y) => y ? x / y : null;
const maybeBit = x => x === null || bit(x);

function forward(rows, view, reference) {
  table(rows, 4, true);
  need(label(view) && label(reference) && view !== reference);
  need(rows.every(([, w, a, b]) => label(w) && whole(a, 5) && (b === null || whole(b, 5))));
  const seen = rows.filter(r => r[3] !== null);
  const used = seen.filter(r => r[1] === view || r[1] === reference);
  return {...compare(used.map(r => [r[2], r[1] === view ? 0 : 1, r[3]])), missing: rows.length - seen.length};
}

function reverse(rows, view) {
  table(rows, 4, true);
  need(label(view));
  need(rows.every(([, w, a, z]) => label(w) && whole(a, 5) && (z === null || label(z))));
  const seen = rows.filter(r => r[3] !== null);
  return {...compare(seen.map(r => [r[1], r[2] ? 0 : 1, r[3] === view ? 1 : 0])),
          missing: rows.length - seen.length};
}

// Table 1, 1606, in thousandths. An asterisk marks p < .05 against the community response.
const printed = {
  substances: {expressive: "129*", utilitarian: "80", theistic: "-211*"},
  trouble: {expressive: "203*", utilitarian: "77", theistic: "-226*"},
  volunteering: {expressive: "-305*", utilitarian: "-303*", theistic: "27"},
};

function published(outcome, view, other) {
  need(Object.hasOwn(printed, outcome) && view !== other);
  const row = {community: "0", ...printed[outcome]};
  need(Object.hasOwn(row, view) && Object.hasOwn(row, other));
  const gap = parseInt(row[view]) - parseInt(row[other]);
  const tested = [view, other].filter(x => x !== "community");
  return {ratio: Math.exp(gap / 1000), differs: tested.length === 1 ? row[tested[0]].endsWith("*") : null};
}

// Table 2, 1610, in thousandths: expressive, utilitarian, theistic and the joint Wald test.
const wave2 = {
  "expressivist": "1106*** 876*** 25 ***", "utilitarian": "534** 848*** 205 **",
  "theistic": "553** 733** 1242*** ***", "moral relativist": "225 -120 -391** ***",
  "friends using substances": "-9 -81 15 ", "friends in trouble": "-6 -172 -67 ",
  "friends volunteering": "49 -20 82 ", "friends of the same religion": "18 -40 58 ",
  "adult network closure": "-162** -168* 61 **", "dating": "35 34 -150 ", "number of friends": "177 270* -28 ",
};

function second(predictor) {
  need(typeof predictor === "string" && Object.hasOwn(wave2, predictor));
  const [a, b, c, joint] = wave2[predictor].split(" ");
  const [expressive, utilitarian, theistic] = [a, b, c].map(x => [parseInt(x) / 1000, x.replace(/[-0-9]/g, "")]);
  return {expressive, utilitarian, theistic, joint};
}

function together(people) {
  table(people, 5, true);
  need(people.every(r => r.slice(1, 4).every(bit) && number(r[4])));
  return jointly(people, ["opportunity", "preference", "ability"]);
}

// Table 2, 370. Significant coefficients by group. A minus sign is a negative coefficient.
const significant = {
  known: [["-black", "-hispanic"], ["extroversion"], []],
  discuss: [["-black", "-female", "-hispanic"], ["extroversion"], []],
  density: [["-asian"], ["extroversion"], ["quality"]],
  sex: [["age squared", "-female"], [], []],
  race: [["asian", "black", "hispanic", "-native", "other"], ["openness"], ["accuracy"]],
  age: [["-asian"], ["-extroversion"], []],
};

function related(outcome) {
  need(typeof outcome === "string" && Object.hasOwn(significant, outcome));
  const [opportunity, preference, ability] = significant[outcome].map(g =>
    g.map(x => x[0] === "-" ? [x.slice(1), -1] : [x, 1]));
  return {opportunity, preference, ability, unmarked: outcome === "density" ? [["openness", -1]] : []};
}

function density(pairs) {
  const quarters = new Map([["friends", 4], ["family", 3], ["acquaintances", 2], ["strangers", 0], ["dislike", 0]]);
  need(Array.isArray(pairs) && pairs.every(p => p === null || quarters.has(p)));
  const total = sum(pairs.map(p => quarters.get(p) ?? 0)) / 4, missing = pairs.filter(p => p === null).length;
  return {density: ratio(total, pairs.length - missing), missing, ifZero: ratio(total, pairs.length)};
}

function order(people) {
  table(people, 4, true);
  need(people.every(([, t, f, y]) => bit(t) && bit(f) && number(y)));
  const cell = (t, f) => mean(people.filter(p => p[1] === t && p[2] === f).map(p => p[3]));
  const before = minus(cell(1, 1), cell(0, 1)), after = minus(cell(1, 0), cell(0, 0));
  return {before, after, interaction: minus(after, before)};
}

function available(population, own, contacts) {
  table(population, 2, true);
  const size = new Map(population), all = sum(population.map(r => r[1]));
  need(population.every(r => whole(r[1])) && (size.get(own) ?? 0) >= 1 && all > 1);
  need(Array.isArray(contacts) && contacts.every(c => size.has(c)));
  for (const c of contacts) size.set(c, size.get(c) - 1);
  need([...size].every(([g, n]) => n >= (g === own ? 1 : 0)));
  for (const c of contacts) size.set(c, size.get(c) + 1);
  const observed = ratio(contacts.filter(c => c !== own).length, contacts.length);
  const expected = 1 - (size.get(own) - 1) / (all - 1);
  return {observed, expected, excess: minus(observed, expected)};
}

function explain(relations) {
  table(relations, 5, true);
  need(relations.every(r => r.slice(1).every(bit)));
  return jointly(relations, ["strength", "parentChild", "woman"]);
}

function supply(kinds) {
  table(kinds, 3, true);
  need(kinds.length && kinds.every(([, n, p]) => whole(n) && share(p)));
  const amounts = kinds.map(([kind, n, p]) => [kind, n * p]);
  const top = rows => rows.filter(([, x]) => rows.every(([, y]) => y <= x)).map(r => r[0]).sort(byText);
  return {supply: amounts, total: sum(amounts.map(r => r[1])),
          likeliest: top(kinds.map(([k, , p]) => [k, written(p)])),
          largest: top(kinds.map(([k, n, p]) => [k, BigInt(n) * written(p)]))};
}

function kin(requests) {
  table(requests, 2, true);
  const count = new Map([["none", 0], ["not asked", 0], ["refused", 0], ["helped", 0], [null, 0]]);
  for (const [, s] of requests) {
    need(count.has(s));
    count.set(s, count.get(s) + 1);
  }
  const [none, notAsked, refused, helped, unknown] = count.values();
  return {none, notAsked, refused, helped, unknown, helpedIfAsked: ratio(helped, refused + helped)};
}

function disposable(isNew, intimacy, copresence, exchange, trust, start, end, seen) {
  need([isNew, intimacy, copresence, exchange, trust].every(maybeBit));
  need(number(start) && number(seen, start) && (end === null || number(end, start, seen)));
  // The lowest entry decides. Unknown lies between low and high.
  const lowest = Math.min(...[isNew, intimacy, copresence, exchange].map(x => x ?? 1 / 2));
  const four = [intimacy, copresence, exchange, trust];
  return {candidate: lowest === 1 ? true : lowest === 0 ? false : null, days: (end ?? seen) - start,
          ended: end !== null, apart: four.includes(0) && four.includes(1) || (four.includes(null) ? null : false)};
}

function baselines(people, ties) {
  table(people, 3, true);
  need(people.every(([, c, u]) => label(c) && label(u)));
  const m = matrix(people.map(p => p[0]), ties);
  // Counts of [similar tied, tied, similar, all] pairs inside units and across them.
  const inside = [0, 0, 0, 0], across = [0, 0, 0, 0];
  people.forEach(([, c, u], i) => people.slice(0, i).forEach(([, d, v], j) => {
    const into = u === v ? inside : across, tied = m[i][j], same = c === d ? 1 : 0;
    [same * tied, tied, same, 1].forEach((x, k) => { into[k] += x; });
  }));
  const report = ([a, b, c, d]) => {
    const observed = ratio(a, b), expected = ratio(c, d);
    return {observed, expected, excess: minus(observed, expected)};
  };
  return {whole: report(inside.map((x, k) => x + across[k])), within: report(inside), crossing: across[1]};
}

function turnover(ties) {
  need(table(ties, 2).every(r => r.every(bit)));
  const n = (same, ended) => ties.filter(t => t[0] === same && t[1] === ended).length;
  const [a, b, c, d] = [n(1, 0), n(1, 1), n(0, 0), n(0, 1)];
  return {formed: ratio(a + b, a + b + c + d), remaining: ratio(a, a + c),
          endedSame: ratio(b, a + b), endedDifferent: ratio(d, c + d)};
}

function consolidation(pairs) {
  need(table(pairs, 3).every(r => r.every(bit)));
  return compare(pairs.map(([a, b, tied]) => [b, 1 - a, tied]));
}

function synthesis(findings, trait, measure) {
  table(findings, 5);
  need(findings.every(f => f.every(label) && ["+", "-", "ns"].includes(f[4])) && label(trait) && label(measure));
  need(new Set(findings.map(f => JSON.stringify(f.slice(0, 4)))).size === findings.length);
  const count = {"+": 0, "-": 0, ns: 0}, studies = new Set();
  for (const [s, , t, m, r] of findings) if (t === trait && m === measure) {
    count[r]++;
    studies.add(s);
  }
  const seen = Object.keys(count).filter(k => count[k]).join(" ");
  const reading = {"": "not assessed", ns: "not significant", "+": "positive", "-": "negative",
                   "+ ns": "mixed", "- ns": "mixed"}[seen] ?? "conflicting";
  return {studies: studies.size, positive: count["+"], negative: count["-"], ns: count.ns, reading};
}

function formation(people, before, after) {
  table(people, 2, true);
  need(people.every(p => bit(p[1])));
  const [a, b] = [before, after].map(w => matrix(people.map(p => p[0]), w, true));
  const report = level => {
    const n = [[0, 0], [0, 0]];
    people.forEach(([, h], i) => people.forEach((_, j) => { if (h === level && i !== j) n[a[i][j]][b[i][j]]++; }));
    return {formed: ratio(n[0][1], n[0][0] + n[0][1]), kept: ratio(n[1][1], n[1][0] + n[1][1])};
  };
  return {high: report(1), low: report(0)};
}

export const rules = {
  "R13.forward": forward, "R13.reverse": reverse, "R13.published": published,
  "R13.second": second,
  "R03.together": together, "R03.related": related, "R03.density": density,
  "R03.order": order, "R03.available": available,
  "R05.explain": explain, "R05.supply": supply, "R07.kin": kin, "R07.disposable": disposable,
  "R08.baselines": baselines, "R08.turnover": turnover, "R08.consolidation": consolidation,
  "R22.synthesis": synthesis, "R22.formation": formation,
};
serve(import.meta.url, rules);
