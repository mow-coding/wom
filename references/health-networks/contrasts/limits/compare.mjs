// SPDX-License-Identifier: Apache-2.0
import {nested} from "./nested.mjs";
import {readFileSync} from "node:fs";
import {pathToFileURL} from "node:url";

export function path(table, target, reference) {
  if (![target,reference].every(i => Number.isInteger(i) && i>=1 && i<=6) || target === reference) return null;
  const rate = table.nonreturn_pct[target-1];
  const pp = x => Math.round(x*100)/100;
  const vs1 = (target === 1 || reference === 1) ? table.p_vs_1[Math.max(target,reference)-1] : null;
  return {
    watch:table.watch.includes(target), delta_pp:pp(rate-table.nonreturn_pct[reference-1]),
    vs_overall_pp:pp(rate-table.overall), global_p:table.global_p, vs_1_p:vs1,
    scheffe_p_below:table.scheffe_upper[[target,reference].join("-")] ??
      table.scheffe_upper[[reference,target].join("-")] ?? null
  };
}

export function child(table, partner) {
  if (typeof partner !== "boolean") return null;
  const result = {reference:partner?"partner_only":"alone", gains:[], losses:[], marginal:[], hypothesis:null};
  const row = partner ? table.partner_child : table.single_child;
  table.columns.forEach((key,i) => {
    const [beta,mark] = row[i];
    if (mark === "‡") result.marginal.push(key);
    if (["*","**","***"].includes(mark)) {
      const direction = ["demand","disorder"].includes(key) ? -1 : 1;
      result[beta*direction > 0 ? "gains" : "losses"].push(key);
    }
  });
  return result;
}

export function theory(irr, mark, interaction) {
  if (!Number.isFinite(irr) || irr<=0 || !["","†","*","**","***"].includes(mark) ||
      typeof interaction !== "boolean") return null;
  if (!mark || mark==="†") return "insufficient_at_05";
  if (irr===1) return null;
  if (interaction) return irr<1 ? "ratio_decreases" : "ratio_increases";
  return irr>1 ? "strain_direction" : "support_or_control_direction";
}

export function models(rows, period, first, second) {
  if (first!==2 || ![3,4].includes(second)) return null;
  const cell = (model, when) => {
    const matches = rows.filter(r => r.source_id==="H20" && r.term==="interaction" &&
      r.table==="2" && r.page==="1027" && r.model===String(model) && r.contrast_group===when);
    return matches.length===1 ? matches[0] : null;
  };
  const a = cell(first,period), b = cell(second,period);
  if (!a || !b) return null;
  const beta = Number(a.estimate), other = Number(b.estimate);
  if (second===3) return {
    change:"controls", reference:"stable",
    full:beta, full_se:Number(a.se), full_mark:a.stars,
    reduced:other, reduced_se:Number(b.se), reduced_mark:b.stars,
    reduced_minus_full:Math.round((other-beta)*1000)/1000, difference_test:null
  };
  const baseline = cell(2,"pre_le1");
  if (period==="pre_le1" || !baseline) return null;
  return {change:"reference", stable:beta,
    rebased:Math.round((beta-Number(baseline.estimate))*1000)/1000,
    printed:other, se:Number(b.se), mark:b.stars};
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const {inputs, cases} = JSON.parse(readFileSync(0,"utf8"));
  const rules = {path,child,theory,models,nested};
  console.log(JSON.stringify(cases.map(([rule,source,args]) =>
    rules[rule](...(source ? [inputs[source],...args] : args)))));
}
