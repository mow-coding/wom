# SPDX-License-Identifier: Apache-2.0
"""Offline by default. Optionally pass both locally available agency workbooks."""
import argparse, csv, io, itertools, json, subprocess
from pathlib import Path
from collections import Counter
import contrasts as rules

D=Path(__file__).resolve().parent
def read(name):
    return (D/name).read_text(encoding='utf8')


def main():
    if not __debug__:raise SystemExit('Assertions must be enabled.')
    p=argparse.ArgumentParser()
    p.add_argument('--xlsx',nargs=2,metavar=('H28','H29'))
    args=p.parse_args()
    cases=[]
    def test(op,args,expected):
        actual=getattr(rules,op)(*args)
        assert actual==expected,(op,args,actual,expected)
        cases.append([op,args,expected])
        return actual

    table=list(csv.DictReader(io.StringIO(read('gaps.tsv')),delimiter='\t'))
    rest=json.loads(read('rest.json'))
    if args.xlsx:
        import openpyxl
        import workbooks
        for name,op,expected in zip(args.xlsx,[workbooks.derive,workbooks.h29],[read('gaps.tsv'),rest]):
            f=openpyxl.load_workbook(name,read_only=True,data_only=True,keep_links=False)
            try: assert op(f)==expected
            finally: f.close()
        print('Agency spreadsheets agree with both inputs.')

    # Annual between-category differences followed by within-category year changes.
    rows={(x['outcome'],x['indicator'],x['sex']):list(map(int,list(x.values())[-4:])) for x in table}
    assert len(table)==len(rows)==30
    def compare(*seq):
        z=[(a+b)/2 for a,b in zip(seq[0],seq[-1])]
        margins=[abs(a)-abs(b) for a,b in itertools.product(z[:2],z[2:])]
        return test('compare',[list(seq)],[z,sum(margins)/4,all(x>0 for x in margins)])
    checks={
        'satisfaction':(5,6,0), 'happiness':(5,5,0), 'worry':(0,3,1),
        'depression':(4,5,1), 'meaning':(5,5,0)}
    for outcome,want in checks.items():
        totals=[0,0,0]
        combined=[]
        for axis in ['activity','contact','support']:
            strata=[rows[outcome,axis,s] for s in ['M','F']]
            for r in strata:
                _,m,strict=compare(r)
                totals=[totals[0]+strict,totals[1]+(m>0),totals[2]+(m==0)]
            combined.append(compare(*strata))
        assert tuple(totals)==want
        if outcome=='satisfaction':
            assert [r[0] for r in combined]==[[22,23.5,3,4.5],[97,56.5,42,1.5],[81.5,45,38,1.5]]
            assert all(r[2] for r in combined)
            assert rows[outcome,'support','M']==[90,40,55,5]
            assert sorted([n for k,v in rows.items() if k[0]==outcome for n in v[:2]])[::11]==[9,127]
    # A temporal shift can dominate. Equal and opposite strata can cancel.
    test('compare',[[[5,5,10,10]]],[[5,5,10,10],-5,False])
    test('compare',[[[5,5,0,0],[-5,-5,0,0]]],[[0,0,0,0],0,False])
    for malformed in [None,[],[[1,2,3]],[[1,2,3,3]],[[0,0,None,None]],[[0,0,True,True]],
                      [[1,1,1000,1000]],[[0,0,0,0]]*3]:
        test('compare',[malformed],None)

    # Reconstruct the four labels from printed numbers, including the exact midpoint.
    for enough,barrier in itertools.product([False,True,None],repeat=2):
        for x,y in itertools.product([1,2,3,4,5,None],repeat=2):
            k=None if None in (x,y) else sum(v in {1,2,3} for v in (x,y))
            label='rested' if enough is True else None
            if enough is False and barrier is True and k is not None:label=['risk','border','insufficient'][k]
            test('printed',[enough,barrier,x,y],[k,label])
    for v in [0,6,2.5,True,'3']:
        test('printed',[False,True,v,1],None)
    test('printed',[1,True,3,3],None)
    assert rest['by_capacity']==[[333,19,3],[690,264,191]]
    labels=Counter()
    for i,row in enumerate(rest['by_capacity']):
        # Synthetic representatives. No implied distribution of raw answers within a cell.
        for weight,(x,y) in zip(row,[(3,3),(3,4),(4,4)]):
            _,label=rules.printed(i==0,i==1,x,y)
            labels[label]+=weight
    assert rest["low_high_risk_tenths"]==[231,46]
    assert rest["by_outcome_tenths"]["happiness"][2]==62 and rest["by_outcome_tenths"]["satisfaction"][2]==60
    totals=[labels[k] for k in ['rested','insufficient','border','risk']]
    assert totals==[355,690,264,191] and sum(totals)==1500
    assert [round(1000*v/1500) for v in totals]==rest['by_group_tenths']==[237,460,176,127]
    test('risk_gap',[rest['low_high_risk_tenths']],185)
    test('strata',rest['by_outcome_tenths']['happiness'],[-5,0,5,23,23])
    test('strata',rest['by_outcome_tenths']['satisfaction'],[-5,3,8,25,28])
    test('strata',[[70,60],[68,50],65],[5,-15,-20,-2,-10])
    for bad in [[1,None],[-1,1],[1,2,3],[True,1],[1001,1]]:
        test('risk_gap',[bad],None)
        test('strata',[bad,[20,30],50],None)
    # Five shares at one decimal place can account for at most 0.25 percentage points of rounding.
    assert sum([204,212,218,186,129])==949 and 1000-949>5/2
    js="""import * as C from './contrasts.mjs'
    import fs from 'node:fs'
    const rows = JSON.parse(fs.readFileSync(0,'utf8'))
    console.log(JSON.stringify(rows.map(([op,args])=>C[op](...args))))"""
    proc=subprocess.run(['node','--input-type=module','-e',js],input=json.dumps([x[:2] for x in cases]).encode(),capture_output=True,check=True,cwd=D)
    assert json.loads(proc.stdout)==[x[2] for x in cases]
    print('H28/H29',len(cases),'per language',dict(Counter(x[0] for x in cases)))

if __name__=='__main__':main()
