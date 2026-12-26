// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from 'node:fs';

function sites(rows, joinCenter, parkTotal) {
  if (!Array.isArray(rows) || !rows.length || typeof joinCenter !== 'boolean') return 'invalid';
  const ids = new Set(), result = {};
  const positive = x => Number.isInteger(x) && x > 0 && x <= 50;
  for (const row of rows) {
    if (!Array.isArray(row) || row.length !== 4) return 'invalid';
    const [id,place,n,k] = row;
    if (!positive(id) || id > 26 || ids.has(id) ||
        !['street','park','center','high'].includes(place) ||
        (n !== null && !positive(n)) || !Number.isInteger(k) || k < 0 || k > 6) return 'invalid';
    ids.add(id);
    const group = place === 'center' && joinCenter ? 'high' : place;
    const out = result[group] ??= [0,0,null,0,0,0,null];
    out[0] += 1;
    out[1] += k;
    out[3] += Number(k >= 3);
    out[4] += n ?? 0;
    out[5] += Number(n === null);
  }
  if (parkTotal !== null && (!positive(parkTotal) || !result.park)) return 'invalid';
  for (const [key,out] of Object.entries(result)) {
    const [count,sum,,,known,missing] = out;
    out[2] = sum/count;
    if (key === 'park' && parkTotal !== null) {
      if (parkTotal < known + missing || (!missing && parkTotal !== known)) return 'invalid';
      out[6] = parkTotal/count;
    } else if (!missing) out[6] = known/count;
  }
  return result;
}

function care(before, after) {
  if (![before,after].every(xs => Array.isArray(xs) && xs.length === 2 &&
      xs.every(x => Number.isFinite(x) && x >= 0 && x <= 168))) return 'invalid';
  const change = after.map((x,i) => x-before[i]);
  return {gap: [before,after].map(([f,m]) => m-f), change,
          growth: change.map((x,i) => before[i] === 0 ? null : x/before[i]),
          ratio: [before,after].map(([f,m]) => f === 0 ? null : m/f)};
}

const calls = JSON.parse(readFileSync(0,'utf8'));
console.log(JSON.stringify(calls.map(([name,args]) => ({sites,care})[name](...args))));
