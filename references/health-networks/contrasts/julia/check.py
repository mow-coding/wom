# SPDX-License-Identifier: Apache-2.0
"""Prepare two JSON tables for base Julia. Check Julia results against saved R output."""
from pathlib import Path
from argparse import ArgumentParser
from math import isclose
import json,subprocess,os

D=Path(__file__).resolve().parent
B=D.parent
if not __debug__:raise SystemExit('Assertions required')
p=ArgumentParser()
p.add_argument('--live',type=Path,help='Julia executable')
p.add_argument('--write',action='store_true')
args=p.parse_args()
if args.write and not args.live:p.error('--write requires --live')
def load(path):return json.loads((B/path).read_text(encoding='utf8'))
def inputs():
    for i,place,n,k in load('primary/sites.json'):
        yield 'site',i,place,'NA' if n is None else n,k
    r=load('trends/rest.json')
    for i,row in enumerate(r['by_capacity']):yield 'capacity',i,*row
    yield 'risk',*r['low_high_risk_tenths']
    for key,(lo,hi,m) in r['by_outcome_tenths'].items():yield 'strata',key,*lo,*hi,m
def rows(lines):
    assert lines[0]=='key\tvalues'
    data={}
    for line in lines[1:]:
        key,values=line.split('\t')
        assert key not in data,key
        data[key]=values.split('|')
    return data
def same(x,y):
    try:return isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-10)
    except ValueError:return x==y
file=D/'results.tsv'
if args.live:
    feed=''.join('\t'.join(map(str,row))+'\n' for row in inputs())
    env=dict(os.environ,JULIA_LOAD_PATH='@stdlib',JULIA_PKG_OFFLINE='true',OPENBLAS_NUM_THREADS='1')
    r=subprocess.run([str(args.live.resolve()),'--startup-file=no','--history-file=no','--threads=1',
                      str(D/'contrasts.jl')],cwd=D,input=feed.encode(),env=env,capture_output=True,timeout=140)
    print(r.stderr.decode('utf8','replace')[:1300])
    r.check_returncode()
    lines=r.stdout.decode('utf8').splitlines()
else:lines=file.read_text(encoding='utf8').splitlines()
actual=rows(lines)
ref=rows((B/'rstats/results.tsv').read_text(encoding='utf8').splitlines())
ids={'H28','H29','H15','H26','H27','H04'}
expected={k:v for k,v in ref.items() if k.split('/')[0] in ids}
assert set(actual)==set(expected),(set(expected)-set(actual),set(actual)-set(expected))
for k,v in actual.items():
    w=expected[k]
    assert len(v)==len(w) and all(same(x,y) for x,y in zip(v,w)),(k,v,w)
assert len(actual)==84
if args.write:file.write_bytes(('\n'.join(lines)+'\n').encode())
assert lines==file.read_text(encoding='utf8').splitlines()
print('live Julia' if args.live else 'archived Julia',len(actual),'rows',sum(map(len,actual.values())),'values agree with R')
