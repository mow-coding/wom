# SPDX-License-Identifier: Apache-2.0
"""Research prototypes, H21–H30. None means unavailable, ambiguous or outside scope."""
from math import isfinite, prod, log, exp
from decimal import Decimal
import json
import sys


def num(x):
    return type(x) in (int, float) and isfinite(x)


def count(x):
    return num(x) and x >= 0 and x == int(x) and x <= 2**53 - 1


def flag(x):
    return type(x) is bool


def vector(x, n, ok=num):
    return type(x) is list and len(x) == n and all(ok(v) for v in x)


def names(x):
    return type(x) is list and all(type(i) is str and i.strip() for i in x)


def nonnegative(x):
    return num(x) and x >= 0


def H21_house(spouse, additional):
    if not (flag(spouse) and flag(additional)):
        return None
    if spouse:
        return 'couple_plus' if additional else 'couple'
    return 'without_spouse_plus' if additional else 'alone'


def H21_time(reference, other, t):
    if not (vector(reference, 2) and vector(other, 2) and nonnegative(t)):
        return None
    gap = other[0] - reference[0]
    slope = other[1] - reference[1]
    return [gap, slope, gap + t*slope]


def H22_generation(spouse, child, ages, anchored):
    if anchored is not True or not all(map(flag, [spouse, child])) or type(ages) is not list:
        return None
    base = 'couple' if spouse else 'alone'
    if not ages:
        group = 'child' if child else 'reference'
    elif not child:
        group = 'skip'
    elif not all(map(count, ages)):
        group = None
    elif max(ages) < 18:
        group = 'young'
    elif min(ages) >= 19:
        group = 'adult'
    else:
        group = None
    return [base, group]


def H22_resources(contact, meetings, satisfaction, care, money, income, need):
    # Already in years for contacts and transfers, months for care, not raw frequencies.
    social = (contact + sum(meetings)/7)/2 if nonnegative(contact) and vector(meetings, 7, nonnegative) else None
    sat = [x if num(x) and 0 <= x <= 100 else None for x in satisfaction] if vector(satisfaction, 2, lambda x: True) else None
    hours = care[0]-care[1]-care[2] if vector(care, 3, nonnegative) else None
    balance = sum(money[:2])-sum(money[2:]) if vector(money, 4, nonnegative) else None
    ratio = income/need if nonnegative(income) and num(need) and need > 0 else None
    return [social, sat, hours, balance, ratio, None if ratio is None else ratio < 1]


def H22_evidence(effects, symbols, marginal):
    if not flag(marginal) or not vector(effects, 5) or not vector(symbols, 5, lambda x:x in ['', '+', '*', '**', '***']):
        return None
    used = [i for i,m in enumerate(symbols) if '*' in m or (marginal and m == '+')]
    return [any(effects[i] < 0 for i in used), any(effects[i] > 0 for i in used)]


def H23_select(loadings):
    if not vector(loadings, 4, lambda x:num(x) and abs(x) <= 1):
        return None
    # The paper prints thousandths. Do not round extra digits to a decision boundary.
    if any(x != round(x, 3) for x in loadings):
        return None
    order = sorted(range(4), key=lambda i:-abs(loadings[i]))
    x,y = (abs(Decimal(str(loadings[i]))) for i in order[:2])
    if x < Decimal('.3'):
        return 'weak'
    if y >= Decimal('.3') and x-y < Decimal('.1'):
        return 'cross'
    return ['autonomy', 'detachment', 'anxiety', 'resources'][order[0]]


def H23_quality(cr, ave, interval):
    valid = lambda x:num(x) and 0 <= x <= 1
    converges = cr > .6 and ave >= .4 if valid(cr) and valid(ave) else None
    separates = max(map(abs, interval)) < .9 if vector(interval, 2, lambda x:num(x) and abs(x)<=1) and interval[0]<=interval[1] else None
    return [converges, separates]


def H23_align(raw):
    # H23 appendix positions, grouped by target H24 order. Signed indexes mark reversal.
    if not vector(raw, 19, lambda x: count(x) and 1 <= x <= 5):
        return None
    # Printed 1 = strongest agreement. The sign below is relative to agreement.
    agreement = [6-x for x in raw]
    keys = [[-7,-19,8,-9,10,-11,-12,-15], [4,5,6], [1,2,3], [13,14,16,17,18]]
    return [sum(agreement[i-1] if i>0 else raw[-i-1] for i in ds)/len(ds) for ds in keys]


def H24_total(means, same_cases):
    """True attests identical respondents AND complete 19-item records for each.
    Four means alone cannot establish either prerequisite.
    """
    if same_cases is not True or not vector(means, 4, lambda x:num(x) and 1<=x<=5):
        return None
    a,d,x,r = means
    return (8*a + 3*d + 3*(6-x) + 5*r)/19


def H24_support(groups):
    if not vector(groups, 3, names):
        return None
    ranks = [sum(len(set(g)) >= cut for cut in (1,3,5,10)) for g in groups]
    return [ranks, sum(ranks)/3, len(set().union(*groups))]


def H24_profile(age, before, after):
    if not count(age) or not 20 <= age < 80 or not vector([before,after],2,lambda x:num(x) and 1<=x<=5):
        return None
    health, symptoms = (.345,-.417) if age<40 else ((.264,-.347) if age<60 else (.190,-.324))
    return [health*(after-before), symptoms*(after-before)]


def H25_cut(months, limitation, insured, medicare, change):
    if not count(months) or not 720 <= months < 840 or not flag(limitation):
        return None
    if insured is False and medicare is True:
        return None
    return [months >= 780, limitation, insured if flag(insured) else None,
            medicare if flag(medicare) else None,
            {'worse':0,'same':1,'better':2}.get(change)]


def H25_ratio(first, reduced, aligned, smooth, isolated, monotone):
    if not vector([first,reduced],2) or not 0 < first <= 1 or aligned is not True:
        return None
    ratio = reduced / first
    return [ratio, ratio if smooth is True and isolated is True and monotone is True else None]


def H25_specs(adjusted, reference_local):
    if not vector(adjusted,5):
        return None
    return [min(adjusted), max(adjusted), max(adjusted)-min(adjusted),
            adjusted[-1]-reference_local if num(reference_local) else None]


def H26_transition(was_working, works, seeks, healthy):
    if was_working is not True or not flag(works):
        return None
    if works:
        return ['not_retired', 'worker', True]
    if not flag(seeks):
        return None
    if seeks:
        return ['not_retired', 'seeker', True]
    return ['retired', 'retired', healthy if flag(healthy) else None]


def H26_measures(days, symptom_bits):
    exercise = days >= 1 if count(days) and days<=7 else None
    total = sum(symptom_bits) if vector(symptom_bits,10,lambda x:count(x) and x<=1) else None
    return [exercise, total]


def H26_comparison(model, group, reference):
    sets = {
        'main_FE': {'nonretired':[0,0,0], 'retired':[.1457,.4622,.1525]},
        'restricted_three': {'worker':[0,0,0], 'retired':[.1515,.3513,.1418], 'seeker':[.1063,.9380,.1501]}
    }
    if not all(isinstance(x,str) for x in (model,group,reference)):
        return None
    if model == "main_FE":
        group, reference = ("nonretired" if x == "not_retired" else x for x in (group, reference))
    table=sets.get(model,{})
    if group not in table or reference not in table:
        return None
    return [x-y for x,y in zip(table[group],table[reference])]


def H27_providers(family, household, support):
    if not (names(family) and names(household)):
        return None
    f,h = set(family), set(household)
    if not names(support):
        return [len(f-h),len(h-f),None,None,None]
    s = set(support)
    return [len(f-h),len(h-f),len(s),len(s-h),len(s-f)]


def H27_adjust(strata):
    # A/B events and denominators, common external weights. Synthetic, not book data.
    if not isinstance(strata,list) or not strata or not all(vector(row,5,count) for row in strata):
        return None
    if any(a>n or b>m for a,n,b,m,w in strata):
        return None
    aa, nn, bb, mm, ww = map(sum,zip(*strata))
    if min(nn,mm,ww)==0:
        return None
    raw = aa/nn-bb/mm
    if any(w and (not n or not m) for a,n,b,m,w in strata):
        return [raw,None]
    return [raw,sum(w*(a/n-b/m) for a,n,b,m,w in strata if w)/ww]


def H28_daily(events):
    # The work exclusion applies to non-kin only. Never guess at mixed contacts.
    if type(events) is not list:
        return None
    categories = {}
    for row in events:
        if type(row) is not list or len(row) not in (3,4):
            return None
        person,kin,home = row[:3]
        work = row[3] if len(row)==4 else None
        if not names([person]) or not flag(kin) or (kin and not flag(home)):
            return None
        if home is not None and not flag(home):
            return None
        if work is not None and not flag(work):
            return None
        if not kin and work is None:
            return None
        key = ('work' if work else 'other') if not kin else ('home' if home else 'kin')
        if person in categories and categories[person] != key:
            return None
        categories[person] = key
    return [list(categories.values()).count(k) for k in ('kin','other')]


def H28_available(expected, received):
    if not vector(expected,3,lambda x:flag(x) or x is None):
        return None
    absent = [None if x is None else not x for x in expected]
    none = False if True in expected else (None if None in expected else True)
    return [absent,none,received if flag(received) else None]


def H28_calendar(before, common, elder):
    def ok(v):
        return vector(v,2,count) and 0 <= v[0] <= v[1] and v[1] > 0
    if not all(map(ok,[before,common])):
        return None
    rate = before[0]/before[1]
    pooled = (common[0]+elder[0])/(common[1]+elder[1]) if ok(elder) else None
    return [None if pooled is None else 100*(pooled-rate),100*(common[0]/common[1]-rate)]


def H28_display(before, after, text_delta):
    if not vector([before,after],2,lambda p:num(p) and 0<=p<=100):
        return None
    d=Decimal(str(after))-Decimal(str(before))
    half = Decimal('.05')
    a,b=Decimal(str(before)),Decimal(str(after))
    lo=max(0,b-half)-min(100,a+half)
    hi=min(100,b+half)-max(0,a-half)
    plausible = lo-half < Decimal(str(text_delta)) < hi+half if num(text_delta) else None
    return [float(d),plausible]


def H29_classify(enough, barrier, first, second):
    capacity = int(first)+int(second) if flag(first) and flag(second) else None
    if enough is True:
        label='rested'
    elif enough is False and barrier is True and capacity is not None:
        label=['risk','border','insufficient'][capacity]
    else:
        label=None
    return [capacity,label]


def H29_distribution(rested, blocked):
    if not all(vector(g,3,count) for g in (rested,blocked)):
        return None
    counts = [sum(rested), *blocked]
    n=sum(counts)
    if not n:
        return None
    return [counts,[100*x/n for x in counts]]


def H30_strain(slots):
    if not isinstance(slots,list) or not slots or not all(vector(v,3,nonnegative) for v in slots):
        return None
    demands=sum(x+y for x,y,t in slots)
    overflow=sum(max(0,x+y-t) for x,y,t in slots)
    return [demands,overflow]


def H30_home(partner, child, extra, cesd):
    group = (4*partner + 2*child + int(extra)) if all(map(flag,[partner,child,extra])) else None
    if not count(cesd) or cesd>33:
        return [group,None,None]
    return [group,cesd>=10,cesd>=9]


def H30_resources(initial, adjusted, n1, n2):
    if not vector(initial,3) or not vector(adjusted,3):
        return None
    # Raw association with worse health, preserving three different log-odds scales.
    oriented=[-adjusted[0],adjusted[1],adjusted[2]]
    reduced=[abs(b)<abs(a) for a,b in zip(initial,adjusted)]
    sizes = lambda v:vector(v,3,lambda n:count(n) and n>0)
    delta_n=[x-y for x,y in zip(n1,n2)] if sizes(n1) and sizes(n2) else None
    return [oriented,reduced,delta_n]


def H30_roles(ties):
    kinds={'spouse':0,'partner':0,'parent':1,'child':1,'sibling':2,'blood':3,
           'in_law':4,'stepchild':4,'friend':5,'neighbor':6,'other':6}
    if not names(ties) or not 1<=len(ties)<=5 or any(t not in kinds for t in ties):
        return None
    counts=[0]*7
    for t in ties:
        k=kinds[t]
        counts[k]=min(2,counts[k]+1)
    return None if counts[0]>1 else [len(ties),*counts]


def H30_selection(models):
    if type(models) is not list or not models:
        return None
    seen=set()
    for row in models:
        if not vector(row,3,lambda v:True):
            return None
        k,bic,stable=row
        if not count(k) or k<1 or k in seen or not num(bic) or not flag(stable):
            return None
        seen.add(k)
    def smallest(rows):
        if not rows:
            return None
        low=min(row[1] for row in rows)
        return sorted(row[0] for row in rows if row[1]==low)
    return [smallest(models),smallest([r for r in models if r[2]])]


def feasible_observations(labels, n):
    """Could any roster of 1–5 distinct nominees have these observed categories?"""
    roles = {"spouse_partner", "parent_child", "siblings", "extended_kin",
             "affinal_kin", "friend", "other"}
    if not isinstance(labels, list) or len(labels) != n:
        return False
    seen = set()
    lo, hi, size = 0, 0, None
    for pair in labels:
        if not vector(pair, 2, lambda v: isinstance(v, str)):
            return False
        key, value = pair
        if key in seen:
            return False
        seen.add(key)
        if key == "size" and value in {"1", "2", "3", "4", "5"}:
            size = int(value)
        elif key in roles and value in {"0", "1"}:
            lo += int(value)
            hi += int(value)
        elif key in roles - {"spouse_partner"} and value == "2plus":
            lo += 2
            hi += 5
        else:
            return False
    hi += sum(1 if name == "spouse_partner" else 5 for name in roles - seen)
    return max(1, lo) <= min(5, hi) if size is None else lo <= size <= hi


def H30_posterior(prior, likelihoods, labels=None):
    probability=lambda p:num(p) and 0<=p<=1
    if not isinstance(prior,list) or len(prior)<2 or not all(map(probability,prior)) or abs(sum(prior)-1)>1e-9:
        return None
    if not isinstance(likelihoods,list) or not 1<=len(likelihoods)<=8 or not all(vector(row,len(prior),probability) for row in likelihoods):
        return None
    # An unlabeled one-indicator example and generic toy mixtures remain supported.
    if labels is None:
        if len(prior) == 6 and len(likelihoods) > 1:
            return None
    elif not feasible_observations(labels, len(likelihoods)):
        return None
    weights=[prod(column) for column in zip(prior,*likelihoods)]
    den=sum(weights)
    if den < 1e-280:
        logs=[sum(map(log, col)) if all(col) else -float("inf") for col in zip(prior,*likelihoods)]
        peak=max(logs)
        if not isfinite(peak):
            return None
        weights=[exp(x-peak) for x in logs]
        den=sum(weights)
    return [[v/den for v in weights],[i+1 for i,v in enumerate(weights) if abs(v-max(weights)) <= 1e-12*den]]


def H30_outside(home, nominees, more):
    if not names(home) or not names(nominees) or (more is not None and not flag(more)):
        return None
    h,d=set(home),set(nominees)
    if len(d)!=len(nominees) or len(h)!=len(home) or len(d)>5 or (more and len(d)!=5):
        return None
    return [len(d),len(d & h),len(d-h),None if more is not False else len(d-h)]


def H30_contrast(total, outside):
    if not vector(total,2) or not vector(outside,2):
        return None
    t, o = total[1]-total[0], outside[1]-outside[0]
    return [t,o,t>0 and o>0]


def evaluate(rule,args):
    return globals()[rule.replace('.','_')](*args)


if __name__ == '__main__':
    print(json.dumps([evaluate(row[0],row[1]) for row in json.load(sys.stdin)],allow_nan=False))
