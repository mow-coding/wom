// SPDX-License-Identifier: Apache-2.0
// Independent calculations for check.py. Only inputs and assumptions are shared.
const numeric = (x, y) => x - y;

// F15 - Stovel and Shaw, pp. 141-146. Synthetic requests in strict chronological order.
function brokerage() {
  const arrived = {X: 1, Y: 2};
  const contact = {B: [5, "X"], C: [6, "Y"]};
  function match(when) {
    const outcomes = [];
    // Assign one available request to each recipient in chronological order.
    function visit(remaining, pending, confirmed) {
      if (!remaining.length) {
        outcomes.push(confirmed);
        return;
      }
      const [next, ...others] = remaining;
      const [time, topic] = contact[next];
      for (const k of pending) {
        if (arrived[k] >= when[next]) continue;
        const agrees = topic === k && time > when[next];
        visit(others, pending.filter(item => item !== k), confirmed + Number(agrees));
      }
    }
    visit(Object.keys(when).sort((i, j) => when[i] - when[j]), Object.keys(arrived), 0);
    return outcomes.sort(numeric);
  }
  const openPairs = (names, tied) => {
    let count = 0;
    for (const x of names) for (const y of names)
      if (x < y && !tied.includes(x+y) && !tied.includes(y+x)) count++;
    return count;
  };
  return {example: {followups: match({B: 3, C: 4}),
                    open_pairs: [[], ["AB"]].map(links => openPairs("ABCD", links))},
          earlier: match({B: 2, C: 4})};
}

// C01 - Film distributors, pp. 276-277, Table 6, model 3.
function ratioBounds(coef, se, halfStep) {
  if (halfStep < 0 || Math.min(coef, se) <= halfStep)
    throw new Error("Positive intervals required");
  const ends = x => [x - halfStep, x + halfStep];
  const ratios = ends(coef).flatMap(x => ends(se).map(y => x / y));
  return [Math.min(...ratios), Math.max(...ratios)];
}

function film() {
  const b = 2.58, se = 1.96, t = 2.364;
  return {example: {ratio: b/se, range: ratioBounds(b, se, .005), reported_t: t}};
}

// C02 - Rossman et al., pp. 36-39, 43. Synthetic credits and Table 3 log-odds contrast.
function academy() {
  const titles = ["AX", "AX", "AX", "BY", "BZ", "XU", "XV", "XW"];
  function scores(alpha, keepRepeats) {
    const films = keepRepeats ? titles : [...new Set(titles)];
    // Walk backwards along credits to count each path down to a leaf.
    function paths(actor, visited) {
      if (visited.includes(actor)) throw new Error("Expected acyclic credits");
      let value = 1;
      for (const [first, second] of films) {
        if (actor === first) value += alpha * paths(second, visited + actor);
      }
      return value;
    }
    return ["A", "B"].map(actor => paths(actor, ""));
  }
  // Sum printed log-odds coefficients with a hypothetical baseline of 1%.
  const shift = (163 + 1224 + 359) / 1000;
  const probability = 1 / (1 + Math.exp(-(Math.log(.01/.99) + shift)));
  return {example: {log_odds_change: shift, odds_ratio: Math.exp(shift),
                    new_pct: 100 * probability},
          once: scores(1/4, false), repeated: scores(1/4, true),
          different: scores(1/2, false), equal: scores(1/3, false)};
}

// C04 - Study retention, pp. 36-41. Published counts and coefficient. Unknown overlaps.
function retention() {
  const people = 37, byTerm = [0, 1, 4, 6, 13, 29];
  // Construct histories one student at a time. Exclude the empty term
  // and handle the final term separately. Each earlier history is nonempty.
  const last = byTerm.at(-1), targets = byTerm.slice(0, -1).filter(x => x > 0);
  const patterns = [];
  for (let mask = 1; mask < 2 ** targets.length; mask++) {
    const bits = targets.map((_, i) => (mask >> i) & 1);
    patterns.push([bits, Number(bits.reduce((s, n) => s + n, 0) >= 2)]);
  }
  const empty = targets.map(() => 0);
  let states = new Map([["start", [empty, 0]]]);
  const answers = new Map();
  for (let seen = 1; seen <= people && states.size; seen++) {
    const next = new Map();
    for (const [counts, revisits] of states.values()) {
      for (const [bits, repeat] of patterns) {
        const totals = counts.map((x, i) => x + bits[i]);
        if (totals.some((x, i) => x > targets[i])) continue;
        const r = revisits + repeat;
        next.set([...totals, r].join(","), [totals, r]);
      }
    }
    states = next;
    const fresh = people - seen, returning = last - fresh;
    if (returning < 0) continue;
    for (const [counts, alreadyRepeated] of states.values()) {
      if (counts.some((x, i) => x !== targets[i])) continue;
      const once = seen - alreadyRepeated;
      // Old participants include students with either one or several prior entries.
      for (let fromOnce = 0; fromOnce <= Math.min(returning, once); fromOnce++) {
        if (returning - fromOnce > alreadyRepeated) continue;
        const pair = [alreadyRepeated + fromOnce, fresh];
        answers.set(pair.join(","), pair);
      }
    }
  }
  const pairs = [...answers.values()].sort(([a, b], [c, d]) => a - c || b - d);
  const source_counts = [32, 105];
  return {example: {calculated_pct: 100 * source_counts[0] / source_counts[1], reported_pct: 30.1,
                    hazard_ratio: 1 / Math.exp(.103)}, source_counts, pairs};
}

// Positive directed lengths. Compute all shortest-path counts with Dijkstra,
// then credit each intermediate node with its share of the routes (Brandes).
function betweenness(graph) {
  const ids = graph.map((_, i) => i);
  const score = ids.map(() => 0);
  for (const source of ids) {
    const distances = ids.map(() => Infinity), count = ids.map(() => 0);
    const previous = ids.map(() => []), order = [];
    const pending = new Set(ids);
    distances[source] = 0;
    count[source] = 1;
    while (pending.size) {
      let best;
      for (const id of pending) {
        if (best === undefined || distances[id] < distances[best]) best = id;
      }
      if (!Number.isFinite(distances[best])) break;
      pending.delete(best);
      order.push(best);
      for (const [dest, length] of graph[best]) {
        if (!(length > 0)) throw new Error("Nonpositive path length");
        const d = distances[best] + length;
        if (d < distances[dest]) {
          distances[dest] = d;
          previous[dest] = [];
          count[dest] = 0;
        }
        if (d === distances[dest]) {
          previous[dest].push(best);
          count[dest] += count[best];
        }
      }
    }
    const share = ids.map(() => 0);
    for (const v of order.reverse()) {
      for (const u of previous[v]) share[u] += count[u] / count[v] * (1 + share[v]);
      if (v !== source) score[v] += share[v];
    }
  }
  return score;
}

// C05 - Help networks, pp. 926-927, 930-931. Synthetic nominations and alternative tie rules.
function helpNetwork() {
  const names = "ABCDEFG";
  const listed = ["", "D", "D", "A", "ABC", "ABC", "ABC"];
  const graph = listed.map(row => [...row].map(s => [names.indexOf(s), 1]));
  const votes = listed.map(() => 0);
  for (const edges of graph) for (const [v] of edges) votes[v]++;
  function top(dense) {
    const groups = [...new Set(votes)].filter(x => x > 0).sort((a,b) => b-a);
    const winners = [];
    for (const [idx, n] of groups.entries()) {
      if ((dense ? idx : winners.length) >= 3) break;
      votes.forEach((v, i) => { if (v === n) winners.push(i); });
    }
    const a = winners.map(i => names[i]).sort();
    const b = winners.map(i => "DEFABCG"[i]).sort();
    return [a, b, a.filter(n => b.includes(n))];
  }
  const dense = top(true), competition = top(false);
  return {example: {incoming: votes.filter(v => v > 0).sort((a,b) => b-a),
                    top_three_sizes: [dense[0].length, competition[0].length]},
          dense, competition, between: betweenness(graph)};
}

// C06 - Student flows, pp. 75-76, 82-83. Published cutoff applied to invented flows.
function inflowBounds(reported, suppressed, threshold = 5) {
  if (!Number.isInteger(threshold) || threshold < 1 || !Number.isInteger(suppressed)
      || suppressed < 0 || reported.some(n => !Number.isInteger(n) || n < threshold))
    throw new RangeError("Invalid flow or suppression count");
  const extremes = [0, threshold-1].map(x => [...reported, ...Array(suppressed).fill(x)]);
  return {
    origins_at_threshold: reported.length,
    origins_with_arrivals: extremes.map(row => row.filter(n => n > 0).length),
    students: extremes.map(row => row.reduce((sum, n) => sum + n, 0))
  };
}

function studentFlow() {
  const total = 10000;
  // Rounding up passes exactly when the raw percentage exceeds 1 minus one unit.
  const minimum = [1, 10, 100].map(scale => Math.floor(total * (scale-1) / (100*scale)) + 1);
  const movements = [["U","P",5], ["V","P",6], ["P","A",5], ["Q","B",9], ["U","A",4]];
  function scores(incoming, beta) {
    const neighbors = new Map();
    for (const [from, to, n] of movements) {
      if (n < 5) continue;
      const [v, u] = incoming ? [to, from] : [from, to];
      if (!neighbors.has(v)) neighbors.set(v, []);
      neighbors.get(v).push(u);
    }
    return ["A", "B"].map(v => (neighbors.get(v) ?? []).reduce(
      (sum, u) => sum + 1 + beta * (neighbors.get(u)?.length ?? 0), 0));
  }
  const qualifying_origins = [1, 3].map(k => Array(k).fill(12/k).filter(n => n >= 5).length);
  for (const args of [[[4], 0], [[5], -1], [[], 1, 0]]) {
    try { inflowBounds(...args); }
    catch (err) { if (err instanceof RangeError) continue; throw err; }
    throw new Error("Invalid suppression inputs accepted");
  }
  return {example: {qualifying_origins, bounds: inflowBounds([12], 2)}, minimum,
          incoming: [-1/4, 0, 1/4].map(b => scores(true, b)),
          outgoing: scores(false, 1/4)};
}

// C07 - Residential mobility, pp. 103-105, Table 4. Match by district name.
function netFlow(arrivals, departures) {
  if (![arrivals, departures].every(n => Number.isInteger(n) && n >= 0))
    throw new RangeError("Expected two nonnegative event counts");
  return arrivals - departures;
}

function mobility() {
  let rejected = false;
  try { netFlow(null, 1); }
  catch (err) { rejected = err instanceof RangeError; }
  if (!rejected || netFlow(0, 0) !== 0 || netFlow(1, 0) !== 1)
    throw new Error("Bad flow boundary");
  return {example: {net_flow: netFlow(11784, 12397)}};
}

console.log(JSON.stringify({
  F15: brokerage(),
  C01: film(),
  C02: academy(),
  C04: retention(),
  C05: helpNetwork(),
  C06: studentFlow(),
  C07: mobility(),
}));
