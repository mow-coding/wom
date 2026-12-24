// R22 compared with the R23 abstract. The ordering matches check.py.
// Only signs supported by the abstract can be compared.
function leadership() {
  const incoming = "higher", unspecified = null;
  const howManyAtHigherTrait = [
    incoming, incoming, unspecified,
    incoming, incoming, { atLowerOpenness: "fewer" },
  ];
  function matches(phrases) {
    return howManyAtHigherTrait.map((fact, i) => {
      if (fact === null) return null;
      const sign = typeof fact === "string" ? fact :
        (fact.atLowerOpenness === "fewer" ? "higher" : "lower");
      return sign === phrases[i];
    });
  }
  // Each entry lists people nominating E and people nominated by E.
  const waves = [["AB", "C"], ["AB", "C"], ["AC", "B"]];
  function tally(input) {
    const records = [0, 1].map(d => input.map(w => w[d]).join(""));
    return [...records.map(x => x.length), ...records.map(x => new Set(x).size)];
  }
  return {
    table: matches(["higher", "higher", "unclear", "lower", "lower", "higher"]),
    prose: matches(["unclear", "unclear", "higher", "higher", "higher", "lower"]),
    received_sent_uniqueReceived_uniqueSent: tally(waves),
    reversed: tally(waves.map(([a, b]) => [b, a])),
  };
}

function friend(x) {
  if (x === null) return null;
  if (!Number.isInteger(x) || x < 1 || x > 6) throw new RangeError("invalid rating");
  return x > 3;
}

function friendship() {
  for (const x of [0, 7, 3.5, "4", true]) {
    try {
      friend(x);
      throw new Error("invalid rating was accepted");
    } catch (e) {
      if (!(e instanceof RangeError)) throw e;
    }
  }
  // R24 Table 2, using hundredths. Evaluate the two endpoints of the
  // covariance term in Var(ego - alter) on the printed scale.
  function contrast(ego, alter, seEgo, seAlter) {
    const levels = [-1, 1].map(r => Math.sqrt(
      seEgo ** 2 + seAlter ** 2 - 2*r*seEgo*seAlter));
    const delta = ego - alter;
    return {egoMinusAlter: delta/100, se: [levels[1]/100, levels[0]/100],
            absRatio: levels.map(level => Math.abs(delta)/level)};
  }
  return {ratings: [1, 2, 3, 4, 5, 6, null].map(friend),
          extraversion: contrast(10, 1, 1, 3),
          agreeableness: contrast(7, 14, 4, 1)};
}

function turnover() {
  // R25 S79. Build the total from the two disjoint ways of changing.
  const n = 2261, observed = 2213, equal = 780, swapped = 627;
  const differentSize = observed - equal;
  const changed = differentSize + swapped;
  const possible = Array.from({length: n-observed+1}, (_, i) => (changed+i)/n*100);
  // Among four candidates, select two from the two old names and/or
  // the two remaining names. Binomial counts for 0, 1, or 2 chosen.
  const chooseFromTwo = [1, 2, 1];
  return {
    sameNames: observed - changed, differentSize, changed,
    sameSizePct: swapped/equal*100, completePct: changed/observed*100,
    missing: n-observed, allPctIfMissingBinary: [Math.min(...possible), Math.max(...possible)],
    listsBySharedNames: chooseFromTwo.map((v, k) => v*chooseFromTwo[2-k]),
  };
}

function capped() {
  // R26 i49, Table 1. Expand the six groups to a synthetic list of lengths.
  const lengths = [73, 334, 498, 570, 501, 1029].flatMap(
    (count, size) => Array(count).fill(size));
  const people = lengths.length;
  const nominations = lengths.reduce((total, n) => total + n, 0);
  const fraction = lengths.filter(n => n === 5).length / people;
  // Two hypothetical capped lists ABCDE and BCDEF. Only the membership of
  // A in the second and F in the first can be unknown in this universe.
  const states = [false, true];
  function changes(beforeFlag, afterFlag) {
    const values = new Set();
    for (const fBefore of states) for (const aAfter of states) {
      if (beforeFlag !== null && beforeFlag !== fBefore) continue;
      if (afterFlag !== null && afterFlag !== aAfter) continue;
      const lostA = !aAfter, addedF = !fBefore;
      values.add(Number(lostA) + Number(addedF));
    }
    return [...values].sort((a, b) => a-b);
  }
  return {
    people, nominations, unweightedPct: fraction*100,
    weightedMinusUnweightedPp: (0.368-fraction)*100,
    changedMemberships: [changes(null, null), changes(true, true),
                         changes(false, false), changes(false, true)],
  };
}

console.log(JSON.stringify({
  R23: leadership(), R24: friendship(), R25: turnover(), R26: capped(),
}));
