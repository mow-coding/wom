// SPDX-License-Identifier: Apache-2.0
// H31. Equivalent observable results on synthetic, bounded JSON inputs.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

function requireValid(ok) {
  if (!ok) throw new RangeError('invalid input')
}
function code(x, maximum, minimum = 1) {
  requireValid(Number.isInteger(x) && x >= minimum && x <= maximum)
  return x
}
function vector(xs, n) {
  requireValid(Array.isArray(xs) && xs.length === n)
  return xs
}
function responses(xs, n, maximum) {
  return vector(xs, n).map(x => x === null ? null : code(x, maximum))
}
const reverse = (x, maximum) => x === null ? null : maximum + 1 - x
const check = (x, expected) => x === null ? null : x === expected

function rates(v) {
  const [invited, participated, base, ...supplements] =
    vector(v, 6).map(x => code(x, 10_000_000, 0))
  const extra = supplements.reduce((a, b) => a + b, 0)
  const done = base + extra
  requireValid(done > 0 && done <= participated && participated <= invited)
  return [extra, done, Math.round(1000 * done / invited), Math.round(1000 * done / participated)]
}
function age(x) {
  code(x, 130, 0)
  return [x >= 19 && x <= 79, x >= 18 && x <= 79, x >= 20 && x <= 64, x >= 19 && x <= 64]
}
function screening(v) {
  const [, structure, personal] = vector(v, 3)
  requireValid(v.every(x => x === null || typeof x === 'boolean'))
  if (structure === null || personal === null) return null
  return structure ? (personal ? 1 : 2) : (personal ? 3 : 4)
}
function a02(v) {
  const aligned = responses(v, 3, 5).map(x => reverse(x, 5))
  const [freedom, , access] = aligned
  const risk = freedom === null || access === null ? null : freedom <= 2 && access <= 2
  return [...aligned, risk]
}
function ranking(v, maximum) {
  requireValid(Array.isArray(v) && v.length > 0 && v.length <= maximum && new Set(v).size === v.length)
  return v.map(x => code(x, maximum))
}
function companions(v) {
  const values = new Set(ranking(v, 12).map(x => x === 8 ? 2 : x))
  return [values.values().next().value, Array.from(values).sort((a, b) => a - b)]
}
function concordance(v) {
  // A05-1's family category has no unique corresponding A03-1 item.
  const mapWho = [null, 1, 2, 3, 4, 5, null, 6, 7, 8, 9, 10, 11, null]
  const scores = vector(v, 3).map((pair, i) => {
    const [row, ideal] = vector(pair, 2)
    const maximum = [12, 20, 25][i]
    const ranked = ranking(row, maximum)
    code(ideal, i === 0 ? 13 : maximum)
    const target = i === 0 ? mapWho[ideal] : (ideal === maximum ? null : ideal)
    if (target === null) return null
    const rank = ranked.indexOf(target)
    return rank < 0 ? 0 : rank === 0 ? 2 : 1
  })
  return [...scores, scores.includes(null) ? null : scores.reduce((a, b) => a + b, 0)]
}
function gap(v) {
  const [m, w, reported] = vector(v, 3).map(x => code(x, 1000, 0))
  return [w - m, Math.abs(m - w) === reported]
}
function a11(v) {
  const [reason, row] = vector(v, 2)
  if (code(reason, 9) === 9) {
    requireValid(row === null)
    return null
  }
  const [a,b,c,d,attention,e,f,g] = responses(row, 9, 5)
  return [[reverse(a, 5), b, reverse(c, 5), reverse(d, 5), reverse(e, 5), f, g], check(attention, 2)]
}
function chronic(v) {
  const data = responses(v, 13, 2)
  return [data.filter(x => x === 2).length, data.filter(x => x !== 1).length].map(n => Math.min(4, n))
}
function c3(v) {
  const values = responses(v, 11, 4)
  const attention = check(values[5], 3)
  const scored = values.filter((_, i) => i !== 5)
  if (scored.includes(null)) return [null, null, attention]
  const raw = scored.reduce((a, b) => a + b)
  // Rows 5 and 9 are positions 4 and 7 once the instruction is dropped.
  const oriented = raw + 10 - 2 * (scored[4] + scored[7])
  return [raw, oriented, attention]
}
function loneliness(v) {
  return responses(v, 3, 4).map(x => reverse(x, 4))
}
function support(v) {
  const aid = [[0,0], [1,2], [3,4], [5,9], [10,null]]
  const friends = [[0,0], [1,2], [3,5], [6,10], [11,20], [21,null]]
  return vector(v, 4).map((x, i) => x === null ? null : (i === 3 ? friends : aid)[code(x, i === 3 ? 6 : 5) - 1])
}
function indicators(v) {
  // Negative upper bound means the questionnaire is reversed relative to the proposed factor.
  const directions = [-5,-5,-5,-5,10,-4,4,-5,5,5,5,6,10,-5]
  return vector(v, 14).map((x, i) => {
    if (x === null) return null
    const d = directions[i]
    code(x, Math.abs(d), d === 10 ? 0 : 1)
    return d < 0 ? 1 - d - x : x
  })
}
function external(v) {
  const values = responses(v, 3, 5)
  return [2, 0, 1].map(i => reverse(values[i], 5))
}
function directions(v) {
  const signs = ['+-+++--', '-+---++', '-+---++', '-+---++']
  const ids = [1,2,3,4,6,7,8]
  const discrepancies = []
  vector(v, 4).forEach((row, i) => vector(row, 7).forEach((x, j) => {
    const actual = ['-', '0', '+'][code(x, 1, -1) + 1]
    if (actual !== signs[i][j]) discrepancies.push([i+1, ids[j]])
  }))
  return discrepancies
}
function targeted(v) {
  const percentages = vector(v, 4).map(x => code(x, 1000, 0))
  const gaps = percentages.slice(0,3).map(x => x - percentages[3])
  return [...gaps, percentages[2] > 200]
}
function paths(v) {
  const [d,a,b,c,e] = vector(v, 5).map(x => code(x, 10000, -10000))
  return [d * 100, a * b, c * e, a * b + c * e, 100 * d + a * b + c * e]
}
const rules = {rates,age,screening,a02,companions,concordance,gap,a11,chronic,c3,loneliness,support,indicators,external,directions,targeted,paths}

export function evaluate([name, data]) {
  if (!Object.hasOwn(rules, name)) throw new Error('unknown rule')
  try {
    return rules[name](data)
  } catch (error) {
    if (error instanceof RangeError) return 'invalid'
    throw error
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const inputs = JSON.parse(readFileSync(0, 'utf8'))
  process.stdout.write(JSON.stringify(inputs.map(evaluate)))
}
