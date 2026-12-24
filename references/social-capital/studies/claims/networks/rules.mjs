// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

function requireInput(ok) {
  if (!ok) throw new RangeError("outside the case domain");
}
const count = x => Number.isSafeInteger(x) && x >= 0;
const name = x => typeof x === "string" && x.length > 0;
function distinct(xs) {
  requireInput(Array.isArray(xs) && xs.every(name) && new Set(xs).size === xs.length);
}

export function opportunities(tasks, before, after, referrals) {
  for (const group of [tasks, before, after, referrals]) {
    distinct(group);
    requireInput(group.every(x => tasks.includes(x)));
  }
  const open = tasks.filter(x => !before.includes(x));
  const closed = open.filter(x => after.includes(x));
  return {
    openBefore: open.length, openAfter: tasks.length - after.length, closed: closed.length,
    introducedAndClosed: closed.filter(x => referrals.includes(x)).length,
  };
}

export function support(linear, squared, low, high, lag) {
  requireInput([linear, squared, low, high].every(Number.isFinite));
  requireInput(low >= 0 && low < high && squared <= 0 && count(lag));
  if (lag !== 1) return null;
  const slope = x => linear + 2 * squared * x;
  requireInput([low, high].every(x => Number.isFinite(slope(x))));
  if (linear === 0 && squared === 0) return "flat";
  if (slope(low) <= 0) return "decreasing";
  if (slope(high) >= 0) return "increasing";
  return "interior peak";
}

export function billing(actor, history, current, peers, writers, director) {
  distinct(current);
  requireInput(current.includes(actor) && count(peers) && peers < current.length);
  requireInput(count(writers) && typeof director === "boolean");
  let incoming = 0;
  for (const row of history) {
    requireInput(Array.isArray(row) && row.length === 2);
    const [years, cast] = row;
    requireInput(count(years));
    distinct(cast);
    if (years === 0 || years > 5) continue;
    let preceded = false;
    for (const fellow of cast) {
      if (preceded) incoming++;
      if (fellow === actor) preceded = true;
    }
  }
  const eligible = current.slice(0, 10).includes(actor);
  const shift = (163 * peers + 359 * writers + (director ? 1224 : 0)) / 1000;
  return {incoming, eligible, teamLogOdds: eligible ? shift : null};
}

export function retention(incoming, terms) {
  requireInput(incoming.every(x => Array.isArray(x) && x.length === 2));
  distinct(incoming.map(x => x[0]));
  let score = 0;
  for (const [, weight] of incoming) {
    requireInput(weight === null || (count(weight) && weight >= 1 && weight <= 4));
    if (weight === null) score = null;
    else if (score !== null) score += weight;
  }
  requireInput(terms.every(t => typeof t === "boolean"));
  const stop = terms.findIndex(t => !t);
  return {n: incoming.length, score,
          relativeHazard: score === null ? null : Math.exp(-103 * score / 1000),
          time: stop < 0 ? terms.length : stop + 1, event: stop >= 0};
}

export function nominations(study, friendship, ranks) {
  requireInput(count(ranks) && ranks > 0 && study.length === friendship.length);
  function top(layer) {
    const scores = Array(layer.length).fill(0);
    layer.forEach((names, source) => {
      requireInput(Array.isArray(names) && names.length <= 5 && new Set(names).size === names.length);
      for (const target of names) {
        requireInput(count(target) && target < layer.length && target !== source);
        scores[target]++;
      }
    });
    const leaders = [];
    scores.forEach((score, i) => {
      if (score && new Set(scores.filter(n => n > score)).size < ranks) leaders.push(i);
    });
    return leaders;
  }
  const a = top(study), b = top(friendship);
  return {study: a, friendship: b, overlap: a.filter(i => b.includes(i))};
}

export function destinations(flows, threshold) {
  requireInput(count(threshold) && threshold > 0);
  const result = flows.map(() => ({students: 0, origins: 0, paths: 0}));
  const links = flows.map((row, i) => {
    requireInput(row.length === flows.length && row.every(count) && row[i] === 0);
    return row.map((amount, j) => {
      result[j].students += amount;
      requireInput(count(result[j].students));
      if (amount >= threshold) result[j].origins++;
      return amount >= threshold;
    });
  });
  links.forEach((row, i) => row.forEach((first, k) => {
    if (first) links[k].forEach((second, j) => {
      if (second && i !== j) result[j].paths++;
    });
  }));
  return result;
}

export function moves(city, focal, rows, includeExternal) {
  distinct(city);
  requireInput(city.includes(focal) && typeof includeExternal === "boolean");
  let inbound = 0, outbound = 0;
  for (const row of rows) {
    requireInput(Array.isArray(row) && row.length === 4);
    const [from, to, solo, n] = row;
    requireInput(name(from) && name(to) && typeof solo === "boolean" && count(n));
    if (!solo || from === to) continue;
    if (focal === to && (includeExternal || city.includes(from))) inbound += n;
    if (focal === from && (includeExternal || city.includes(to))) outbound += n;
  }
  requireInput(count(inbound) && count(outbound));
  return {inbound, outbound, net: inbound - outbound};
}

export const rules = {F15: opportunities, C01: support, C02: billing, C04: retention,
                      C05: nominations, C06: destinations, C07: moves};
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const cases = JSON.parse(readFileSync(0, "utf8"));
  const answers = cases.map(([key, args]) => {
    try {
      requireInput(args.length === rules[key].length);
      return rules[key](...args);
    } catch (err) {
      if (!(err instanceof RangeError)) throw err;
      return "invalid";
    }
  });
  process.stdout.write(JSON.stringify(answers));
}
