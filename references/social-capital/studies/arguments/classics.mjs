// SPDX-License-Identifier: Apache-2.0
import { allSteps, bit, byText, compare, label, matrix, mean, merged, minus, need, number, serve,
         share, sum, table, whole, written } from "./domain.mjs";

const names = xs => need(Array.isArray(xs) && xs.every(label) && new Set(xs).size === xs.length);
const maybeBit = x => x === null || bit(x);

function sanction(affected, required, ties) {
  table(affected, 3, true);
  const tasks = Array.isArray(required);
  need(tasks ? required.length && required.every(label) && new Set(required).size === required.length
             : number(required, 0) && required > 0);
  need(affected.every(([, h, c]) => bit(h) &&
       (tasks ? Array.isArray(c) && c.every(label) : number(c, 0))));
  // What a group still lacks: tasks nobody holds, or the missing amount.
  const lacking = rows => tasks ? required.filter(t => !rows.some(r => r[2].includes(t))).length
                                : required - sum(rows.map(r => r[2]));
  const harmed = affected.filter(r => r[1]);
  const alone = harmed.filter(r => lacking([r]) <= 0).map(r => r[0]).sort(byText);
  let joint = false;
  if (ties === null) {
    if (harmed.length > 1 && lacking(harmed) <= 0) joint = null;
  } else {
    const names = affected.map(r => r[0]);
    const groups = merged(names, affected.map(r => r[1]), matrix(names, ties));
    joint = groups.filter(g => g.length > 1)
                  .some(g => lacking(harmed.filter(r => g.includes(r[0]))) <= 0);
  }
  return {externality: harmed.length > 0, alone, joint, possible: alone.length ? true : joint};
}

function credit(slips) {
  table(slips, 3, true);
  need(slips.every(([, n, t]) => number(n, 0) && (t === null || share(t))));
  const total = unknown => sum(slips.map(([, n, t]) => n * (t ?? unknown)));
  return {outstanding: sum(slips.map(r => r[1])), callable: [total(0), total(1)]};
}

function family(less, more, relation) {
  need(share(relation) && number(less, 0) && number(more, less));
  const gain = f => f(more) - f(less);
  return {product: gain(h => h * relation), minimum: gain(h => Math.min(h, relation)),
          additive: gain(h => h + relation)};
}

function invest(cost, own, others) {
  need(number(cost, 0) && number(own, 0) && Array.isArray(others) && others.every(x => number(x, 0)));
  const price = written(cost), first = written(own);
  const alone = first > price, together = others.reduce((total, x) => total + written(x), first) > price;
  return {alone, together, underinvestment: together && !alone};
}

function structure(people, ties) {
  names(people);
  need(table(ties, 3).every(t => t[2] === 1 || t[2] === 2));
  const all = matrix(people, ties.map(t => t.slice(0, 2)));
  const strong = matrix(people, ties.filter(t => t[2] === 2).map(t => t.slice(0, 2)));
  // Shared strong contacts of each unconnected pair are the forbidden triads.
  const openTriads = near => sum(people.flatMap((_, i) => people.slice(0, i).map((_, j) =>
    near[i][j] ? 0 : sum(strong[i].map((x, k) => x * strong[j][k])))));
  const forbidden = openTriads(all), strongForbidden = openTriads(strong);
  const at = new Map(people.map((x, i) => [x, i]));
  const exceptions = ties.filter(([a, b, s]) => {
    const [x, y] = [strong[at.get(a)], strong[at.get(b)]];
    const shared = all[at.get(a)].some((v, k) => v && all[at.get(b)][k]);
    return s === 2 && !shared && sum(x) + sum(y) > 2;
  }).map(([a, b]) => [a, b].sort(byText)).sort((p, q) => byText(p.join("\n"), q.join("\n")));
  const inside = people.map(() => 1), size = g => g.length, up = (a, b) => a - b;
  const groups = merged(people, inside, strong);
  // A group of n is a clique when it holds n(n - 1) / 2 ties.
  const strongTies = ties.filter(t => t[2] === 2).length;
  return {forbidden, strongForbidden, exceptions, groups: merged(people, inside, all).map(size).sort(up),
          strongGroups: groups.map(size).sort(up),
          cliques: strongTies === sum(groups.map(g => g.length * (g.length - 1) / 2))};
}

function transmission(people, ties, chance, steps) {
  names(people);
  need(table(ties, 3).length <= 12 && ties.every(t => t[2] === 1 || t[2] === 2));
  need(number(chance, 0, 1) && chance > 0 && chance < 1 && (steps === null || whole(steps)));
  matrix(people, ties.map(t => t.slice(0, 2)));
  const at = new Map(people.map((x, i) => [x, i]));
  // Expected pairs for a list of ties. Each removal is a new calculation.
  const pairs = list => {
    let total = 0;
    for (let set = 0; set < 1 << list.length; set++) {
      const working = list.filter((_, i) => set >> i & 1).map(([a, b]) => [at.get(a), at.get(b)]);
      const k = working.length;
      let reached = 0;
      for (const start of new Set(working.flat())) {
        // Go once over the working ties for each step. At most k steps add anybody.
        let seen = new Set([start]);
        for (let t = 0; t < Math.min(steps ?? k, k); t++) {
          const wider = new Set(seen);
          for (const [a, b] of working) {
            if (seen.has(a)) wider.add(b);
            if (seen.has(b)) wider.add(a);
          }
          seen = wider;
        }
        reached += (seen.size - 1) / 2;
      }
      total += reached * chance ** k * (1 - chance) ** (list.length - k);
    }
    return total;
  };
  const full = pairs(ties);
  const loss = kind => mean(ties.filter(t => t[2] === kind).map(t => full - pairs(ties.filter(u => u !== t))));
  return {pairs: full, weakLoss: loss(1), strongLoss: loss(2)};
}

function contingency(categories, few) {
  table(categories, 5, true);
  need(whole(few) && categories.every(([, n, c, l, v]) => whole(n) && bit(c) && bit(l) && share(v)));
  return compare(categories.map(([, n, c, l, v]) => [`${c}${l}`, n <= few ? 0 : 1, v]));
}

function category(managers) {
  table(managers, 4, true);
  need(managers.every(([, h, x, y]) => label(h) && number(x) && number(y)));
  // Sums over pairs of managers with the same human capital, which need no means.
  const size = new Map();
  for (const [, h] of managers) size.set(h, (size.get(h) ?? 0) + 1);
  let xx = 0, yy = 0, xy = 0;
  for (const [, h, x, y] of managers) for (const [, g, u, v] of managers) {
    if (h !== g) continue;
    const w = 1 / (2 * size.get(h));
    xx += w * (x - u) ** 2;
    yy += w * (y - v) ** 2;
    xy += w * (x - u) * (y - v);
  }
  const r = xx && yy ? xy / Math.sqrt(xx * yy) : null;
  return {correlation: r, value: r === null ? null : Math.abs(r), slope: xx ? xy / xx : null};
}

function brokerage(people, ties, ego, used) {
  names(people);
  need(people.includes(ego));
  const m = matrix(people, ties), e = people.indexOf(ego);
  const hole = (a, b) => a !== b && a >= 0 && b >= 0 && m[e][a] && m[e][b] && !m[a][b];
  let twice = 0;
  people.forEach((_, a) => people.forEach((_, b) => { if (hole(a, b)) twice++; }));
  const acted = table(used, 2).map(pair => pair.map(x => people.indexOf(x)));
  need(acted.every(([a, b]) => hole(a, b)));
  need(new Set(acted.map(p => String(p.sort((a, b) => a - b)))).size === used.length);
  return {opportunities: twice / 2, used: used.length};
}

function network(contacts, now, lasts) {
  table(contacts, 5, true);
  need(number(now) && number(lasts, 0));
  need(contacts.every(([, a, b, t, k]) => maybeBit(a) && maybeBit(b) &&
                      (t === null || number(t, -1e9, now)) && number(k, 0)));
  const state = ([, a, b, t]) => {
    if (a === 0 || b === 0 || (t !== null && now - t > lasts)) return "no";
    return a === null || b === null || t === null ? "unknown" : "ready";
  };
  const pick = s => contacts.filter(c => state(c) === s);
  return {ready: pick("ready").map(c => c[0]).sort(byText), unknown: pick("unknown").map(c => c[0]).sort(byText),
          amounts: pick("ready").map(c => c[4]).sort((a, b) => a - b)};
}

function accumulate(people, keep, rate, returns, periods) {
  need(table(people, 3, true).length === 2 && share(keep) && number(rate, 0, 10));
  need(people.every(([, k, n]) => number(k, 0) && k > 0 && number(n, 0, 10)));
  need(["proportional", "equal"].includes(returns) && whole(periods, 50));
  // Closed forms of the two recursions.
  const paths = people.map(([, k, n]) => Array.from({length: periods + 1}, (_, t) => {
    if (returns === "proportional") return k * (keep + rate * n) ** t;
    const series = keep === 1 ? t : (1 - keep ** t) / (1 - keep);
    return k * keep ** t + rate * n * series;
  }));
  const ends = [0, periods].map(t => paths.map(p => p[t]));
  return {paths, gap: ends.map(([a, b]) => a - b), ratio: ends.map(([a, b]) => b ? a / b : null)};
}

function loan(sources, complete, received) {
  table(sources, 3, true);
  need(bit(complete) && bit(received) && sources.every(([, w, m]) => bit(w) && bit(m)));
  const able = sources.filter(([, w, m]) => w && m).length;
  need(!(received && complete && !able));
  return {willing: sources.filter(r => r[1]).length,
          feasible: able || received ? true : complete ? false : null, received: received === 1};
}

function motives(repaid, guaranteed, bounded, scheduled) {
  need([null, "nobody", "recipient", "community"].includes(repaid));
  need([guaranteed, bounded, scheduled].every(maybeBit));
  // [source, repaid by, guarantee, bounded, scheduled], null where the source says nothing.
  const patterns = [
    ["bounded solidarity", "nobody", null, 1, null], ["value introjection", "nobody", null, 0, null],
    ["enforceable trust", "community", null, null, null], ["enforceable trust", "recipient", 1, null, null],
    ["reciprocity", "recipient", 0, null, 0], ["market exchange", "recipient", 0, null, 1]];
  const record = [repaid, guaranteed, bounded, scheduled];
  const fits = patterns.filter(p => record.every((x, i) => x === null || p[i + 1] === null || x === p[i + 1]));
  return [...new Set(fits.map(p => p[0]))].sort(byText);
}

function hiring(members, outsiders, jobs, restricted) {
  need([members, outsiders, jobs].every(x => whole(x)) && bit(restricted));
  const chance = n => n ? Math.min(n, jobs) / n : 0;
  const open = chance(members + outsiders);
  return {members: members ? (restricted ? chance(members) : open) : null,
          outsiders: outsiders ? (restricted ? 0 : open) : null};
}

function claim(definition, outcomes, measured, rivals, origin) {
  for (const items of [definition, outcomes]) need(Array.isArray(items) && items.length && items.every(label));
  need(measured === null || (Array.isArray(measured) && measured.length === 2 && measured.every(x => number(x))));
  need(maybeBit(rivals) && maybeBit(origin));
  const answer = x => x === null ? null : x === 1;
  const checks = {separate: definition.every(x => !outcomes.includes(x)),
                  ordered: measured && measured[0] < measured[1], rivals: answer(rivals), origin: answer(origin)};
  const all = Object.values(checks);
  return {...checks, ready: all.some(x => x === false) ? false : all.every(Boolean) ? true : null};
}

function access(contacts, used) {
  table(contacts, 2, true);
  need(contacts.every(c => number(c[1], 0)));
  const chosen = contacts.find(c => c[0] === used);
  need(used === null || chosen);
  const order = contacts.map(c => c[1]).sort((a, b) => a - b);
  return {highest: order.at(-1) ?? null, count: order.length,
          range: order.length ? order.at(-1) - order[0] : null, used: chosen ? chosen[1] : null};
}

// Figure 1, 473. A minus sign marks the arrows printed as negative.
const arrows = {origin: ["network"], education: ["network", "contact", "attained"], extensity: ["network"],
                network: ["-tie", "contact", "attained"], tie: ["-contact"], contact: ["attained"], attained: []};

function routes(start, end) {
  need(Object.hasOwn(arrows, start) && Object.hasOwn(arrows, end) && start !== end);
  const follow = here => here === end ? [[[end], 1]] : arrows[here].flatMap(arrow =>
    follow(arrow.replace("-", "")).map(([path, sign]) => [[here, ...path], arrow[0] === "-" ? -sign : sign]));
  return follow(start).map(([path, sign]) => [path.join(">"), sign]).sort((a, b) => byText(a[0], b[0]));
}

function propositions(searches) {
  table(searches, 5, true);
  need(searches.every(([, o, w, c, y]) => bit(o) && number(y, 0) &&
                      (w === null && c === null || bit(w) && bit(c))));
  const users = searches.filter(r => r[3] !== null), rest = searches.filter(r => r[3] === null);
  const share1 = o => mean(users.filter(r => r[1] === o).map(r => r[3]));
  return {resources: compare(users.map(r => [r[1], 1 - r[3], r[4]])),
          tie: compare(users.map(r => [r[1], 1 - r[2], r[3]])), position: minus(share1(1), share1(0)),
          informal: minus(mean(users.map(r => r[4])), mean(rest.map(r => r[4])))};
}

function capital(resource, invested, mobilized, returned) {
  need([resource, invested, mobilized].every(bit) && maybeBit(returned));
  // Each stage needs the one before it.
  need(invested <= resource && mobilized <= invested && (returned ?? 0) <= mobilized);
  return {capital: invested + mobilized === 2, processed: invested + mobilized, returned: returned === null ? null : returned === 1};
}

function spillover(people, own, shared) {
  table(people, 3, true);
  need(number(own, 0) && number(shared));
  need(people.every(([, a, n]) => (a === null || label(a)) && whole(n)));
  const total = new Map();
  for (const [, a, n] of people) total.set(a, (total.get(a) ?? 0) + n);
  return people.map(([p, a, n]) => {
    if (shared === 0) return [p, own * n];
    return [p, a === null || total.get(null) ? null : own * n + shared * (total.get(a) - n)];
  });
}

function reciprocity(events, person) {
  need(label(person) && table(events, 3).every(([a, b, e]) => label(a) && label(b) && a !== b
                                                           && ["receiver", "anyone", null].includes(e)));
  const count = {specific: [0, 0, 0], generalized: [0, 0, 0], unknown: [0, 0, 0]}, helpers = new Set();
  // Read backwards and remember who still helps the person later.
  for (const [giver, receiver, expects] of [...events].reverse()) {
    if (receiver === person) helpers.add(giver);
    if (giver !== person) continue;
    const row = expects === null ? count.unknown : expects === "anyone" ? count.generalized : count.specific;
    row[helpers.has(receiver) ? 0 : helpers.size ? 1 : 2]++;
  }
  return count;
}

function membership(start, leaving, joining) {
  need(number(start, 0) && share(leaving) && Array.isArray(joining) && joining.every(x => number(x, 0)));
  // Each cohort shrinks on its own from the period in which it joined.
  const cohorts = [start, ...joining];
  const path = cohorts.map((_, t) => sum(cohorts.slice(0, t + 1).map((n, k) => n * (1 - leaving) ** (t - k))));
  const top = Math.max(...path);
  return {path, peak: path.findIndex(x => x >= top - 1e-9)};
}

export const rules = {
  "F06.sanction": sanction, "F06.credit": credit, "F06.family": family, "F06.invest": invest,
  "F02.structure": structure, "F02.transmission": transmission,
  "F08.contingency": contingency, "F08.category": category, "F08.brokerage": brokerage,
  "F20.network": network, "F20.accumulate": accumulate,
  "F10.loan": loan, "F10.motives": motives, "F10.hiring": hiring, "F10.claim": claim,
  "F11.access": access, "F11.routes": routes, "F11.propositions": propositions,
  "F12.process": capital,
  "F17.spillover": spillover, "F17.reciprocity": reciprocity, "F17.membership": membership,
};
serve(import.meta.url, rules);
