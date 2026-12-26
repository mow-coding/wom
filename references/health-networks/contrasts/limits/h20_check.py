# SPDX-License-Identifier: Apache-2.0
"""Checks of H20 model changes, reported conclusions and rounding bounds."""
from fractions import Fraction as Q
from itertools import product


def verify_h20(inputs, test, read):
    rows = inputs["H20"]
    rmse, reports = read("H20", "rmse"), read("H20", "tests")
    inputs["nested"] = dict(values=rows, rmse=rmse, reports=reports)
    periods = "pre_gt7 pre_3_7 pre_1_3 pre_le1 post_le1 post_1_3 post_3_7 post_gt7".split()
    # A coefficient's stars do not determine the test of a difference.
    table = {(int(r["model"]),r["term"],r["contrast_group"]): r for r in rows}
    assert len(table) == len(rows) == 79
    for (m,t,p), x in table.items():
        assert (x["page"],x["table"]) == (("1027","2") if m<=4 else ("1030","3"))
        assert x["stars"] in ("","*","**","***")
    for m in (5,6):
        assert table[m,"men","pre_gt7"]["stars"]==""
    assert table[2,"main","post_3_7"]["stars"]=="*"
    assert table[3,"main","post_3_7"]["stars"]==""
    errors = {int(r["model"]):Q(r["rmse"]) for r in rmse}
    assert len(rmse)==8 and len(reports)==20
    assert [errors[m]*1000 for m in range(1,9)] == [1145,1145,1155,1145,1117,1105,1193,1185]

    # Including both ends of every rounding interval, independently enumerate
    # 16 corners. The implementation computes extrema directly by monotonicity.
    half = Q(1,2000)
    def variance(sf, sr, n, d):
        return sf**2 - sr**2*n**2/d**2

    # Textual claims are checked separately from the arithmetic.
    sig = ("significant","<0.05")
    ns = ("not_significant",None)
    dec = ("significant_decrease","<0.001")
    conflict = ("excluded_in_prose","<0.05")
    patterns = {
        (1,2,"main"): [None]*3+[sig]+[None]*4,
        (2,3,"main"): [None]*6+[ns,ns],
        (2,3,"interaction"): [None]*7+[ns],
        (5,6,"men"): [sig]+[ns]*7,
        (7,8,"women"): [dec,conflict,dec,dec,sig,ns,ns,ns]
    }
    results = {}
    for (i,j,t), entries in patterns.items():
        f,r = (i,j) if i==2 else (j,i)
        for p, stated in zip(periods,entries,strict=True):
            v = test("nested","nested",i,j,t,p)
            results[i,j,t,p] = v
            expected = None if stated is None else dict(
                page="1028" if i<=2 else "1029",prose=stated[0],p=stated[1])
            assert v["author_report"]==expected, (i,j,t,p)
            a = v["arithmetic"]
            assert a["full_model"]==f
            assert Q(str(a["change"]))==Q(table[j,t,p]["estimate"])-Q(table[i,t,p]["estimate"])
            for key,n,d in (("direct",f,r),("reciprocal",r,f)):
                args = (Q(table[f,t,p]["se"]),Q(table[r,t,p]["se"]),errors[n],errors[d])
                corners = [variance(*(x+e for x,e in zip(args,offsets)))
                           for offsets in product((-half,half),repeat=4)]
                bounds = [Q(*a[key][k]) for k in ("lower","printed","upper")]
                assert bounds==[min(corners),variance(*args),max(corners)]
                if i == 1:
                    assert bounds[0] > 0
                else:
                    assert bounds[2] < 0
            assert (v["difference_test"] is None)==(i!=1)
    assert results[1,2,"main","pre_le1"]["difference_test"]["approx_abs_ratio"]==2.105514
    assert results[5,6,"men","pre_gt7"]["arithmetic"]["change"]==.063
    assert results[7,8,"women","pre_3_7"]["arithmetic"]["change"]==-.056
    assert results[2,3,"interaction","post_le1"]["arithmetic"]["change"]==.027

    for invalid in [(3,2,"main","pre_le1"), (2,4,"interaction","pre_1_3"),
                    (1,2,"interaction","pre_le1"), (5,6,"women","pre_gt7"), (7,8,"women","stable")]:
        assert test("nested","nested",*invalid) is None

    # Author statements survive invalid arithmetic inputs. Conversely, removal
    # of a report must not turn the absence of evidence into nonsignificance.
    args = (5,6,"men","pre_gt7")
    target = results[args]
    def run(name, **changes):
        inputs[name] = {**inputs["nested"], **changes}
        return test("nested",name,*args)
    def replace(seq,row,**changes):
        return [dict(x,**changes) if x is row else x for x in seq]
    selected = table[6,"men","pre_gt7"]
    model6 = next(r for r in rmse if r["model"]=="6")
    for case in [
        run("no_rmse",rmse=[r for r in rmse if r is not model6]),
        run("zero_rmse",rmse=replace(rmse,model6,rmse="0.000")),
        run("repeated_rmse",rmse=rmse+[model6]),
        run("negative_se",values=replace(rows,selected,se="-0.147")),
        run("wrong_term",values=replace(rows,selected,term="main"))
    ]:
        assert case == dict(author_report=target["author_report"],arithmetic=None,difference_test=None)
    report = next(r for r in reports if r["term"]=="men" and r["contrast_group"]=="pre_gt7")
    for case in [run("no_reports",reports=[]),run("duplicate_reports",reports=reports+[report])]:
        assert case==dict(target,author_report=None)
    assert run("stars_added",values=replace(rows,selected,stars="***"))==target
    zero = run("zero_radicand",values=replace(rows,selected,se="0.150"),
               rmse=replace(rmse,model6,rmse="1.117"))
    assert zero["arithmetic"]["direct"]["printed"][0]==0 and zero["difference_test"] is None
    positive = run("changed_se",values=replace(rows,selected,se="0.200"))
    assert positive["author_report"]==target["author_report"] and positive["difference_test"] is not None
    return results
