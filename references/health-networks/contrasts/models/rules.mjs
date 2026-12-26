// SPDX-License-Identifier: Apache-2.0
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const cuts=[1.959963984540054,2.5758293035489004,3.2905267314919255];
const rank=(x,c=cuts)=>c.filter(k=>x>k).length;
export function markers(z,lo,hi,n) {
  if (![z,lo,hi].every(Number.isFinite)||lo<0||z<lo||hi<z||![0,1,2,3].includes(n))return null;
  return [rank(z),rank(z,[1.6448536269514722,...cuts.slice(0,2)]),n>=rank(lo)&&n<=rank(hi)];
}
const marked=m=>['','*','**','***'].includes(m);
const each=(obj,f)=>Object.fromEntries(Object.keys(obj).map(k=>[k,f(obj[k],k)]));
const dif=(a,b)=>Number((a-b).toFixed(8));
export function h13([x,s],unit){
  if(!marked(s)||!Number.isFinite(x)||!['B','IRR'].includes(unit)||(unit==='IRR'&&x<=0))return null;
  let d=x-(unit==='IRR'?1:0);
  return [unit,x,s,d===0?'equal':d>0?'above':'below',null];
}
export function h22(data,plus){
  if(data.length!==5||typeof plus!=='boolean')return null;
  let low=false,high=false;
  for(const [v,m] of data){
    if(!Number.isFinite(v)||(!marked(m)&&m!=='+'))return null;
    if(m===''||(!plus&&m==='+'))continue;
    if(v<0)low=true;
    if(v>0)high=true;
  }
  return [low,high];
}
export function h30(a,b){
  for(const [r,v,m,ref,model,N] of [a,b]){
    if(![r,v].every(Number.isFinite)||r<1||r>5||!marked(m)||!ref||!model||!Number.isInteger(N)||N<1)return null;
  }
  if(a.length!==6||b.length!==6||[3,4,5].some(i=>a[i]!==b[i]))return null;
  return [b[0]>a[0]&&b[1]>a[1],a[2]!=='',b[2]!=='',dif(a[1],b[1]),null];
}
export function contrasts(t){
  const f=t.H03.family,r=t.H10,j=t.H22.printed;
  const accepted=Object.values(j).filter(Boolean).length;
  const positive=t.H01.slice(1,3).every(([x,m])=>m!==''&&x>0);
  const M=Object.entries(t.H13).filter(([k])=>k.startsWith('M/'));
  return {
    H13_pairs:Object.fromEntries(M.map(([k,v])=>[k.slice(2),[v[1],t.H13['F/'+k.slice(2)][1],null]])),
    H01:[t.H01[0][1]!=='',...t.H01.slice(1).map(([x,m])=>m!==''&&x>0),null,{'1a':positive||null,'1b':positive?false:null}],
    H03:[...t.H03.groups.map(g=>[g[0]<0&&g[1]<0&&g[2]>0,dif(g[2],-g[3]),g[4]<0,g[5]>0]),f[1]-f[0]],
    H07:[...t.H07.means.map(q=>{
      let s=dif(q[1],q[0]),c=dif(q[3],q[2]);return [s,c,Math.abs(c)>Math.abs(s)];
    }),[...t.H07.lost,null]],
    H10:[r[0]+r[1]+r[2],r[3]>0&&r[4]<0,Math.max(Math.abs(r[3]),Math.abs(r[4]))<1,null,r[0]===5&&r[1]===3&&r[2]===5?['PRQ','NRQ','shared_activities']:null],
    H13:each(t.H13,(v,k)=>h13(v,k.split('/').at(-1))),
    H16:each(t.H16,([v,m,span])=>[v<0,m.length>0,span]),
    H22:[accepted,Object.keys(j).length-accepted,each(t.H22.data,(v,k)=>[h22(v,false),h22(v,true),j[k]??null])],
    H24:[t.H24.observed!==t.H24.predicted,null,each(t.H24.facets,v=>v.filter(r=>r[2]!=='').map(r=>r[0]))],
    H30:t.H30.map(([p,q])=>h30(p,q))
  };
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const methods={markers,h13,h22,h30,contrasts};
 console.log(JSON.stringify(JSON.parse(readFileSync(0,'utf8')).map(([op,params])=>methods[op](...params))));
}
