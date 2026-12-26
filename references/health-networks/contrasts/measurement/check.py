# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import sys, json, subprocess, math, itertools
D=Path(__file__).resolve().parent
base=D.parents[1]
load=lambda f:json.loads(f.read_bytes())
t=load(D/'tables.json')
rows=load(D.parent/'trends/rest.json')['by_capacity']
def agrees(a,b):
    if isinstance(b,list):
        return isinstance(a,list) and len(a)==len(b) and all(agrees(x,y) for x,y in zip(a,b))
    if type(b) in (int,float):
        return type(a) in (int,float) and math.isclose(a,b,rel_tol=0,abs_tol=1e-12)
    return a==b and type(a)==type(b)

def run(root,cases):
    answers=[]
    for tool,file in [([sys.executable,'-B'],'rules.py'),(['node'],'rules.mjs')]:
        out=json.loads(subprocess.check_output([*tool,str(root/file)],input=json.dumps([row[:2] for row in cases]).encode()))
        assert len(out)==len(cases)
        for i,((k,args,v),actual) in enumerate(zip(cases,out)):
            assert agrees(actual,v),(file,k,i,args,actual,v)
        answers.append(out)
    return answers

before=load(D/'regression.json')
expected=[[2,5,5,5],None,[0,0],None,[.0079,.1252,.1173,.0736],[.1457,.4622,.1525]]
cases=[(k,a,e) for (k,a),e in zip(before['inputs'],expected,strict=True)]
for lang in ('python','javascript'):
    assert [agrees(x,y) for x,y in zip(before[lang],expected,strict=True)]==[False]*5+[True]
# Independently keyed appendix order, one altered response at a time.
order='XXXDDDAAAAAARRARRRA'
for item,factor in enumerate(order,1):
    for number in range(1,6):
        x=[3]*19
        x[item-1]=number
        delta=(number-3) if item in [7,9,11,12,15,19] else (3-number)
        means=[3]*4
        means['ADXR'.index(factor)]+=delta/order.count(factor)
        cases.append(('H23.align',[x],means))
for n,means,total in [(1,[2,5,5,5],59),(3,[3,3,3,3],57),(5,[4,1,1,1],55)]:
    cases.extend([('H23.align',[[n]*19],means),('H24.total',[means,True],total/19)])
for n in [0,6,True,None]:
    cases.append(('H23.align',[[3]*18+[n]],None))
for kin,home,biz in itertools.product((True,False),(None,True,False),(None,True,False)):
    flag=home if kin else biz
    v=None if flag is None else [0,0] if flag else [1,0] if kin else [0,1]
    cases.append(('H28.daily',[[['p',kin,home,biz]]],v))
for k,v in [([['p',True,False],['p',True,False]],[1,0]),
            ([['a',False,None,False],['a',False,None,False],['b',True,False]],[1,1]),
            ([['p',False,None,True],['p',False,None,False]],None),
            ([['p',False,None,False],['p',True,False]],None)]:
    cases.append(('H28.daily',[k],v))
a,b=t['h25']['with'],t['h25']['without']
cases.extend([('H25.specs',[a['t8'],b['t8'][-1]],[.0079,.1252,.1173,.0736]),
              ('H25.specs',[b['t8'],None],[.0093,.0341,.0248,None]),
              ('H25.specs',[a['t8']+[.1],None],None),
              ('H26.comparison',['restricted_three','seeker','retired'],[-.0452,.5867,.0083]),
              ('H26.comparison',['main_FE','seeker','nonretired'],None),
              ('H29.distribution',rows,[[355,690,264,191],[355/15,46,17.6,191/15]])])
for key,expected_row in zip(('retired','seeker'),t['h26']['restricted']):
    cases.append(('H26.comparison',['restricted_three',key,'worker'],expected_row))
runs=run(base/'rules/c',cases)
supplement=[('risk',[rows,t['h31']['n']],[t['h31']['low'],191,3]),
            ('risk',[rows,2000],None),('risk',[[[0,0,0],[0,0,1]],1],[1,1,0]),
            ('orientation',[t['h26']['main'],True],['favourable','unfavourable','unfavourable']),
            ('orientation',[[0,-1,-1],True],['same','favourable','favourable']),
            ('orientation',[[1,2,3],False],None),('orientation',[[None,2,3],True],None),
            ('rounding',[1,0,1],None),('rounding',[500,1000,5000],True)]
for g in [a,b]:
    supplement.append(('rounding',list(map(lambda x:round(x*10000),[g['t8'][-1],g['t5'][0],g['t9'][0]])),False))
run(D,supplement)
print('measurement',len(cases),'+',len(supplement),'per language. Old outputs rejected for 5 cases in each.')
