// SPDX-License-Identifier: Apache-2.0
// A second calculation of the same four synthetic cases.
function unions(a, b) {
  const sizes = new Set();
  const first = Array.from({ length: a }, (_, i) => i);
  for (let start = 0; start <= a; start++) {
    const second = Array.from({ length: b }, (_, i) => i + start);
    sizes.add(new Set([...first, ...second]).size);
  }
  return [...sizes];
}

function paths() {
  const result = [];
  for (const tie of [1, 0]) {
    for (const perception of [0, 1]) {
      if (tie + perception === 1) result.push([[0, 0], [tie, perception], [1, 1]]);
    }
  }
  return result;
}

function concentration(xs) {
  if (xs.length < 2 || xs.some(x => !Number.isFinite(x) || x < 0))
    throw new Error("Need at least two nonnegative incomes");
  if (xs.every(x => x === 0)) return null;
  const total = xs.map(() => 0);
  for (let i = 0; i < xs.length; i++) {
    for (let j = i + 1; j < xs.length; j++) {
      // Keep the pair in the denominator and assign both contributions zero.
      const scale = Math.max(xs[i], xs[j]);
      if (scale === 0) continue;
      const share = (xs[i]/scale) / (xs[i]/scale + xs[j]/scale);
      total[i] += share;
      total[j] += 1 - share;
    }
  }
  return total.reduce((s, x) => s + (x / (xs.length - 1) - .5) ** 2, 0) / xs.length;
}

for (const row of [[0], [-1, 2], [false, 1], [1, NaN], [0, Infinity]]) {
  try { concentration(row); }
  catch { continue; }
  throw new Error("R29 accepted invalid incomes");
}

function losses(errors) {
  return errors.reduce(([a, b], e) => [a + Math.abs(e), b + e ** 2], [0, 0]);
}

console.log(JSON.stringify({
  F04: [unions(399, 399), unions(0, 2)],
  R28: paths(),
  R29: [[10, 20, 40], [20, 40, 80], [0, 0, 10], [0, 0, 0, 10],
        [0, 0, 0], [0, 0, 10, 20], [1, 1], [0, 1]].map(concentration),
  R30: [[1, -1, 1], [0, 0, 2.5]].map(losses),
}));
