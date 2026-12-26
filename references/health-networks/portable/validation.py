# SPDX-License-Identifier: Apache-2.0
"""Diagnose the inputs that coarse integer outputs can conflate."""
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
portable=runpy.run_path(str(root/'portable/spec.py'))
survey=runpy.run_path(str(root/'rules/c/rules.py'))

def diagnose(key,*raw):
    """Use None for absent raw data. H29 additionally allows explicit missing code 0."""
    widths={'h07':4,'h08':4,'h15':2,'h16':2,'h19':2,'h29':4,'h34':3}
    if key not in widths:raise KeyError(key)
    if len(raw)!=widths[key] or any(x is not None and
        (type(x) is not int or not 0<=x<=10000) for x in raw):
        return 'invalid',None
    bounds={'h07':(1,10000,10000,10000),'h08':(1,1,1,1),'h15':(6,6),
            'h16':(10000,1),'h19':(2000,2000),'h29':(1,1,5,5),'h34':(1,1,1)}
    if any(x is not None and x>upper for x,upper in zip(raw,bounds[key])):
        return 'invalid',None
    if key=='h07' and raw[3] is not None and any(x is not None and x<raw[3] for x in raw[1:3]):
        return 'invalid',None
    if key=='h08' and raw[3]==1 and 0 in raw[1:3]:
        return 'invalid',None
    if key=='h29':
        raw=raw[:2]+tuple(0 if x is None else x for x in raw[2:])
    if None in raw:return 'missing',None
    value=portable[key](*raw)
    if key=='h29':
        if value==99:return 'invalid',None
        if value==0:return ('missing' if raw[1] and 0 in raw[2:] else 'unclassified'),None
    if key in ('h07','h08') and not raw[0]:return 'no_basis',None
    if value==0:return 'invalid',None
    return 'value',value

def complete_total(records):
    """One H23-order vector per respondent. No pooling of partial item means."""
    if not isinstance(records,dict) or not records:return None
    scores=[]
    for items in records.values():
        if type(items) is not list or len(items)!=19 or any(
            type(x) is not int or not 1<=x<=5 for x in items):return None
        means=survey['H23_align'](items)
        scores.append(survey['H24_total'](means,True))
    return sum(scores)/len(scores)
