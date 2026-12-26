# SPDX-License-Identifier: Apache-2.0
"""H20 Table 2/3. Store reported tests separately from reconstructed arithmetic."""
from math import sqrt
from re import fullmatch


def _parts(standard_full, standard_reduced, rmse_num, rmse_den):
    # All inputs are positive thousandths. Offset one unit after doubling.
    def fraction(offset):
        a = 2 * standard_full + offset
        b = 2 * standard_reduced - offset
        n = 2 * rmse_num - offset
        d = 2 * rmse_den + offset
        return [(a*d)**2 - (b*n)**2, (2000*d)**2]
    return dict(lower=fraction(-1), printed=fraction(0), upper=fraction(1))


def _one(items):
    return items[0] if len(items)==1 else None


def _cell(data, model, term, period):
    page, table = ("1027", "2") if model < 5 else ("1030", "3")
    def fits(row):
        return (row["source_id"], row["model"], row["page"], row["table"]) == (
            "H20", str(model), page, table)
    row = _one([r for r in data["values"] if fits(r) and r["term"]==term
                and r["contrast_group"]==period])
    error = _one([r for r in data["rmse"] if fits(r)])
    if not row or not error:
        return None
    # Only the printed, three-decimal H20 table cells are eligible.
    fields = [row["estimate"], row["se"], error["rmse"]]
    if not all(isinstance(x, str) and fullmatch(r"-?[0-9][.][0-9]{3}", x) for x in fields):
        return None
    estimate, se, rmse = (int(x.replace(".", "")) for x in fields)
    return (estimate, se, rmse) if min(se, rmse)>0 else None


def nested(data, first, second, term, period):
    """Use display order for the change and covariate inclusion for the variance."""
    pairs = {(1,2): ("main",), (2,3): ("main","interaction"), (5,6): ("men",), (7,8): ("women",)}
    if type(first) is not int or type(second) is not int or term not in pairs.get((first,second), ()):
        return None
    if period not in ("pre_gt7","pre_3_7","pre_1_3","pre_le1","post_le1","post_1_3","post_3_7","post_gt7"):
        return None
    page = "1028" if first < 5 else "1029"
    report = _one([r for r in data["reports"] if
                   (r["source_id"], r["page"], r["from_model"], r["to_model"], r["term"], r["contrast_group"])
                   == ("H20", page, str(first), str(second), term, period)])
    author = None if not report else dict(page=page, prose=report["prose"], p=report["printed_p"] or None)
    result = dict(author_report=author, arithmetic=None, difference_test=None)
    a, b = (_cell(data, model, term, period) for model in (first,second))
    if not a or not b:
        return result
    full, reduced = (a,b) if first==2 else (b,a)
    delta = b[0]-a[0]
    direct = _parts(full[1], reduced[1], full[2], reduced[2])
    reciprocal = _parts(full[1], reduced[1], reduced[2], full[2])
    # Bounds are exact numerator/denominator pairs in squared CES-D points.
    result["arithmetic"] = dict(full_model=first if first==2 else second,
                                change=delta/1000, direct=direct, reciprocal=reciprocal)
    num, den = direct["printed"]
    if num > 0:
        # No p-value or reference distribution is inferred.
        result["difference_test"] = dict(approx_abs_ratio=round(abs(delta)/1000/sqrt(num/den), 6))
    return result
