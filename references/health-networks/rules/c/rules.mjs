// SPDX-License-Identifier: Apache-2.0
// Independent JavaScript comparators. All unobserved outputs are explicit null.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

const number = Number.isFinite
const bit = x => typeof x === 'boolean'
const natural = x => Number.isSafeInteger(x) && x >= 0
const array = Array.isArray
const shape = (x,n,ok=number) => array(x) && x.length===n && x.every(ok)
const positiveOrZero = x => number(x) && x >= 0
const ids = x => array(x) && x.every(v => typeof v==='string' && v.trim().length>0)
const sum = a => a.reduce((total,v) => total+v,0)
const fivePoint = x => number(x) && x>=1 && x<=5
const chance = p => number(p) && p>=0 && p<=1

export const rules = {
  'H21.house'(s,o){
    if (![s,o].every(bit)) return null
    return ['alone','without_spouse_plus','couple','couple_plus'][Number(s)*2+Number(o)]
  },
  'H21.time'(a,b,time){
    if (!positiveOrZero(time) || !shape(a,2) || !shape(b,2)) return null
    const at = (v,t) => v[0] + v[1]*t
    return [at(b,0)-at(a,0), b[1]-a[1], at(b,time)-at(a,time)]
  },
  'H22.generation'(spouse,child,ages,ego){
    if (!bit(spouse) || !bit(child) || !array(ages) || ego !== true) return null
    let type = null
    if (!ages.length) type=child?'child':'reference'
    else if (!child) type='skip'
    else if (ages.every(natural)){
      if (ages.every(a=>a<=17)) type='young'
      if (ages.every(a=>a>18)) type='adult'
    }
    return [spouse?'couple':'alone',type]
  },
  'H22.resources'(visits,groups,relation,help,flows,amount,floor){
    const contact = positiveOrZero(visits) && shape(groups,7,positiveOrZero)
      ? visits/2 + sum(groups)/14 : null
    const sat = shape(relation,2,()=>true) ? relation.map(v=>positiveOrZero(v)&&v<=100?v:null) : null
    const care = shape(help,3,positiveOrZero) ? help[0]-(help[1]+help[2]) : null
    const cash = shape(flows,4,positiveOrZero) ? (flows[0]-flows[2])+(flows[1]-flows[3]) : null
    const valid = positiveOrZero(amount)&&number(floor)&&floor>0
    return [contact,sat,care,cash,valid?amount/floor:null,valid?amount<floor:null]
  },
  'H22.evidence'(b,marks,allow){
    if (!bit(allow) || !shape(b,5) || !shape(marks,5,x=>['','+','*','**','***'].includes(x))) return null
    const signs = new Set()
    for(let i=0;i<5;i++){
      if(marks[i]==='' || (marks[i]==='+' && !allow)) continue
      signs.add(Math.sign(b[i]))
    }
    return [signs.has(-1),signs.has(1)]
  },
  'H23.select'(row){
    if (!shape(row,4,x=>number(x)&&Math.abs(x)<=1)) return null
    if (row.some(x=>Math.round(1000*x)/1000 !== x)) return null
    const factors=['autonomy','detachment','anxiety','resources']
    const active=row.map((x,i)=>[Math.abs(x),factors[i]]).filter(([x])=>x>=0.3)
    if(!active.length) return 'weak'
    active.sort((a,b)=>b[0]-a[0])
    if(active.length>=2 && active[0][0] < active[1][0]+0.1-1e-12) return 'cross'
    return active[0][1]
  },
  'H23.quality'(reliability,variance,range){
    const ok = chance(reliability) && chance(variance)
    const limits = shape(range,2,x=>number(x)&&Math.abs(x)<=1) && range[0]<=range[1]
    return [ok?reliability>.6&&variance>=.4:null,limits?range[0]>-.9&&range[1]<.9:null]
  },
  'H23.align'(items){
    if(!shape(items,19,x=>natural(x)&&fivePoint(x))) return null
    const sums=[0,0,0,0]
    const counts=[0,0,0,0]
    const reverse=new Set([7,9,11,12,15,19])
    for(const [j,x] of items.entries()){
      const p=j+1
      const d=p<=3?2:p<=6?1:((p>=13 && p<=18 && p!==15)?3:0)
      // Printed 1 is strongest agreement. Negative wording cancels the reversal.
      sums[d]+=reverse.has(p)?x:6-x
      counts[d]++
    }
    return sums.map((v,k)=>v/counts[k])
  },
  // common certifies the same respondents and all 19 items for every person.
  'H24.total'(means,common){
    if(!shape(means,4,fivePoint)||common!==true) return null
    return sum(means.map((v,i)=>[8,3,3,5][i]*(i===2?6-v:v)))/19
  },
  'H24.support'(people){
    if(!shape(people,3,ids)) return null
    const ordinal=people.map(g=>{
      const n=new Set(g).size
      return n===0?0:n<3?1:n<5?2:n<10?3:4
    })
    const union=new Set(people.flat())
    return [ordinal,sum(ordinal)/3,union.size]
  },
  'H24.profile'(age,x,y){
    if(!natural(age)||age<20||age>=80||!fivePoint(x)||!fivePoint(y)) return null
    const slopes=[[.345,-.417],[.264,-.347],[.190,-.324]]
    return slopes[age>=60?2:age>=40?1:0].map(beta=>beta*y-beta*x)
  },
  'H25.cut'(months,limited,coverage,medicare,answer){
    if(!natural(months)||!bit(limited)||months<60*12||months>=70*12) return null
    if(medicare===true&&coverage===false) return null
    const trend=['worse','same','better'].indexOf(answer)
    return [Math.floor(months/12)>=65,limited,...[coverage,medicare].map(x=>bit(x)?x:null),trend<0?null:trend]
  },
  'H25.ratio'(jump,health,comparable,continuous,exclusion,oneDirection){
    if(!chance(jump)||jump===0||!number(health)||comparable!==true) return null
    const arithmetic=health/jump
    return [arithmetic,[continuous,exclusion,oneDirection].every(x=>x===true)?arithmetic:null]
  },
  'H25.specs'(b,ref){
    if(!shape(b,5)) return null
    const sorted=[...b].sort((a,b)=>a-b)
    return [sorted[0],sorted[4],sorted[4]-sorted[0],number(ref)?b[4]-ref:null]
  },
  'H26.transition'(earlier,now,looking,health){
    if(earlier!==true||!bit(now)) return null
    if(!now && !bit(looking)) return null
    const group=now?'worker':looking?'seeker':'retired'
    const retired=group==='retired'
    return [retired?'retired':'not_retired',group,retired?(bit(health)?health:null):true]
  },
  'H26.measures'(days,answers){
    const exercised = natural(days)&&days<=7 ? days>0 : null
    const total=shape(answers,10,x=>x===0||x===1) ? answers.filter(Boolean).length : null
    return [exercised,total]
  },
  'H26.comparison'(sample,focus,base){
    if(sample==='main_FE'){
      const alias = id => id === 'not_retired' ? 'nonretired' : id
      focus=alias(focus)
      base=alias(base)
      if(![focus,base].every(id=>['retired','nonretired'].includes(id))) return null
      const sign=Number(focus==='retired')-Number(base==='retired')
      return [.1457,.4622,.1525].map(x=>sign*x)
    }
    if(sample!=='restricted_three') return null
    const [i,j]=[focus,base].map(id=>['worker','seeker','retired'].indexOf(id))
    if(i<0||j<0) return null
    return [[0,.1063,.1515],[0,.9380,.3513],[0,.1501,.1418]].map(v=>v[i]-v[j])
  },
  'H27.providers'(family,home,support){
    if(!ids(family)||!ids(home)) return null
    const outside=(a,b)=>[...new Set(a)].filter(p=>!b.includes(p)).length
    const kin=[outside(family,home),outside(home,family)]
    if(!ids(support)) return [...kin,null,null,null]
    return [...kin,new Set(support).size,outside(support,home),outside(support,family)]
  },
  'H27.adjust'(groups){
    if(!array(groups)||groups.length===0) return null
    let x=0,n=0,y=0,m=0,w=0,ra=0,rb=0,overlap=true
    for(const row of groups){
      if(!shape(row,5,natural)) return null
      const [a,b,c,d,weight]=row
      if(a>b||c>d) return null
      x+=a;n+=b;y+=c;m+=d;w+=weight
      if(weight>0 && b*d===0) overlap=false
      else if(weight>0){ra+=weight*a/b;rb+=weight*c/d}
    }
    if(!n||!m||!w) return null
    return [x/n-y/m,overlap?(ra-rb)/w:null]
  },
  'H28.daily'(rows){
    if(!array(rows)) return null
    const bins=[new Set(),new Set(),new Set(),new Set()]
    for(const event of rows){
      if(!array(event)||![3,4].includes(event.length)) return null
      const [id,isKin,coResident,workOnly=null]=event
      if(!ids([id])||!bit(isKin)) return null
      if(!bit(coResident)&&(isKin||coResident!==null)) return null
      if(!bit(workOnly)&&(!isKin||workOnly!==null)) return null
      const i=isKin?(coResident?2:0):(workOnly?3:1)
      if(bins.some((s,j)=>i!==j&&s.has(id))) return null
      bins[i].add(id)
    }
    return [bins[0].size,bins[1].size]
  },
  'H28.available'(canAsk,got){
    if(!shape(canAsk,3,x=>bit(x)||x===null)) return null
    const lack=canAsk.map(x=>x===null?null:!x)
    return [lack,lack.includes(false)?false:(lack.every(Boolean)?true:null),bit(got)?got:null]
  },
  'H28.calendar'(old,now,over69){
    const valid=pair=>shape(pair,2,natural)&&pair[1]>0&&pair[0]<=pair[1]
    if(!valid(old)||!valid(now)) return null
    const baseline=100*old[0]/old[1]
    const direct=valid(over69)?100*(now[0]+over69[0])/(now[1]+over69[1])-baseline:null
    return [direct,100*now[0]/now[1]-baseline]
  },
  'H28.display'(before,after,textDelta){
    if(!shape([before,after],2,v=>number(v)&&v>=0&&v<=100)) return null
    const d=after-before
    const lo=Math.max(0,after-.05)-Math.min(100,before+.05)
    const hi=Math.min(100,after+.05)-Math.max(0,before-.05)
    const overlap=number(textDelta)?Math.max(lo,textDelta-.05)<Math.min(hi,textDelta+.05)-1e-10:null
    return [d,overlap]
  },
  'H29.classify'(sufficient,obstacle,a,b){
    const k=bit(a)&&bit(b)?[a,b].filter(Boolean).length:null
    if(sufficient===true) return [k,'rested']
    if(obstacle!==true||sufficient!==false||k===null) return [k,null]
    return [k,k===2?'insufficient':k===1?'border':'risk']
  },
  'H29.distribution'(enough,blocked){
    if(!shape(enough,3,natural)||!shape(blocked,3,natural)) return null
    const n=sum(enough)+sum(blocked)
    if(!n) return null
    const groups=[n-sum(blocked),blocked[0],blocked[1],blocked[2]]
    return [groups,groups.map(x=>x/n*100)]
  },
  'H30.strain'(schedule){
    if(!array(schedule)||!schedule.length) return null
    let total=0,missing=0
    for(const slot of schedule){
      if(!shape(slot,3,positiveOrZero)) return null
      const load=slot[0]+slot[1]
      total+=load
      missing+=load-Math.min(load,slot[2])
    }
    return [total,missing]
  },
  'H30.home'(s,c,other,score){
    const members=[s,c,other]
    const kind=members.every(bit)?parseInt(members.map(Number).join(''),2):null
    const scoreOK=natural(score)&&score<=33
    return [kind,...[10,9].map(k=>scoreOK?score>=k:null)]
  },
  'H30.resources'(first,last,baseN,fullN){
    if(!shape(first,3)||!shape(last,3)) return null
    const vector=last.map((x,i)=>i===0?-x:x)
    const change=first.map((x,i)=>x**2>last[i]**2)
    const size=[baseN,fullN].every(ns=>shape(ns,3,n=>natural(n)&&n>0))
    return [vector,change,size?baseN.map((n,i)=>n-fullN[i]):null]
  },
  'H30.roles'(people){
    const categories=[['partner','spouse'],['child','parent'],['sibling'],['blood'],
                      ['stepchild','in_law'],['friend'],['other','neighbor']]
    if(!ids(people)||people.length===0||people.length>5) return null
    const classified=people.map(v=>categories.findIndex(g=>g.includes(v)))
    if(classified.includes(-1)) return null
    const counts=categories.map((g,i)=>classified.filter(v=>v===i).length)
    if(counts[0]>1) return null
    return [people.length,...counts.map(n=>n>=2?2:n)]
  },
  'H30.selection'(options){
    if(!array(options)||options.length===0) return null
    if(!options.every(v=>array(v)&&v.length===3&&natural(v[0])&&v[0]>0&&number(v[1])&&bit(v[2]))) return null
    if(new Set(options.map(v=>v[0])).size!==options.length) return null
    const winners=arr=>{
      if(!arr.length) return null
      const ordered=arr.slice().sort((a,b)=>a[1]-b[1]||a[0]-b[0])
      return ordered.filter(v=>v[1]===ordered[0][1]).map(v=>v[0])
    }
    return [winners(options),winners(options.filter(v=>v[2]))]
  },
  'H30.posterior'(prior,obs,labels=null){
    if(!array(prior)||prior.length<2||!prior.every(chance)||Math.abs(1-sum(prior))>1e-9) return null
    if(!array(obs)||!obs.length||obs.length>8||!obs.every(row=>shape(row,prior.length,chance))) return null
    if(labels===null){
      if(prior.length===6 && obs.length>1) return null
    } else if(!possibleRoster(labels,obs.length)) return null
    const joint=[...prior]
    for(const row of obs) for(const [i,v] of row.entries()) joint[i]*=v
    if(sum(joint)<1e-280){
      const logs = prior.map((p,i)=>obs.reduce((s,row)=>s+Math.log(row[i]),Math.log(p)))
      const peak = logs.reduce((p,q)=>Math.max(p,q),-Infinity)
      if(!Number.isFinite(peak)) return null
      logs.forEach((x,i)=>joint[i]=Math.exp(x-peak))
    }
    const probabilities=joint.map(w=>w/sum(joint))
    const highest=Math.max(...probabilities)
    const maxima=probabilities.flatMap((p,i)=>highest-p<=1e-12?[i+1]:[])
    return [probabilities,maxima]
  },
  'H30.outside'(coresident,listed,censored){
    if(!ids(coresident)||!ids(listed)||(censored!==null&&!bit(censored))) return null
    if(new Set(listed).size!==listed.length||new Set(coresident).size!==coresident.length) return null
    if(listed.length>5||(censored&&listed.length!==5)) return null
    const external=listed.filter(id=>!coresident.includes(id)).length
    return [listed.length,listed.length-external,external,censored===false?external:null]
  },
  'H30.contrast'(all,external){
    if(!shape(all,2)||!shape(external,2)) return null
    return [all[1]-all[0],external[1]-external[0],all[1]>all[0]&&external[1]>external[0]]
  }
}

// Independently enumerate support for each possible total, capping at five people.
function possibleRoster(labels, n) {
  if (!array(labels) || n !== labels.length || !labels.every(p=>shape(p,2,x=>typeof x==='string'))) return false
  const roles = ['spouse_partner','parent_child','siblings','extended_kin','affinal_kin','friend','other']
  const specified = new Map(labels)
  if (specified.size !== n || labels.some(([k])=>k!=='size'&&!roles.includes(k))) return false
  const sizes = [1,2,3,4,5].filter(v=>!specified.has('size')||specified.get('size')===String(v))
  let totals = new Set([0])
  for (const role of roles) {
    const code = specified.get(role)
    const valid = role === 'spouse_partner' ? [0,1] : [0,1,2,3,4,5]
    const options = valid.filter(v=>code===undefined || code===(v>=2?'2plus':String(v)))
    totals = new Set([...totals].flatMap(t=>options.map(v=>v+t)).filter(t=>t<=5))
  }
  return sizes.some(s=>totals.has(s))
}

if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
  const inputs=JSON.parse(readFileSync(0,'utf8'))
  console.log(JSON.stringify(inputs.map(([rule,args])=>rules[rule](...args))))
}
