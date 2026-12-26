// SPDX-License-Identifier: Apache-2.0
import {readFileSync} from 'node:fs';
export function counts(a,b) {
  if (!Array.isArray(a)||!Array.isArray(b)||!a.length||a.length!==b.length) return null;
  let before=0,after=0,more=0,fewer=0;
  for (let i=0;i<a.length;i++) {
    if (![a[i],b[i]].every(n=>Number.isSafeInteger(n)&&n>=1&&n<=10000)) return null;
    before+=a[i]; after+=b[i];
    if (a[i]<b[i]) more++;
    if (b[i]<a[i]) fewer++;
  }
  return [a.length,after-before,more,fewer,more+fewer];
}
export function strata(...signs) {
  if (signs.length!==3||signs.some(x=>![-1,0,1].includes(x))) return null;
  return Math.min(...signs)===Math.max(...signs)?signs[0]:'heterogeneous';
}
if (process.argv.includes('--check')) {
  const examples = JSON.parse(readFileSync(0,'utf8'));
  console.log(JSON.stringify(examples.map(([name,input])=>({counts,strata})[name](...input))));
}
