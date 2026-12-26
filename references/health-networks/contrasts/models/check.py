# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import csv,json,subprocess,runpy,sys
import rules
D=Path(__file__).resolve().parent
ROOT=D.parents[1]
if not __debug__: raise SystemExit('Assertions required')
def rows(file):
    with file.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
t=json.loads((D/'results.json').read_text(encoding='utf8'))['inputs']
out=rules.contrasts(t)
assert out['H01']==[False,True,True,True,None,{'1a':True,'1b':False}]
assert out['H03']==[[True,-.06,True,True],[True,-.13,True,True],8]
assert out['H07']==[[-.03,-.08,True],[-.05,.02,False],[3193,17.1,15.3,None]]
assert out['H10']==[13,True,True,None,['PRQ','NRQ','shared_activities']]
assert out['H13_pairs']['out/within/B']==['','**',None]
assert len(out['H13'])==24 and sum(bool(x[2]) for x in out['H13'].values())==8
assert out['H13']['F/out/within/B']==['B',.106,'**','above',None]
assert out['H13']['M/out/within/B']==['B',.002,'','above',None]
assert len(out['H16'])==6 and all(x==[True,k.startswith('mental_'),'2weeks' if k.startswith('health_') else '12months'] for k,x in out['H16'].items())
assert out['H22'][:2]==[3,3] and len(out['H22'][2])==8
assert out['H22'][2]['no/grandchild_no_child']==[[False,False],[True,False],True]
assert out['H22'][2]['yes/child'][2] is None
assert out['H24'][:2]==[True,None] and len(out['H24'][2])==6
assert out['H30']==[[True,True,False,-.15,None],[True,True,False,-.29,None]]
a,b=t['H30'][0]
cases=[('contrasts',[t],out),('h13',[[0,'*'],'IRR'],None),('h13',[[.8,''],'IRR'],['IRR',.8,'','below',None]),
       ('h13',[[.8,''],'B'],['B',.8,'','above',None]),('h22',[[[1,'']]*4,False],None),
       ('h22',[[[-1,'+'],[1,'*']]+[[0,'']]*3,False],[False,True]),
       ('h30',[a,b[:3]+['other',*b[4:]]],None),('h30',[a,b[:-1]+[1]],None),('h30',[a,t['H30'][1][1]],None),
       ('markers',[1,2,3,0],None)]
report={}
pairs=rows(D/'ratios.tsv')
for r in pairs:
    p=int(r['printed'])
    z=[float(r[k]) for k in ('abs_ratio','low','high')]+[p]
    m=rules.markers(*z)
    cases.append(('markers',z,m))
    key=r['study']+'/'+r['table']
    report[key]=[a+b for a,b in zip(report.get(key,[0]*5),[1,p>0,p!=m[0],p!=m[1],not m[2]])]
expected={'H02/2':[57,22,3],'H02/3':[70,26,1],'H02/4':[118,25,2],
          'H05/2':[33,18,9,0],'H05/3':[66,31,22,1],'H05/4':[33,16,13,1]}
assert report.keys()==expected.keys()
for k,v in expected.items():assert report[k][:len(v)]==v and report[k][4]==v[2],(k,report[k])
other=json.loads(subprocess.run(['node',str(D/'rules.mjs')],input=json.dumps([[k,v] for k,v,_ in cases]),
                  check=True,text=True,capture_output=True).stdout)
assert len(other)==len(cases)
for (method,args,want),got in zip(cases,other):
    assert getattr(rules,method)(*args)==want==got,(method,got,want)
file=D/'results.json'
results={'inputs':t,'outputs':out,'paired_marked_mismatch_alternative_robust':report}
assert json.loads(file.read_text())==results
print('Two-sided normal approximation vs printed markers: 239/245 agree for H02, 88/132 for H05.')
print('9 contrasts, 377 paired cells, 9 boundary cases, Python = JavaScript',report)
