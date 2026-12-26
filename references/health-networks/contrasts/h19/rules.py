# SPDX-License-Identifier: Apache-2.0
"""H19, published article. Counts and printed precision, no imputation."""
def classify(age, married, spouse, children, others, source):
    if source not in ('methods36','sample38','both'):
        raise ValueError(source)
    if age is not None and (type(age) is not int or age < 0):
        raise ValueError(age)
    if any(x is not None and type(x) is not bool for x in (married,spouse,children,others)):
        raise ValueError('flags')
    if age is not None and (age >= 65 or age < 19 or age == 19 and source=='methods36'):
        return 'excluded'
    if None not in (married,spouse) and married!=spouse:
        return 'excluded'
    if age is None or married is None or spouse is None or others is None:
        return 'unknown'
    if age==19 and source=='both':
        return 'age_conflict'
    if not others and children is None:
        return 'unknown'
    return ('couple' if spouse else 'single')+('_others' if others else '_children' if children else '')

def flow(invited,started,completed,extra,eligible,education,households,counts):
    if len(counts)!=6 or any(type(i) is not int or i<0 for i in [invited,started,completed,extra,eligible,education,households,*counts]):
        return 'invalid'
    if not invited>=started>=completed>=extra or not completed-extra>=eligible>=education+households or eligible-education-households!=sum(counts):
        return 'invalid'
    return [completed-extra,sum(counts),sum(counts[:3]),sum(counts[3:])]

def interval(low,high):
    if low is None or high is None:return 'unknown'
    if low>high:return 'invalid'
    if low>0:return 'positive'
    if high<0:return 'negative'
    return 'includes_zero'

# Each printed coefficient q means [(2q-1)/2000,(2q+1)/2000] allowing ties.
# Products are on the scale 4,000,000. Multiplication of endpoints suffices.
def paths(d):
    out=[]
    for i,group in enumerate(d['groups']):
        ab_min=ab_max=0
        for j,key in enumerate(d['dimensions']):
            a,b=d['a'][i][j],d['b'][j]
            point,se,lo,hi=d['boot_effect_se_lower_upper'][i][j]
            endpoints=[(2*a+e)*(2*b+f) for e in (-1,1) for f in (-1,1)]
            lower,upper=min(endpoints),max(endpoints)
            ab_min+=lower
            ab_max+=upper
            compatible=(lower<=4000*point+2000 and upper>=4000*point-2000)
            out.append([group,key,a*b,point,interval(lo,hi),compatible])
        delta=d['total'][i]-d['adjusted'][i]
        out.append([group,'difference',delta,ab_min<=4000*(delta+1) and ab_max>=4000*(delta-1)])
    return out

def compare(d):
    w,m=(d['parent_couple_by_sex'][sex] for sex in ['women','men'])
    return [[a,b,a-b,'no_interaction_test'] for a,b in zip(w['differences'],m['differences'],strict=True)]
