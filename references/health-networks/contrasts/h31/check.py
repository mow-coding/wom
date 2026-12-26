# SPDX-License-Identifier: Apache-2.0
"""Run from this directory with python -B check.py. No private inputs."""
import csv
import json
import subprocess
from itertools import product
from pathlib import Path
from rules import RULES, evaluate

HERE = Path(__file__).resolve().parent
cases, answers = [], []


def add(name, data, expected):
    cases.append([name, data])
    answers.append(expected)


add("rates", [16262,4304,1500,200,200,100], [500,2000,123,465])
add("rates", [16262,4304,1500,0,0,0], [0,1500,92,349])  # wrong numerator control
add("rates", [1,2,1,0,0,0], "invalid")
add("rates", [2,1,1,1,0,0], "invalid")
add("rates", [1,1,0,0,0,0], "invalid")
add("rates", [16,16,1,0,0,0], [0,1,63,63])
add("age", 18, [False,True,False,False])
add("age", 19, [True,True,False,True])
add("age", 20, [True]*4)
add("age", 64, [True]*4)
add("age", 65, [True,True,False,False])
add("age", 79, [True,True,False,False])
add("age", 80, [False]*4)
add("age", True, "invalid")
add("screening", [True,False,True], 3)
add("screening", [False,True,False], 2)
add("screening", [True,False,1], "invalid")
add("a02", [4,1,5], [2,5,1,True])
add("a02", [4,5,3], [2,1,3,False])
add("a02", [4,None,5], [2,None,1,True])
add("a02", [None,1,5], [None,5,1,None])
add("companions", [8,1,2,6], [2,[1,2,6]])
add("companions", [6,1,8], [6,[1,2,6]])
add("companions", [1,2,2], "invalid")
add("companions", [], "invalid")
add("companions", [13], "invalid")
add("concordance", [[[6],7],[[2,3],3],[[1],4]], [2,1,0,3])
add("concordance", [[[6],6],[[1],1],[[2],2]], [None,2,2,None])
add("concordance", [[[8],9],[[1],1],[[2],2]], [2,2,2,6])
add("concordance", [[[2],9],[[1],1],[[2],2]], [0,2,2,4])
add("concordance", [[[12],13],[[20],20],[[25],25]], [None]*4)
add("concordance", [[[6],7],[[1,1],1],[[2],2]], "invalid")
add("gap", [490,682,292], [192,False])
add("gap", [399,188,211], [-211,True])
add("targeted", [95,144,206,129], [-34,15,77,True])
add("targeted", [95,144,200,129], [-34,15,71,False])
add("external", [1,2,5], [1,5,4])
add("external", [1,2,None], [None,5,4])
add("a11", [9,None], None)
add("a11", [9,[3]*9], "invalid")
add("a11", [2,[1,5,1,1,2,1,5,5,4]], [[5]*7,True])
add("a11", [1,[5,1,5,5,4,5,1,1,4]], [[1]*7,False])
add("a11", [3,[1,5,1,1,None,None,5,5,4]], [[5]*4+[None,5,5],None])
add("chronic", [2,2,2]+[None]*10, [3,4])
add("chronic", [2]*4+[None]*9, [4,4])
add("chronic", [0]*13, "invalid")
add("c3", [1,1,1,1,4,3,1,1,4,1,1], [16,10,True])
add("c3", [4,4,4,4,1,1,4,4,1,4,4], [34,40,False])
add("c3", [1,1,1,1,4,None,1,1,4,1,1], [16,10,None])
add("c3", [None]+[3]*10, [None,None,True])
add("c3", [3]*10, "invalid")
add("loneliness", [1,2,4], [4,3,1])
add("support", [3,3,3,3], [[3,4],[3,4],[3,4],[3,5]])
add("support", [5,None,1,6], [[10,None],None,[0,0],[21,None]])
add("support", [1,6,1,1], "invalid")
add("indicators", [1,1,1,1,10,1,4,1,5,5,5,6,10,1], [5,5,5,5,10,4,4,5,5,5,5,6,10,5])
add("indicators", [None,5,5,5,0,4,1,5,1,1,1,1,0,5], [None,1,1,1,0,1,1,1,1,1,1,1,0,1])
add("indicators", [1]*11 + [7,10,1], "invalid")
add("paths", [70,-44,-130,28,45], [7000,5720,1260,6980,13980])
add("paths", [70,-44,-13,28,45], [7000,572,1260,1832,8832])
add("paths", [70,44,130,28,45], [7000,5720,1260,6980,13980])
add("paths", [70,44,-130,28,45], [7000,-5720,1260,-4460,2540])
add("paths", [70,-44,-130,28,None], "invalid")
add("paths", [0.7,-44,-130,28,45], "invalid")
signs = [[1,-1,1,1,1,-1,-1]] + [[-1,1,-1,-1,-1,1,1] for _ in range(3)]
add("directions", signs, [])
fixed = len(cases)
assert {name for name, data in cases} == set(RULES)

# Aggregated attendance only, not named participant data (pp.217–222).
screening_counts = {(True,True):16, (True,False):7, (False,True):7, (False,False):9}
assert sum(screening_counts.values()) == sum([7,7,7,6,7,5]) == 39
for society, structural, personal in product((True,False,None), repeat=3):
    pair = (structural, personal)
    expected = list(screening_counts).index(pair)+1 if pair in screening_counts else None
    add("screening", [society,structural,personal], expected)
for a,k,r in product(range(1,6), repeat=3):
    add("a02", [a,k,r], [6-a,6-k,6-r,min(a,r)>3])
for xs in product([1,2], repeat=13):
    count = sum(xs)-13
    add("chronic", list(xs), [min(count,4)]*2)
for favourable in product((1,4), repeat=10):
    vals = list(favourable)
    vals[4], vals[7] = 5-vals[4], 5-vals[7]
    for attention in (1,2,3,4,None):
        row = vals[:5]+[attention]+vals[5:]
        add("c3", row, [sum(vals), sum(favourable), None if attention is None else attention==3])
for dimension in range(4):
    for j, item in enumerate((1,2,3,4,6,7,8)):
        mutant = [r[:] for r in signs]
        mutant[dimension][j] *= -1
        add("directions", mutant, [[dimension+1,item]])
for direct, a,b,c,d in product((-1,0,1), repeat=5):
    sm, sn = a*b, c*d
    expected = [100*direct,sm,sn,sm+sn,100*direct+sm+sn]
    for sign in (1,-1):
        add("paths", [direct,a*sign,b*sign,c*sign,d*sign], expected)

def encode(value):
    return json.dumps(value, separators=(',',':'), allow_nan=False)


def check_results(engine, results):
    assert len(results) == len(answers)
    for index,(actual,expected) in enumerate(zip(results,answers)):
        if encode(actual) != encode(expected):
            raise AssertionError((engine,index,cases[index],actual,expected))
    print(engine, len(cases), 'passed,', fixed, 'fixed,', len(cases)-fixed, 'generated')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without optimization')
    check_results('Python', [evaluate(case) for case in cases])
    run = subprocess.run(['node', str(HERE/'rules.mjs')], input=encode(cases),
                         capture_output=True, check=True, text=True)
    check_results('Node.js', json.loads(run.stdout))
