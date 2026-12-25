// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

export function need(ok) {
  if (!ok) throw new RangeError("Outside the model domain");
}
export const label = x => typeof x === "string" && x !== "";
export const number = (x, low = -1e9, high = 1e9) => Number.isFinite(x) && x >= low && x <= high;
export const bit = x => x === 0 || x === 1;
export const whole = (x, high = 1e6) => Number.isInteger(x) && x >= 0 && x <= high;
export const share = x => number(x, 0, 1);
// The shortest decimal that stands for this float, as an exact number in units of 1e-350. Digits that
// a float cannot hold are lost before this, when the input is read.
export function written(x) {
  const [digits, power = "0"] = String(x).split("e"), [whole, part = ""] = digits.split(".");
  return BigInt(whole + part) * 10n ** BigInt(350 + Number(power) - part.length);
}
export const sum = xs => xs.reduce((a, b) => a + b, 0);
export const mean = xs => xs.length ? sum(xs) / xs.length : null;
export const minus = (a, b) => a === null || b === null ? null : a - b;
// Order by code point, as Python does. The default compares halves of characters.
export function byText(a, b) {
  const [x, y] = [a, b].map(s => Array.from(s, c => c.codePointAt(0)));
  const k = x.findIndex((c, i) => c !== y[i]);
  return k < 0 ? x.length - y.length : k < y.length ? x[k] - y[k] : 1;
}
export const varies = values => new Set(values).size > 1;

export function table(rows, size, key = false) {
  need(Array.isArray(rows) && rows.every(r => Array.isArray(r) && r.length === size));
  if (key) need(rows.every(r => label(r[0])) && new Set(rows.map(r => r[0])).size === rows.length);
  return rows;
}

// A matrix of 0 and 1 in the order of the names.
export function matrix(names, ties, directed = false) {
  need(Array.isArray(names) && names.every(label));
  const at = new Map(names.map((x, i) => [x, i]));
  need(at.size === names.length);
  const m = names.map(() => names.map(() => 0));
  for (const [a, b] of table(ties, 2)) {
    need(at.has(a) && at.has(b) && a !== b);
    const i = at.get(a), j = at.get(b);
    need(!m[i][j]);
    m[i][j] = 1;
    if (!directed) m[j][i] = 1;
  }
  return m;
}

// All shortest distances at once, by allowing one more intermediary at a time.
export function allSteps(m) {
  const d = m.map((row, i) => row.map((x, j) => i === j ? 0 : x ? 1 : Infinity));
  for (let k = 0; k < d.length; k++)
    for (let i = 0; i < d.length; i++)
      for (let j = 0; j < d.length; j++)
        d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
  return d;
}

// Merge the labels of adjacent members until each group has one label.
export function merged(names, inside, m) {
  const mark = names.map((_, i) => i);
  for (let i = 0; i < names.length; i++)
    for (let j = 0; j < names.length; j++)
      if (inside[i] && inside[j] && m[i][j] && mark[i] !== mark[j]) {
        const old = mark[j], fresh = mark[i];
        mark.forEach((x, k) => { if (x === old) mark[k] = fresh; });
      }
  const groups = new Map();
  names.forEach((name, i) => {
    if (inside[i]) groups.set(mark[i], [...(groups.get(mark[i]) ?? []), name]);
  });
  return [...groups.values()].map(g => g.sort(byText)).sort((a, b) => byText(a[0], b[0]));
}

// Rows of [stratum, first or second group, outcome]. Work from totals in each stratum.
export function compare(rows) {
  const strata = new Map();
  for (const [stratum, second, y] of rows) {
    if (!strata.has(stratum)) strata.set(stratum, [[0, 0], [0, 0]]);
    const cell = strata.get(stratum)[second];
    cell[0] += y;
    cell[1]++;
  }
  const shared = [...strata.values()].filter(([a, b]) => a[1] && b[1]);
  const size = sum(shared.map(([a, b]) => a[1] + b[1]));
  const weighted = sum(shared.map(([a, b]) => (a[0] / a[1] - b[0] / b[1]) * (a[1] + b[1])));
  const overall = k => mean(rows.filter(r => r[1] === k).map(r => r[2]));
  return {raw: minus(overall(0), overall(1)), adjusted: size ? weighted / size : null,
          strata: shared.length};
}

// Factors in columns 1 to n and the outcome in the last column.
export const jointly = (rows, names) => Object.fromEntries(names.map((name, k) => [name, compare(rows.map(r =>
  [String(r.slice(1, -1).filter((_, j) => j !== k)), 1 - r[k + 1], r.at(-1)]))]));

export function serve(url, rules) {
  if (!process.argv[1] || url !== pathToFileURL(process.argv[1]).href) return;
  const answers = JSON.parse(readFileSync(0, "utf8")).map(([key, args]) => {
    const rule = rules[key];
    if (!rule) throw new Error(`Unknown rule ${key}`);
    try {
      need(args.length === rule.length);
      return rule(...args);
    } catch (e) {
      if (e instanceof RangeError) return "invalid";
      throw e;
    }
  });
  process.stdout.write(JSON.stringify(answers));
}
