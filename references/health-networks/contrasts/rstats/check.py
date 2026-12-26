# SPDX-License-Identifier: Apache-2.0
"""Check saved R outputs or invoke webR on the current data in memory."""
from pathlib import Path
from collections import defaultdict
import csv, io, json, runpy, argparse, math, subprocess, sys

sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
B=D.parent
ROOT=B.parent
def load(name):return json.loads((B/name).read_text(encoding='utf8'))
def table(name):
    with (B/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def code(path):return runpy.run_path(str(ROOT/path))
if not __debug__:raise RuntimeError('Run without -O')
args=argparse.ArgumentParser()
args.add_argument('--live',type=Path,help='existing project containing node_modules/webr')
args.add_argument('--write',action='store_true',help='save validated live output')
opts=args.parse_args()
if opts.write and not opts.live:args.error('--write requires --live')
buf=io.StringIO()
writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
writer.writerow(['group','key']+['v'+str(i+1) for i in range(12)])
def feed(group,k,v):
    assert len(v)<=12
    writer.writerow([group,k]+['NA' if x is None else int(x) if type(x) is bool else x or (0 if x==0 else '_') for x in v]+['NA']*(12-len(v)))

expected={}
def want(k,*v):
    assert k not in expected
    expected[k]=v

# Existing independent calculations serve as the comparison, not as R results.
trend=code('contrasts/trends/contrasts.py')
primary=code('contrasts/primary/rules.py')
p1=code('contrasts/models/rules.py')
pairs=defaultdict(list)
for r in table('trends/gaps.tsv'):
    k='/'.join([r['outcome'],r['indicator']])
    x=list(map(int,list(r.values())[-4:]))
    feed('gaps',k+'/'+r['sex'],x)
    pairs[k].append(x)
    want('H28/'+k+'/'+r['sex'],*trend['compare']([x])[1:])
for k,v in pairs.items():want('H28/'+k+'/equal',*trend['compare'](v)[1:])
rest=load('trends/rest.json')
for i,v in enumerate(rest['by_capacity']):feed('capacity',i,v)
feed('risk','low_high',rest['low_high_risk_tenths'])
want('H29/gap',185)
want('H29/groups',355,690,264,191,*rest['by_group_tenths'])
for k,(l,h,avg) in rest['by_outcome_tenths'].items():
    feed('strata',k,l+h+[avg])
    want('H29/'+k,*trend['strata'](l,h,avg))
sites=load('primary/sites.json')
for i,k,n,t in sites:feed('sites',i,[k,n,t])
for label,joined,total in [('raw',False,None),('combined',True,15)]:
    for k,v in primary['sites'](sites,joined,total).items():want('H15/'+label+'/'+k,*v)
c=code('rules/c/rules.py')['H26_comparison']
for k,m,g,r in [('main','main_FE','retired','not_retired'),('retired','restricted_three','retired','worker'),('seeker','restricted_three','seeker','worker')]:
    feed('health',k,c(m,g,r))
want('H26/main',.1457,.4622,.1525,'exercise_up','depression_up','health_worse')
want('H26/restricted',.3513,.9380,.5867)
# H27 p.213, also in primary/check.py. Father, mother. Weekly hours.
feed('care',1999,[3,18])
feed('care',2014,[6,23])
for k,v in primary['care']([3,18],[6,23]).items():want('H27/'+k,*v)
a=code('rules/a/rules.py')['adjustment']
for sex in 'MF':
    for history in ('M','N','MDM','MWM','MD','MW','MWMD','MWMDM'):
        label,values,stars,status,paths=a(sex,history)
        key=sex+'/'+label
        feed('marital',key,values+(stars or [None]*4))
        want('H04/'+key,*values,status)
        if paths:
            feed('paths',key,paths[:3]+paths[3])
            want('H04/paths/'+key,*paths[:3],*paths[3],paths[2]-sum(paths[:2]))

v=load('models/results.json')['inputs']
o=p1['contrasts'](v)
for i,row in enumerate(v['H01']):feed('H01',i,row)
want('H01/marks',*o['H01'][:4],o['H01'][5]['1a'],o['H01'][5]['1b'])
for i,row in enumerate(v['H03']['groups']):
    feed('H03',i,row)
    want('H03/'+str(i),*o['H03'][i])
feed('family',0,v['H03']['family'])
want('H03/family',o['H03'][2])
for i,row in enumerate(v['H07']['means']):
    feed('H07',i,row)
    want('H07/'+str(i),*o['H07'][i])
feed('lost',0,v['H07']['lost'])
want('H07/lost',*o['H07'][2])
feed('H10',0,v['H10'])
want('H10/dimensions',*o['H10'][:3],*o['H10'][4])
for k,r in v['H13'].items():feed('H13',k,r)
for k,r in o['H13_pairs'].items():want('H13/'+k,*r)
for k,r in v['H16'].items():
    feed('H16',k,r)
    want('H16/'+k,*o['H16'][k])
for k,rows in v['H22']['data'].items():
    feed('H22',k,sum(rows,[])+[v['H22']['printed'].get(k)])
    x,y,z=o['H22'][2][k]
    want('H22/'+k,*x,*y,z)
want('H22/verdict',*o['H22'][:2])
feed('age',0,[v['H24']['predicted'],v['H24']['observed']])
want('H24/age',*o['H24'][:2])
for k,rows in v['H24']['facets'].items():
    feed('H24',k,sum(rows,[]))
    want('H24/'+k,*o['H24'][2][k] or ['none'])
for i,(x,y) in enumerate(v['H30']):
    feed('H30',i,x+y)
    want('H30/'+str(i),*o['H30'][i])

for r in table('models/ratios.tsv'):
    feed('ratio','/'.join(r[k] for k in ('study','table','row','column')),[r[k] for k in ('printed','abs_ratio','low','high')])
for k,vals in load('models/results.json')['paired_marked_mismatch_alternative_robust'].items():want(k,*vals)

file=D/'results.tsv'
if opts.live:
    proc=subprocess.run(['node','--require','./portable/win-path.cjs',str(D/'live.cjs'),str(opts.live.resolve())],
        cwd=ROOT,input=buf.getvalue().encode(),capture_output=True,timeout=140)
    print(proc.stderr.decode('utf8','replace')[:1200])
    proc.check_returncode()
    data=proc.stdout.decode('utf-8-sig').splitlines()
else:data=file.read_text(encoding='utf8').splitlines()
assert data[0]=='key\tvalues'
rows=[row.split('\t') for row in data[1:]]
assert len(rows)==len(expected)==len(dict(rows))
cells=0
for k,r in rows:
    ref=expected[k]
    vals=r.split('|')
    assert len(ref)==len(vals),(k,vals,ref)
    for x,y in zip(ref,vals):
        if x is None:assert y=='NA',(k,x,y)
        elif type(x) is str:assert (x or '_')==y,(k,x,y)
        else:assert math.isclose(x,float(y),rel_tol=1e-10,abs_tol=1e-10),(k,x,y)
        cells+=1
if opts.write:file.write_bytes(('\n'.join(data)+'\n').encode())
assert data==file.read_text(encoding='utf8').splitlines()
print('live webR' if opts.live else 'archived R output',len(rows),'rows',cells,'cells agree')
