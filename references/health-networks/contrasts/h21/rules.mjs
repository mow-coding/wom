// SPDX-License-Identifier: Apache-2.0
// H21. Coefficients in thousandths, in model order. Null omits an item.
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

const homes = ['couple','couple_plus','alone','without_spouse_plus']
const OMIT = n => Array(n).fill(null)
const models = [
  [23617,-508,-1423,-2108,...OMIT(14)],
  [24264,-492,-168,-719,-365,...OMIT(13)],
  [26103,-327,-115,-587,-288,...OMIT(6),-142,-388,-387,-505,500,-7,313],
  [25149,-316,-166,-668,-281,...OMIT(3),14,null,null,-136,-380,-379,-505,481,44,320],
  [25620,-306,-147,-594,-282,...OMIT(4),230,329,-137,-382,-379,-495,460,-4,305],
  [24681,-295,-197,-674,-275,...OMIT(3),14,232,320,-132,-374,-371,-495,442,48,312],
  [24539,-186,268,-470,-232,-34,-146,-60,14,234,324,-133,-378,-371,-492,438,40,329]
]
const means = [6511,85,71,418,332,24,81,31,29,26]
const limits = [100,6,1,10,5,7,10,1,1,1]
function expect(ok) {
  if (!ok) throw new RangeError('invalid input')
}
function num(x,lo,hi) {
  expect(Number.isInteger(x) && x>=lo && x<=hi)
  return x
}
function vec(v,n) {
  expect(Array.isArray(v) && v.length===n)
  return v
}
function house(spouse,other) {
  if (typeof spouse!=='boolean' || typeof other!=='boolean') return null
  return spouse ? (other ? 'couple_plus' : 'couple') : (other ? 'without_spouse_plus' : 'alone')
}
function clock(year) {
  const t = num(year,2008,2014)-2008
  return [t,[2,null,3,null,4,null,5][t]]
}
function meeting(code) {
  if (code===null) return null
  const n = [730,104,260,24,48,3,7,11,2,0][num(code,1,10)-1]
  return [n/2,Number([1,2,3,5].includes(code))]
}
function activities(flags) {
  const data = vec(flags,7).map(z => z===null ? null : num(z,0,1))
  if (data.includes(null)) return null
  const total = data.filter(x => x===1).length
  return [total,total!==7]
}
function satisfaction(spouse,child) {
  for (const value of [spouse,child]) {
    if (value!==null) expect(num(value,0,100)%10===0)
  }
  return spouse===null || child===null ? null : (spouse+child)/2
}
function assistance(adl,iadl) {
  return [adl,iadl].map((row,j) => {
    const values = vec(row, j===0 ? 7:10).map(z => z===null ? null : num(z,0,2))
    return values.includes(null) ? null : values.reduce((sum,z) => sum+Number(z!==0),0)
  })
}
function scoreband(value) {
  if (value===null) return null
  num(value,0,30)
  return value>=24 ? '24-30' : value>=18 ? '18-23' : '0-17'
}
function denominators(persons,rows,low,subgroup) {
  num(persons,1,1e7)
  num(rows,persons,4*persons)
  num(low,1,rows)
  num(subgroup,0,low)
  return [4*persons,4*persons-rows,Math.round(10000*low/rows),Math.round(10000*subgroup/low)]
}
function covariates(model,home,t,values,scale) {
  const b = models[num(model,1,7)-1]
  const j = homes.indexOf(home)
  expect(j!==-1)
  num(t,0,6)
  const indicators = [1,2,3].map(g => Number(j===g))
  const adjusted = vec(values,10).map((val,k) => {
    if (b[k+8]===null) return 0
    if (val===null && scale===100) return null
    return num(val,k===4 ? scale:0,limits[k]*scale)
  })
  return [1,...indicators,t,...indicators.map(v=>v*t)].map(v=>v*scale).concat(adjusted)
}
function linear(model,home,t,profile100) {
  const X = covariates(model,home,t,profile100,100)
  if (X.includes(null)) return null
  return X.reduce((sum,x,j) => sum+x*(models[model-1][j]??0),0)
}
function figure(home,t) {
  return linear(7,home,t,means)
}
function contrast(model,home,t) {
  const first = (figureFor(home,0)-figureFor('couple',0))
  const slope = figureFor(home,1)-figureFor(home,0)
  const difference = figureFor(home,t)-figureFor('couple',t)
  return [first/100,(slope-figureFor('couple',1)+figureFor('couple',0))/100,difference/100,model===1 ? null : slope/100]
  function figureFor(h,k) {
    return linear(model,h,k,means)
  }
}

// Small synthetic panels only. Center the full design, then solve by partial pivoting.
function solve(A) {
  const n = A.length
  for (let k=0;k<n;k++) {
    let pivot = k
    for (let r=k+1;r<n;r++) if (Math.abs(A[r][k])>Math.abs(A[pivot][k])) pivot=r
    if (Math.abs(A[pivot][k])<1e-9) return null
    const old = A[k]
    A[k]=A[pivot]
    A[pivot]=old
    for (let i=k+1;i<n;i++) {
      const factor = A[i][k]/A[k][k]
      for (let j=k;j<=n;j++) A[i][j] -= A[k][j]*factor
    }
  }
  const beta = new Array(n).fill(0)
  for (let k=n-1;k>=0;k--) {
    let value = A[k][n]
    for (let j=k+1;j<n;j++) value -= A[k][j]*beta[j]
    beta[k] = value/A[k][k]
  }
  return beta.map(x => Math.round(x*1000))
}
function fit(model,rows) {
  const b = models[num(model,1,7)-1]
  expect(Array.isArray(rows) && rows.length>0 && rows.length<=1000)
  const people = new Map()
  for (const row of rows) {
    const [id,year,home,y,inputs] = vec(row,5)
    const [t,wave] = clock(year)
    expect(typeof id==='string' && id.length>0 && wave!==null)
    if (!people.has(id)) people.set(id,new Map())
    const record = people.get(id)
    expect(!record.has(wave))
    const X = covariates(model,home,t,inputs,1).filter((_,j) => j!==0 && b[j]!==null)
    record.set(wave,[...X,num(y,0,30)])
  }
  const p = b.filter(x=>x!==null).length-1
  const equations = Array.from({length:p},()=>Array(p+1).fill(0))
  let singletons = 0
  for (const rec of people.values()) {
    const data = Array.from(rec.values())
    if (data.length===1) singletons++
    const means = data[0].map((_,j)=>data.reduce((sum,row)=>sum+row[j],0)/data.length)
    for (const row of data) {
      const residual = row.map((x,j)=>x-means[j])
      for (let i=0;i<p;i++) {
        for (let j=0;j<=p;j++) equations[i][j] += residual[i]*residual[j]
      }
    }
  }
  return [people.size,rows.length,singletons,solve(equations)]
}
const rules = {house,clock,meeting,activities,satisfaction,assistance,scoreband,denominators,
               contrast,linear,figure,fit}
export function evaluate([name,args]) {
  if (!Object.hasOwn(rules,name)) throw new Error('unknown rule')
  try {
    return rules[name](...args)
  } catch (err) {
    if (err instanceof RangeError) return 'invalid'
    throw err
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.stdout.write(JSON.stringify(JSON.parse(readFileSync(0,'utf8')).map(evaluate)))
}
