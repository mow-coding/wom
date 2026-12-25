// SPDX-License-Identifier: Apache-2.0
import { allSteps, bit, byText, compare, label, matrix, mean, merged, minus, need, number,
         serve, share, sum, table, whole } from "./domain.mjs";

const times = (a, b) => a.map(row => b[0].map((_, j) => sum(row.map((x, k) => x * b[k][j]))));
const names = xs => {
  need(Array.isArray(xs) && xs.every(label) && new Set(xs).size === xs.length);
  return xs;
};

function act(people, before, after, unseen, broker, flows, introduced) {
  const order = [...names(people)].sort(byText), n = order.length, at = new Map(order.map((p, i) => [p, i]));
  const [old, later, hidden, met] = [before, after, unseen, introduced].map(t => matrix(order, t));
  const c = at.get(broker);
  need(c !== undefined);
  for (let i = 0; i < n; i++) {
    need(!hidden[c][i] && !met[c][i]);
    for (let j = 0; j < n; j++) need(!(old[i][j] && (hidden[i][j] || met[i][j])) && !(met[i][j] && !old[c][i]));
  }
  const passed = order.map(() => order.map(() => 0));
  for (const [a, b, via] of table(flows, 3)) {
    const [i, j] = [at.get(a), at.get(b)];
    need(via === broker && i !== undefined && j !== undefined && i !== j && old[c][i] && old[c][j]);
    passed[i][j] = passed[j][i] = 1;
  }
  const pairs = [];
  let open = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    if (later[c][i] && later[c][j] && !later[i][j]) open++;
    if (!old[c][i] || !old[c][j] || old[i][j]) continue;
    // One digit for each fact: unseen, tied later, introduced, passed on.
    const code = hidden[i][j] ? "undetermined"
      : {"100": "closed without record", "101": "closed without record", "110": "catalyst", "111": "catalyst",
         "001": "middleman", "010": "introduced, no tie yet", "011": "introduced, no tie yet"}[`${later[i][j]}${met[i][j]}${passed[i][j]}`] ?? "position only";
    pairs.push([order[i], order[j], code]);
  }
  return {pairs, before: pairs.filter(p => p[2] !== "undetermined").length, after: open};
}

function depend(people, ties, broker) {
  const m = matrix(names(people), ties), c = people.indexOf(broker);
  need(c >= 0);
  const d = allSteps(m), rest = allSteps(m.map((row, i) => row.map((x, j) => i === c || j === c ? 0 : x)));
  // The number of walks as long as the distance is the number of shortest paths.
  const walks = [m.map((row, i) => row.map((_, j) => i === j ? 1 : 0))];
  for (let k = 1; k < people.length; k++) walks.push(times(walks[k - 1], m));
  let through = 0, lost = 0;
  for (let i = 0; i < people.length; i++) for (let j = 0; j < i; j++) {
    if (i === c || j === c || d[i][j] === Infinity) continue;
    if (d[i][c] + d[c][j] === d[i][j])
      through += walks[d[i][c]][i][c] * walks[d[c][j]][c][j] / walks[d[i][j]][i][j];
    if (rest[i][j] === Infinity) lost++;
  }
  return {through, lost};
}

function trust(brokers) {
  table(brokers, 4, true);
  need(brokers.every(([, g, c, t]) => bit(g) && bit(c) && number(t)));
  const at = (g, c) => mean(brokers.filter(b => b[1] === g && b[2] === c).map(b => b[3]));
  const cohesive = minus(at(1, 1), at(0, 1)), loose = minus(at(1, 0), at(0, 0));
  return {cohesive, loose, difference: minus(cohesive, loose)};
}

function sides(people, ties, flows) {
  table(people, 2, true);
  need(people.every(p => label(p[1])));
  const m = matrix(people.map(p => p[0]), ties), at = new Map(people.map((p, i) => [p[0], i]));
  const groups = [...new Set(people.map(p => p[1]))].sort(byText), g = people.map(p => groups.indexOf(p[1]));
  const n = groups.map(() => groups.map(() => [0, 0])), brokers = people.map(() => false);
  for (const row of table(flows, 3)) {
    const [i, j, c] = row.map(x => at.get(x));
    need(i !== undefined && j !== undefined && c !== undefined && i !== j && m[c][i] && m[c][j]);
    brokers[c] = true;
    n[Math.min(g[i], g[j])][Math.max(g[i], g[j])][0]++;
  }
  m.forEach((row, i) => row.forEach((x, j) => { if (x && g[i] < g[j] && !brokers[i] && !brokers[j]) n[g[i]][g[j]][1]++; }));
  return n.flatMap((row, i) => row.map((x, j) => [groups[i], groups[j], ...x]).slice(i + 1)).filter(r => r[2] || r[3]);
}

// Square the matrix again and again. Every column then points to the leading vector. Two strong pairs
// far apart differ beyond the digits of a float, so this counts in whole units of 1e-200.
function leading(m) {
  const one = 10n ** 200n, most = xs => xs.reduce((a, b) => a > b ? a : b, 0n);
  const scaled = xs => { const top = most(xs); return xs.map(v => v * one / top); };
  let p = m.map(row => row.map(v => BigInt(v) * one));
  if (!m.length) return [];
  for (let k = 0; k < 300; k++) {
    const q = p.map(row => m.map((_, j) => row.reduce((s, v, i) => s + v * p[i][j], 0n)));
    const top = most(q.flat());
    p = q.map(row => row.map(v => v * one / top));
    const columns = m.map((_, j) => p.map(row => row[j]));
    if (columns.some(c => !most(c))) return null;
    const [first, ...others] = columns.map(scaled);
    if (others.every(c => c.every((v, i) => (v > first[i] ? v - first[i] : first[i] - v) < 10n ** 150n)))
      return first.map(v => Number(v / 10n ** 170n) / 1e30);
  }
  return null;
}

function project(credits, year) {
  need(table(credits, 3).every(([c, w, y]) => label(c) && label(w) && whole(y)) && whole(year));
  need(new Set(credits.map(r => JSON.stringify(r))).size === credits.length);
  const recent = credits.filter(r => r[2] <= year && r[2] > year - 3);
  const [companies, workers] = [0, 1].map(k => [...new Set(recent.map(r => r[k]))].sort(byText));
  need(companies.length >= 1 && companies.length <= 12);
  const a = companies.map(() => workers.map(() => 0));
  for (const [c, w] of recent) a[companies.indexOf(c)][workers.indexOf(w)] = 1;
  const joint = times(a, workers.map((_, j) => a.map(row => row[j])));
  const shared = joint.flatMap((row, i) => row.map((x, j) => [companies[i], companies[j], x]).slice(i + 1)).filter(r => r[2]);
  const linked = joint.map((row, i) => row.some((x, j) => i !== j && x > 0));
  if (merged(companies, linked, joint).length > 1) return {shared, centrality: null};
  const chosen = companies.map((_, i) => i).filter(i => linked[i]);
  const x = leading(chosen.map(i => chosen.map(j => i === j ? 1 : joint[i][j])));
  return {shared, centrality: x && companies.map((c, i) => [c, linked[i] ? x[chosen.indexOf(i)] : 0])};
}

function curve(linear, squared, observed) {
  need(number(linear) && number(squared) && table(observed, 3).length);
  need(observed.every(([c, y, x]) => label(c) && whole(y) && share(x)));
  need(new Set(observed.map(r => JSON.stringify(r.slice(0, 2)))).size === observed.length);
  const x = observed.map(r => r[2]).sort((a, b) => a - b), low = x[0], high = x.at(-1);
  const turn = squared ? linear / squared / -2 : null, times = new Map();
  for (const [c, , v] of observed) if (turn !== null && v > turn) times.set(c, (times.get(c) ?? 0) + 1);
  return {turn, inside: turn !== null && turn > low && turn < high, beyond: [times.size, sum([...times.values()])],
          slopes: [linear + low * squared * 2, linear + high * squared * 2]};
}

// Tables 6 and 7, model 3, 277-278, in hundredths.
const centralityTerms = {"2007-2011": [258, 196, -164, 111], "2012-2017": [215, 122, -254, 138]};

function stages(period) {
  need(typeof period === "string" && Object.hasOwn(centralityTerms, period));
  const [b, e, c, f] = centralityTerms[period];
  return {linear: [b / 100, e / 100], squared: [c / 100, f / 100], turn: b / c / -2};
}

function status(casts, weight) {
  need(Array.isArray(casts) && number(weight, 0));
  const people = [...new Set(casts.flatMap(names))].sort(byText);
  need(people.length >= 1 && people.length <= 12);
  const below = people.map(a => people.map(b => casts.some(c =>
    c.includes(a) && c.includes(b) && c.indexOf(a) < c.indexOf(b)) ? 1 : 0));
  // Add the chains of deference of up to 1, 3, 7, 15 ... steps. Squaring doubles the length each time.
  let score = people.map(() => 1), power = below.map(row => row.map(x => x * weight));
  for (let k = 0; k < 60 && power.flat().some(x => x > 1e-18); k++) {
    score = score.map((x, i) => x + sum(power[i].map((p, j) => p * score[j])));
    need(Math.max(...score) < 1e12);
    power = times(power, power);
  }
  need(power.flat().every(x => x <= 1e-18));
  return people.map((a, i) => [a, score[i], sum(below[i])]);
}

function record(ego, team, nominations, year) {
  const count = {actor: 0, writer: 0, director: 0}, known = c => Object.hasOwn(count, c);
  need(label(ego) && number(year) && table(team, 2).every(([p, c]) => label(p) && known(c)));
  need(team.some(([p, c]) => p === ego && c === "actor") && new Set(team.map(r => JSON.stringify(r))).size === team.length);
  need(table(nominations, 3).every(([p, c, y]) => label(p) && known(c) && number(y)));
  for (const [p, c] of team)
    if (p !== ego && Math.min(...nominations.filter(n => n[0] === p && n[1] === c).map(n => n[2])) < year) count[c]++;
  return {actors: count.actor, writers: count.writer, director: count.director > 0};
}

function mediated(actors) {
  table(actors, 4, true);
  need(actors.every(r => r.slice(1).every(bit)));
  return compare(actors.map(([, e, s, y]) => [s, 1 - e, y]));
}

function within(performances) {
  need(table(performances, 3).every(([a, t, y]) => label(a) && bit(t) && bit(y)));
  return compare(performances.map(([a, t, y]) => [a, 1 - t, y]));
}

function chances(base, own, team) {
  need(number(base, 1e-9, 1 - 1e-9) && number(own, -20, 20) && number(team, -20, 20));
  const odds = base / (1 - base), p = r => odds * r / (1 + odds * r);
  const [a, b] = [Math.exp(own), Math.exp(team)];
  return {own: p(a), team: p(b), both: p(a * b), excess: p(a * b) - p(a) - (p(b) - base)};
}

function directions(students, absent, answers) {
  const m = matrix(names(students), table(answers, 3).map(r => r.slice(0, 2)), true);
  need(names(absent).every(a => students.includes(a)) && m.every(row => sum(row) <= 5));
  const w = students.map(() => students.map(() => 0));
  for (const [a, b, s] of answers) {
    need(whole(s) && s >= 1 && s <= 4 && !absent.includes(a));
    w[students.indexOf(a)][students.indexOf(b)] = s;
  }
  return students.map((p, i) => [p, sum(w.map(row => row[i])), absent.includes(p) ? null : sum(w[i]),
                                 absent.every(a => a === p)]);
}

// Tables 2 to 4, 40. The table, then p in thousandths.
const foretold = new Map([["received closeness", [2, 25]], ["given closeness", [2, 75]], ["received consultation", [2, 52]],
  ["given consultation", [2, 141]], ["own closeness", [3, 400]], ["own consultation", [3, 777]],
  ["conversations", [4, 526]], ["meetings", [4, 966]]]);

function foretell(measure) {
  need(foretold.has(measure));
  const [number, p] = foretold.get(measure);
  return {table: number, p: p / 1000, significant: p < 50, model: p < 50 ? [-103, 46, 902].map(x => x / 1000) : null};
}

function waves(students, asked, answers) {
  need(names(students).length && table(asked, 2).every(([w, k]) => whole(w) && label(k)));
  const cells = new Map(asked.map(r => [JSON.stringify(r), []]));
  need(cells.size === asked.length);
  for (const [w, k, a, b] of table(answers, 4)) {
    const key = JSON.stringify([w, k]);
    need(cells.has(key));
    cells.get(key).push([a, b]);
  }
  return [...cells].map(([key, ties]) => {
    const m = matrix(students, ties, true), received = students.map((_, j) => sum(m.map(row => row[j])));
    need(m.every(row => sum(row) <= 5));
    const both = sum(m.map((row, i) => sum(row.map((x, j) => x * m[j][i])))), top = Math.max(...received, 1);
    return [...JSON.parse(key).reverse(), ties.length, ties.length / students.length, ties.length ? both / ties.length : null,
            students.filter((_, j) => received[j] === top).sort(byText)];
  }).sort((a, b) => byText(a[0], b[0]) || a[1] - b[1]);
}

function alone(students, answers) {
  table(students, 2, true);
  need(students.every(([, w]) => w === null || bit(w)));
  const m = matrix(students.map(s => s[0]), answers, true);
  need(m.every(row => sum(row) <= 5));
  const left = students.filter((_, i) => !sum(m[i]) && !m.some(row => row[i]));
  const having = w => left.filter(s => s[1] === w).map(s => s[0]);
  return {noProblem: having(0), withProblem: having(1), unknown: having(null)};
}

function moves(flows, age) {
  need(table(flows, 4).every(([a, b, g, n]) => label(a) && label(b) && label(g) && whole(n)));
  need(age === null || flows.some(r => r[2] === age));
  const total = new Map();
  for (const [a, b, g, n] of flows) {
    for (const x of [a, b]) if (!total.has(x)) total.set(x, [0, 0]);
    if (a === b || (age !== null && age !== g)) continue;
    total.get(b)[0] += n;
    total.get(a)[1] += n;
  }
  return [...total].map(([area, [i, o]]) => [area, i, o, i - o]).sort((x, y) => byText(x[0], y[0]));
}

function position(areas) {
  table(areas, 4, true);
  need(areas.length && areas.every(r => r.slice(1).every(n => whole(n))));
  const leading = k => areas.filter(r => areas.every(s => s[k] <= r[k])).map(r => r[0]).sort(byText);
  return {residents: leading(1), arrivals: leading(2), departures: leading(3), net: areas.map(([a, , i, o]) => [a, i - o])};
}

export const rules = {
  "F15.act": act, "F15.depend": depend, "F15.trust": trust, "F15.sides": sides,
  "C01.project": project, "C01.curve": curve, "C01.stages": stages,
  "C02.status": status, "C02.record": record, "C02.mediated": mediated, "C02.within": within, "C02.chances": chances,
  "C04.directions": directions, "C04.foretell": foretell, "C05.waves": waves, "C05.alone": alone,
  "C07.moves": moves, "C07.position": position,
};
serve(import.meta.url, rules);
