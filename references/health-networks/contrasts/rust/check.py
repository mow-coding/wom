# SPDX-License-Identifier: Apache-2.0
"""Compare hand-written Rust with local Python and SQLite. No package installation."""
import csv
import itertools
import json
import math
import os
from pathlib import Path
import runpy
import shutil
import sqlite3
import subprocess
from collections import Counter, defaultdict
from contextlib import closing
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
R3 = HERE.parent
ROOT = R3.parent
if not __debug__:
    raise RuntimeError('Run without -O')


def encode(x):
    if x is None:
        return '.'
    if isinstance(x, bool):
        return str(int(x))
    return str(x)


def cases(db):
    tests = []

    def add(study, args, output=None):
        line = ' '.join([study, *map(encode,args)])
        tests.append((line, ['invalid'] if output is None else output))

    trend = runpy.run_path(str(R3/'trends/contrasts.py'))
    primary = runpy.run_path(str(R3/'primary/rules.py'))
    groups = defaultdict(list)
    with (R3/'trends/gaps.tsv').open(encoding='utf8') as f:
        for out,ind,sex,sheet,cells,*values in list(csv.reader(f,delimiter='\t'))[1:]:
            row = list(map(int,values))
            groups[out,ind,sex].append(row)
            groups[out,ind,'paired'].append(row)
    margins = []
    for rows in groups.values():
        means,delta,all_larger = trend['compare'](rows)
        add('H28',sum(rows,[]),[*means,delta,all_larger])
        if len(rows)==1:
            margins.append((delta,all_larger))
    assert len(groups)==45 and sum(d>0 for d,_ in margins)==24 and sum(k for _,k in margins)==19
    add('H28',[0,0,0,1])
    add('H28',[900,900,900,900])
    add('H28',[0,0,0,None])

    rest = json.loads((R3/'trends/rest.json').read_text(encoding='utf8'))
    # Accumulate the first six Rust labels after execution, using the six published counts.
    weights = {}
    for rested,counts in zip((True,False),rest['by_capacity']):
        for (a,b),n in zip(((3,3),(3,4),(4,4)),counts):
            args = [rested,not rested,a,b]
            weights[len(tests)] = n
            add('H29',args,trend['printed'](*args))
    add('H29',sum(rest['by_capacity'],[]),[355,690,264,191,*rest['by_group_tenths']])
    add('H29',[333,19,0,690,264,191])
    add('H29',[333,19,None,690,264,191])
    flags = [True,False,None]
    responses = [1,2,3,4,5,None]
    for args in itertools.product(flags,flags,responses,responses):
        add('H29',args,trend['printed'](*args))
    shares = rest['low_high_risk_tenths']
    assert trend['risk_gap'](shares)==185
    add('H29',shares,[185])
    for low,high,mean in rest['by_outcome_tenths'].values():
        add('H29',[*low,*high,mean],trend['strata'](low,high,mean))
    add('H29',[True,False,0,3])
    add('H29',[1,5,4,20,None])

    sites = json.loads((R3/'primary/sites.json').read_text(encoding='utf8'))
    for rows,join,n in [(sites,False,None),(sites[::-1],True,15),(sites,True,None),
                        (sites,False,15),(sites,True,14),(sites+[sites[0]],False,None),
                        ([[1,'street',4,1],[2,'street',1,5]],False,None),
                        ([[1,'park',None,1]],False,None),([[1,'park',0,1]],False,None)]:
        ans = primary['sites'](rows,join,n)
        expected = (None if ans=='invalid' else
                    [v for place in sorted(ans) for v in [place,*ans[place]]])
        add('H15',[join,n,*sum(rows,[])],expected)

    for m,g,ref,a,b,c,direction in db.execute('SELECT * FROM retirement_contrasts'):
        add('H26',[m,g,ref],[a,b,c,direction])
    add('H26',['main_FE','retired','not_retired'],[1457,4622,1525,'worse'])
    add('H26',['main_FE','seeker','retired'])
    add('H26',['main_FE',None,'retired'])
    for a,b in [([3,18],[6,23]),([0,0],[2,1]),([2,0],[0,0]),([5,5],[4,7]),
                ([3,None],[5,4]),([2,3],[-1,2])]:
        answer = primary['care'](a,b)
        add('H27',[*a,*b],None if answer=='invalid' else
            [*answer['gap'],*answer['change'],*answer['growth'],*answer['ratio']])

    classify = runpy.run_path(str(ROOT/'rules/a/rules.py'))['marital']
    for sex in 'MF':
        for h in ['M','N','MW','MD','MWM','MDM','MWMD','MDMWM','MWMWMW','MDMDM']:
            group,_ = classify(sex,h)
            row = db.execute('SELECT * FROM adjustment WHERE sex=? AND history=?',(sex,group)).fetchone()
            add('H04',[sex,h],row[1:])
    for args in [('F','MDMWD'),('F','W'),('X','M'),('M',None)]:
        add('H04',args)
    return tests,weights


def matches(observed, expected):
    if type(expected) is float:
        return math.isclose(float(observed),expected,rel_tol=1e-12,abs_tol=1e-12)
    return observed==encode(expected)


def run():
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('PRAGMA temp_store=MEMORY')
        db.executescript((R3/'sql/contrasts.sql').read_text(encoding='utf8'))
        tests,weights = cases(db)
    with TemporaryDirectory(dir=HERE) as name:
        wd = Path(name)
        env = {**os.environ,'TMP':name,'TEMP':name,'TMPDIR':name,
               'RUSTUP_AUTO_INSTALL':'0','PYTHONDONTWRITEBYTECODE':'1'}

        def command(args,data=None):
            proc = subprocess.run(args,cwd=wd,env=env,input=data,capture_output=True,
                                  encoding='utf8',errors='replace',timeout=60)
            if proc.returncode:
                raise RuntimeError(proc.stderr.replace(str(ROOT),'<root>').replace(str(Path.home()),'<home>')[-950:])
            return proc.stdout.strip()

        compiler = ['rustc']
        if shutil.which('rustup'):
            assert any(t.startswith('stable-') for t in command(['rustup','toolchain','list']).splitlines())
            compiler.append('+stable')
        print(command(compiler+['--version']))
        exe = wd/('contrasts.exe' if os.name=='nt' else 'contrasts')
        command(compiler+['--edition=2021','-D','warnings','-C','overflow-checks=yes',
                          str(HERE/'contrasts.rs'),'-o',str(exe)])
        output = command([str(exe)],''.join(line+'\n' for line,_ in tests)).splitlines()
        assert len(output)==len(tests)
        counts = Counter()
        for i,((line,expected),actual) in enumerate(zip(tests,output)):
            cells = actual.split()
            assert len(cells)==len(expected) and all(matches(x,y) for x,y in zip(cells,expected)),(
                line,actual,expected)
            if i in weights:
                counts[cells[1]]+=weights[i]
        assert counts=={'rested':355,'insufficient':690,'border':264,'risk':191}
        print('Rust vs Python/SQLite',len(tests),sorted(Counter(s[:3] for s,_ in tests).items()))
    assert not wd.exists()
    print('Temporary output removed')


if __name__=='__main__':
    run()
