// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";

function evaluate([ab, ac, bc, report]) {
  // An existing direct tie beats the only possible two-step route.
  const viaC = !ab && ac && bc;
  const path = ab ? "AB" : viaC ? "ACB" : "unreachable";
  const score = viaC ? 1 : 0;
  let verdict = "undetermined";
  if (report === "yes") verdict = score ? "agreement" : "counterexample";
  if (report === "no") verdict = score ? "counterexample" : "agreement";
  return [ab, ac, bc, report, path, score, verdict];
}

const cases = JSON.parse(readFileSync(0, "utf8"));
console.log(JSON.stringify(cases.map(evaluate)));
