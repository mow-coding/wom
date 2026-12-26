// SPDX-License-Identifier: Apache-2.0
// H20. Keep exact rational bounds as pairs of safe integers.
function bounds(sf, sr, n, d) {
  function edge(i) {
    const top = ((2*sf+i)*(2*d+i))**2 - ((2*sr-i)*(2*n-i))**2;
    const bottom = (2000*(2*d+i))**2;
    if (![top,bottom].every(Number.isSafeInteger)) throw new RangeError("H20 fixed-point overflow");
    return [top,bottom];
  }
  return {lower:edge(-1),printed:edge(0),upper:edge(1)};
}

function unique(rows) {
  return rows.length===1 ? rows[0] : null;
}

function cell(data, model, term, period) {
  const table = model<5 ? "2" : "3";
  const page = model<5 ? "1027" : "1030";
  const matches = r=>r.source_id==="H20" && r.table===table && r.page===page && r.model===String(model);
  const row = unique(data.values.filter(r=>matches(r) && r.term===term && r.contrast_group===period));
  const rmse = unique(data.rmse.filter(matches));
  if (!row || !rmse) return null;
  const numbers = [row.estimate,row.se,rmse.rmse];
  if (!numbers.every(x=>typeof x==="string" && /^-?[0-9][.][0-9]{3}$/.test(x))) return null;
  const [beta,s,e] = numbers.map(x=>Number(x.replace(".","")));
  return s>0 && e>0 ? {beta,s,e} : null;
}

export function nested(data, first, second, term, period) {
  const pairs = [[1,2,"main"], [2,3,"main"], [2,3,"interaction"], [5,6,"men"], [7,8,"women"]];
  if (!pairs.some(([a,b,t])=>a===first && b===second && t===term)) return null;
  if (!["pre_gt7","pre_3_7","pre_1_3","pre_le1","post_le1","post_1_3","post_3_7","post_gt7"].includes(period)) return null;
  const page = first < 5 ? "1028" : "1029";
  const report = unique(data.reports.filter(r=>r.source_id==="H20" && r.page===page &&
    r.from_model===String(first) && r.to_model===String(second) && r.term===term && r.contrast_group===period));
  const author_report = report ? {page, prose:report.prose, p:report.printed_p || null} : null;
  const result = {author_report,arithmetic:null,difference_test:null};
  const a = cell(data,first,term,period), b = cell(data,second,term,period);
  if (!a || !b) return result;
  const [f,r] = first===2 ? [a,b] : [b,a];
  const direct = bounds(f.s, r.s, f.e, r.e);
  const reciprocal = bounds(f.s, r.s, r.e, f.e);
  const change = (b.beta - a.beta)/1000;
  result.arithmetic = {full_model:first===2 ? first : second, change, direct, reciprocal};
  const [num,den] = direct.printed;
  if (num>0) result.difference_test = {approx_abs_ratio:
    Number((Math.abs(change)/Math.sqrt(num/den)).toFixed(6))};
  return result;
}
