# SPDX-License-Identifier: Apache-2.0
"""Check a common integer contract, including missingness and counterexamples."""
import sys,os,json,sqlite3,shutil,tempfile,subprocess as sp,re,hashlib,itertools
from contextlib import closing
from generate import FILES,D,generate,signatures,Path
import spec

def dataset():
    names={k:a for k,a,_ in signatures()}
    assert set(names)=={'h%02d'%i for i in range(1,35) if i!=32}
    cases={}
    for line in (D/'examples.txt').read_text(encoding='utf8').splitlines():
        n,parts=line.split(' ',1)
        for part in parts.split('|'):
            *args,v=map(int,part.split())
            assert len(args)==len(names['h'+n]) and all(0<=i<=10000 for i in args)
            k=('h'+n,tuple(args))
            assert k not in cases
            cases[k]=v
    assert {k for k,a in cases}==set(names)
    initial=len(cases)
    def add(tag,args,v):
        assert cases.setdefault((tag,args),v)==v
    for item,no in itertools.product(range(1,20),range(1,6)):
        add('h23',(item,no),no if item in [7,9,11,12,15,19] else 6-no)
    for k,h,b in itertools.product(range(2),range(3),range(3)):
        add('h28',(k,h,b),(1,0,99)[h] if k else (2,0,99)[b])
    # The eligible codes are enumerated independently of the translated inequalities.
    grades={0:None,1:True,2:True,3:True,4:False,5:False}
    for e,b,i,j in itertools.product(range(3),range(3),[*grades,6,10000],[*grades,6,10000]):
        v=99
        if e in (0,1) and b in (0,1) and i in grades and j in grades:
            v=1 if e else 0
            if not e and b and None not in (grades[i],grades[j]):
                v=(4,3,2)[grades[i]+grades[j]]
        add('h29',(e,b,i,j),v)
    for n in range(1,5):
        for i,j in itertools.product(range(n+1),repeat=2):
            # Independent enumeration of all subsets, not the formula under test.
            masks=range(2**n)
            possible={(u&v).bit_count() for u in masks if u.bit_count()==i for v in masks if v.bit_count()==j}
            for k in range(n+1):add('h02',(1,n,i,j,k),int(k in possible))
    return names,cases,initial

def bash(args,where,stdin=None,env=None):
    out=sp.run(args,cwd=where,input=stdin,text=True,capture_output=True,timeout=120,env=env)
    if out.returncode:
        raise RuntimeError(str(out.returncode)+' '+out.stderr[-800:]+' '+out.stdout[:180])
    return out.stdout.strip()

def check():
    names,cases,initial=dataset()
    for k,file in FILES.items():
        assert generate(k).encode()==(D/file).read_bytes(),file
    target=list(cases.values())
    def compare(lang,values):
        assert len(values)==len(target),(lang,len(values),len(target))
        for case,v,w in zip(cases,values,target):
            assert type(v) is int and v==w,(lang,case,v,w)
        print(lang,len(values),'ok')
    compare('python',[getattr(spec,k)(*a) for k,a in cases])
    with closing(sqlite3.connect(':memory:')) as db:
        queries=dict(re.findall(r'^-- (h\d+)\n(SELECT .+;)$',generate('sql'),re.M))
        assert set(queries)==set(names)
        compare('sqlite',[db.execute(queries[k],dict(zip(names[k],a))).fetchone()[0] for k,a in cases])
    calls=[k+'('+','.join(map(str,a))+')' for k,a in cases]
    js='import * as S from "./rules.mjs"; console.log(JSON.stringify(['+','.join('S.'+c for c in calls)+']))'
    compare('node',json.loads(bash(['node','--input-type=module','-'],D,js)))
    extra=sys.argv[1:]
    print('projection',len(names),'hand cases',initial,'distinct after expansions',len(cases))
    key=hashlib.sha256()
    for f in sorted(['examples.txt','generate.py','spec.py','check.py','live.cjs',*FILES.values()]):
        key.update((D/f).read_bytes())
    print('inputs',key.hexdigest())
    if not extra:return
    def numbers(x):return [int(v) for v in x.split()]
    with tempfile.TemporaryDirectory(prefix='run-',dir=D) as folder:
        tmp=Path(folder)
        if '--native' in extra:
            rust=generate('rs')+'\nfn main(){\n'+'\n'.join('println!("{}",'+c+');' for c in calls)+'\n}'
            exe=tmp/('projection.exe' if os.name=='nt' else 'projection')
            rustc=['rustc']+(['+stable'] if shutil.which('rustup') else [])
            env=dict(os.environ,RUSTUP_AUTO_INSTALL='0')
            bash(rustc+['--edition=2021','-C','overflow-checks=yes','--crate-name','projection','-','-o',str(exe)],tmp,rust,env)
            compare('rust',numbers(bash([str(exe)],tmp)))
            csc=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
            cs=generate('cs')+'\nclass Driver { static void Main(){\n'+'\n'.join('System.Console.WriteLine(Study.'+c+');' for c in calls)+'\n}}'
            (tmp/'Driver.cs').write_text(cs,encoding='utf8')
            bash([str(csc),'/nologo','/out:Driver.exe','Driver.cs'],tmp)
            compare('csharp',numbers(bash([str(tmp/'Driver.exe')],tmp)))
        if '--java' in extra:
            java=generate('java').rsplit('}',1)[0]+'  public static void main(String[] args){\n'+'\n'.join('System.out.println('+c+');' for c in calls)+'\n}}'
            (tmp/'Study.java').write_bytes(java.encode())
            image='sha256:c861c938f5ca89b5f2c22ac53d1dc270a1b029bace4fbccb6aa7966d569656d0'
            compare('java',numbers(bash(['docker','run','--rm','--network','none','--pull','never','--read-only',
                '--cpus','1','--memory','512m','--tmpfs','/tmp:rw,size=64m','--mount',f'type=bind,source={tmp},target=/src,readonly',
                image,'java','/src/Study.java'],D)))
        if '--webr' in extra:
            pkg=Path(extra[extra.index('--webr')+1]).resolve()
            out=bash(['node','--require','./win-path.cjs','live.cjs',str(pkg)],D,'c('+','.join(calls)+')')
            compare('R',numbers(out))
        if '--julia' in extra:
            exe=Path(extra[extra.index('--julia')+1]).resolve()
            expr=generate('jl')+'\n'+'\n'.join('println('+c+')' for c in calls)
            compare('julia',numbers(bash([str(exe),'--startup-file=no','--history-file=no','--threads=1','-'],tmp,expr)))
    assert not tmp.exists()
    print('removed native outputs')
if __name__=='__main__':check()
