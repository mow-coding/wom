# SPDX-License-Identifier: Apache-2.0
"""Offline checks. No personal data, network access or runtime installation required."""
from pathlib import Path
from collections import Counter
import argparse, csv, hashlib, json, subprocess, sys

ROOT=Path(__file__).resolve().parent

def rows(name):
    with (ROOT/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def index():
    studies=rows('works.tsv')
    assert [r['id'] for r in studies]==[f'H{i:02d}' for i in range(1,35)]
    assert Counter(r['evidence'] for r in studies)=={'text':32,'abstract':1,'bibliographic':1}
    assert all(r['authors'] and r['title'] and r['source'].startswith('https://') for r in studies)
    assert all(r['rule']==('' if r['id']=='H32' else r['id'].lower()) for r in studies)
    assert studies[16]['evidence']=='abstract' and studies[31]['evidence']=='bibliographic'
    refs=rows('citation-map.tsv')
    keys={r['ref_id']:r for r in refs}
    assert len(refs)==len(keys)==1545
    assert len({r['work_key'] for r in refs})==1543
    assert all(r['work_key'] in keys and r['work_key'][:3]==r['ref_id'][:3] for r in refs)
    assert sum(int(r['use_count']) for r in refs)==1836
    assert sum(int(r['unique_memo_count']) for r in refs)==1835
    assert sum(int(r['use_count'])==0 for r in refs)==137
    assert [r['ref_id'] for r in refs if r['work_key']!=r['ref_id']]==['H30-066','H30-104']
    assert keys['H31-027']['candidate_pages']=='27' and keys['H31-027']['link_state']=='candidate'
    assert all(int(r['use_count'])==0 for r in refs if r['link_state']=='candidate')
    assert sum(r['link_state']=='candidate' for r in refs)==9
    counts=rows('citation-counts.tsv')
    assert {r['id'] for r in counts}=={r['ref_id'][:3] for r in refs} <= {r['id'] for r in studies}
    for summary in counts:
        paper=[r for r in refs if r['ref_id'][:3]==summary['id']]
        unique=[r for r in paper if r['ref_id']==r['work_key']]
        assert len(paper)==int(summary['rows']) and len(unique)==int(summary['keys'])
        assert int(summary['counted_memos'])==sum(int(r['unique_memo_count']) for r in unique)
        assert int(summary['keys_without_memo'])==sum(int(r['use_count'])==0 for r in unique)
        assert int(summary['keys_with_memo'])==sum(int(r['use_count'])>0 for r in unique)
        assert int(summary['provisional_links'])==sum(r['link_state']=='candidate' for r in unique)
    print('34 sources, 33 projections, 1,545 reference positions, 1,543 within-study keys')

def archive():
    p=ROOT/'portable'
    report=json.loads((p/'run.json').read_bytes())
    digest=hashlib.sha256()
    for name in sorted(['examples.txt','generate.py','spec.py','check.py','live.cjs','rules.mjs',
                        'rules.rs','rules.sql','rules.R','Study.cs','Study.java','rules.jl']):
        digest.update((p/name).read_bytes())
    assert report['inputs_sha256']==digest.hexdigest()
    assert all(run['exit']==0 and 'inputs '+digest.hexdigest() in run['output'] for run in report['observed'])
    assert report['studies']==33 and report['cases']==1171
    assert {s.split()[0] for run in report['observed'] for s in run['output']
            if s.endswith(' 1171 ok')}=={'python','node','sqlite','julia','R','rust','csharp','java'}
    print('Saved runs checked for eight languages. Default live execution uses Python, Node and SQLite.')

def main():
    if not __debug__:raise SystemExit('Do not use -O')
    ap=argparse.ArgumentParser()
    ap.add_argument('--rust',action='store_true',help='include live rustc checks for the compatible subset')
    opts=ap.parse_args()
    index()
    archive()
    programs=['rules/check.py','portable/check.py','portable/regression.py','proofs/check.py','ports/check.py']
    programs+=['contrasts/'+item+'/check.py' for item in
               ('h19','h21','h31','h33','h34','primary','measurement','models','trends','limits','sql','rstats','julia')]
    if opts.rust:programs+=['contrasts/rust/check.py','ports/compare_rust.py']
    for name in programs:
        print('Checking',name,flush=True)
        subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/name)],cwd=ROOT,check=True,timeout=180)
    print('Passed',len(programs),'programs plus the bibliography and stored run checks.')

if __name__=='__main__':
    main()
