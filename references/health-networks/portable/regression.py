# SPDX-License-Identifier: Apache-2.0
"""Add hand-written counterexamples for argument substitutions and distinguish H29 policies."""
from pathlib import Path
import ast, sys, runpy, json, csv, hashlib
from itertools import product
from collections import Counter

portable=Path(__file__).resolve().parent
root=portable.parent
from check import dataset
from validation import diagnose

additions={'h04':['2 1 0 6'],'h07':['1 0 0 0 1','1 0 1 0 3'],'h09':['1 0 1 101'],
           'h15':['0 7 0'],'h30':['1 0 1 0 0'],'h34':['0 0 1 7']}

def examples():
    names,cases,n=dataset()
    added=set()
    for name,items in additions.items():
        for example in items:
            *args,v=map(int,example.split())
            assert cases[name,tuple(args)]==v
            added.add((name,tuple(args)))
    assert (len(added),len(cases),n)==(7,1171,281)
    # Substitute another input at exactly one load. Compare old and new cases.
    # Only the local integer functions are compiled. No external source is read.
    tree=ast.parse((portable/'spec.py').read_text(encoding='utf8'))
    detected=[]
    for fn in tree.body:
        if not isinstance(fn,ast.FunctionDef):continue
        keys=names[fn.name]
        tests=[(args,v,(name,args) in added) for (name,args),v in cases.items() if name==fn.name]
        for node in ast.walk(fn):
            if not isinstance(node,ast.Name) or node.id not in keys:continue
            old=node.id
            for alt in keys:
                if alt==old:continue
                node.id=alt
                env={'__builtins__':{},'minimum':min,'maximum':max}
                exec(compile(ast.Module([fn],[]),'<argument substitution>','exec'),env)
                changed=env[fn.name]
                if all(changed(*args)==v for args,v,new in tests if not new):
                    bad=[args for args,v,new in tests if new and changed(*args)!=v]
                    if bad:detected.append((fn.name,old,alt,node.col_offset,bad[0]))
            node.id=old
    print('newly caught argument substitutions',len(detected),dict(Counter(x[0] for x in detected)))
    assert len(detected)==9 and {r[0] for r in detected}==set(additions)
    return detected

def indicator():
    printed=runpy.run_path(str(root/'contrasts/trends/contrasts.py'))['printed']
    diff=[]
    labels=[None,'rested','insufficient','border','risk']
    indicators=[0,1,None]
    answers=[None,*range(7)]
    for e,b,x,y in product(indicators,indicators,answers,answers):
        flag=lambda v:None if v is None else bool(v)
        result=printed(flag(e),flag(b),x or None,y or None)
        state,v=diagnose('h29',e,b,x,y)
        if result is None:
            assert state=='invalid'
            continue
        outcome=labels[v] if v is not None else None
        if result[1]!=outcome:
            assert (e,b,result[1],state)==(1,None,'rested','missing')
            diff.append((x,y))
    assert set(diff)==set(product(answers[:-1],repeat=2)) and len(diff)==49
    print('H29 missing-indicator domain: 576 combinations, 49 intentional differences')

if __name__=='__main__':
    cases=examples()
    indicator()
