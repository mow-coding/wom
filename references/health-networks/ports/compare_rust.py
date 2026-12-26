# SPDX-License-Identifier: Apache-2.0
"""Compile the Rust-compatible functions in coverage.tsv and compare finite inputs.

This check uses rustc. Rattle compilation and the Lean proofs are separate.
The adapter supplies the H16 cutoff, converts integer flags, combines H29
item validity with its group code and selects the risk digit for H31.
"""
import collections
import itertools
import os
from pathlib import Path
import re
import runpy
import shutil
import sys
import tempfile

if not __debug__:
    raise SystemExit("Run without -O")

root = Path(__file__).resolve().parent
projections = runpy.run_path(str(root / "check.py"))["projections"]()
sys.path.insert(0, str(root.parent / "portable"))
from check import bash, dataset, spec

names, cases, _ = dataset()
assert set(names) == {tag.lower() for tag in projections}
source = []
for entries in projections.values():
    for filename, term in entries:
        data = (root / filename).read_text(encoding="utf8")
        found = re.findall(r"^pub fn " + re.escape(term) + r"\(.*?^}", data, re.S | re.M)
        assert len(found) == 1, term
        source.extend(found)

source.append("""
use std::io::{self, BufRead};
fn main(){
    for line in io::stdin().lock().lines(){
        let x: Vec<u32>=line.unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect();
        let k=x[0];let a=x[1];let b=x[2];let c=x[3];let d=x[4];let e=x[5];
        let y=match k {
          1=>roles(a,b),2=>possible(a==1,b,c,d,e).map(|x|x as u32).unwrap_or(99),
          3=>screen(a,b),4=>marriage(a,b,c),5=>ratio_gate(a,b,c,d,e),
          6=>visits(a,b),7=>roster(a==1,b,c,d),8=>if b>1 || c>1 || d>1 {0} else {item(a==1,b==1,c==1,d==1)},
          9=>resources(a,b,c),10=>partner(a,b,c),11=>helpers(a,b),12=>breadth(a),
          13=>interaction(a,b,c,d),14=>mediation(a,b),15=>support(a,b),
          16=>if b>1 {0} else {threshold(a,312,b==1)},17=>descriptions(a,b),18=>rest_choice(a,b),
          19=>interval(a,b),20=>period(a,b),21=>residence(a,b),22=>generations(a,b,c),
          23=>rest_item(a,b),24=>rest_sum(a,b,c,d),25=>span(a,b,c,d,e),26=>orientation(a,b),
          27=>provider(a,b),28=>contact_class(a,b,c),
          29=>{let m=adequate(c);let n=adequate(d);
               if a>1 || b>1 || (c!=0 && m>1) || (d!=0 && n>1) {99}
               else if a==1 {class_of_rest(true,false,0)}
               else if b==0 || m>1 || n>1 {class_of_rest(false,false,0)}
               else {class_of_rest(false,true,m+n)}},
          30=>outside(a==1,b,c,d),31=>a02(a,3,b)%10,33=>overlap(a,b,c),
          34=>if a>1 || b>1 || c>1 {0} else {living(a==1,b==1,c==1)},_=>panic!()
        };
        println!("{}",y);
    }
}
""")
bit=range(2)
flag=range(3)
choice=range(7)
counts=range(7)
domains={1:[range(12),range(8)],2:[bit,*[range(6)]*4],3:[flag,range(32)],
    4:[range(4),range(4),flag],5:[range(4),range(4),flag,flag,flag],6:[flag,flag],
    7:[bit,counts,counts,counts],8:[bit]*4,9:[flag,flag,range(5)],10:[counts,flag,flag],
    11:[range(8),range(8)],12:[range(14)],13:[flag,flag,range(12),range(12)],
    14:[flag,flag],15:[range(8),range(8)],16:[[0,311,312,313,780,10000],bit],
    17:[flag,flag],18:[range(4)]*2,19:[[0,646,965,999,1000,1001,2000,2001]]*2,
    20:[range(4),[0,1,12,13,36,37,84,85,10000]],21:[range(4)]*2,
    22:[flag,[0,17,18,19,22],[10,17,18,19,24]],23:[range(21),choice],
    24:[[7,8,16,32,40,41],[2,3,9,15,16],[2,3,9,15,16],[4,5,15,25,26]],
    25:[[0,79,450,1090,1252,932,10000]]*5,26:[range(4)]*2,27:[flag]*2,
    28:[range(4)]*3,29:[bit,bit,choice,choice],30:[bit,range(7),range(7),range(7)],
    31:[choice]*2,33:[range(8),range(5),range(5)],34:[bit]*3}
assert len(domains)==len(names)==33
for i,axis in domains.items():
    tag=f'h{i:02d}'
    for args in itertools.product(*axis):
        assert len(args)==len(names[tag])
        value=getattr(spec,tag)(*args)
        assert cases.setdefault((tag,args),value)==value
rows=''.join(' '.join(map(str,(int(tag[1:]),*args,*([0]*(5-len(args))))))+'\n' for tag,args in cases)
compiler=['rustc']+(['+stable'] if shutil.which('rustup') else [])
env=dict(os.environ,RUSTUP_AUTO_INSTALL='0')
with tempfile.TemporaryDirectory(prefix='wom-port-') as folder:
    tmp=Path(folder)
    exe=tmp/('compare.exe' if os.name=='nt' else 'compare')
    bash(compiler+['--edition=2021','-C','overflow-checks=yes','--crate-name','compare','-','-o',str(exe)],tmp,'\n'.join(source),env)
    results=list(map(int,bash([str(exe)],tmp,rows).split()))
    assert len(results)==len(cases)==25103
    for key,x,y in zip(cases,cases.values(),results):
        assert x==y,(key,x,y)
assert not tmp.exists()
print('Rust compatibility only',len(cases),'distinct cases, temporary executable removed')
print(dict(sorted(collections.Counter(k for k,a in cases).items())))
