// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs"
import { pathToFileURL } from "node:url"

function check(test) {
  if (!test) throw new RangeError("Outside the example's domain")
}
const count = x => Number.isInteger(x) && x >= 0 && x <= 1_000_000
const bit = x => count(x) && x <= 1
const rows = (r, n) => {
  check(Array.isArray(r) && r.length > 0 && r.length <= 1000 &&
        r.every(row => Array.isArray(row) && row.length === n))
  return r
}
const mean = xs => xs.length ? xs.reduce((a, b) => a + b, 0) / xs.length : null

export function nonmembers(n, m, h) {
  check([n, m, h].every(count) && n > 0 && m <= n && h <= n)
  if (n === m) return [null, null]
  const outside = n - m
  // Assign as many healthy people as possible to either side.
  return [1 - Math.min(n - h, outside) / outside, Math.min(h, outside) / outside]
}

export function efficacy(survey, occasions, events) {
  check(count(occasions) && count(events) && events <= occasions)
  check(rows(survey, 2).every(pair => pair.every(bit)))
  return [mean(survey.map(x => x[0])), mean(survey.map(x => x[1])),
          occasions ? events / occasions : null]
}

export function groups(people, cutoff, delta) {
  check(count(cutoff))
  let bonding = 0, bridging = 0, total = 0
  for (const [activity, type, w] of rows(people, 3)) {
    check(count(activity) && count(w) && w > 0 &&
          typeof type === "string" && /^[SD]{3}$/.test(type))
    total += w
    if (activity >= cutoff && type === "SSS") bonding += w
    if (activity >= cutoff && type === "DDD") bridging += w
  }
  check(Array.isArray(delta) && delta.length === 2 &&
        delta.every(x => Number.isFinite(x) && Math.abs(x) <= 10))
  const shares = [bonding / total, bridging / total, (total - bonding - bridging) / total]
  return [shares, [-0.151*delta[0], -0.053*delta[1]]]
}

export function cessation(model, environment, flips, trials) {
  check(["shared", "influence"].includes(model))
  check(Array.isArray(environment) && environment.length === 2 && environment.every(count))
  const [n0, n1] = environment
  check(n0 + n1 > 0 && count(flips) && count(trials) && flips <= trials && trials > 0)
  const follows = trials - flips
  const observed = [n0*follows, n0*flips, n1*flips, n1*follows]
  const common = (observed[1] + observed[3]) / ((n0+n1)*trials)
  return [observed, model === "shared" ? [common, common] : [flips/trials, follows/trials]]
}

export function ageing(panel, cutoff) {
  check(count(cutoff) && cutoff >= 45)
  const old = [], later = [], cohort = []
  const less = [], lonely = []
  for (const row of rows(panel, 8)) {
    const [age0, age1, y0, y1, c0, c1, l0, l1] = row
    check(l0 >= 1 && l0 <= 4 && l1 >= 1 && l1 <= 4)
    check(row.every(count) && age0 >= 45 && age1 >= age0)
    if (age0 >= cutoff) {
      old.push(y0)
      cohort.push(y1)
      if (c1 < c0) less.push(y1 - y0)
      if (l1 > l0) lonely.push(y1 - y0)
    }
    if (age1 >= cutoff) later.push(y1)
  }
  if (!old.length) return [null, null, null, null]
  return [mean(later) - mean(old), mean(cohort) - mean(old), mean(less), mean(lonely)]
}

export function roles(entries, other, wave) {
  check(count(other) && other <= 9 && bit(wave))
  let child = false, club = false
  for (const [kind, level] of rows(entries, 2)) {
    check(["child", "club"].includes(kind) && count(level) && level <= 2)
    if (kind === "child" && level === 2) child = true
    if (kind === "club" && level > 0) club = true
  }
  const d = other + Number(child) + Number(club)
  const f = x => (7 + 2*wave)*x - x*x
  return [d, d === 11 ? null : f(d+1)-f(d)]
}

export function community(people) {
  const scores = [], outcomes = [[], []]
  for (const [items, group, poor] of rows(people, 3)) {
    check(Array.isArray(items) && items.length === 5 && bit(group) && bit(poor))
    const answers = items.filter(x => x !== null)
    check(answers.every(x => count(x) && x >= 1 && x <= 4))
    if (answers.length >= 3) {
      scores.push(mean(answers))
      outcomes[group].push(poor)
    }
  }
  return [mean(scores), mean(outcomes.flat()),
          outcomes.every(xs => xs.length > 0) ? mean(outcomes.map(mean)) : null]
}

export const rules = new Map([
  ["C09", nonmembers], ["C23", efficacy], ["C10", groups], ["C12", cessation],
  ["C16", ageing], ["C15", roles], ["C11", community]
])

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const requests = JSON.parse(readFileSync(0, "utf8"))
  const results = requests.map(([id, args]) => {
    const fn = rules.get(id)
    try {
      check(args.length === fn.length)
      return fn(...args)
    } catch (error) {
      if (error instanceof RangeError) return "invalid"
      throw error
    }
  })
  process.stdout.write(JSON.stringify(results))
}
