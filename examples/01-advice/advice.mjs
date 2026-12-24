// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";

const outgoing = new Map();
const incoming = new Map();
const missing = new Set();
const rows = readFileSync(0, "utf8").trimEnd().split(/\r?\n/).slice(1);
for (const row of rows) {
  const [member, adviser] = row.split("\t");
  if (member === adviser) throw new Error("Self-nomination");
  if (!outgoing.has(member)) outgoing.set(member, new Set());
  if (adviser === "UNKNOWN") missing.add(member);
  if (adviser === "NONE" || adviser === "UNKNOWN") continue;
  outgoing.get(member).add(adviser);
  if (!incoming.has(adviser)) incoming.set(adviser, new Set());
  incoming.get(adviser).add(member);
}

console.log("member\toutgoing\tincoming_observed\tincoming_upper");
for (const member of [...outgoing.keys()].sort()) {
  const count = missing.has(member) ? "UNKNOWN" : outgoing.get(member).size;
  const observed = incoming.get(member)?.size ?? 0;
  const upper = observed + missing.size - Number(missing.has(member));
  console.log([member, count, observed, upper].join("\t"));
}
