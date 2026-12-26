# SPDX-License-Identifier: Apache-2.0
"""A single UTF-8 JSON Lines set for comparing existing ports. No grammar decisions."""
from pathlib import Path
from collections import Counter
import json,csv,math,subprocess,sys,runpy,io
BASE=Path(__file__).resolve().parent

def read(name):return (BASE/name).read_text(encoding='utf-8-sig')
def rows(name):return list(csv.DictReader(io.StringIO(read(name)),delimiter='\t'))
def encode(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False)
def tagged(v):
    if v in ('!invalid','invalid'):return {'state':'invalid'}
    if v is None:return {'state':'unresolved'}
    return {'state':'value','value':v}
def equal(a,b):
    if type(b) in (float,int):
        return type(a) in (int,float) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10)
    if isinstance(b,list):
        return isinstance(a,list) and len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(b,dict):
        return isinstance(a,dict) and a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    return type(a)==type(b) and a==b

def pyanswer(g,mod,name,inputs):
    if g in ('a','c'):return mod['evaluate'](name,inputs)
    try:return mod[name](*inputs)
    except ValueError as err:
        if g=='b' and str(err)=='invalid observation':return '!invalid'
        raise

def jsanswers(g,tasks):
    if g=='b':
        args=['node','--input-type=module','-e',"""
import {readFileSync} from 'node:fs';
import * as f from './rules.mjs';
const requests=JSON.parse(readFileSync(0,'utf8'));
console.log(JSON.stringify(requests.map(([name,args])=>{
  try {
    const v=f[name](...args);
    if (v===undefined) throw Error(name);
    return v;
  } catch(e){
    if(e instanceof RangeError && e.message==='invalid observation')return '!invalid';
    throw e;
  }
}),(k,v)=>{if(typeof v==='number'&&!Number.isFinite(v))throw Error('not finite');return v}));
"""]
    else:
        args=['node','rules.mjs']+(['--check'] if g=='d' else [])
    return json.loads(subprocess.check_output(args,cwd=BASE/g,input=encode(tasks).encode('utf8'),timeout=35))


def main():
    if not __debug__:raise SystemExit('Assertions must be enabled')
    rules=rows('coverage.tsv')
    works={r['id'] for r in rows('../works.tsv')}
    by_key={(r['group'],r['rule']):r for r in rules}
    data=[json.loads(s) for s in read('examples.jsonl').splitlines()]
    assert len(data)==len({x['case_id'] for x in data})==573
    assert len(rules)==len(by_key)==87 and len({r['study'] for r in rules})==31
    assert Counter((x['group'],x['rule']) for x in data)=={k:int(v['cases']) for k,v in by_key.items()}
    for g in 'abcd':
        group=[x for x in data if x['group']==g]
        mod=runpy.run_path(str(BASE/g/'rules.py'))
        out=jsanswers(g,[[x['rule'],x['args']] for x in group])
        for x,js in zip(group,out,strict=True):
            key=x['rule']
            ref=by_key[g,key]
            assert x['study']==ref['study'] and x['study'] in works
            assert x['source_level']==ref['source_for_rule']
            py=pyanswer(g,mod,key,x['args'])
            assert equal(tagged(py),x['expected']) and equal(tagged(js),x['expected']), x['case_id']
    assert not equal(True,1) and not equal(False,0) and not equal(None,False)
    print('87 paired rules, 573 shared cases in Python and JavaScript')

if __name__=='__main__':main()
