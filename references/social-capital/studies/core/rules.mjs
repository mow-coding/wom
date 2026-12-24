// SPDX-License-Identifier: Apache-2.0
// The small graphs here are undirected. Each row represents one unordered pair.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

const count = x => Number.isSafeInteger(x) && x >= 0
const sum = xs => xs.reduce((a, b) => a + b, 0)
function requireInput(ok) {
  if (!ok) throw new RangeError('invalid input')
}

function network(edges, binary) {
  const rows = new Map()
  for (const edge of edges) {
    const [i, j, w] = edge
    requireInput(edge.length === 3 && count(i) && count(j) && i !== j &&
                 count(w) && w > 0 && (!binary || w <= 2))
    for (const [u, v] of [[i, j], [j, i]]) {
      if (!rows.has(u)) rows.set(u, new Map())
      requireInput(!rows.get(u).has(v))
      rows.get(u).set(v, w)
    }
  }
  return rows
}

function detour(rows, a, b) {
  // Expand distance shells. Remove the focal pair in both directions.
  const visited = new Set([a])
  let frontier = [a]
  for (let hops = 1; frontier.length; hops++) {
    const next = []
    for (const u of frontier) {
      for (const v of rows.get(u).keys()) {
        if (visited.has(v) || (u === a && v === b)) continue
        if (v === b) return hops
        visited.add(v)
        next.push(v)
      }
    }
    frontier = next
  }
  return 'infinite'
}

export function bridge(edges, a, b) {
  requireInput(count(a) && count(b) && a !== b)
  const rows = network(edges, true)
  const tie = (i, j) => rows.get(i)?.get(j) ?? 0
  const others = [...rows.keys()].filter(v => v !== a && v !== b)
  const either = others.filter(v => tie(v, a) || tie(v, b))
  const both = either.filter(v => tie(v, a) && tie(v, b))
  const otherStrong = either.some(v => tie(a, v) === 2 || tie(b, v) === 2)
  let openStrong = 0
  for (const [i, row] of rows) {
    for (const [u, x] of row) {
      for (const [v, y] of row) {
        if (u < v && x === 2 && y === 2 && !tie(u, v)) openStrong++
      }
    }
  }
  const strength = tie(a, b)
  const span = strength ? detour(rows, a, b) : null
  return {strength, otherStrong, openStrong, span, overlap: either.length ? both.length / either.length : null,
          bridge: strength ? span === 'infinite' : null, local: strength ? both.length === 0 : null}
}

export function reachLoss(edges, hops) {
  requireInput(count(hops) && hops > 0)
  const ids = [...network(edges, true).keys()]
  const index = new Map(ids.map((v, i) => [v, i]))
  // Keep the same people, including those isolated by the deletion.
  function reachable(omit) {
    const d = ids.map((_, i) => ids.map((_, j) => i === j ? 0 : Infinity))
    edges.forEach(([a, b], k) => {
      if (k !== omit) d[index.get(a)][index.get(b)] = d[index.get(b)][index.get(a)] = 1
    })
    for (let k = 0; k < ids.length; k++) {
      for (let i = 0; i < ids.length; i++) {
        for (let j = 0; j < ids.length; j++) {
          d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j])
        }
      }
    }
    return sum(d.map((row, i) => row.slice(i + 1).filter(x => x <= hops).length))
  }
  const pairs = reachable(-1)
  const losses = edges.map((_, k) => pairs - reachable(k))
  function meanLoss(strength) {
    const values = losses.filter((_, i) => edges[i][2] === strength)
    return values.length ? sum(values) / values.length : null
  }
  return {pairs, losses, weak: meanLoss(1), strong: meanLoss(2)}
}

export function constraint(edges, ego) {
  requireInput(count(ego))
  const rows = network(edges, false)
  if (!rows.has(ego)) return null
  // Accumulate routed shares at their destinations, then square.
  const total = i => sum([...rows.get(i).values()])
  const direct = total(ego)
  const routed = new Map()
  for (const [q, w] of rows.get(ego)) {
    const denom = total(q)
    for (const [j, v] of rows.get(q)) {
      if (rows.get(ego).has(j)) {
        routed.set(j, (routed.get(j) ?? 0) + (w / direct) * (v / denom))
      }
    }
  }
  return sum([...rows.get(ego)].map(([j, w]) => (w / direct + (routed.get(j) ?? 0)) ** 2))
}

export function peerCurve(n, scale, exponent) {
  requireInput(count(n) && n > 0 && Number.isFinite(scale) && scale > 0 &&
               Number.isFinite(exponent) && exponent < 0)
  const raw = scale * Math.pow(n, exponent)
  return {raw, admissible: raw <= 1}
}

export function capital(contacts) {
  const roster = new Map()
  for (const record of contacts) {
    const [id, available, quantity] = record
    requireInput(record.length === 3 && count(id) && !roster.has(id) &&
                 typeof available === 'boolean' && count(quantity))
    roster.set(id, available ? quantity : null)
  }
  const amounts = [...roster.values()].filter(x => x !== null).sort((a, b) => a - b)
  const additive = sum(amounts)
  requireInput(count(additive))
  return {size: amounts.length, amounts, additive, largest: amounts.at(-1) ?? null}
}

export function homophily(same, other, tiedSame, tiedOther) {
  requireInput([same, other, tiedSame, tiedOther, same + other].every(count) &&
               tiedSame <= same && tiedOther <= other)
  const pool = same + other, ties = tiedSame + tiedOther
  const baseline = pool ? same / pool : null
  const observed = ties ? tiedSame / ties : null
  // Subtract before rounding. Distinct fractions can round to the same Number.
  const cross = BigInt(tiedSame) * BigInt(other) - BigInt(same) * BigInt(tiedOther)
  return {baseline, observed, gapPP: ties ? Number(100n * cross) / (pool * ties) : null}
}

const rules = new Map(Object.entries({F02: bridge, 'F02.reach': reachLoss, F08: constraint, 'F08.peers': peerCurve,
                                      F20: capital, R08: homophily}))
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const cases = JSON.parse(readFileSync(0, 'utf8'))
  const results = cases.map(([key, args]) => {
    const fn = rules.get(key)
    try {
      requireInput(args.length === fn.length)
      return fn(...args)
    } catch (error) {
      if (error instanceof RangeError) return 'invalid'
      throw error
    }
  })
  process.stdout.write(JSON.stringify(results))
}
