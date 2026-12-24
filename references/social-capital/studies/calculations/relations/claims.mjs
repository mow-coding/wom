// SPDX-License-Identifier: Apache-2.0
// Independent calculations on published summaries and fictional examples.
// No Python output or raw survey record is read here.
const total = xs => xs.reduce((sum, x) => sum + x, 0);
const avg = xs => total(xs) / xs.length;

// F12 - Lin, chapter 6, p. 93. Synthetic job positions and mixed search routes.
function lin() {
  // Each row: prestige, formal application, helper tier (0 = no helper).
  const jobs = [[45, true, 0], [55, true, 0], [30, false, 1],
                [60, false, 2], [85, true, 2]];
  const baseline = avg(jobs.filter(x => x[1] && !x[2]).map(x => x[0]));
  const gaps = [false, true].map(include => {
    const helped = jobs.filter(x => x[2] && (!x[1] || include));
    const scores = tier => helped.filter(x => x[2] === tier).map(x => x[0]);
    return [avg(helped.map(x => x[0] - baseline)), avg(scores(2)) - avg(scores(1))];
  });
  return {example: {route_gaps: gaps.map(r => r[0])}, helper_gaps: gaps.map(r => r[1])};
}

// R05 - Wellman and Wortley, pp. 562-567, 577. Published support rates, possible tables.
function support() {
  // First choose all helped ties and the strong ties among them. Integer
  // bounds are inclusive at the lower end, exclusive at the upper end.
  function* matching(n, pct) {
    for (let k = Math.ceil((2 * pct - 1) * n / 200); 200 * k < (2 * pct + 1) * n; k++)
      yield k;
  }
  const sizes = {}, candidates = {};
  for (const n of [328, 334, 344]) {
    const strongTotals = [];
    candidates[n] = [];
    for (const helped of matching(n, 62)) {
      for (const strongHelped of matching(helped, 63)) {
        const otherHelped = helped - strongHelped;
        for (let s = strongHelped; s <= n - otherHelped; s++) {
          if (Math.round(100 * strongHelped / s) === 72 &&
              Math.round(100 * otherHelped / (n - s)) === 50) {
            strongTotals.push(s);
            candidates[n].push([s, strongHelped, otherHelped]);
          }
        }
      }
    }
    sizes[n] = [strongTotals.length, Math.min(...strongTotals), Math.max(...strongTotals),
                strongTotals.filter(s => s === 177).length];
    candidates[n].sort((a, b) => a[0]-b[0] || a[1]-b[1] || a[2]-b[2]);
  }
  return {example: {role_sum: total([31,74,40,143,40]), feasible_by_base: sizes},
          candidates};
}

// R07 - Desmond, pp. 1316-1321. Fictional events. A stay is distinct from a promise.
function desmond() {
  // Compare time intervals by their endpoints, not by publication order.
  const through = 6;
  const intervals = [[4, 6], [6, 7], [7, 8]].map(([start, stop]) =>
    start > through ? "compatible" : stop <= through ? "conflict" : "unknown");
  // In the prior period A hosted B. Later events are fictional.
  const later = ["transfer:expenses:A>B", "request:stay:A>B", "promise:stay:B>A", "withdraw:stay:B>A"];
  const count = (events, types, direction) =>
    events.filter(event => types.some(type => event === `transfer:${type}:${direction}`)).length;
  const checks = [[], ["transfer:stay:B>A"], ["transfer:stay:A>B"]].map(extra =>
    ["A>B","B>A"].map(d => count(later.concat(extra), ["stay"], d) > 0));
  return {example: {original_direction_stays: count(later, ["stay"], "A>B"),
                    original_direction_all_resources: count(later, ["stay","expenses"], "A>B"),
                    new_stays_if_reciprocated: checks[1].filter(Boolean).length},
          fictional_intervals: intervals, stays_by_direction: checks};
}

// R08 - McPherson et al., p. 436. Synthetic nominations and R09, Table 1, reported transitions.
function homophily() {
  // Grow a graph one sender at a time. A recipient can receive only one
  // nomination of each kind. Keep the joint histogram of lost nominations.
  const members = [0, 1, 2, 3, 4, 5];
  const group = i => Math.floor(i / 3);
  const oldWithin = members.map(i => 3 * group(i) + (i + 1) % 3);
  const oldCross = members.map(i => (i + 3) % 6);
  const hist = {};
  function step(i, takenWithin, takenCross, lostWithin, lostCross) {
    if (i === members.length) {
      const key = [lostWithin, lostCross].join(",");
      hist[key] = (hist[key] ?? 0) + 1;
      return;
    }
    for (const w of members) {
      if (i === w || group(w) !== group(i) || takenWithin.includes(w)) continue;
      for (const c of members) {
        if (group(c) === group(i) || takenCross.includes(c)) continue;
        step(i + 1, [...takenWithin, w], [...takenCross, c],
             lostWithin + Number(oldWithin[i] !== w), lostCross + Number(oldCross[i] !== c));
      }
    }
  }
  step(0, [], [], 0, 0);
  const n = 2140, fits = [];
  const rate = x => Math.round(1000 * x / n);
  for (let best = 0; best <= n; best++) {
    if (rate(best) !== 697) continue;
    for (let friend = 0; friend <= n - best; friend++) {
      const other = n - best - friend;
      if (rate(friend) === 257 && rate(other) === 46) fits.push([best, friend, other]);
    }
  }
  return {example: {compatible_counts: fits}, fictional_losses: hist};
}

// R13 - Vaisey and Lizardo, Table 1 and note 6. Model contrast and conditional agreement.
function worldview() {
  // Search integer masses out of 100,000 for both requested tables.
  const base = 100000, first = base * (26 + 11) / 100, byChance = base * 526 / 1000;
  const solutions = [];
  for (let second = 0; second <= base; second++) {
    if (first * second + (base - first) * (base - second) !== base * byChance) continue;
    solutions.push(second);
  }
  if (solutions.length !== 1) throw Error("No unique second-wave margin");
  const [second] = solutions, observed = [], adjusted = [];
  for (let stay = 0; stay <= Math.min(first, second); stay++) {
    const leave = first - stay, enter = second - stay;
    const other = base - stay - leave - enter;
    if (other < 0) continue;
    const same = stay + other;
    const row = [stay, leave, enter, other];
    if (100 * same === 66 * base) observed.push(row);
    if (100 * (same - byChance) === 32 * (base - byChance)) adjusted.push(row);
  }
  if (observed.length !== 1 || adjusted.length !== 1) throw Error("Unexpected margins");
  const [a] = observed, [b] = adjusted;
  const shifted = total(a.map((v, i) => Math.max(0, v - b[i])));
  const maxAdjusted = 100 * (1 - (10000 - 6650) / (10000 - 5255));
  const adjustedPct = 100 * (a[0] + a[3] - byChance) / (base - byChance);
  // Column-wise significance indicators across the four worldview terms.
  const marked = [[1,0,1,0], [1,0,1,0], [1,1,0,0]];
  return {example: {adjusted_agreement_pct: adjustedPct,
                    from_33_pct_changed: 100*(1 - .33*base/(base-byChance)),
                    marked_contrasts: total(marked.map(total)),
                    volunteer_count_change_pct: 100*Math.expm1(-305/1000)},
          conditional_mass: [a, b], shifted, p2: second / base,
          max_adjusted_pct: Number(maxAdjusted.toFixed(6))};
}

// R22 - Selden and Goodie, article in press, pp. 6-8, 10, 14. Hypothetical direction swap.
function direction() {
  // First letter: extraversion/openness. Second: relational/task leader.
  // Last: incoming/outgoing. OTO is 8T on the ns line of Table 2, p. 6.
  // Zero encodes a category for comparison, not a coefficient.
  const table = {ERI: 1, ERO: 0, ETI: 1, ETO: 0, ORI: -1, ORO: 1, OTI: -1, OTO: 0};
  const text = {ERI: 0, ERO: 1, ETI: 0, ETO: 1, ORI: 1, ORO: -1, OTI: 1};
  const checks = [];
  for (const swap of [false, true]) {
    for (const sign of [1, -1]) {
      const row = [0, 0, 0];
      for (const [key, label] of Object.entries(text)) {
        const src = swap ? key.slice(0, 2) + (key[2] === "I" ? "O" : "I") : key;
        if (!(src in table)) row[2]++;
        else if (table[src] * sign === label) row[0]++;
        else row[1]++;
      }
      checks.push(row);
    }
  }
  return {example: {matches_conflicts_unknown_after_swap: checks[2]},
          source_out_openness_task: ({"-1": "-", 0: "ns", 1: "+"})[table.OTO] ?? "?",
          hypothetical_reversal_sign: checks};
}

// R03 - Brashears et al., pp. 367-369, 375. Published weights applied to synthetic lists.
function ego() {
  // Quarter units. Accumulate multiplicities of possible sums before ranking.
  const weights = [0, 2, 3, 4];
  const compare = total([2, 2, 3]);
  let ways = new Map([[4, 1]]);
  for (let missing = 0; missing < 2; missing++) {
    const next = new Map();
    for (const [s, mult] of ways)
      for (const w of weights) next.set(s + w, (next.get(s + w) ?? 0) + mult);
    ways = next;
  }
  const ranks = [0, 0, 0];
  for (const [s, mult] of ways) ranks[1 + Math.sign(s - compare)] += mult;
  const variances = [[20, 30], [20, 20, 30, 30, 32]].map(ages => {
    // Sum of squared pair differences equals n times the centered sum.
    const n = ages.length;
    let pairSum = 0;
    for (let i = 0; i < n; i++)
      for (let j = 0; j < i; j++) pairSum += (ages[i] - ages[j]) ** 2;
    return [pairSum / (n * n), pairSum / (n * (n - 1))];
  });
  const sd = variances.map(row => row.map(v => Number(Math.sqrt(v).toFixed(3))));
  const densities = [...ways.keys()].map(s => s / (4*3));
  return {example: {density_range: [Math.min(...densities), Math.max(...densities)]},
          fictional_density: ranks, sd, variances};
}

console.log(JSON.stringify({
  F12: lin(),
  R05: support(),
  R07: desmond(),
  R08: homophily(),
  R13: worldview(),
  R22: direction(),
  R03: ego(),
}));
