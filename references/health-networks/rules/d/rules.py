# SPDX-License-Identifier: Apache-2.0
"""H34. Arithmetic witnesses with two aligned waves. No weights, no inference."""
def integer(x):
    # JSON 2.0 and 2 denote the same count; exclude Python bool explicitly.
    return type(x) in (float, int) and abs(x) <= 10000 and int(x) == x


def counts(before,after):
    if not isinstance(before,list) or not isinstance(after,list) or not before or len(before)!=len(after):
        return None
    if any(not integer(x) or not 1<=x<=10000 for x in before+after):
        return None
    steps=[int(b)-int(a) for a,b in zip(before,after)]
    return [len(steps),sum(steps),sum(z>0 for z in steps),sum(z<0 for z in steps),
            sum(z!=0 for z in steps)]

def strata(first,second,third):
    # Given directions only, determine whether a common sign is entailed.
    vals=[first,second,third]
    if any(not integer(v) or v not in (-1,0,1) for v in vals):
        return None
    return int(vals[0]) if len(set(vals))==1 else "heterogeneous"
