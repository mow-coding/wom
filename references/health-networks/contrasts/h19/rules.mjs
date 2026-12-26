// SPDX-License-Identifier: Apache-2.0
import {readFileSync} from 'node:fs';
export function classify(age,married,spouse,children,others,source) {
  if (!['methods36','sample38','both'].includes(source)) throw Error('source');
  if (age!==null && (!Number.isSafeInteger(age)||age<0)) throw Error('age');
  if ([married,spouse,children,others].some(x=>x!==null && typeof x!=='boolean')) throw Error('flags');
  const min=source==='methods36'?20:19;
  if (age!==null && (age<min||age>=65)) return 'excluded';
  if (married!==null && spouse!==null && married!==spouse) return 'excluded';
  if ([age,married,spouse,others].includes(null)) return 'unknown';
  if (age===19 && source==='both') return 'age_conflict';
  const group=married?'couple':'single';
  if (others) return group+'_others';
  return children===null?'unknown':children?group+'_children':group;
}
export function flow(invited,started,completed,extra,eligible,edu,out,counts){
  if (counts.length!==6||[invited,started,completed,extra,eligible,edu,out,...counts].some(x=>!Number.isSafeInteger(x)||x<0))return 'invalid';
  let n=counts.reduce((x,y)=>x+y,0), full=completed-extra;
  if(started>invited||completed>started||full<eligible||eligible!==n+edu+out)return 'invalid';
  const pair=counts[0]+counts[1]+counts[2];
  return [full,n,pair,n-pair];
}
export function interval(l,h){
  if(l==null||h==null)return 'unknown';
  if(h<l)return 'invalid';
  if(l<=0&&0<=h)return 'includes_zero';
  return h<0?'negative':'positive';
}
export function paths(d){
  return d.groups.flatMap((g,i)=>{
    let lower=0,upper=0;
    let rr=d.dimensions.map((k,j)=>{
      const a=d.a[i][j],b=d.b[j],[est,,l,h]=d.boot_effect_se_lower_upper[i][j];
      const raw=[(a-.5)*(b-.5),(a+.5)*(b-.5),(a-.5)*(b+.5),(a+.5)*(b+.5)];
      const min=Math.min(...raw),max=Math.max(...raw);
      lower+=min; upper+=max;
      return [g,k,a*b,est,interval(l,h),Math.max(min,1000*est-500)<=Math.min(max,1000*est+500)];
    });
    const delta=d.total[i]-d.adjusted[i];
    rr.push([g,'difference',delta,Math.max(lower,1000*delta-1000)<=Math.min(upper,1000*delta+1000)]);
    return rr;
  });
}
export function compare(d){
  const {women,men}=d.parent_couple_by_sex;
  return women.differences.map((v,i)=>[v,men.differences[i],v-men.differences[i],'no_interaction_test']);
}
const functions={classify,flow,interval,paths,compare};
if(process.argv.includes('--batch')){
  const values=JSON.parse(readFileSync(0,'utf8')).map(([op,args])=>{
    try {return functions[op](...args);}catch{return 'invalid';}
  });
  console.log(JSON.stringify(values));
}
