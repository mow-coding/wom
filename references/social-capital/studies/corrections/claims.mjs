// R31 with X03. Use the drop in residual variation on a common scale
// with total sum of squares 100. These reduced models are hypothetical.
function increment(reduced, full, options = {}) {
  const flags = ["sameRows", "sameOutcome", "nested", "ordinaryR2"];
  if (flags.some(key => options[key] === false)) throw new RangeError("incomparable");
  const residual = r => {
    if (!Number.isFinite(r) || r > 1 || r < 0) throw new RangeError("invalid R squared");
    return 100 - 100*r;
  };
  const drop = residual(reduced) - residual(full);
  if (drop < 0) throw new RangeError("reversed models");
  return drop/100;
}

function mustReject(f) {
  try { f(); }
  catch (error) {
    if (error instanceof RangeError) return;
    throw error;
  }
  throw new Error("invalid input accepted");
}
for (const [a,b] of [[.58,.40], [-.01,.58], [.40,1.01], [null,.58]]) {
  mustReject(() => increment(a,b));
}
for (const key of ["sameRows", "sameOutcome", "nested", "ordinaryR2"]) {
  mustReject(() => increment(.40,.58,{[key]:false}));
}

function organizations() {
  // R15. Compare fitted times at a common arbitrary linear predictor.
  const timeAt = b => Math.exp(2+b) / Math.exp(2);
  const inside = timeAt(.49), outside = timeAt(-.06);
  const squared = 40*40;
  const ageTerm = [squared/20000, squared/1000];
  return {time: [timeAt(-.14), inside, outside, inside*outside, inside/outside],
          ageTerm, months: ageTerm.map(x => Math.exp(4.76)*Math.exp(-.06*40)*Math.exp(x))};
}

function health() {
  // R32. Risk inputs and outputs are in percent here.
  function scenario(percent) {
    const low = 244*percent/100;
    if (!(percent > 0 && low <= 100)) throw new RangeError("invalid risks");
    return [low, 144*percent/100];
  }
  mustReject(() => scenario(0));
  mustReject(() => scenario(50));
  // Tecumseh, men and women. Use hundredths for the two printed ranges.
  const ranges = [[200,300], [150,200]];
  const figure = [387,197];
  return {riskPctAndDifferencePp: [5,10].map(scenario),
          rangeMinusFigure: ranges.map((r,i) => r.map(x => (x-figure[i])/100))};
}

console.log(JSON.stringify({
  R31_X03: [.40,.55,.58].map(x => increment(x,.58)),
  R15: organizations(), R32: health(),
}));
