# SPDX-License-Identifier: Apache-2.0
"""H21. Printed fixed-effects specifications and a separate synthetic within estimator."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import floor

HOMES = ("couple", "couple_plus", "alone", "without_spouse_plus")
# Each entry is 1/1000 K-MMSE point. None denotes an omitted variable.
# Rows: constant, couple+, alone, without spouse+, time, three interactions,
# satisfaction, activity, regular meeting, CES-D, self-rated health, ADL,
# IADL, exercise, smoking, drinking.
COEFS = [
    [23617,24264,26103,25149,25620,24681,24539],
    [-508,-492,-327,-316,-306,-295,-186],
    [-1423,-168,-115,-166,-147,-197,268],
    [-2108,-719,-587,-668,-594,-674,-470],
    [None,-365,-288,-281,-282,-275,-232],
    [None]*6 + [-34], [None]*6 + [-146], [None]*6 + [-60],
    [None,None,None,14,None,14,14],
    [None]*4+[230,232,234], [None]*4+[329,320,324],
    [None,None,-142,-136,-137,-132,-133],
    [None,None,-388,-380,-382,-374,-378],
    [None,None,-387,-379,-379,-371,-371],
    [None,None,-505,-505,-495,-495,-492],
    [None,None,500,481,460,442,438],
    [None,None,-7,44,-4,48,40],
    [None,None,313,320,305,312,329],
]
BOUNDS = [(0,100),(0,6),(0,1),(0,10),(1,5),(0,7),(0,10),(0,1),(0,1),(0,1)]
MEANS_100 = [6511,85,71,418,332,24,81,31,29,26]


def num(x, lo, hi):
    if type(x) not in (float,int) or not lo <= x <= hi or int(x) != x:
        raise ValueError("invalid integer")
    return int(x)


def vec(v,n):
    if type(v) is not list or len(v) != n:
        raise ValueError("invalid vector")
    return v


def house(spouse, additional):
    if type(spouse) is not bool or type(additional) is not bool:
        return None
    return HOMES[2*int(not spouse)+int(additional)]


def clock(year):
    t = num(year,2008,2014)-2008
    return [t, 2+t//2 if t%2==0 else None]


def meeting(code):
    if code is None:
        return None
    annual = [365,52,130,12,24,1.5,3.5,5.5,1,0][num(code,1,10)-1]
    return [annual, int(annual >= 24)]


def activities(flags):
    values = [None if v is None else num(v,0,1) for v in vec(flags,7)]
    if None in values:
        return None
    return [sum(values), sum(values)<=6]


def satisfaction(spouse, child):
    for item in (spouse, child):
        if item is not None and num(item,0,100)%10:
            raise ValueError("not a ten-point increment")
    return None if None in (spouse,child) else int(spouse+child)//2


def assistance(adl, iadl):
    def count(xs,n):
        values = [None if v is None else num(v,0,2) for v in vec(xs,n)]
        return None if None in values else sum(v>0 for v in values)
    return [count(adl,7),count(iadl,10)]


def scoreband(value):
    if value is None:
        return None
    k = num(value,0,30)
    return "0-17" if k<18 else ("18-23" if k<24 else "24-30")


def denominators(persons, rows, low, subgroup):
    n = num(persons,1,10**7)
    m = num(rows,n,4*n)
    k = num(low,1,m)
    j = num(subgroup,0,k)
    return [4*n,4*n-m,(20000*k+m)//(2*m),(20000*j+k)//(2*k)]


def terms(model):
    column = num(model,1,7)-1
    return {idx: row[column] for idx,row in enumerate(COEFS) if row[column] is not None}


def group(h):
    if h not in HOMES:
        raise ValueError("unknown household")
    return HOMES.index(h)


def contrast(model,home,t):
    c = terms(model)
    g = group(home)
    t = num(t,0,6)
    gap = c[g] if g else 0
    interaction = c[4+g] if g and model==7 else 0
    return [gap, interaction, gap+interaction*t, c[4]+interaction if 4 in c else None]


def linear(model,home,t,profile100):
    c = terms(model)
    _,_,gap,_ = contrast(model,home,t)
    c0 = c[0]+gap+c.get(4,0)*t
    total = 100*c0
    for j,(x,(low,high)) in enumerate(zip(vec(profile100,10),BOUNDS),8):
        if j in c:
            if x is None:
                return None
            total += c[j]*num(x,low*100,high*100)
    return int(total)


def figure(home,t):
    return linear(7,home,t,MEANS_100)


def design(model,home,t,values):
    g = group(home)
    dummies = [int(g==i) for i in (1,2,3)]
    design_row = [1,*dummies,t,*[t*x for x in dummies],*vec(values,10)]
    out = []
    for j in terms(model):
        if j == 0:
            continue
        value = design_row[j]
        if j>=8:
            value = num(value,*BOUNDS[j-8])
        out.append(value)
    return out


def solve(equations):
    """Gauss-Jordan with exact fractions. Reject unidentified designs."""
    for k in range(len(equations)):
        pivot = next((r for r in range(k,len(equations)) if equations[r][k]),None)
        if pivot is None:
            return None
        equations[k],equations[pivot] = equations[pivot],equations[k]
        denom = equations[k][k]
        equations[k] = [x/denom for x in equations[k]]
        for r,row in enumerate(equations):
            if r != k and row[k]:
                equations[r] = [x-row[k]*p for x,p in zip(row,equations[k])]
    return [floor(1000*r[-1]+Fraction(1,2)) for r in equations]


def fit(model,rows):
    """Small synthetic integer panel. One-way individual FE, no intercept or SE."""
    p = len(terms(model))-1
    if not isinstance(rows,list) or not 1 <= len(rows)<=1000:
        raise ValueError("expected a small nonempty panel")
    seen = set()
    cases = defaultdict(list)
    for row in rows:
        ident,year,home,y,values = vec(row,5)
        t,wave = clock(year)
        if not isinstance(ident,str) or not ident or not wave or (ident,wave) in seen:
            raise ValueError("invalid respondent-wave")
        seen.add((ident,wave))
        cases[ident].append(design(model,home,t,values)+[num(y,0,30)])
    equations = [[Fraction(0) for _ in range(p+1)] for _ in range(p)]
    for cluster in cases.values():
        # Within sum of products equals the pairwise cross-product sum divided by n_i.
        for first,second in combinations(cluster,2):
            delta = [a-b for a,b in zip(first,second)]
            for j,x in enumerate(delta[:-1]):
                if x:
                    for k,z in enumerate(delta):
                        equations[j][k] += Fraction(x*z,len(cluster))
    return [len(cases),len(rows),sum(len(v)==1 for v in cases.values()),solve(equations)]


RULES = {f.__name__:f for f in (
    house,clock,meeting,activities,satisfaction,assistance,scoreband,denominators,
    contrast,linear,figure,fit
)}


def evaluate(case):
    name, args = case
    try:
        return RULES[name](*args)
    except ValueError:
        return "invalid"
