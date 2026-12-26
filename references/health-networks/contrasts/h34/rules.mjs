// SPDX-License-Identifier: Apache-2.0
// H34. Synthetic profiles and published aggregate comparisons only.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

const integer = (x,lo,hi) => Number.isInteger(x) && x >= lo && x <= hi
function expect(ok) { if (!ok) throw new RangeError('invalid input') }
function vector(xs, ranges) {
  expect(Array.isArray(xs) && xs.length === ranges.length)
  xs.forEach((x,i) => expect(integer(x, ...ranges[i])))
  return xs
}
export function living(partner,child,other) {
  if (![partner,child,other].every(x => typeof x === 'boolean')) return 0
  if (partner) return child ? (other ? 4 : 2) : (other ? 3 : 1)
  return child ? (other ? 8 : 6) : (other ? 7 : 5)
}
export function change(before,after) {
  if (![before,after].every(x => integer(x,1,8))) return 4
  if (before === 5) return after === 5 ? 0 : 1
  if (before !== 1) return 3
  return [0,1,1,1,2,1,1,1][after-1]
}
function roster(data) {
  const [p,c,g,o] = vector(data, [[0,1],[0,10000],[0,10000],[0,10000]])
  return [p+c+g+o+1, living(p===1,c>0,g+o>0)]
}
function observed(before,after) {
  const [oldSize,start] = roster(before)
  const [newSize,end] = roster(after)
  const strict = change(start,end)
  let additional = strict
  if (start === end) additional = 0
  if (start === 2 && end === 1) additional = 2
  if ((start === 2 || start === 6) && end === start+2 && after[2]>0 && after[3]===0) additional = 1
  return [newSize-oldSize,start,end,strict,additional]
}
function panel(first,second) {
  function index(rows) {
    expect(Array.isArray(rows))
    const result = new Map()
    for (const row of rows) {
      expect(Array.isArray(row) && row.length === 2)
      const [id, data] = row
      expect(typeof id === 'string' && id.length > 0 && !result.has(id))
      roster(data)
      result.set(id, data)
    }
    return result
  }
  const a = index(first), b = index(second), matches = [], lost = [], added = []
  for (const [key, old] of a) {
    if (b.has(key)) matches.push([key,observed(old,b.get(key))])
    else lost.push(key)
  }
  for (const key of b.keys()) if (!a.has(key)) added.push(key)
  return [matches,lost,added]
}
function reduce(n,d) {
  let a = Math.abs(n), b = d
  while (b) [a,b] = [b,a % b]
  return [n/a,d/a]
}
function needs(first,second) {
  const values = [first,second].map(row => {
    expect(Array.isArray(row) && row.length===2)
    if (row.includes(null)) return null
    vector(row,[[-1e7,1e7],[1,1e7]])
    return reduce(...row)
  })
  let delta = null
  if (!values.includes(null)) {
    const [[a,b],[c,d]] = values
    delta = reduce(c*b-a*d, b*d)
  }
  return [...values,delta,...values.map(pair => pair === null ? null : pair[0] < pair[1])]
}
function trend(v) {
  const [nominal,constant,later] = vector(v, Array(3).fill([1,1e7]))
  return [Math.round(1000*(later-nominal)/nominal), Math.round(1000*(later-constant)/constant),
          100*constant - 112*nominal]
}
function totals(counts,rates) {
  vector(counts,Array(3).fill([0,1e6]))
  vector(rates,Array(3).fill([0,1000]))
  const sum = xs => xs.reduce((x,y) => x+y, 0)
  const total = sum(counts)
  expect(total>0)
  const changed = total-counts[0]
  return [total,changed,Math.round(changed*1000/total),sum(rates)-rates[0],sum(rates)-1000]
}
function relative_deltas(v) {
  const [stable,lower,higher] = vector(v,Array(3).fill([-10000,10000]))
  return [Math.sign(lower),lower-stable,higher-stable]
}
// 10.4 in hundredths, tabulated by regressor instead of by profile.
// Columns: C1, C2, S1, S2. M1 omits the interaction terms.
const coef = [
  [674,671,674,671], [4,11,3,9], [-2,1,-3,0], [-9,-11,-8,-11], [22,23,22,22],
  [-8,0,-8,1], [-29,-19,-29,-18], [0,-23,0,-24], [0,-42,0,-36],
  [0,-16,0,-15], [0,-12,0,-17], [-1,-1,-1,-1], [-9,-9,-9,-9],
  [32,32,32,32], [39,39,39,39], [9,9,9,9], [-9,-9,-9,-9], [2,3,2,3]
]
function linear(axis,model,row) {
  expect(['complexity','size'].includes(axis) && integer(model,1,2))
  const k = (axis === 'size' ? 2 : 0) + model - 1
  const [m,s,g,age,female,college,prior,health,worse,size] = vector(row,
    [[0,2],[0,2],[0,2],[0,130],[0,1],[0,1],[-10000,10000],[-100,100],[0,1],[1,10000]])
  const X = [1,m===2,m===1,s===1,s===2,g===1,g===2,m===2&&g===1,m===2&&g===2,
             m===1&&g===1,m===1&&g===2,age,female,college,0,health,worse,size]
  return X.reduce((value,z,i) => value+100*Number(z)*coef[i][k], prior*coef[14][k])
}
function comparisons(axis,model,group,movement) {
  vector([group,movement],[[0,2],[1,2]])
  const profile = (g,m) => linear(axis,model,[m,0,g,70,0,0,1000,3,0,2])
  const base = profile(0,0), ref = profile(0,movement)
  const old = profile(group,0), next = profile(group,movement)
  return [(group && model===2) ? (next-old-ref+base)/100 : null,
          (next-old)/100, (next-base)/100, (next-ref)/100]
}
function percentage(logHundredths) {
  expect(integer(logHundredths,-500,500))
  return Math.round(Math.expm1(logHundredths/100)*1000)
}
const rules = {living,change,roster,observed,panel,needs,trend,totals,relative_deltas,linear,comparisons,percentage}

export function evaluate([key,args]) {
  if (!Object.hasOwn(rules,key)) throw new Error('unknown rule')
  try {
    return rules[key](...args)
  } catch (err) {
    if (err instanceof RangeError) return 'invalid'
    throw err
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.stdout.write(JSON.stringify(JSON.parse(readFileSync(0,'utf8')).map(evaluate)))
}
