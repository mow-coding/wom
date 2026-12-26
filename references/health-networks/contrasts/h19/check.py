# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from itertools import product
from copy import deepcopy
from collections import Counter
import json,csv,subprocess as sp,io,sys
import rules
ROOT=Path(__file__).resolve().parent
def read(p):return (ROOT/p).read_text(encoding='utf-8-sig')
d=json.loads(read('estimates.json'))
tests=[]
def check(op,args,want):
    try:value=getattr(rules,op)(*args)
    except ValueError:value='invalid'
    assert value==want,(op,args,want,value)
    tests.append([op,args,want])
def main():
    names=['single','single_others','single_children','single_others','couple','couple_others','couple_children','couple_others']
    for m,s,c,o in product([False,True],repeat=4):
        group=names[4*s+2*c+o] if m==s else 'excluded'
        for a in range(0,102):
            for policy in ('methods36','sample38','both'):
                expect=group
                if a not in range(19,65):expect='excluded'
                if a==19 and m==s:expect={'methods36':'excluded','sample38':group,'both':'age_conflict'}[policy]
                check('classify',[a,m,s,c,o,policy],expect)
    for vector,answer in [([32,True,True,None,True],'couple_others'),([32,True,True,None,False],'unknown'),([32,None,True,True,False],'unknown'),([True,True,True,True,False],'invalid'),([52,0,True,True,True],'invalid'),([None,False,True,True,True],'excluded')]:
        check('classify',vector+['both'],answer)
    args=[16262,4304,2000,500,1245,1,33,d['n']]
    check('flow',args,[1500,1211,802,409])
    for i,n in [(1,1999),(3,800),(4,1244),(5,0),(6,34),(7,[223,535,44,40,321])]:
        bad=deepcopy(args);bad[i]=n;check('flow',bad,'invalid')
    for lo,hi,tag in [(0,0,'includes_zero'),(-1,0,'includes_zero'),(0,1,'includes_zero'),(1,2,'positive'),(-5,-2,'negative'),(1,-1,'invalid'),(None,0,'unknown')]:
        check('interval',[lo,hi],tag)
    want=[]
    # The signs below come from the printed bootstrap intervals, not the factors.
    flags=['+++','+0+','000','00+','-00']
    for i,group in enumerate(d['groups']):
        for j,key in enumerate(d['dimensions']):
            effect,se,low,high=d['boot_effect_se_lower_upper'][i][j]
            assert low<=effect<=high and 0<se
            expected_sign={'+':'positive','-':'negative','0':'includes_zero'}[flags[i][j]]
            want.append([group,key,d['a'][i][j]*d['b'][j],effect,expected_sign,True])
        want.append([group,'difference',[629,685,16,434,-265][i],True])
    check('paths',[d],want)
    perturbed=deepcopy(d)
    perturbed['boot_effect_se_lower_upper'][3][2][0]=338
    wrong=deepcopy(want);wrong[14][3]=338;wrong[14][-1]=False
    check('paths',[perturbed],wrong)
    diff=[-1460,-1978,-1710,-1948,-2108]
    check('compare',[d],[[a,b,c,'no_interaction_test'] for a,b,c in zip([-521,-1137,-959,-1304,-1472],[939,841,751,644,636],diff)])
    child=sp.run(['node','rules.mjs','--batch'],cwd=ROOT,text=True,input=json.dumps([r[:2] for r in tests]),capture_output=True,timeout=40,check=True)
    assert json.loads(child.stdout)==[r[2] for r in tests]
    print('H19 published, paired',len(tests),Counter(t[0] for t in tests))
if __name__=='__main__':main()
