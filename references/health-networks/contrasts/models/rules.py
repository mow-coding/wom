# SPDX-License-Identifier: Apache-2.0
"""Derived statements for published contrasts. A mark is not a test of a difference."""
from statistics import NormalDist
from math import isfinite

def normal(z,levels=(.05,.01,.001)):
    if type(z) not in (float,int) or not isfinite(z) or z<0:return None
    return sum(z>NormalDist().inv_cdf(1-p/2) for p in levels)

def markers(z,lower,upper,printed):
    if type(printed)!=int or not 0<=printed<=3:return None
    if any(normal(x) is None for x in (z,lower,upper)) or not lower<=z<=upper:return None
    return [normal(z),normal(z,(.10,.05,.01)),normal(lower)<=printed<=normal(upper)]

def h13(pair,unit):
    # Single contrast within its model. No inference from M vs F stars.
    b,mark=pair
    if mark not in ('','*','**','***') or unit not in ('IRR','B'):return None
    if type(b) not in (float,int) or not isfinite(b) or unit=='IRR' and b<=0:return None
    base=1 if unit=='IRR' else 0
    return [unit,b,mark,'above' if b>base else 'below' if b<base else 'equal',None]

def h22(opposite,marginal):
    # Descriptive check of the direction in five domains, not an inferential test.
    if type(marginal)!=bool or len(opposite)!=5:return None
    if any(type(x) not in (int,float) or not isfinite(x) or s not in ('','+','*','**','***') for x,s in opposite):return None
    used=[v for v,s in opposite if '*' in s or (s=='+' and marginal)]
    return [any(x<0 for x in used),any(x>0 for x in used)]

def h30(a,b):
    # [class mean size, log-odds coefficient, mark, reference class, model, N]
    if len(a)!=6 or len(b)!=6 or a[3:]!=b[3:]:return None
    for r in (a,b):
        if not all(type(v) in (int,float) and isfinite(v) for v in (r[0],r[1])):return None
        if not 1<=r[0]<=5 or r[2] not in ('','*','**','***'):return None
        if not r[3] or not r[4] or type(r[5])!=int or r[5]<=0:return None
    return [a[0]<b[0] and a[1]<b[1],bool(a[2]),bool(b[2]),round(a[1]-b[1],8),None]

def contrasts(t):
    size,d4,d5,by_time=t['H01']
    output={'H01':[bool(size[1]),*[v>0 and bool(m) for v,m in [d4,d5,by_time]],None]}
    output['H03']=[[v[0]<0 and v[1]<0 and v[2]>0,round(v[2]+v[3],5),v[4]<0,v[5]>0]
                    for v in t['H03']['groups']]+[t['H03']['family'][1]-t['H03']['family'][0]]
    output['H07']=[[round(b-a,6),round(d-c,6),abs(d-c)>abs(b-a)] for a,b,c,d in t['H07']['means']]
    output['H07'].append([*t['H07']['lost'],None])
    count1,count2,count3,rpos,rneg=t['H10']
    output['H10']=[sum([count1,count2,count3]),rpos>0>rneg,abs(rpos)<1 and abs(rneg)<1,None]
    output['H13']={k:h13(v,k.split('/')[-1]) for k,v in t['H13'].items()}
    output['H16']={k:[b<0,bool(mark),months] for k,(b,mark,months) in t['H16'].items()}
    decisions=t['H22']['printed']
    output['H22']=[sum(decisions.values()),len(decisions)-sum(decisions.values()),
        {k:[h22(v,False),h22(v,True),decisions.get(k)] for k,v in t['H22']['data'].items()}]
    output['H24']=[t['H24']['predicted']!=t['H24']['observed'],None,
        {k:[name for name,x,mark in v if mark] for k,v in t['H24']['facets'].items()}]
    output['H30']=[h30(a,b) for a,b in t['H30']]
    positive=output['H01'][1] and output['H01'][2]
    output['H01'].append({'1a':True if positive else None,'1b':False if positive else None})
    output['H10'].append(['PRQ','NRQ','shared_activities'] if [count1,count2,count3]==[5,3,5] else None)
    output['H13_pairs']={k[2:]:[v[2],output['H13']['F/'+k[2:]][2],None]
                         for k,v in output['H13'].items() if k.startswith('M/')}
    return output
