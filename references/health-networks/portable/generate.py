# SPDX-License-Identifier: Apache-2.0
"""Translate a restricted, typed subset of the local reference file. No eval or network."""
from pathlib import Path
import ast,functools
D=Path(__file__).resolve().parent
FILES={'js':'rules.mjs','rs':'rules.rs','sql':'rules.sql','r':'rules.R','cs':'Study.cs','java':'Study.java','jl':'rules.jl'}
binary={ast.Add:'+',ast.Sub:'-',ast.Mult:'*',ast.Lt:'<',ast.Gt:'>',ast.GtE:'>=',ast.LtE:'<=',ast.Eq:'==',ast.NotEq:'!='}

def emit(t,lang,names):
    def e(x):return emit(x,lang,names)
    if isinstance(t,ast.Name) and t.id in names:
        return '"'+t.id+'"' if lang=='sql' else t.id
    if isinstance(t,ast.Constant) and type(t.value) is int and 0<=t.value<=10000000:
        return str(t.value)
    if isinstance(t,ast.Compare) and len(t.ops)==1:
        return f'({e(t.left)} {binary[type(t.ops[0])]} {e(t.comparators[0])})'
    if isinstance(t,ast.BinOp):
        return f'({e(t.left)} {binary[type(t.op)]} {e(t.right)})'
    if isinstance(t,ast.BoolOp):
        sep=(' AND ' if lang=='sql' else ' && ') if isinstance(t.op,ast.And) else (' OR ' if lang=='sql' else ' || ')
        return '('+sep.join(map(e,t.values))+')'
    if isinstance(t,ast.IfExp):
        cond,x,y=map(e,(t.test,t.body,t.orelse))
        if lang=='sql':return f'(CASE WHEN {cond} THEN {x} ELSE {y} END)'
        if lang=='rs':return f'(if {cond} {{ {x} }} else {{ {y} }})'
        if lang=='r':return f'(if ({cond}) {x} else {y})'
        return f'({cond} ? {x} : {y})'
    if isinstance(t,ast.Call) and not t.keywords and isinstance(t.func,ast.Name) and t.func.id in ('maximum','minimum'):
        fn=t.func.id[:3]
        if lang in ('cs','java','rs'):
            op={'cs':'System.Math.'+fn.capitalize(),'java':'Math.'+fn,'rs':'std::cmp::'+fn}[lang]
            return functools.reduce(lambda a,b:f'{op}({a}, {b})',map(e,t.args))
        return ('Math.' if lang=='js' else '')+fn+'('+', '.join(map(e,t.args))+')'
    raise ValueError(ast.dump(t))

def signatures():
    for f in ast.parse((D/'spec.py').read_bytes()).body:
        if not isinstance(f,ast.FunctionDef):continue
        assert len(f.body)==1 and isinstance(f.body[0],ast.Return)
        yield f.name,[arg.arg for arg in f.args.args],f.body[0].value

def generate(lang):
    leader={'sql':'--','jl':'#','r':'#'}.get(lang,'//')
    head=leader+' SPDX-License-Identifier: Apache-2.0\n'+leader+' Generated from spec.py. Scalar integers 0..10000 only. See README.md.\n'
    out=[]
    for name,args,tree in signatures():
        expr=emit(tree,lang,args)
        params=', '.join(args)
        if lang=='js':line=f'export function {name}({params}) {{ return {expr}; }}'
        if lang=='rs':
            p=', '.join(x+': i32' for x in args)
            line=f'#[allow(unused_parens)]\npub fn {name}({p}) -> i32 {{ {expr} }}'
        if lang=='r':line=f'{name} <- function({params}) {{ {expr} }}'
        if lang=='jl':line=f'{name}({params}) = {expr}'
        if lang=='sql':
            p=', '.join(f':{x} AS "{x}"' for x in args)
            line=f'-- {name}\nSELECT {expr} AS result FROM (SELECT {p});'
        if lang in ['cs','java']:
            p=', '.join('int '+x for x in args)
            line=f'    public static int {name}({p}) {{ return {expr}; }}'
        out.append(line)
    body='\n\n'.join(out)+'\n'
    if lang in ['cs','java']: body='public '+('static' if lang=='cs' else 'final')+' class Study {\n'+body+'}\n'
    return head+body

if __name__=='__main__':
    for key,filename in FILES.items():
        (D/filename).write_bytes(generate(key).encode())
