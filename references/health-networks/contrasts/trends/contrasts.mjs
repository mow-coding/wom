// SPDX-License-Identifier: Apache-2.0
import {rules} from '../../rules/c/rules.mjs'
const whole = (n, max) => Number.isInteger(n) && n >= 0 && n <= max
const pair = (v,max) => Array.isArray(v) && v.length === 2 && whole(v[0],max) && whole(v[1],max)

export function compare(rows) {
  if (!Array.isArray(rows) || ![1,2].includes(rows.length)) return null
  const result = [0,0,0,0]
  for (const values of rows) {
    if (!Array.isArray(values) || values.length !== 4) return null
    for (const v of values) if (!whole(Math.abs(v),1000) || !Number.isInteger(v)) return null
    const [prev,now,no,yes] = values
    if (prev + yes !== no + now) return null
    const levels = [0, no, prev, prev+yes]
    if (Math.max(...levels)-Math.min(...levels)>1000) return null
    values.forEach((v,i) => { result[i] += v/rows.length })
  }
  const [p,q,r,s] = result.map(Math.abs)
  const strong = p>r && p>s && q>r && q>s
  return [result,(p+q)/2-(r+s)/2,strong]
}

export function printed(enough,barrier,x,y) {
  if (![enough,barrier].every(v=>v===null || typeof v==='boolean')) return null
  if (![x,y].every(v=>v===null || (whole(v,5) && v>0))) return null
  const meets = v => v===null ? null : 6-v >= 3
  return rules['H29.classify'](enough,barrier,meets(x),meets(y))
}

export function strata(a,b,m) {
  if (!pair(a,100) || !pair(b,100) || !whole(m,100)) return null
  const [rested,atRisk] = b
  const excess = atRisk-m
  const deficit = m-a[0]
  return [-deficit,excess,excess+deficit,rested-a[0],atRisk-a[1]]
}

export function risk_gap(v) {
  if (!pair(v,1000)) return null
  const [low,high]=v
  return low-high
}
