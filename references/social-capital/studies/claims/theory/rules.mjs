// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

function requireInput(ok) {
  if (!ok) throw new RangeError("Outside the model domain");
}
const label = x => typeof x === "string" && x.length > 0;
const bit = x => x === 0 || x === 1;
const score = x => Number.isInteger(x) && x >= 0 && x <= 100;
const sum = xs => xs.reduce((a, b) => a + b, 0);
const ratio = (x, y) => y ? x / y : null;

function fields(rows, size, key = false) {
  requireInput(Array.isArray(rows) && rows.every(r => Array.isArray(r) && r.length === size));
  if (key) {
    requireInput(rows.every(([id]) => label(id)));
    requireInput(new Set(rows.map(([id]) => id)).size === rows.length);
  }
}

function pairs(rows, directed = false) {
  fields(rows, 2);
  const unique = new Map();
  for (const [a, b] of rows) {
    requireInput(label(a) && label(b) && a !== b);
    const pair = directed || a < b ? [a, b] : [b, a];
    unique.set(JSON.stringify(pair), pair);
  }
  return unique;
}

function closure(friendParents, contacts) {
  const eligible = pairs(friendParents);
  if (contacts === null) return {eligible: eligible.size, closed: null};
  const observed = pairs(contacts);
  return {eligible: eligible.size, closed: [...eligible.keys()].filter(k => observed.has(k)).length};
}

function support(ties) {
  fields(ties, 4);
  const counts = [[0, 0], [0, 0]];
  for (const [close, voluntary, n, helps] of ties) {
    requireInput([close, voluntary, helps].every(bit) && Number.isInteger(n) && n >= 0 && n <= 9);
    const strong = [close, voluntary, n >= 3].filter(Boolean).length >= 2;
    counts[Number(strong)][helps]++;
  }
  const strong = sum(counts[1]), joint = counts[1][1], providers = counts[0][1] + joint;
  return {strong, providers, joint, helpGivenStrong: ratio(joint, strong),
          strongGivenHelp: ratio(joint, providers)};
}

function loan(sources, received) {
  fields(sources, 3, true);
  requireInput(bit(received) && sources.every(([, w, m]) => bit(w) && bit(m)));
  const willing = sources.filter(([, w]) => w);
  const lenders = willing.filter(([, , m]) => m).length;
  return {willing: willing.length, feasible: lenders > 0, received: !!received,
          unlisted: received > lenders};
}

function resources(contacts, used) {
  fields(contacts, 2, true);
  const roster = new Map(contacts);
  requireInput((used === null || roster.has(used)) && contacts.every(([, rank]) => score(rank)));
  return {reachable: roster.size ? contacts.reduce((best, [, x]) => Math.max(x, best), 0) : null,
          mobilized: roster.get(used) ?? null};
}

function attainment(rows) {
  fields(rows, 2);
  const groups = new Map([["formal", []], ["low", []], ["high", []]]);
  for (const [route, rank] of rows) {
    requireInput(groups.has(route) && score(rank));
    groups.get(route).push(rank);
  }
  const gap = (a, b) => a.length && b.length ? sum(a)/a.length - sum(b)/b.length : null;
  const low = groups.get("low"), high = groups.get("high");
  return {between: gap(low.concat(high), groups.get("formal")), within: gap(high, low)};
}

function dimensions(edges) {
  fields(edges, 2);
  requireInput(edges.every(([a, b]) => bit(a) && bit(b)));
  return {n: edges.length, local: edges.filter(([a]) => a).length,
          across: edges.filter(([, b]) => b).length, joint: edges.filter(([a, b]) => a && b).length};
}

function change(before, after) {
  for (const wave of [before, after]) {
    fields(wave, 3, true);
    requireInput(wave.length <= 5 && wave.every(([, x, y]) => bit(x) && bit(y)));
  }
  const prior = new Map(before.map(([k,x,y]) => [k, [x, y]]));
  const reports = [before, after].map(w => sum(w.map(([, , y]) => y)));
  let entries = 0, behavior = 0, reportsOnly = 0;
  for (const [id, x, y] of after) {
    if (!prior.has(id)) entries++;
    else {
      const [oldX, oldY] = prior.get(id);
      if (x !== oldX) behavior++;
      else if (y !== oldY) reportsOnly++;
      prior.delete(id);
    }
  }
  return {reports, exits: prior.size, entries, behavior, reportsOnly};
}

function exchange(events) {
  requireInput(Array.isArray(events));
  const transfers = ["A>B", "B>A"];
  let promises = 0;
  const phases = events.map((event, i) => {
    if (event === "promise") promises++;
    if (event === "withdraw") requireInput(--promises >= 0);
    if (transfers.includes(event)) return event;
    requireInput(["close", "time", "promise", "withdraw"].includes(event)
                 || (event === "end" && i === events.length - 1));
    return event;
  });
  return {phases, reciprocal: transfers.every(x => events.includes(x)),
          intensive: events.includes("close") && events.includes("time"),
          endpoint: events.includes("end") ? "observed" : "censored"};
}

function perception(ego, nominations, perceived) {
  requireInput(label(ego));
  const recorded = pairs(nominations, true), reported = pairs(perceived, true);
  const edges = [...recorded.values()];
  const overlap = [...recorded.keys()].filter(k => reported.has(k)).length;
  return {outgoing: edges.filter(([a]) => a === ego).length, incoming: edges.filter(([, b]) => b === ego).length,
          added: reported.size - overlap, omitted: recorded.size - overlap};
}

function composition(ego, alters) {
  requireInput(label(ego) && Array.isArray(alters) && alters.length <= 5 && alters.every(label));
  const frequencies = new Map();
  for (const x of alters) frequencies.set(x, (frequencies.get(x) ?? 0) + 1);
  const n = alters.length, denom = n * (n - 1);
  const matching = sum([...frequencies.values()].map(f => f * (f - 1)));
  return {egoDifference: ratio(n - (frequencies.get(ego) ?? 0), n),
          pairDifference: ratio(denom - matching, denom)};
}

export const rules = new Map(Object.entries({
  F06: closure, R05: support, F10: loan, F11: resources, F12: attainment,
  F17: dimensions, R13: change, R07: exchange, R22: perception, R03: composition,
}));

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const cases = JSON.parse(readFileSync(0, "utf8"));
  const results = cases.map(([id, args]) => {
    const fn = rules.get(id);
    try {
      requireInput(args.length === fn.length);
      return fn(...args);
    } catch (e) {
      if (e instanceof RangeError) return "invalid";
      throw e;
    }
  });
  process.stdout.write(JSON.stringify(results));
}
