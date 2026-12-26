# SPDX-License-Identifier: Apache-2.0
"""Cross-check H21 using synthetic panels, not KLoSA records."""
import csv
import json
import random
import subprocess
from itertools import product
from pathlib import Path
from rules import RULES, evaluate

ROOT = Path(__file__).resolve().parent
groups = ['couple','couple_plus','alone','without_spouse_plus']
means = [6511,85,71,418,332,24,81,31,29,26]
cases, expected = [], []


def add(key, inputs, answer):
    cases.append([key,inputs])
    expected.append(answer)


add('house',[True,False],'couple')
add('house',[True,True],'couple_plus')
add('house',[False,False],'alone')
add('house',[False,True],'without_spouse_plus')
add('house',[False,None],None)
add('house',[True,1],None)
add('clock',[2006],'invalid')
add('clock',[2015],'invalid')
add('clock',[True],'invalid')
add('meeting',[None],None)
add('meeting',[0],'invalid')
add('meeting',[True],'invalid')
add('activities',[[0,1,1,0,0,0,1]],[3,True])
add('activities',[[1]*7],[7,False])
add('activities',[[0]*6+[None]],None)
add('activities',[[1]*6],'invalid')
add('activities',[[1]*6+[2]],'invalid')
add('satisfaction',[None,60],None)
add('satisfaction',[50,60],55)
add('satisfaction',[55,60],'invalid')
add('assistance',[[1,2,0,1,0,0,0],[2]*10],[3,10])
add('assistance',[[None]+[0]*6,[0]*10],[None,0])
add('assistance',[[0]*10,[0]*7],'invalid')
add('scoreband',[None],None)
add('scoreband',[31],'invalid')
add('scoreband',[-1],'invalid')
add('denominators',[5333,15341,2769,1013],[21332,5991,1805,3658])
add('denominators',[5333,15341,2769,3000],'invalid')
add('denominators',[5333,21333,2769,1013],'invalid')
add('contrast',[7,'alone',0],[268,-146,268,-378])
add('contrast',[7,'alone',6],[268,-146,-608,-378])
add('contrast',[7,'without_spouse_plus',6],[-470,-60,-830,-292])
add('contrast',[7,'couple_plus',6],[-186,-34,-390,-266])
add('contrast',[1,'alone',6],[-1423,0,-1423,None])
add('contrast',[7,'single',6],'invalid')
add('contrast',[7,'alone',2008],'invalid')
add('contrast',[7,'alone',7],'invalid')
add('figure',['couple',6],2242194)
add('figure',['alone',6],2181394)
add('linear',[1,'alone',4,[None]*10],2219400)
add('linear',[6,'alone',4,[None]*10],None)
add('linear',[7,'couple',0,[6500,700]+means[2:]],'invalid')
add('linear',[7,'couple',0,[6500,100,100,400,0]+means[5:]],'invalid')
blank = [None]*10
row = ['a',2008,'couple',20,blank]
add('fit',[1,[row]],[1,1,1,None])
add('fit',[1,[row,row]],'invalid')
add('fit',[1,[['a',2011,'couple',20,blank]]],'invalid')
add('fit',[1,[row,['a',2014,'couple',22,blank]]],[1,2,0,None])
add('fit',[7,[row]],'invalid')
add('fit',[2,[['a',2012,'alone',32,blank]]],'invalid')
fixed = len(cases)
assert {name for name,_ in cases}==set(RULES)

for i,wave in enumerate([2,None,3,None,4,None,5]):
    add('clock',[2008+i],[i,wave])
for i,z in enumerate([365,52,130,12,24,1.5,3.5,5.5,1,0],1):
    add('meeting',[i],[z,int(i in (1,2,3,5))])
for v in product((0,1),repeat=7):
    add('activities',[list(v)],[sum(v),0 in v])
for a,b in product(range(0,101,10),repeat=2):
    add('satisfaction',[a,b],(a+b)//2)
for k in range(31):
    add('scoreband',[k],'0-17' if k<=17 else '18-23' if k<=23 else '24-30')
for v in product((0,1,2),repeat=7):
    add('assistance',[list(v),[0]*10],[7-v.count(0),0])
for v in product((0,2),repeat=10):
    add('assistance',[[2]*7,list(v)],[7,v.count(2)])
for h,start,slope in zip(groups,[2381394,2362794,2408194,2334394],[-232,-266,-378,-292]):
    for t in range(7):
        add('figure',[h,t],start+100*t*slope)

# Independent expected contrasts from the printed levels, using the survey year scale.
baselines = [2361700,2426400,2395370,2397552,2393702,2396557,2381394]
diffs = [[0,-508,-1423,-2108],[0,-492,-168,-719],[0,-327,-115,-587],
         [0,-316,-166,-668],[0,-306,-147,-594],[0,-295,-197,-674],[0,-186,268,-470]]
for model,scale in enumerate([None,-365,-288,-281,-282,-275,-232],1):
    for j,h in enumerate(groups):
        slope = ([0,-34,-146,-60][j] if model==7 else 0)
        for t in range(7):
            final_gap = diffs[model-1][j]+t*slope
            add('contrast',[model,h,t],[diffs[model-1][j],slope,final_gap,None if not scale else scale+slope])
            add('linear',[model,h,t,means],baselines[model-1]+100*(final_gap+t*(scale or 0)))

# Every model is fitted independently on an unbalanced synthetic panel with a known solution.
# Scores are integers. A different person intercept, missing wave, and singleton are deliberate.
def synthetic(model):
    rng = random.Random(401+model)
    rows = []
    beta = [1000,-1000,-2000]
    if model>=2:
        beta.append(-500)
    if model==7:
        beta.extend([0,500,0])
    if model in (4,6,7):
        beta.append(200)
    if model>=5:
        beta.extend([1000,1000])
    if model>=3:
        beta.extend([-1000,-1000,-1000,-1000,1000,-1000,1000])
    for i in range(24):
        for t in [0,2,4,6]:
            if (i==0 and t!=0) or (i>0 and i%3==0 and t==2):
                continue
            h = rng.randrange(4)
            values = [rng.choice([50,55,60]),rng.randrange(2),rng.randrange(2),
                      rng.randrange(2),rng.randrange(1,3),rng.randrange(2),rng.randrange(2),
                      rng.randrange(2),rng.randrange(2),rng.randrange(2)]
            y = (9 if model in (4,6,7) else 19)+i%3+[0,1,-1,-2][h]
            if model>=2:
                y -= t//2
            if model==7 and h==2:
                y += t//2
            if model in (4,6,7):
                y += values[0]//5
            if model>=5:
                y += values[1]+values[2]
            if model>=3:
                y += -sum(values[3:7])+values[7]-values[8]+values[9]
            assert 0<=y<=29
            rows.append([str(i),2008+t,groups[h],y,values])
    return rows,beta


for model in range(1,8):
    rows,beta = synthetic(model)
    assert len(rows)==86
    add('fit',[model,rows],[24,86,1,beta])
    # Reorder every row and add a person-specific offset to the outcome.
    shifted = [[pid,year,h,y+int(pid)%2,v] for pid,year,h,y,v in reversed(rows)]
    add('fit',[model,shifted],[24,86,1,beta])


def encode(value):
    return json.dumps(value,separators=(',',':'),allow_nan=False)


def check(engine, results):
    assert len(results)==len(cases)
    for k,(result,answer) in enumerate(zip(results,expected)):
        if encode(result)!=encode(answer):
            raise AssertionError((engine,k,str(cases[k])[:125],result,answer))
    print(engine,len(cases),'cases;',fixed,'fixed,',len(cases)-fixed,'generated')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    check('Python',[evaluate(case) for case in cases])
    run = subprocess.run(['node',str(ROOT/'rules.mjs')],input=encode(cases),text=True,
                         capture_output=True,check=True)
    check('Node.js',json.loads(run.stdout))
