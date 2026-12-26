// SPDX-License-Identifier: Apache-2.0
// Independent implementations for the same synthetic JSON contracts.
import {readFileSync} from 'node:fs';

function check(test) {
  if (!test) throw new RangeError('invalid');
}
function number(x, lo = -1e9, hi = 1e9) {
  check(Number.isFinite(x) && x >= lo && x <= hi);
  return x;
}
function integer(x, lo, hi) {
  check(Number.isInteger(x));
  return number(x, lo, hi);
}
const flag = x => integer(x, 0, 1);
const total = xs => xs.reduce((s, x) => s + x, 0);

function roles(spouse, children, contact, clubs, work) {
  for (const rows of [children, clubs]) {
    check(Array.isArray(rows) && rows.every(row => Array.isArray(row) && row.length === 2));
  }
  const domains = new Set();
  let size = flag(spouse);
  if (spouse) domains.add('partner');
  if (flag(work)) domains.add('work');
  if (number(contact, 0, 365) >= 24) {
    domains.add('mixed');
    size++;
  }
  for (const row of children) {
    const [home, times] = row;
    if (!flag(home) && times === null) return null;
    if (times !== null) number(times, 0, 365);
    if (home || times >= 24) {
      domains.add('child');
      size++;
    }
  }
  for (const row of clubs) {
    const [code, times] = row;
    integer(code, 1, 7);
    if (times === null) return null;
    if (number(times, 0, 365) >= 12) {
      domains.add(code);
      size++;
    }
  }
  return [size, domains.size];
}

function curves(d, other, years) {
  number(d, 0, 8);
  number(other, 0, 8);
  check([0, 2, 4, 6].includes(years));
  const slope = .509 + years * .061;
  const peak = (a, b) => Math.min(8, Math.round(a / (2 * b)));
  const contrast = (a, b) => (other - d) * (a - b * (other + d));
  return [contrast(.788, .089), contrast(slope, .076), peak(.788, .089), peak(slope, .076)];
}

function band(age) {
  integer(age, 45);
  return age < 65 ? 0 : age < 75 ? 1 : 2;
}

function symptoms(age, contact, lonely, other) {
  const group = band(age);
  number(contact, 0);
  integer(lonely, 1, 4);
  // Pre-binarized synthetic indicators only. Never infer the original scoring scheme.
  check(Array.isArray(other) && other.length === 9);
  for (const value of other) if (value !== null) flag(value);
  if (other.includes(null)) return null;
  return [group, contact, lonely, total(other.map(x => number(x, 0)))];
}

function changes(age) {
  // Printed age-specific sums from the separate contrast ledger, not a fit.
  const [depression, visits, isolation, prior, now] = [
    [.4819, -.1977, .0199, .4092, .7054],
    [.3241, -.7453, -.0868, .6332, .6074],
    [.0379, -1.9007, -.1182, .8651, .7774],
  ][band(age)];
  return [[depression, visits, isolation], depression - .4819, now - prior];
}

function screen(scale, score) {
  if (scale === 'SA') {
    number(score, 0, 20);
    return null;
  }
  check(scale === 'estimated');
  number(score, 0, 30);
  if (score > 22) return 'ref';
  if (score >= 18) return 'M+';
  return 'D+';
}

function ties(scale, score, sex) {
  const g = screen(scale, score);
  if (g === null) return null;
  check(['F', 'M'].includes(sex));
  const k = ['ref', 'M+', 'D+'].indexOf(g);
  const support = sex === 'F' ? [0, -.46, -.74] : [0, .02, 0];
  const social = sex === 'F' ? [0, -.06, -.13] : [0, .30, .53];
  return [[0, -.23, -.56][k], [0, .03, .08][k], support[k], social[k]];
}

function resources(partner, support, strain) {
  flag(partner);
  return [support, strain].map((items, i) => {
    const expected = [6, 9][i];
    check(items.length === (partner ? expected : expected * 2 / 3));
    if (items.includes(null)) return null;
    const points = total(items.map(x => integer(x, 0, 3)));
    return points / items.length * expected;
  });
}

function marital(sex, events) {
  check(['M','F'].includes(sex) && typeof events === 'string' && events.length > 0);
  let key = events;
  if (events !== 'N') {
    let married = false, count = 0;
    for (const e of events) {
      if (married) {
        check(e === 'D' || e === 'W');
        count++;
      } else check(e === 'M');
      married = !married;
    }
    if (count > 1) key = married ? 'repeat+' : 'repeat-';
  }
  const m = {M: 1, N: .903, MD: 1.054, MDM: .918, MW: 1.134, MWM: .914,
             'repeat+': .848, 'repeat-': 1.180};
  const f = {M: 1, N: .963, MD: .954, MDM: 1.123, MW: 1.103, MWM: 1.504,
             'repeat+': 1.411, 'repeat-': 1.017};
  return [key, (sex === 'M' ? m : f)[key]];
}


function adjustment(sex, events) {
  const [key, full] = marital(sex, events);
  // Table 2, men then women. A reference row has no test against itself.
  const specs = {
    M:       [[1,1,1,null], [1,1,1,null]],
    N:       [[1.047,.925,1,'0000'], [1.259,1.051,1.105,'0000']],
    MDM:     [[.931,.943,.908,'0000'], [1.146,1.160,1.109,'0000']],
    MWM:     [[.893,.905,.904,'0000'], [1.493,1.489,1.504,'2222']],
    'repeat+': [[.929,.904,.861,'0000'], [1.479,1.504,1.384,'3322']],
    MD:      [[1.269,1.102,1.172,'0000'], [1.236,1.026,1.098,'0000']],
    MW:      [[1.279,1.184,1.203,'2010'], [1.273,1.110,1.224,'3030']],
    'repeat-': [[1.471,1.292,1.297,'2000'], [1.261,1.094,1.129,'2000']]
  };
  const [base,econ,health,labels] = specs[key][Number(sex==='F')];
  const stars = labels === null ? null : Array.from(labels,Number);
  const status = !stars ? 'reference' : [stars[0],stars[3]].map(n=>n?'marked':'unmarked').join('_');
  // Table 3. No decomposition was reported for the other contrasts.
  const i = ['M:MW','M:repeat-','F:MWM','F:repeat+','F:MW','F:repeat-'].indexOf(sex+':'+key);
  const joint = i < 0 ? null : [
    [.126,.166,.408,.344,.098,.017][i], [.358,.538,.019,.232,.166,.258][i],
    [.484,.703,.427,.576,.264,.275][i], [i===2 || i===3, i!==2, true],
    [.059,.114,.005,-.002,.113,.129][i], [.429,.607,.047,.250,.143,.235][i]
  ];
  return [key,[base,econ,health,full],stars,status,joint];
}

function incidence(sex, waves) {
  integer(waves.length, 2, 9);
  const impaired = row => {
    check(Array.isArray(row) && row.length === 3);
    const [kind, score] = row;
    if (kind === null || score === null) return null;
    if (kind === 'proxy') return integer(score, 0, 11) >= 3;
    check(kind === 'self');
    return integer(score, 0, 27) < 12;
  };
  const initial = impaired(waves[0]);
  if (initial === null) return null;
  if (initial) return 'baseline_excluded';
  const intervals = [];
  for (let j = 1; j < waves.length; j++) {
    const events = waves[j-1][2];
    if (events === null) return null;
    const state = marital(sex, events);
    if (j > 1) {
      const prior = waves[j-2][2];
      check(prior === 'N' || events.startsWith(prior));
    }
    const event = impaired(waves[j]);
    if (event === null) return null;
    intervals.push([2004 + j*2, ...state, event]);
    if (event) break;
  }
  return intervals;
}

function predicted(sex, events, comparison) {
  const [key, odds] = marital(sex, events);
  check(['continuous','same_end'].includes(comparison));
  let p, reference;
  if (comparison === 'continuous') {
    if (sex !== 'F' || !['MWM','repeat+'].includes(key)) return null;
    p = key === 'MWM' ? .117 : .111;
    reference = .084;
  } else {
    if (sex === 'F' && key === 'MWM') [p, reference] = [.117, .091];
    else if (sex === 'F' && key === 'repeat+') [p, reference] = [.111, .085];
    else if (sex === 'M' && key === 'repeat+') [p, reference] = [.083, .109];
    else return null;
  }
  return [comparison === 'continuous' ? odds : null, (p - reference)*100, p/reference];
}

function ratio(first, reduced) {
  for (const row of [first, reduced]) {
    check(row.length === 4);
    if (row.includes(null)) return null;
    number(row[0]);
    integer(row[1], 1);
    check(row.slice(2).every(x => typeof x === 'string' && x.length));
  }
  const [a, n, frame, design] = first;
  if (n !== reduced[1] || frame !== reduced[2] || design !== reduced[3] || !a) return null;
  return reduced[0] / a;
}

function paths(before, after, direct) {
  for (const row of [before, after]) {
    check(row.length === 2);
    if (row.includes(null)) return null;
    number(row[0], 0);
    number(row[1], 0, 30);
  }
  number(direct);
  const x = after[0] - before[0];
  const y = after[1] - before[1];
  return x === 0 ? null : [x, y, y/x, y/x - direct/x];
}

function visit(inbound, outbound) {
  const kind = flag(inbound) ? (flag(outbound) ? 'both' : 'in') : (flag(outbound) ? 'out' : 'none');
  const k = ['both', 'out', 'in', 'none'].indexOf(kind);
  const odds = [[.954,.749],[1.003,.853],[.842,.790],[1,1]][k];
  const p = [[.159,.021],[.164,.024],[.147,.022],[.163,.027]][k];
  return [kind, odds, [100*(p[0]-.163), 100*(p[1]-.027)]];
}

function time_contrast(inbound, outbound, year) {
  integer(year, 2011, 2018);
  const [key] = visit(inbound, outbound);
  const baseline = .231;
  const slope = {none: .231, in: .135, out: .240, both: .209}[key];
  const change = slope - baseline;
  let gap = null;
  if (key === 'none') gap = 0;
  if (key === 'in') gap = .046 + change * (year - 2011);
  return [slope, change, gap];
}

function roster(before, after, confirmed) {
  if (!flag(confirmed)) return null;
  const sets = rows => {
    check(Array.isArray(rows));
    const all = new Set(), a = new Set(), other = new Set();
    const optional = new Set();
    for (const row of rows) {
      check(Array.isArray(row) && row.length === 2);
      const [id, category] = row;
      check(typeof id === 'string' && id && id === id.trim() && !all.has(id));
      all.add(id);
      if (category === 'A') a.add(id);
      else if (category === 'B' || category === 'C') {
        check(!optional.has(category));
        optional.add(category);
        other.add(id);
      } else check(category === 'D');
    }
    check(a.size <= 5);
    return [a, other];
  };
  const [old, former] = sets(before), [now, later] = sets(after);
  const common = (s, t) => [...s].filter(k => t.has(k)).length;
  const kept = common(old, now), movedOut = common(old, later), movedIn = common(now, former);
  return [kept, movedOut, movedIn, old.size - kept - movedOut, now.size - kept - movedIn];
}

function turnover(people) {
  check(Array.isArray(people));
  const differences = [];
  for (const record of people) {
    if (record === null) continue;
    check(Array.isArray(record) && record.length === 3);
    if (record.includes(null)) continue;
    const f = roster(...record);
    if (f === null) continue;
    differences.push([f[2]+f[4], f[1]+f[3]]);
  }
  const same = differences.filter(([inside, outside]) => inside === outside);
  const changed = same.filter(([inside]) => inside > 0).length;
  return [differences.length, people.length - differences.length,
          total(differences.map(([x,y])=>x-y)), same.length, changed,
          same.length ? changed / same.length : null];
}

function flow_total(kept, toBC, fromBC, left, entered) {
  [kept, toBC, fromBC, left, entered].forEach(x => integer(x, 0));
  const outside = entered - left, moved = fromBC - toBC;
  const old = kept + toBC + left;
  return [old, old + outside + moved, outside, moved, outside + moved];
}

function item_stage(interview, returned, finance, attitude) {
  if (interview === null) return null;
  if (!flag(interview)) {
    check([returned, finance, attitude].every(x => x === null));
    return [null, null, null];
  }
  const count = (items, length) => {
    if (items === null) return null;
    check(items.length === length);
    let missing = 0, unknown = false;
    for (const x of items) {
      if (x === 'unknown') unknown = true;
      else if (x === 'refused' || x === 'blank') missing++;
      else check(x === 'answer');
    }
    return unknown ? null : missing;
  };
  if (returned !== 1) check(attitude === null);
  return [returned === null ? null : (flag(returned) ? 0 : 1),
          count(finance, 7), count(attitude, 10)];
}

function weighted(rows) {
  if (rows.length === 0) return null;
  let unreturned = 0, absent = 0, yes = 0, no = 0;
  for (const row of rows) {
    check(row.length === 3);
    const [weight, returned, y] = row;
    if (weight === null || returned === null) return null;
    check(number(weight, 0) > 0);
    if (!flag(returned)) {
      check(y === null);
      unreturned += weight;
    } else if (y === null) absent += weight;
    else if (flag(y)) yes += weight;
    else no += weight;
  }
  const returned = absent + yes + no, denom = returned + unreturned;
  return [returned / denom, yes + no ? yes / (yes + no) : null,
          yes / denom, 1 - no / denom];
}

function selection(stage, points) {
  number(points, -20, 20);
  if (stage === 'return_loss') return ['log_odds', -.41 - points * .11];
  if (stage === 'finance') return ['log_count', .14 - points * .07];
  check(stage === 'attitude');
  return ['log_count', -.47 - points * .06];
}

function household(partner, ownChild, extra) {
  const ref = flag(partner) ? 'P' : 'S';
  const child = flag(ownChild) ? 'child' : 'no-child';
  if (extra === 'mixed') return null;
  check(['young','adult','none'].includes(extra));
  const pooled = ref === 'S' && child === 'no-child' && extra !== 'none';
  return [ref, child, pooled ? 'pooled' : extra];
}

function portfolio(partner, ownChild, extra) {
  const types = household(partner, ownChild, extra);
  if (!types) return null;
  const tag = types[2];
  if (tag === 'none') return ['outside', [], [], null];
  // Independent direction coding of selected .05-marked contrasts.
  const effects = {
    'P/no-child/adult': [['support'], ['income']],
    'P/no-child/young': [[], []],
    'P/child/adult': [[], ['demand','income']],
    'P/child/young': [['demand'], []],
    'S/no-child/pooled': [[], ['demand','disorder','income']],
    'S/child/adult': [['support'], ['income']],
    'S/child/young': [[], ['disorder','network','support']]
  };
  const [gain, loss] = effects[types.join('/')];
  return tag === 'young'
    ? ['H1', gain, loss, gain.length === 0 && loss.length > 1]
    : ['H2', gain, loss, gain.length > 0];
}

function scales(linked, z) {
  flag(linked);
  check(z.length === 13);
  const sums = [0,0,0], counts = [0,0,0];
  z.forEach((value, i) => {
    if (value === null || (i === 2 && linked === 0)) return;
    const k = i < 5 ? 0 : i < 8 ? 1 : 2;
    sums[k] += number(value);
    counts[k]++;
  });
  return counts.map((n,k) => [n ? sums[k]/n : null, n]);
}

function dyad(left, right, samePair) {
  if (!flag(samePair) || left.includes(null) || right.includes(null)) return null;
  check(left.length === 2 && right.length === 2);
  const a = scales(...left), b = scales(...right);
  const coverage = a.map(([,n],k) => [n,b[k][1]]);
  const gap = coverage.map(([n,m],k) => n && m ? a[k][0] - b[k][0] : null);
  return [gap, coverage];
}

function pair_profile(frame, domain) {
  check(frame === 'partnered' || frame === 'paired');
  const i = ['positive','negative','shared'].indexOf(domain);
  check(i >= 0);
  const both = frame === 'paired';
  const m = (both ? [.07,.07,.08] : [.06,.05,.08])[i];
  const f = (both ? [-.05,-.06,-.01] : [-.07,-.12,-.02])[i];
  return [both ? 2 * 950 : 1307 + 1180, m - f, 'individual_mean'];
}

const rules = {
  'H04.predicted': predicted, 'H07.flow_total': flow_total,
  'H08.selection': selection, 'H10.pair_profile': pair_profile,
  'H01.roles':roles, 'H01.curves':curves, 'H02.symptoms':symptoms, 'H02.changes':changes,
  'H03.screen':screen, 'H03.ties':ties, 'H03.resources':resources,
  'H04.adjustment':adjustment, 'H04.marital':marital, 'H04.incidence':incidence, 'H05.ratio':ratio, 'H05.paths':paths,
  'H06.visit':visit, 'H06.time_contrast':time_contrast, 'H07.roster':roster,
  'H07.turnover':turnover, 'H08.item_stage':item_stage, 'H08.weighted':weighted,
  'H09.household':household, 'H09.portfolio':portfolio, 'H10.scales':scales, 'H10.dyad':dyad,
};
function evaluate([key,args]) {
  if (!Object.hasOwn(rules, key)) throw new Error('unknown rule');
  if (key !== 'H08.item_stage' && args.includes(null)) return null;
  try {
    check(args.length === rules[key].length);
    return rules[key](...args);
  } catch (error) {
    if (error instanceof RangeError || error instanceof TypeError) return 'invalid';
    throw error;
  }
}
const requests = JSON.parse(readFileSync(0, 'utf8'));
console.log(JSON.stringify(requests.map(evaluate), (k,v) => {
  if (v === undefined || (typeof v === 'number' && !Number.isFinite(v)))
    throw new Error('non-finite or undefined output');
  return v;
}));
