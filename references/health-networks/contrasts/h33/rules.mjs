// SPDX-License-Identifier: Apache-2.0
// Return all compatible dimension triples. Bit order is leisure, close ties, participation.
export function classify(companion, dimensions) {
  if (!Number.isInteger(companion) || companion < 1 || companion > 6) throw Error("companion");
  if (!Array.isArray(dimensions) || dimensions.length !== 3 ||
      !Array.from(dimensions).every(x => x === null || typeof x === "boolean")) throw Error("dimensions");
  const possible = [];
  for (let mask = 0; mask < 8; mask++) {
    const bits = mask.toString(2).padStart(3, "0");
    if (dimensions.every((x, i) => x === null || x === (bits[i] === "1"))) possible.push(bits);
  }
  const lower = dimensions.filter(x => x === true).length;
  const upper = 3 - dimensions.filter(x => x === false).length;
  const group = [null, "alone", "close", "close", "organized", "organized", null][companion];
  return {group, possible, lower, upper, overlap: [lower >= 2, upper >= 2]};
}

export function compare(row) {
  if (!Array.isArray(row) || row.length !== 3 ||
      !Array.from(row).every(x => Number.isInteger(x) && Math.abs(x) <= 10000)) throw Error("ticks");
  return {direction: row.map(Math.sign), residual: row.reduce((a,b) => a+b, 0)};
}
