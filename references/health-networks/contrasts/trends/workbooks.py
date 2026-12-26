# SPDX-License-Identifier: Apache-2.0
"""Read agency workbooks supplied locally. Keep calculated differences, not worksheets."""
import csv
import io
from decimal import Decimal
from itertools import product

def exact(cell, scale):
    v=Decimal(str(cell.value))*scale
    if v!=int(v):raise ValueError(cell.coordinate)
    return int(v)

def derive(b):
    out=io.StringIO()
    wr=csv.writer(out, delimiter='\t',lineterminator='\n')
    wr.writerow(('outcome','indicator','sex','sheet','cells','with_minus_without_2019','with_minus_without_2020','change_without','change_with'))
    for sheet,first,outcome in [(29,15,'satisfaction'),(30,15,'happiness'),(31,15,'worry'),(31,27,'depression'),(32,15,'meaning')]:
        ws=b['그림'+str(sheet)]
        for (name,col),(sex,r) in product([('activity',17),('contact',21),('support',25)],[('M',first),('F',first+6)]):
            a,before,c,d=[cell for row in ws.iter_rows(min_row=r,max_row=r+1,min_col=col,max_col=col+1) for cell in row]
            area=a.coordinate+':'+d.coordinate
            values=[exact(t,100) for t in (a,before,c,d)]
            assert all(0<=x<=1000 for x in values)
            x,y,u,v=values
            wr.writerow([outcome,name,sex,ws.title,area,u-x,v-y,y-x,v-u])
    return out.getvalue()

def h29(b):
    def rect(name, area,scale=10):
        return [[exact(c,scale) for c in row]for row in b[name][area]]
    return {'by_capacity':rect('표2','D15:F16',1),
            'by_group_tenths':[v[0] for v in rect('그림27','Q14:Q17')],
            'low_high_risk_tenths':[rect('그림28','T21:T25')[i][0]for i in [0,4]],
            'by_outcome_tenths':{name:[values[0][:2],values[4][:2],values[0][2]]
            for name,num in [('happiness',29),('satisfaction',30)]
            for values in [rect('그림'+str(num),'Q21:S25')]}}
