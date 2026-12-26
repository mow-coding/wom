# SPDX-License-Identifier: Apache-2.0
"""Offline, no individual records or publication files required."""
import csv
import json
import subprocess
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from rules import RULES, evaluate

ROOT = Path(__file__).resolve().parent
cases = []
expected = []


def add(key, inputs, answer):
    cases.append([key, inputs])
    expected.append(answer)


# a..h in the chapter order. Neither the table row order nor an ordinal ranking.
types = [(True,False,False),(True,True,False),(True,False,True),(True,True,True),
         (False,False,False),(False,True,False),(False,False,True),(False,True,True)]
for i, row in enumerate(types, 1):
    add('living', list(row), i)
for invalid in [None, 1, 0, "yes"]:
    add('living', [invalid,True,True], 0)
add('change', [False, 1], 4)
add('change', [5, 1.0], 1)
add('change', [1, 9], 4)
add('change', ["5", 5], 4)
add('roster', [[0,0,0,0]], [1,5])
add('roster', [[1,0,2,0]], [4,3])
add('roster', [[2,1,0,0]], 'invalid')
add('roster', [[True,1,1,0]], 'invalid')
add('observed', [[1,0,0,0],[0,1,0,0]], [0,1,6,1,1])
add('observed', [[1,1,0,0],[1,2,0,0]], [1,2,2,3,0])
add('observed', [[1,1,0,0],[1,1,1,0]], [1,2,4,3,1])
add('observed', [[1,1,0,0],[1,1,0,1]], [1,2,4,3,3])
add('observed', [[1,1,0,0],[1,0,0,0]], [-1,2,1,3,2])
add('observed', [[0,1,0,0],[0,1,1,0]], [1,6,8,3,1])
add('observed', [[0,0,0,0],[1,0,0,0]], [1,5,1,1,1])
one, two = [0,0,0,0], [1,0,0,0]
add('panel', [[['a',one],['b',two]],[['b',two],['a',one]]],
    [[['a',[0,5,5,0,0]],['b',[0,1,1,0,0]]],[],[]])
add('panel', [[['a',one],['b',two]],[['c',two],['a',two]]],
    [[['a',[1,5,1,1,1]]],['b'],['c']])
add('panel', [[['a',one],['a',two]],[]], 'invalid')
add('panel', [[['',one]],[]], 'invalid')
add('panel', [[],[]], [[],[],[]])
# Thresholds are synthetic inputs, not historical CPS values.
add('needs', [[40000,20000],[45000,30000]], [[2,1],[3,2],[-1,2],False,False])
add('needs', [[250,250],[220,250]], [[1,1],[22,25],[-3,25],False,True])
add('needs', [[0,100],[-25,100]], [[0,1],[-1,4],[-1,4],True,True])
add('needs', [[None,10],[15,20]], [None,[3,4],None,None,True])
add('needs', [[10,0],[15,20]], 'invalid')
add('needs', [[True,5],[15,20]], 'invalid')
# Table 10.1. First reading of the nominal medians can reverse the direction.
for values, answer in [
    ([42681,47654,43220], [13,-93,-14872]), ([46018,51380,47586], [34,-74,-16016]),
    ([26930,30068,30662], [139,20,-9360]), ([26583,30221,23238], [-126,-231,44804])]:
    add('trend',[values],answer)
add('trend',[[100,112,112]], [120,0,0])
# Column sums computed separately for the case counts in Tables 10.2 and 10.3.
row_counts = [(435,0,127),(42,34,14),(22,45,7),(23,21,2),
              (867,122,128),(65,109,31),(12,38,10),(13,43,0)]
strata = [(1138,275,186),(206,93,78),(135,44,55)]
assert list(map(sum,row_counts)) == [562,90,74,46,1117,205,60,56]
assert list(map(sum,strata)) == [1599,377,234]
assert list(map(sum,zip(*row_counts))) == list(map(sum,zip(*strata))) == [1479,412,319]
assert 2210-20 == 2190 and round(312/731*100,1) == 42.7
add('totals', [[1479,412,319],[681,186,134]], [2210,731,331,320,1])
add('totals', [[1138,275,186],[705,178,117]], [1599,461,288,295,0])
add('totals', [[206,93,78],[547,249,204]], [377,171,454,453,0])
add('totals', [[135,44,55],[577,195,228]], [234,99,423,423,0])
add('totals', [[0,0,0],[0,0,0]], 'invalid')
for values, answer in [
    ([-16,24,-97],[1,40,-81]), ([-23,34,-101],[1,57,-78]),
    ([48,4,-77],[1,-44,-125]), ([2,-47,-99],[-1,-49,-101])]:
    add('relative_deltas',[values],answer)

base = [0,0,0,70,0,0,1000,3,0,2]
add('linear', ['complexity',1,base], 102500)
add('linear', ['complexity',2,[2,0,2]+base[3:]], 97400)
add('linear', ['size',2,[2,0,2]+base[3:]], 97900)
add('linear', ['size',2,[3,0,0]+base[3:]], 'invalid')
add('linear', ['size',3,base], 'invalid')
add('linear', ['both',2,base], 'invalid')
add('comparisons', ['complexity',2,1,2], [-23,-12,-12,-23])
add('comparisons', ['complexity',2,2,2], [-42,-31,-50,-61])
add('comparisons', ['size',2,1,2], [-24,-15,-14,-23])
add('comparisons', ['size',2,2,2], [-36,-27,-45,-54])
add('comparisons', ['complexity',1,2,1], [None,-2,-31,-29])
add('comparisons', ['complexity',2,0,2], [None,11,11,0])
add('comparisons', ['size',2,3,2], 'invalid')
for val, answer in [(22,246),(-29,-252),(-23,-205),(-42,-343),
                    (11,116),(-12,-113),(-31,-267),(-50,-393),(-15,-139),(-27,-237)]:
    add('percentage',[val],answer)
fixed = len(cases)
assert set(name for name,args in cases) == set(RULES)
# The 64 cells intentionally preserve 48 underdetermined transitions.
matrix = [[0,1,1,1,2,1,1,1]] + [[3]*8 for _ in range(3)] + [[1,1,1,1,0,1,1,1]] + [[3]*8 for _ in range(3)]
assert Counter(x for row in matrix for x in row) == {0:2,1:13,2:1,3:48}
for i,j in product(range(8),repeat=2):
    add('change',[i+1,j+1], matrix[i][j])
for p,c,g,o in product(range(2),range(4),range(3),range(3)):
    add('roster',[[p,c,g,o]], [1+p+c+g+o,1+types.index((p==1,c!=0,g!=0 or o!=0))])
for m,n in product(range(-1,6),repeat=2):
    for d,e in product(range(1,6),repeat=2):
        a,b = Fraction(m,d), Fraction(n,e)
        out = [[t.numerator,t.denominator] for t in (a,b,b-a)]
        add('needs',[[m,d],[n,e]],out+[m<d,n<e])
# Independent, precomputed group x change log contrasts vs white stable.
grids = [
    ('complexity',1,[[0,-2,4],[-8,-10,-4],[-29,-31,-25]],[0,-9,22]),
    ('complexity',2,[[0,1,11],[0,-15,-12],[-19,-30,-50]],[0,-11,23]),
    ('size',1,[[0,-3,3],[-8,-11,-5],[-29,-32,-26]],[0,-8,22]),
    ('size',2,[[0,0,9],[1,-14,-14],[-18,-35,-45]],[0,-11,22])]
for axis, model, grid, status in grids:
    for g,m in product(range(3),[1,2]):
        within = grid[g][m]-grid[g][0]
        interaction = within-grid[0][m] if g and model==2 else None
        add('comparisons',[axis,model,g,m],[interaction,within,grid[g][m],grid[g][m]-grid[0][m]])
    for g,m,s,w,d in product(range(3),range(3),range(3),range(2),range(2)):
        x = [m,s,g,70,w,1,1000,3,d,2]
        out = (102500 if model==1 else 102400)+100*(grid[g][m]+status[s]-9*w+32-9*d)
        add('linear',[axis,model,x],out)
    # Verify each control independently including the hundredths on log baseline.
    for k,beta in enumerate([-100,-900,3200,39,900,-900,200 if model==1 else 300],3):
        row = base[:]
        row[k] += 1
        add('linear',[axis,model,row],(102500 if model==1 else 102400)+beta)


def encode(x):
    return json.dumps(x,allow_nan=False,separators=(',',':'))


def check(engine, outputs):
    assert len(outputs) == len(cases)
    for j,(found,target) in enumerate(zip(outputs,expected)):
        if encode(found)!=encode(target):
            raise AssertionError((engine,j,cases[j],found,target))
    print(engine,len(outputs),'cases;',fixed,'fixed,',len(outputs)-fixed,'generated')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    check('Python',[evaluate(case) for case in cases])
    result = subprocess.run(['node', str(ROOT/'rules.mjs')], text=True, input=encode(cases),
                            capture_output=True, check=True)
    check('Node.js',json.loads(result.stdout))
