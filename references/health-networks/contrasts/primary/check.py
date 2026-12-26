# SPDX-License-Identifier: Apache-2.0
"""Run Python and Node against hand-derived contrasts. PDF path is optional, local only."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
A = HERE.parents[1] / 'rules' / 'a'
if not __debug__:
    raise RuntimeError('Run without -O')

def node(folder, requests):
    return json.loads(subprocess.run(
        ['node', str(folder / 'rules.mjs')], input=json.dumps(requests),
        text=True, capture_output=True, timeout=15, check=True).stdout)

TABLE = runpy.run_path(str(HERE/'h15_table.py'))
TableError = TABLE['TableError']


def source_rows(pdf):
    """Retain the three-column helper for earlier review scripts."""
    return [(i,n,k) for i,_,n,k in TABLE['read_pdf'](Path(pdf))]


def layout_checks():
    # Invented two-site table in units of column spacing. No PDF dependency.
    head = [(-8,0,'location'),(-6,0,'Participants'),(10,0,'Gathering/interview'),
            (10,-.5,'location'),(6,0,'SUM'),*[(i,0,t) for i,t in enumerate('ABCDEF')]]
    left = [(-8,.5,'9'),(0,.51,'1'),(6,.5,'1'),(9.5,.5,'Public'),(10.5,.5,'park')]
    right = [(-8,-2,'3'),(-6,-2,'4'),(0,-2,'1'),(5,-2,'1'),(6,-2,'2'),
             (9.6,-2,'Neighborhood'),(11,-2,'street')]
    expected = [[3,'street',4,2],[9,'park',None,1]]
    for a,b in ((1,0),(0,-.25),(0,.5),(-2,0)):
        # Rotate and rescale both pages, translate and reverse the word order.
        pages = [[(17+a*x-b*y,41+b*x+a*y,t) for x,y,t in reversed(p)]
                 for p in (head+left,right)]
        TABLE['compare'](TABLE['extract'](pages),expected)
    bad = [
        ([],right,'no word coordinates'),
        (head[:-1]+left,right,"header 'F'"),
        (head+left,right[1:],'0 site rows'),
        (head+left,right+[right[1]],'count needs one'),
        (head+left,right[:3]+right[4:],'disagrees with SUM'),
        (head+left,right[:4]+right[5:],'SUM needs one'),
        (head+left,right[:-1],'gathering-place label'),
        (head+left+[left[0]],right,'duplicate=[9]'),
        (head+left+[(-6,.5,'1')],right,'participants PDF=1, sites.json=None'),
        (head+left,right[:1]+right[2:],'participants PDF=None, sites.json=4'),
        (head+left,right[:1]+[(-6,-2,'0')]+right[2:],'outside 1–50'),
    ]
    for first,second,diagnostic in bad:
        try:
            TABLE['compare'](TABLE['extract']([first,second]),expected)
        except TableError as error:
            assert diagnostic in str(error), (diagnostic,error)
        else:
            raise AssertionError(f'H15 failed to detect {diagnostic}')
    print(f'H15 T2: four synthetic layouts matched, {len(bad)} corrupted layouts rejected.')


def sensitivity(rows):
    # Table 1 identifies the remainder only if it covers the same sites as Table 2.
    park = [n for _,place,n,_ in rows if place=='park']
    assert park.count(None)==1 and sum(n for n in park if n is not None)==14
    imputed = 15 - sum(n for n in park if n is not None)
    assert imputed==1
    for category,expected in [(('street',),(112,27)),(('park',),(32,15)),(('high','center'),(19,8))]:
        pairs = [(imputed if n is None else n,k) for _,area,n,k in rows if area in category]
        assert (sum(n*k for n,k in pairs),sum(n for n,k in pairs))==expected
    high = [(i,n,k) for i,area,n,k in rows if area=='high' and i not in (20,21)]
    assert high==[(19,1,2),(23,1,3)]
    assert sum(k for _,_,k in high)/len(high)==2.5 and sum(n for _,n,_ in high)/len(high)==1
    # Figure 4 prints pairs in this order. Recalculate Table 2 and compare at the
    # precision shown in each matching pair. The discrepancy is not auto-corrected.
    figure = {'street':(3.9,2.7),'park':(2.2,1.6),'high':(2.09,1.4)}
    grouped = runpy.run_path(str(HERE/'rules.py'))['sites'](rows,True,15)
    values = {g:(round(v[2],2),round(v[-1],1)) for g,v in grouped.items()}
    assert values=={'street':figure['street'],'park':figure['high'],'high':figure['park']}
    for measure in (0,1):
        for by_area in (values,figure):
            assert by_area['street'][measure]>max(by_area[g][measure] for g in ('park','high'))

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--pdf', type=Path)
    args = p.parse_args()
    a = runpy.run_path(str(A / 'rules.py'))['evaluate']
    histories = ['M','N','MDM','MWM','MD','MW','MWMD','MWMDM']
    calls = [['H04.adjustment',[sex,h]] for sex in 'MF' for h in histories]
    calls += [['H04.adjustment',[s,h]] for s,h in
              [('F','MDMWD'), ('F','MDMWM'), ('Q','MW'), ('F','W'), ('M',None)]]
    out = [a(k,x) for k,x in calls]
    assert out == node(A, calls)
    for (_,x), (key,ors,stars,status,paths) in zip(calls[:16],out):
        assert [key,ors[3]] == a('H04.marital',x)
        assert (paths is not None) == (x[1] in ('MW','MWMD') or
                                      x[0]=='F' and x[1] in ('MWM','MWMDM'))
    assert out[0][2:]==[None,'reference',None]
    assert out[3][1:4]==[[.893,.905,.904,.914],[0]*4,'unmarked_unmarked']
    assert out[5][1:4]==[[1.279,1.184,1.203,1.134],[2,0,1,0],'marked_unmarked']
    assert out[6][4][:3]==[.166,.538,.703]  # published rounding
    assert out[11][1:]==[[1.493,1.489,1.504,1.504],[2]*4,'marked_marked',
                         [.408,.019,.427,[True,False,True],.005,.047]]
    assert out[12][1][0]>1>out[12][1][-1] and out[12][3]=='unmarked_unmarked'
    assert out[13][1:4]==[[1.273,1.110,1.224,1.103],[3,0,3,0],'marked_unmarked']
    assert out[14][1:4]==[[1.261,1.094,1.129,1.017],[2,0,0,0],'marked_unmarked']
    assert out[15][1:]==[[1.479,1.504,1.384,1.411],[3,3,2,2],'marked_marked',
                         [.344,.232,.576,[True]*3,-.002,.250]]
    assert out[16:]==['invalid',out[15],'invalid','invalid',None]
    rows = json.loads((HERE/'sites.json').read_text(encoding='utf8'))
    assert [r[0] for r in rows]==list(range(1,27))
    assert rows[8]==[9,'park',None,1] and rows[25]==[26,'center',3,3]
    layout_checks()
    sensitivity(rows)
    if args.pdf:
        try:
            TABLE['compare'](TABLE['read_pdf'](args.pdf),rows)
        except TableError as error:
            p.error(f'H15 Table 2: {error}')
        print('H15 T2: 26 sites, categories, participant counts incl. blank, sums and item counts matched.')
    else:
        print('H15 T2: original PDF not checked (optional --pdf).')
    raw = {'street':[10,39,39/10,8,27,0,27/10], 'park':[11,23,23/11,3,14,1,None],
           'high':[4,8,2,1,5,0,5/4], 'center':[1,3,3,1,3,0,3]}
    joined = {k:v for k,v in raw.items() if k!='center'}
    joined['park'] = [11,23,23/11,3,14,1,15/11]
    joined['high'] = [5,11,11/5,2,8,0,8/5]
    cases = [
        ('sites',[rows,False,None],raw), ('sites',[rows[::-1],True,15],joined),
        ('sites',[rows,True,14],'invalid'), ('sites',[rows+[rows[0]],True,15],'invalid'),
        ('sites',[[[9,'park',0,1]],False,None],'invalid'),
        ('sites',[[[1.0,'street',4,1],[2,'street',1.0,5.0]],False,None],{'street':[2,6,3,1,5,0,2.5]}),
        ('sites',[[[1,'park',1,7]],False,None],'invalid'),
        ('care',[[3,18],[6,23]],{'gap':[15,17],'growth':[1,5/18],'ratio':[6,23/6],'change':[3,5]}),
        ('care',[[0,0],[2,1]],{'gap':[0,-1],'growth':[None,None],'ratio':[None,.5],'change':[2,1]}),
        ('care',[[3,18],[4,-1]],'invalid'),('care',[[3,18],[4,None]],'invalid')]
    mod = runpy.run_path(str(HERE / 'rules.py'))
    js = node(HERE,[[k,x] for k,x,_ in cases])
    assert len(js)==len(cases)
    for (key,x,expected),actual in zip(cases,js):
        py = mod[key](*x)
        assert py == expected == actual, (key,py,expected,actual)
    print('H04 21 calls, H15 7, H27 4 passed in Python and JavaScript.')

if __name__ == '__main__':
    main()
