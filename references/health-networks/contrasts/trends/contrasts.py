# SPDX-License-Identifier: Apache-2.0
"""Compare published contrasts in their display units, not individual outcomes."""
from pathlib import Path
import runpy

source=Path(__file__).resolve().parents[2]/'rules/c/rules.py'
classify=runpy.run_path(str(source))['H29_classify']


def valid(values,size,lower,upper):
    return (type(values) is list and len(values)==size and
            all(type(v) is int and lower<=v<=upper for v in values))


def compare(gaps):
    """H28. One stratum or two with equal weights. Input in 0.01 point units."""
    if type(gaps) is not list or len(gaps) not in (1,2):
        return None
    for row in gaps:
        if not valid(row,4,-1000,1000):
            return None
        pre,post,without,with_=row
        offsets=[0, pre, without, without+post]
        if post-pre!=with_-without or max(offsets)-min(offsets)>1000:
            return None
    means=[sum(v)/len(gaps) for v in zip(*gaps)]
    a,b,c,d=map(abs,means)
    return [means, (a+b-c-d)/2, min(a,b)>max(c,d)]


def printed(enough,barrier,first,second):
    """H29. Respect printed direction. Missing capacity need not hide 'rested'."""
    if not all(x is None or type(x) is bool for x in (enough,barrier)):
        return None
    if any(x is not None and not valid([x],1,1,5) for x in (first,second)):
        return None
    passed=[None if x is None else x<=3 for x in (first,second)]
    return classify(enough,barrier,*passed)


def strata(low,high,mean):
    """H29. Each row contains well rested and at risk, in tenths of a point."""
    if not all(valid(x,2,0,100) for x in [low,high]) or not valid([mean],1,0,100):
        return None
    return [low[0]-mean,high[1]-mean,high[1]-low[0],
            high[0]-low[0],high[1]-low[1]]


def risk_gap(shares):
    """H29. Denominators are different. Result in tenths of a percentage point."""
    return shares[0]-shares[1] if valid(shares,2,0,1000) else None
