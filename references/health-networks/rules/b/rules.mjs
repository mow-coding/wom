// SPDX-License-Identifier: Apache-2.0
// Independent JS implementation. Null is unobserved, not false.
const check = ok => { if (!ok) throw new RangeError("invalid observation") }
const bit = x => x === 0 || x === 1
const nat = x => Number.isSafeInteger(x) && x >= 0
function validate(xs, n, valid) {
  check(Array.isArray(xs) && xs.length === n && xs.every(x => x === null || valid(x)))
}
const sum = xs => xs.reduce((a, b) => a + b, 0)

export function h11_support(helpers, institutions) {
  validate(helpers, 6, x => typeof x === "string")
  const code = new Map([["recent",1],["past",1],["aware",0],["unknown",0]])
  validate(institutions, 7, x => code.has(x))
  return [helpers.includes(null) ? null : helpers.filter(x => x !== "").length,
          institutions.includes(null) ? null : sum(institutions.map(x => code.get(x)))]
}

export function h11_slope(kind, children, discrimination) {
  check(["roles","use"].includes(kind))
  validate([children,discrimination], 2, bit)
  if (children === null || discrimination === null) return null
  // childless vs parents, in thousandths of a log odds unit
  const absent = kind === "roles" ? [112,93] : [30,48]
  const present = kind === "roles" ? [232,69] : [-21,24]
  const diff = present.map((s,i) => s - absent[i])
  return [(discrimination ? present : absent)[children],diff[children],diff[0] - diff[1]]
}

function visit(pair) {
  if (pair === null) return null
  validate(pair, 2, bit)
  const [inbound, outbound] = pair
  if (inbound === null || outbound === null) return null
  if (inbound) return outbound ? "both" : "in"
  return outbound ? "out" : "none"
}

export function h12_panel(waves, target) {
  check(Array.isArray(waves) && waves.length >= 1 && waves.length <= 3)
  check(["in","out","both"].includes(target))
  const categories = waves.map(visit)
  if (categories.includes(null)) return [categories,null,null]
  const indicators = categories.map(c => Number(target === c))
  const n = indicators.length, total = sum(indicators)
  return [categories,total/n,indicators.map(i => (n*i - total)/n)]
}

export function h12_count(events) {
  validate(events, 12, nat)
  if (events.includes(null)) return null
  const raw = events.filter(x => x !== 0).length
  return [raw, raw > 7 ? 6 : raw === 7 ? null : raw]
}

export function h12_model(pair, component) {
  check(["within","between"].includes(component))
  const category = visit(pair)
  if (category === null) return null
  if (category === "none") return "reference"
  const data = component === "within"
    ? {in:[1406,1419,871],out:[1222,1241,1244],both:[1327,1313,1060]}
    : {in:[2175,2205,717],out:[1488,1455,1659],both:[1690,1612,555]}
  const [m1,m2,m3] = data[category]
  return [m1/1000,m2/1000,m3/1000,m2 < m1]
}

export function h13_contrast(pair, sex, component) {
  check(["M","F"].includes(sex) && ["within","between"].includes(component))
  const c = visit(pair)
  if (c === null) return null
  if (c === "none") return "reference"
  // M within, F within, M between, F between
  const i = (sex === "F" ? 1 : 0) + (component === "between" ? 2 : 0)
  const irr = {in:[1516,1171,2143,2245],out:[1182,1217,1028,2041],both:[1441,1266,1286,2340]}
  const points = {in:[30,66,107,31],out:[2,106,313,-41],both:[181,142,292,112]}
  return [irr[c][i]/1000,points[c][i]/1000]
}

export function h13_moderation(pair, model) {
  check(["M_count","F_withdrawal"].includes(model))
  const category = visit(pair)
  if (category === null) return null
  const count = model === "M_count"
  const i = ["none","in","out","both"].indexOf(category)
  if (count) {
    const interaction = [1000,941,1379,912][i]
    return [interaction/1000,787 * interaction/1e6,i === 2]
  }
  const shift = [0,55,4,240][i]
  return [shift/1000,(shift - 291)/1000,i === 3]
}

export function h13_order(pairs, z) {
  check(Array.isArray(pairs) && pairs.length > 0 && pairs.length <= 3)
  const n = pairs.length
  validate(z, n, Number.isFinite)
  const cats = pairs.map(visit)
  if (cats.includes(null) || z.includes(null)) return null
  const x = cats.map(c => Number(c === "both"))
  const products = z.map((v,i) => v*x[i])
  const meanX = sum(x)/n, meanZ = sum(z)/n, meanXZ = sum(products)/n
  return [products.map(v => v-meanXZ),z.map((v,i) => (v-meanZ)*(x[i]-meanX))]
}

export function h14_path(female, direction) {
  check(direction === 1 || direction === -1)
  if (female === null) return null
  check(bit(female))
  const slope = -423 + (female ? 363 : 0)
  const via = slope * -135
  const [low,high] = female ? [-16,37] : [15,109]
  return [direction*slope/1000,direction*via/1e6,direction*(213000+via)/1e6,low*high <= 0]
}

export function h14_gap(conflict, order) {
  check(order === "M-F" || order === "F-M")
  if (conflict === null) return null
  check(Number.isFinite(conflict) && conflict >= 1 && conflict <= 5)
  const sign = order === "M-F" ? 1 : -1
  const bounds = [.009*sign,.104*sign].sort((a,b)=>a-b)
  return [(940-363*conflict)*sign/1000,.049*sign,...bounds]
}

export function h15_types(yes, no) {
  const all = Array.from("ABCDEF")
  for (const record of [yes,no]) check(Array.isArray(record) && record.every(x => all.includes(x)))
  check(yes.every(x => !no.includes(x)))
  const low = all.filter(x => yes.includes(x)).length
  const high = all.filter(x => !no.includes(x)).length
  return [low,high,high < 3 ? false : low >= 3 ? true : null]
}

export function h15_pair(events, target) {
  function unordered(ab) {
    check(typeof ab === "string" && /^[A-Za-z]{2}$/.test(ab) && ab[0] !== ab[1])
    return ab.split("").sort().join("")
  }
  const key = unordered(target)
  check(Array.isArray(events))
  const observed = events.filter(row => row !== null)
  for (const row of observed) {
    check(Array.isArray(row) && row.length === 2)
    if (row[0] !== null) unordered(row[0])
  }
  const pairs = observed.filter(([p]) => p !== null && unordered(p) === key)
  const threshold = rows => h15_types(rows.map(row => row[1]).filter(x => x !== null),[])[2]
  return [threshold(observed),threshold(pairs)]
}

export function h15_place(mobility, chosen, adjusted, gathering) {
  const xs = [mobility,chosen,adjusted,gathering]
  validate(xs,4,Number.isSafeInteger)
  return [0,2].map(i => {
    const earlier = xs[i], later = xs[i+1]
    if (earlier === later || earlier === null || later === null) return null
    return later > earlier
  })
}

export function h16_edge(months, recallMonths) {
  check(recallMonths === 12)
  if (months === null) return null
  check(Number.isSafeInteger(months))
  return [months >= 0, months >= 0 && months - recallMonths < 0]
}

export function h16_stage(first, second, observed, coding, comparable) {
  check(["uninsured","insured"].includes(coding) && [true,false,null].includes(comparable))
  validate([first,second,observed],3,Number.isFinite)
  if (!comparable || first === null || first === 0 || second === null) return null
  const flip = coding === "insured"
  const a = flip ? -first : first, b = flip ? -second : second
  const predicted = a*b
  const fits = observed === null ? null : Math.abs(predicted*10000 - observed*10000) < .5
  return [a,b,predicted,fits]
}

export function h16_group(items, bandwidth) {
  validate(items,6,nat)
  check(["CCT","IK"].includes(bandwidth))
  const flag = items.some(v => v !== null && v !== 0)
  if (items.includes(null) && !flag) return null
  const i = Number(flag)*2 + Number(bandwidth === "IK")
  return [flag,[.0532,.0562,.1215,.1308][i],[-.3093,-.3520,-.4780,-.3492][i],i >= 2 ? "*" : ""]
}

export function h17_dimensions(a, b) {
  validate(a,3,Number.isFinite)
  validate(b,3,Number.isFinite)
  return b.map((v,i) => v === null || a[i] === null ? null : Math.sign(v-a[i]))
}

export function h17_implies(before, after) {
  for (const row of [before,after]) check(Array.isArray(row) && row.length === 4 && (row[0] === null || nat(row[0])))
  const delta = h17_dimensions(before.slice(1),after.slice(1))
  if (before[0] === null || after[0] === null) return null
  if (after[0] >= before[0]) return "no_decrease"
  const desired = [1,-1,1]
  if (delta.some((d,i) => d !== null && d !== desired[i])) return "counterexample"
  return delta.includes(null) ? null : "consistent"
}

export function h18_support(counts) {
  validate(counts,3,nat)
  if (counts.includes(null)) return null
  return sum(counts.map(x => x === 0 ? 1 : x <= 2 ? 2 : x <= 4 ? 3 : x <= 9 ? 4 : 5))
}

export function h18_rest(usual, preferred) {
  validate([usual,preferred],2,bit)
  if (usual === null) return null
  if (!usual) return "with"
  if (preferred === null) return null
  return ["involuntary","voluntary"][preferred]
}

export function h18_gap(age, usual, preferred, counts, center) {
  const support = h18_support(counts), group = h18_rest(usual,preferred)
  if ([age,support,group,center].includes(null)) return null
  check(nat(age) && age >= 20 && Number.isFinite(center) && center >= 3 && center <= 15)
  const i = age >= 60 ? 2 : age >= 40 ? 1 : 0
  const baseline = [-46,-658,-535][i]
  if (group === "with") return [0,baseline/1000,null]
  const willing = group === "voluntary"
  const gap = (willing ? [1542,564,562] : [626,1252,947])[i]
  const interaction = (willing ? [-845,-84,48] : [-1092,-165,430])[i]
  return [(gap+interaction*(support-center))/1000,(baseline+interaction)/1000,i === 0]
}

export function h19_home(age, spouse, children, others) {
  validate([spouse,children,others],3,bit)
  if (age === null) return null
  check(nat(age))
  if (age < 20 || age >= 65) return "excluded"
  if ([spouse,children,others].includes(null)) return null
  const suffix = ["","_others","_children",null][children*2+others]
  return suffix === null ? "mixed" : (spouse ? "couple" : "single") + suffix
}

export function h19_report(age, spouse, children, others, sex) {
  check(["M","F",null].includes(sex))
  const home = h19_home(age,spouse,children,others)
  switch (home) {
    case "couple": return ["reference","reference"]
    case "single": case "single_others": return [null,"higher"]
    case "couple_children": return ["lower",sex === "F" ? "linked_in_women" : null]
    case "single_children": return ["lower",sex === "M" ? "attenuated" : null]
    case "couple_others": return ["different","attenuated"]
    default: return null
  }
}

export function h19_abstract(age, sex, parent, dimension) {
  check(["M","F",null].includes(sex) && (parent === null || bit(parent)))
  check(["autonomy","access","overall","skill"].includes(dimension))
  if (age === null) return null
  check(nat(age))
  if (age === 65) return "age_boundary"
  const applies = age >= 20 && age <= 64 && sex === "F" && parent === 1
  return applies && ["autonomy","access","overall"].includes(dimension)
    ? ["negative","contrast_unknown"] : null
}

export function h20_period(transition, months) {
  check([null,false,true].includes(transition))
  if (transition === null) return null
  if (!transition) { check(months === null); return "stable" }
  if (months === null || months === 0) return null
  check(Number.isSafeInteger(months))
  const i = [12,36,84,Infinity].findIndex(limit => Math.abs(months) <= limit)
  return (months > 0 ? "post_" : "pre_") + ["le1","1_3","3_7","gt7"][i]
}

export function h20_score(items) {
  validate(items,7,x => nat(x) && x >= 1 && x <= 4)
  if (items.includes(null)) return null
  const reversed = [false,false,false,true,true,false,false]
  return sum(items.map((x,i) => Number(reversed[i] ? x < 3 : x > 2)))
}

export function h20_contrast(reference, target) {
  const periods = ["pre_gt7","pre_3_7","pre_1_3","pre_le1","stable","post_le1","post_1_3","post_3_7","post_gt7"]
  const m = [197,84,32,-40,0,502,422,358,339]
  const gap = [5,103,127,442,0,448,13,-251,-515]
  const [i,j] = [reference,target].map(record => {
    if (record === null) return -1
    check(Array.isArray(record) && record.length === 2)
    return periods.indexOf(h20_period(...record))
  })
  if (i < 0 || j < 0) return null
  const men = m[j]-m[i], women = m[j]+gap[j]-m[i]-gap[i]
  return [men,women,women-men,gap[j]-15]
}
