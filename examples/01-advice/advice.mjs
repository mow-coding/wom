// SPDX-License-Identifier: Apache-2.0
import { readFileSync } from "node:fs";

const outgoing = new Map();
const incoming = new Map();
const missing = new Set();
const rows = readFileSync(0, "utf8").split(/\r?\n/);
if (rows[rows.length - 1] === "") rows.pop();
if (rows.shift() !== "member\tadviser" || !rows.length) throw new Error("Invalid header or empty roster");
const none = new Set();
for (const row of rows) {
  const [member, adviser, ...extra] = row.split("\t");
  if (extra.length || ![member, adviser].every(x => x && /^[A-Za-z0-9_-]+$/.test(x)))
    throw new Error("Invalid row");
  if (["NONE", "UNKNOWN"].includes(member.toUpperCase())) throw new Error("Reserved member ID");
  if (adviser === "NONE") none.add(member);
  if (member === adviser) throw new Error("Self-nomination");
  if (!outgoing.has(member)) outgoing.set(member, new Set());
  if (adviser === "UNKNOWN") missing.add(member);
  if (adviser === "NONE" || adviser === "UNKNOWN") continue;
  outgoing.get(member).add(adviser);
  if (!incoming.has(adviser)) incoming.set(adviser, new Set());
  incoming.get(adviser).add(member);
}

for (const name of incoming.keys()) {
  if (!outgoing.has(name)) throw new Error("Outside roster");
}
for (const [member, names] of outgoing) {
  if (Number(none.has(member)) + Number(missing.has(member)) + Number(names.size > 0) !== 1)
    throw new Error("Mixed response");
}
console.log("member\toutgoing\tincoming_observed\tincoming_upper");
for (const member of [...outgoing.keys()].sort()) {
  const count = missing.has(member) ? "UNKNOWN" : outgoing.get(member).size;
  const observed = incoming.get(member)?.size ?? 0;
  const upper = observed + missing.size - Number(missing.has(member));
  console.log([member, count, observed, upper].join("\t"));
}
