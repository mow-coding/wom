# SPDX-License-Identifier: Apache-2.0
"""H15 site-weighted descriptive statistics and H27 weekly childcare contrasts."""

def integer(x):
    # JSON has one number type. Accept 1 and 1.0 equally, but not true.
    return type(x) is int or (type(x) is float and x.is_integer())


def sites(rows, join_center, park_total):
    if type(join_center) is not bool or not isinstance(rows, list) or not rows:
        return 'invalid'
    seen, buckets = set(), {}
    for row in rows:
        if not isinstance(row, list) or len(row) != 4:
            return 'invalid'
        i, place, n, k = row
        if (not integer(i) or not 1 <= i <= 26 or i in seen or
                place not in ('street', 'park', 'high', 'center') or
                (n is not None and (not integer(n) or not 1 <= n <= 50)) or
                not integer(k) or not 0 <= k <= 6):
            return 'invalid'
        seen.add(i)
        key = 'high' if join_center and place == 'center' else place
        buckets.setdefault(key, []).append((n, k))
    if park_total is not None and ('park' not in buckets or not integer(park_total)
                                   or not 1 <= park_total <= 50):
        return 'invalid'
    result = {}
    for key, observations in buckets.items():
        count = len(observations)
        types = sum(k for n, k in observations)
        over = sum(k >= 3 for n, k in observations)
        observed = [n for n, k in observations if n is not None]
        blank, known = count - len(observed), sum(observed)
        total = None if blank else known
        if key == 'park' and park_total is not None:
            if park_total < known + blank or (not blank and known != park_total):
                return 'invalid'
            total = park_total
        result[key] = [count, types, types/count, over, known, blank,
                       None if total is None else total/count]
    return result


def care(before, after):
    for pair in (before, after):
        if (not isinstance(pair, list) or len(pair) != 2 or
                any(type(x) not in (float, int) or not 0 <= x <= 168 for x in pair)):
            return 'invalid'
    f0, m0 = before
    f1, m1 = after
    return {'gap': [m0-f0, m1-f1], 'change': [f1-f0, m1-m0],
            'growth': [(y-x)/x if x else None for x,y in zip(before,after)],
            'ratio': [m/f if f else None for f,m in (before,after)]}
