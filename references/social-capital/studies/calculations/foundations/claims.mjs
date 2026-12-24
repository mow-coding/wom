// SPDX-License-Identifier: Apache-2.0
// Separate calculations using the printed summaries and synthetic settings
// described in the study guide. This script does not read Python or its results.
const range = n => Array.from({length: n}, (_, i) => i);
const sum = values => values.reduce((s, v) => s + v, 0);
const ascending = (a, b) => a - b;
const pairOrder = (a, b) => a[0] - b[0] || a[1] - b[1];

// F06 - Coleman, pp. S111-S115, S119. Printed predictions and synthetic calibrations.
function coleman() {
  // At the calibration point let x be the odds for the midpoint profile.
  // (1-p)*x² + (1-2p)*cosh(h)*x - p = 0. Use its positive root.
  const p = 0.144, m = 0.57, slope = 0.407, intercept = -2.305;
  const risk = odds => odds / (1 + odds);
  const profiles = [0, 0.2, 0.25].map(h => {
    const b = (1 - 2*p) * Math.cosh(h);
    const x = 2*p / (Math.sqrt(b*b + 4*(1-p)*p) + b);
    const center = Math.log(x) - intercept - slope*m;
    const odds = transfers => x * Math.exp(slope*(transfers-m));
    const rates = range(3).map(t =>
      50 * (risk(odds(t)*Math.exp(h)) + risk(odds(t)/Math.exp(h))));
    return [h, center, rates, 100*risk(odds(0))];
  });
  const pct = [11.8, 16.7, 23.1];
  const changes_pp = pct.slice(1).map((v, i) => v - pct[i]);
  return {example: {changes_pp}, profiles, logit_intercept: intercept, move_coefficient: slope};
}

// F02 - Granovetter, pp. 1371-1372. Rounded shares and hypothetical pairings.
function granovetter() {
  // Invert the rounding interval directly. Neither endpoint is integral here.
  function recover(n, tenths) {
    return tenths.map(t => {
      const first = Math.ceil(n*(2*t-1)/2000);
      const last = Math.ceil(n*(2*t+1)/2000)-1;
      if (first !== last) throw new Error("Ambiguous margin");
      return first;
    });
  }
  const freq = recover(54, [167, 556, 278]);
  const steps = recover(64, [391, 453, 125, 31]);
  const long = sum(steps.slice(2)), splits = [], gaps = [];
  // Fix rare contacts, then solve for the remaining two cell sizes.
  for (let rare = 0; rare <= Math.min(long, freq[2]); rare++) {
    const others = long - rare;
    const lo = Math.max(0, others-freq[1]), hi = Math.min(freq[0], others);
    if (lo <= hi) gaps.push(rare/freq[2] - others/(freq[0]+freq[1]));
    for (let often = lo; often <= hi; often++) splits.push([often, others-often, rare]);
  }
  return {example: {rare: freq[2], frequency_n: sum(freq), path_n: sum(steps)},
          details: [freq, steps, splits.sort(pairOrder), gaps.sort(ascending)]};
}

// F08 - Burt, pp. 358-361. Two printed exponents. Hypothetical rounding bounds.
function burt() {
  // Solve decreasing curves numerically, without logarithms or inverse powers.
  function root(curve, target, lo, hi) {
    if (curve(lo) < target || curve(hi) > target) throw new Error("Root not bracketed");
    for (let step = 0; step < 70; step++) {
      const mid = (lo+hi)/2;
      if (curve(mid) > target) lo = mid;
      else hi = mid;
    }
    return (lo+hi)/2;
  }
  const targets = [[24, 0.75], [276, 0.12]], half = 0.005;
  const lower = 8.40-half, upper = 8.40+half;
  const bounds = targets.map(([n, y]) => [
    root(b => lower/n**b, y+half, 0, 2),
    root(b => upper/n**b, y-half, 0, 2)
  ]);
  const low = Math.max(...bounds.map(r => r[0]));
  const high = Math.min(...bounds.map(r => r[1]));
  const excluded = bounds.map(([, right]) => right < 0.78-half);
  const curves = [8.40, 8.401].map(a => {
    const curve = n => a / n**0.76;
    return [a, targets.map(([n]) => curve(n)), root(curve, 1, 1, 100)];
  });
  if (!excluded.every(Boolean)) throw Error("Check exponent intervals");
  const points = b => targets.map(([n]) => 8.40 / Math.pow(n, b));
  // Approximate readings digitized from Figure 6.
  const readings = [[50,.4289], [100,.2554], [150,.1880], [200,.1506]];
  const deviations = readings.map(([n, v]) =>
    [.76,.78].map(b => Math.abs(8.4 / Math.pow(n,b) - v)));
  return {example: {power_minus_076: points(.76), power_minus_078: points(.78)},
          bounds: [bounds, low, high], curves, figure_6_absolute_deviations: deviations};
}

// F20 - Bourdieu, 2004 reprint, pp. 21-22. Synthetic job openings and recognition rules.
function bourdieu() {
  // Each respondent selects a subset of {acquaintance, recognition}.
  // Bits 2 and 1 stand for the two answers. A and B get two bits each.
  const outcomes = [], diff = [], nested = [], possible = [];
  for (const a of range(4)) for (const b of range(4)) {
    const common = a & b;
    const flags = [common === 3, common !== 0, a !== 0 && b !== 0];
    const answers = [a & 2, a & 1, b & 2, b & 1].map(Boolean);
    outcomes.push(flags);
    if (flags[1] !== flags[2]) diff.push(answers);
    if (a !== 1 && b !== 1) nested.push(answers);
    if (a === 2 && (b & 1)) possible.push(flags);
  }
  const counts = range(3).map(i => outcomes.filter(r => r[i]).length);
  const distinct_openings = ["XX", "XY"].map(([a,b]) => 1 + Number(a !== b));
  return {example: {distinct_openings}, reports: [outcomes, counts, diff, nested, possible]};
}

// F17 - Putnam, chapter 1. Synthetic contacts. Each person has one occupation.
function putnam() {
  // Examine all six unordered pairs of four people using adjacency masks.
  // Bit positions 0, 1, 2, 3 correspond to A, B, X, Y.
  const neighbors = [0b1100, 0b0100, 0b1011, 0b0101];
  function counts(k, areas) {
    const crossings = range(k*k).map(index => {
      const jobs = [0, 1, Math.floor(index/k), index%k];
      let cut = 0;
      for (const i of range(jobs.length)) for (const j of range(i)) {
        if ((neighbors[i] & (1<<j)) && areas[i] === areas[j] && jobs[i] !== jobs[j]) cut++;
      }
      return cut;
    });
    return crossings;
  }
  const assignments = [2,3].map(k => counts(k, [0,0,0,0]));
  const separate_areas = [...new Set(counts(2, [0,0,1,2]))].sort(ascending);
  const [two_jobs, three_jobs] = assignments.map(vals => [...new Set(vals)].sort(ascending));
  return {example: {two_jobs, three_jobs, separate_areas}, assignments};
}

// F10 - Portes, pp. 15-21. Synthetic approvals with changing applicant shares.
function portes() {
  // Each scenario has insider and outsider counts [approved, applied].
  const samples = [[[8, 10], [4, 10]], [[15, 16], [1, 4]], [[10, 10], [6, 10]]];
  const [[u, m], [v, n]] = samples[0];
  const rates = samples.map(([[a, b], [c, d]]) => {
    const raw = (a+c)/(b+d);
    const standardized = (m*a*d+n*c*b)/((m+n)*b*d);
    return [raw, standardized, standardized-(u+v)/(m+n)];
  });
  const outsiders = samples.slice(0, 2).map(([, [yes, n]]) => yes / n);
  return {example: {overall: rates.slice(0, 2).map(r => r[0]), outsiders,
                    standardized: rates[1][1]}, alternatives: rates};
}

// F11 - Lin, p. 474 Table 1. Jointly reported position and tie effects.
// 2 = yes, 1 = conditional, 0 = no. The p. 479 reading is a sensitivity check.
function jointSupport(rows) {
  const lower = rows.map(([,position,tie]) => Math.min(position, tie));
  return [2,1].map(minimum => lower.filter(v => v >= minimum).length);
}

function lin1999() {
  const paired = [[1,2,2], [2,2,0], [10,2,0], [12,1,0],
                  [15,2,1], [21,2,1], [23,2,2], [31,2,2]];
  const observed = jointSupport(paired);
  const row_23_as_no = jointSupport(paired.map(r => r[0] === 23 ? [23,2,0] : r));
  // Margins counted from 31 printed rows: yes / conditional / no / unreported.
  // Enumerate complete 4x4 contingency tables satisfying the observed overlap.
  const groups = [
    [[5, 1, 0, 7], [1, 1, 4, 7], 4],
    [[2, 0, 0, 5], [0, 1, 0, 6], 1],
    [[2, 0, 1, 4], [1, 2, 0, 4], 2],
    [[1, 0, 0, 3], [1, 0, 0, 3], 1]
  ];
  const unique = pairs => [...new Map(pairs.map(p => [p.join(","), p])).values()].sort(pairOrder);
  const blocks = groups.map(([rows, cols, overlap]) => {
    if (sum(rows) !== sum(cols)) throw new Error("Inconsistent margins");
    const solutions = [];
    function fill(pos, both, strict, inclusive) {
      if (both > overlap) return;
      if (pos === 16) {
        if (both === overlap) solutions.push([strict, inclusive]);
        return;
      }
      const i = Math.floor(pos/4), j = pos%4;
      const max = Math.min(rows[i], cols[j]);
      for (let k = 0; k <= max; k++) {
        if ((i === 3 && k !== cols[j]) || (j === 3 && k !== rows[i])) continue;
        rows[i] -= k;
        cols[j] -= k;
        fill(pos+1, both + (i < 3 && j < 3 ? k : 0),
             strict + (i === 0 && j === 0 ? k : 0),
             inclusive + (i < 2 && j < 2 ? k : 0));
        rows[i] += k;
        cols[j] += k;
      }
    }
    fill(0, 0, 0, 0);
    if (!solutions.length) throw new Error("No table fits");
    return unique(solutions);
  });
  const totals = blocks.reduce((previous, next) => unique(previous.flatMap(
    ([s, q]) => next.map(([x, y]) => [s+x, q+y]))), [[0, 0]]);
  const values = i => [...new Set(totals.map(row => row[i]))].sort(ascending);
  return {example: {both_reported: sum(groups.map(g => g[2])), observed, row_23_as_no,
                    strict: values(0), inclusive: values(1)}, blocks, totals};
}

console.log(JSON.stringify({
  F06: coleman(),
  F02: granovetter(),
  F08: burt(),
  F20: bourdieu(),
  F17: putnam(),
  F10: portes(),
  F11: lin1999(),
}));
