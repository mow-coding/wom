// SPDX-License-Identifier: Apache-2.0
// Algebraic alternatives to the Python enumeration. No respondent data are read.
// C09 - Kawachi and Berkman, Table 8-2. Compare C21 Table 3 and C22 Table 5.
function regression() {
  const first = [141, 119], second = [114, 114]; // hundredths
  const differences = [first, second].map(([paper, chapter]) => (paper - chapter)/100);
  const conditional_r = -83.17 / Math.hypot(83.17, Math.sqrt(39 - 2)*24.24);
  return {example: {differences, minimum_first: (first[0] - first[1] - 1)/100},
          conditional_r};
}

// C23 - Sampson, pp. 156, 168. Printed totals and hypothetical opportunities to intervene.
function surveys() {
  const first = [8782, 8732], later = 3105;
  const interventions = 0;
  const rates = [0, 4].map(n => n === 0 ? null : interventions / n);
  // No fixed frame limiting overlap between the samples.
  return {example: {printed_gap: Math.max(...first)-Math.min(...first),
                    intervention_rates: rates},
          size_ratios: first.map(n => later/n), possible_overlap: [0, Math.min(...first, later)]};
}

// C10 - Kim et al., Table 5. Published coefficients. Assumed estimator correlations.
function contrast() {
  // Work in thousandths. Correlations 0 and 0.5 are hypothetical.
  const delta = -151 - (-53);
  const v = 35**2 + 39**2;
  const critical = (v - (delta/1.96)**2) / (2*35*39);
  const z = [v, v - 35*39].map(variance => Math.abs(delta)/Math.sqrt(variance));
  return {example: {difference: delta/1000, absolute_z: z}, critical_rho: critical};
}

// C12 - Christakis and Fowler, Figure 4. Reverse the reference under a relative-change reading.
function swapBase() {
  const remaining = [[67,59,73],[15,-35,50]].map(row => row.map(d => 100-d));
  const reversed = remaining.map(row => row.map(end => (100/end - 1)*100));
  return {example: {remaining: remaining[0][0], reverse_pct: reversed[0][0]},
          reversed_endpoints: reversed};
}

// C16 - Kim and Lee, Table 2. Published coefficients and hypothetical panel membership.
function panel() {
  const n = 3642, b = 2816, a = 9746 - 2*n;
  const worlds = [Math.min(a,b), Math.max(0,a+b-n)].map(x => [x,a-x,b-x]);
  return {example: {within_group_change: (4819-4440)/10000}, synthetic_overlap: worlds};
}

// C15 - Network diversity, pp. 9-10, 15-16. Reported cutoffs, hypothetical contacts and scores.
function roleCurve() {
  const children = ["A", "B", "C"];
  const childrenDomain = gaps => Number(gaps.some(d => d === "fortnightly"));
  const monthlyGroup = meetings => Number(meetings >= 1);
  const roles = [childrenDomain(children.map(() => "fortnightly")),
                 childrenDomain(children.map(() => "monthly")), monthlyGroup(1)];
  const curves = [0, 1].map(t => {
    const vertex = (7-2*t)/2;
    return [[Math.floor(vertex), Math.ceil(vertex)], 2*vertex-7];
  });
  return {example: {role_counts: roles}, synthetic_curves: curves};
}

// C11 - Neighborhood health, pp. 71-73, 79-80. Synthetic responses and printed intercepts.
function thresholds() {
  const means = [(1+4)/2, (3*1+5*4)/(3+5)];
  const center = Math.log(.207) - 1.894;
  const interval = [center+Math.log1p(-.0005/.207)-.0005,
                    center+Math.log1p(.0005/.207)+.0005];
  const values = [3.830,3.470].map(x => Math.exp(1.894)/Math.exp(x));
  return {example: {means, values}, intercept_interval: interval};
}

console.log(JSON.stringify({
  C09: regression(),
  C23: surveys(),
  C10: contrast(),
  C12: swapBase(),
  C16: panel(),
  C15: roleCurve(),
  C11: thresholds(),
}));
