# SPDX-License-Identifier: Apache-2.0
"""Offline regression and equivalence on the shared JSON domain."""
import csv
import json
import subprocess
from itertools import product
from pathlib import Path
from rules import classify, compare

here = Path(__file__).resolve().parent
cases = []
answers = []
def test(name, args, answer):
    try:
        got = dict(classify=classify, compare=compare)[name](*args)
    except ValueError:
        got = 'invalid'
    assert answer == got, (args, got, answer)
    cases.append([name, args])
    answers.append(answer)

for code, group in enumerate(['alone','close','close','organized','organized',None], 1):
    for obs in product([True,False,None],repeat=3):
        low, high = obs.count(True), 3-obs.count(False)
        choices = ['01' if x is None else '1' if x else '0' for x in obs]
        expected = [''.join(w) for w in product(*choices)]
        assert len(expected) == 2**obs.count(None)
        test('classify',[code,list(obs)],dict(group=group,possible=expected,
             lower=low,upper=high,overlap=[low>=2,high>=2]))
a,b = [classify(3, d) for d in ([False,True,False],[True,True,True])]
assert a['group']==b['group'] and a['overlap']!=b['overlap']
assert classify(1,[None]*3)['upper']==3  # no identifying restriction from the proxy
assert classify(6,[False]*3)['possible']==['000']
# Synthetic contrasts exercise directions and rounding residuals.
test('compare',[[10,-7,-2]],dict(direction=[1,-1,-1],residual=1))
test('compare',[[-9,3,6]],dict(direction=[-1,1,1],residual=0))
test('compare',[[0,0,0]],dict(direction=[0]*3,residual=0))
for code in (0,7,None,True,'1',1.25): test('classify',[code,[None]*3],'invalid')
for row in (None,'abc',{},[0,1,1],[True,False],[None]*4,[True,'no',None]):
    test('classify',[2,row],'invalid')
for row in (None,'abc',{},[0,1],[True,0,0],[0,None,0],[10001,1,0],[1.25,1,0]):
    test('compare',[row],'invalid')
js = """
import * as rules from './rules.mjs';
import {readFileSync} from 'node:fs';
console.log(JSON.stringify(JSON.parse(readFileSync(0,'utf8')).map(([fn,args]) => {
  try { return rules[fn](...args); } catch (e) { return 'invalid'; }
})));
"""
run = subprocess.run(['node','--input-type=module','-e',js],input=json.dumps(cases),
                     cwd=here,capture_output=True,text=True,check=True,timeout=15)
assert json.loads(run.stdout) == answers
print('H33 Python and JavaScript', len(cases), 'cases each')
