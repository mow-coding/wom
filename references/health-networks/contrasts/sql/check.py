# SPDX-License-Identifier: Apache-2.0
"""Run all views without creating a database, importing records or contacting any service."""
import csv
import itertools
import json
import runpy
import sqlite3
from collections import defaultdict
from contextlib import closing
from pathlib import Path

HERE = Path(__file__).resolve().parent
R3 = HERE.parent
ROOT = R3.parent
if not __debug__:
    raise RuntimeError('Run without -O')


def rejected(db, sql, args):
    try:
        db.execute(sql,args)
    except sqlite3.IntegrityError:
        return
    raise AssertionError(args)


def trends(db):
    ref = runpy.run_path(str(R3 / 'trends/contrasts.py'))
    groups = defaultdict(list)
    with (R3/'trends/gaps.tsv').open(encoding='utf8',newline='') as f:
        for out,ind,sex,sheet,cells,*values in list(csv.reader(f,delimiter='\t'))[1:]:
            row = list(map(int,values))
            groups[out,ind,sex].append(row)
            groups[out,ind,'paired'].append(row)
            db.execute('INSERT INTO gaps VALUES(?,?,?,?,?,?,?)',(out,ind,sex,*row))
    results = db.execute('SELECT * FROM gap_contrasts').fetchall()
    assert len(results)==len(groups)==45
    for out,ind,sex,*x in results:
        v,margin,every = ref['compare'](groups[out,ind,sex])
        assert x == [*v,margin,int(every)]
    assert db.execute("""SELECT count(*),sum(margin>0),sum(margin=0),sum(every_pair)
                         FROM gap_contrasts WHERE sex!='paired'""").fetchone()==(30,24,2,19)
    for row in [(0,0,0,1),(900,900,900,900)]:
        rejected(db,'INSERT INTO gaps VALUES(?,?,?,?,?,?,?)',('test','test','F',*row))

    r = json.loads((R3/'trends/rest.json').read_text(encoding='utf8'))
    for out,(low,high,overall) in r['by_outcome_tenths'].items():
        db.execute('INSERT INTO averages VALUES(?,?,?,?,?,?)',(out,*low,*high,overall))
        _,*d = db.execute('SELECT * FROM strata WHERE outcome=?',(out,)).fetchone()
        assert d==ref['strata'](low,high,overall)
    assert dict(db.execute('SELECT outcome,high_vs_all FROM strata'))=={'happiness':0,'satisfaction':3}
    db.execute('INSERT INTO prevalence VALUES(1,?,?)',r['low_high_risk_tenths'])
    assert db.execute('SELECT * FROM risk_difference').fetchone()==(185,)
    # Six representative cells, then zero-weight probes for the full response space.
    records = []
    for rested,counts in zip((True,False),r['by_capacity']):
        for (a,b),count in zip([(3,3),(3,4),(4,4)],counts):
            records.append((rested,not rested,a,b,count))
    for x in itertools.product([True,False,None],[True,False,None],*[list(range(1,6))+[None]]*2):
        records.append((*x,0))
    db.executemany('INSERT INTO responses VALUES(?,?,?,?,?,?)',
                   [(i,*r) for i,r in enumerate(records)])
    actual = db.execute('SELECT * FROM classified').fetchall()
    assert len(actual)==330
    for i,weight,s,label in actual:
        assert [s,label]==ref['printed'](*records[i][:4])
    assert dict(db.execute('SELECT label,sum(weight) FROM classified WHERE weight>0 GROUP BY label'))=={
        'rested':355,'insufficient':690,'border':264,'risk':191}
    rejected(db,'INSERT INTO responses VALUES(?,?,?,?,?,?)',(999,1,0,6,3,1))


def primary(db):
    ref = runpy.run_path(str(R3/'primary/rules.py'))
    rows = json.loads((R3/'primary/sites.json').read_text(encoding='utf8'))
    db.executemany('INSERT INTO locations VALUES(?,?,?,?)',rows)
    for join in (False,True):
        got = {key:v for _,key,*v in db.execute('SELECT * FROM site_comparison WHERE merged=?',(join,))}
        assert got==ref['sites'](rows,join,15 if join else None)
        assert got['street']==[10,39,3.9,8,27,0,2.7]
        assert got['park'][-1]==(15/11 if join else None)
    rejected(db,'INSERT INTO locations VALUES(?,?,?,?)',rows[0])
    for i,(before,after) in enumerate([([3,18],[6,23]),([0,0],[2,1]),([5,5],[0,4])]):
        db.execute('INSERT INTO hours VALUES(?,?,?,?,?)',(i,*before,*after))
        x = ref['care'](before,after)
        assert db.execute('SELECT * FROM care WHERE id=?',(i,)).fetchone()==(
            i,*x['gap'],*x['change'],*x['growth'],*x['ratio'])
    assert db.execute('SELECT gap0,gap1,ratio0,ratio1 FROM care WHERE id=0').fetchone()==(15,17,6,23/6)
    rejected(db,'INSERT INTO hours VALUES(?,?,?,?,?)',(20,3,18,6,-1))

    adjust = runpy.run_path(str(ROOT/'rules/a/rules.py'))['adjustment']
    cases = db.execute('SELECT * FROM adjustment').fetchall()
    assert len(cases)==16 and sum(x[8] is not None for x in cases)==6
    for sex,key,*values in cases:
        hist = {'repeat-':'MWMD','repeat+':'MWMDM'}.get(key,key)
        group,ors,stars,status,paths = adjust(sex,hist)
        assert group==key and values[:4]==[round(n*1000) for n in ors]
        assert values[4:6]==[None if stars is None else ''.join(map(str,stars)),status]
        if paths is None:
            assert values[6:]==[None]*6
        else:
            a,b,c,flags,d,e = paths
            assert values[6:]==[round(a*1000),round(b*1000),round(c*1000),
                                 ''.join(str(int(v)) for v in flags),round(d*1000),round(e*1000)]
    assert dict(db.execute("""SELECT history,status FROM adjustment
                              WHERE sex='F' AND history IN ('MW','MWM','MD')"""))=={
        'MW':'marked_unmarked','MWM':'marked_marked','MD':'unmarked_unmarked'}


def retirement(db):
    compare = runpy.run_path(str(ROOT/'rules/c/rules.py'))['H26_comparison']
    contrasts = db.execute('SELECT * FROM retirement_contrasts').fetchall()
    assert len(contrasts)==13
    for m,g,b,ex,dep,h,direction in contrasts:
        expected = compare(m,g,b)
        assert [ex,dep,h]==[round(n*10000) for n in expected]
        assert direction==('worse' if expected[2]>0 else 'better' if expected[2]<0 else 'equal')
    assert ('main_FE','retired','nonretired',1457,4622,1525,'worse') in contrasts
    assert ('restricted_three','seeker','retired',-452,5867,83,'worse') in contrasts
    assert not any(m=='main_FE' and 'seeker' in (g,b) for m,g,b,*_ in contrasts)


def main():
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('PRAGMA temp_store=MEMORY')
        db.executescript((HERE/'contrasts.sql').read_text(encoding='utf8'))
        trends(db)
        primary(db)
        retirement(db)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
    print('SQLite',sqlite3.sqlite_version,
          'H28 30+15, H29 330 + strata, H15 26 sites x 2, H26 13, H27 3, H04 16 passed')


if __name__ == '__main__':
    main()
