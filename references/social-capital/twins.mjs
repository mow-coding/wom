// SPDX-License-Identifier: Apache-2.0
// Fictional attendance rules. Each row represents half the population.
import assert from "node:assert/strict";

function world(secondDay) {
  const observed = [];
  let absent = 0;
  let present = 0;
  for (const u of [0, 1]) {
    const a = u;
    observed.push([a, secondDay(u, a)]);
    // Keep the invitation fixed when changing first-day attendance.
    absent += 0.5 * secondDay(u, 0);
    present += 0.5 * secondDay(u, 1);
  }
  return {
    observed_AB: observed,
    B_rate_if_A_0: absent,
    B_rate_if_A_1: present,
    difference: present - absent,
  };
}

if (process.argv.length !== 2) {
  console.error("Usage: node twins.mjs");
  process.exit(1);
}
const result = {
  common_cause: world((u, a) => u),
  influence: world((u, a) => a),
};
assert.deepStrictEqual(result, {
  common_cause: {
    observed_AB: [[0, 0], [1, 1]], B_rate_if_A_0: 0.5, B_rate_if_A_1: 0.5, difference: 0,
  },
  influence: {
    observed_AB: [[0, 0], [1, 1]], B_rate_if_A_0: 0, B_rate_if_A_1: 1, difference: 1,
  },
});
console.log(JSON.stringify(result));
