# SPDX-License-Identifier: Apache-2.0
"""Offline H08/H09/H12/H20 checks. Use --study H20 to inspect one set of results."""
import argparse
import csv
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
import subprocess

import compare
from h20_check import verify_h20
from nested import nested

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run without -O to enable the checks.")
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("--study", choices=["H08","H09","H12","H20"])
args = cli.parse_args()
sources = json.loads((HERE/"sources.json").read_text(encoding="utf-8"))


def read(study, name="values"):
    with (HERE / f"{study}-{name}.tsv").open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


inputs = json.loads((HERE / "printed.json").read_text(encoding="utf-8-sig"))
inputs["H20"] = read("H20")
cases = []
answers = []


def test(name, source, *args):
    cases.append([name, source, args])
    rule = nested if name=="nested" else getattr(compare, name)
    value = rule(*([inputs[source]] if source else []), *args)
    answers.append(value)
    return value


# H08. Compare all distinct ordered pairs of assigned protocols.
assert inputs["H08"]["nonreturn_pct"][0] == 9.49
assert inputs["H08"]["nonreturn_pct"][1] == 16.94
assert inputs["H08"]["nonreturn_pct"][5] == 14.81
pairs = {(i, j): test("path", "H08", i, j) for i, j in permutations(range(1, 7), 2)}
for (i,j), r in pairs.items():
    assert r["delta_pp"] == -pairs[j,i]["delta_pp"]
    assert r["watch"] == (i in (2,6)) and r["global_p"] == .011
    assert r["scheffe_p_below"] == pairs[j,i]["scheffe_p_below"]
    assert (r["vs_1_p"] is None) == (1 not in (i,j))
assert pairs[2,1]["delta_pp"] == 7.45 and pairs[2,1]["vs_1_p"] == .021
assert pairs[6,1]["delta_pp"] == 5.32 and pairs[6,1]["vs_1_p"] == .094
assert pairs[2,1]["vs_overall_pp"] == 5.57 and pairs[6,1]["vs_overall_pp"] == 3.44
assert {(i,j): r["scheffe_p_below"] for (i,j), r in pairs.items()
        if r["watch"] and r["scheffe_p_below"]} == {(2,3):.02,(2,4):.02,(2,5):.02,(6,3):.05,(6,4):.05}
for a,b in ((1,1),(0,2),(1,7),(True,2),(None,1)):
    assert test("path","H08",a,b) is None

# H09. A marginal mark is not a deficit at .05. No marks do not establish equality.
assert test("child","H09",True) == dict(reference="partner_only", gains=[], losses=["disorder","income"],
                                         marginal=["network"], hypothesis=None)
assert test("child","H09",False) == dict(reference="alone", gains=[], losses=[], marginal=[], hypothesis=None)
for bad in (None,0,"0"):
    assert test("child","H09",bad) is None

# H12. M3 main associations are conditional. Only the interaction is tested here.
h12 = read("H12")
assert len(h12)==18
displayed = {}
for row in h12:
    predictor, model, side = row["predictor"], int(row["model"]), row["contrast"]
    assert (row["id"],row["page"],row["table"]) == ("H12","268","2")
    assert side in ("within","between") and float(row["SE"])>0
    displayed[predictor,model,side] = float(row["IRR"]),row["mark_printed"]
assert len(displayed)==18
conflict = sources["H12"]["conflict"]
assert displayed[conflict["predictor"],conflict["model"],conflict["contrast"]][1]==conflict["table_mark"]
assert conflict["text_p"] == .66 and conflict["exact_p_resolved"] is False
assert displayed["inbound_only",1,"within"] == (1.406,"**")
assert displayed["inbound_only",1,"between"] == (2.175,"**")
assert displayed["outbound_only",2,"within"] == (1.241,"†")
assert all(mark=="" for (p,_,_),(_,mark) in displayed.items() if p.endswith("_x_esteem"))
directions = {}
for row in h12:
    p,m,c = row["predictor"], row["model"], row["contrast"]
    interaction = p in ("inbound_x_esteem","outbound_x_esteem","both_x_esteem")
    if not (interaction or (m in ("1","2") and p in ("inbound_only","outbound_only","both"))):
        continue
    assert row["table"] == "2" and row["page"] == "268"
    directions[p,m,c] = test("theory",None,float(row["IRR"]),row["mark_printed"],interaction)
assert len(directions)==18 and list(directions.values()).count("insufficient_at_05")==14
assert {key for key,v in directions.items() if v=="strain_direction"} == {
    ("inbound_only",m,c) for m in ("1","2") for c in ("within","between")}
for x,mark,interaction,expected in [
    (.7,"*",False,"support_or_control_direction"),(.7,"*",True,"ratio_decreases"),
    (1.2,"*",True,"ratio_increases"),(1.2,"†",False,"insufficient_at_05"),
    (1.2,"",False,"insufficient_at_05"),(1.2,None,False,None),(1,"*",False,None),
    (-1,"**",False,None),(True,"**",False,None),(1.406,"**",None,None)]:
    assert test("theory",None,x,mark,interaction)==expected

# H20. The reference change and control change are distinct contrasts.
# M2 estimate, SE, stars; M3 estimate, SE, stars; M3 minus M2 (CES-D points).
model_pairs = {
    "pre_gt7":  (.005,.149,"", .101,.158,"", .096),
    "pre_3_7":  (.103,.135,"", .171,.144,"", .068),
    "pre_1_3":  (.127,.151,"", .160,.159,"", .033),
    "pre_le1":  (.442,.211,"*", .537,.219,"*", .095),
    "post_le1": (.448,.186,"*", .475,.193,"*", .027),
    "post_1_3": (.013,.154,"", .032,.162,"", .019),
    "post_3_7": (-.251,.158,"", -.206,.167,"", .045),
    "post_gt7": (-.515,.184,"**", -.436,.193,"*", .079)
}
source = inputs["H20"]
assert len(source)==79 and len({(r["table"],r["model"],r["term"],r["contrast_group"]) for r in source})==79
assert len([r for r in source if r["model"]=="3" and r["term"]=="interaction"])==8
for p,(a,a_se,a_mark,b,b_se,b_mark,delta) in model_pairs.items():
    controls = test("models","H20",p,2,3)
    assert controls == dict(change="controls", reference="stable",
                            full=a, full_se=a_se, full_mark=a_mark,
                            reduced=b, reduced_se=b_se, reduced_mark=b_mark,
                            reduced_minus_full=delta, difference_test=None), p
    ref = test("models","H20",p,2,4)
    if p=="pre_le1":
        assert ref is None
        continue
    assert ref["change"]=="reference" and abs(ref["rebased"]-ref["printed"]) < .00101
    if p=="post_le1":
        assert [ref[x] for x in ("stable","rebased","printed","se","mark")]==[.448,.006,.006,.265,""]
for a,b in ((3,4),(2,2),(2,6),(4,3)):
    assert test("models","H20","post_le1",a,b) is None
assert test("models","H20","unknown",2,3) is None

# Other cells and duplicate rows cannot stand in for the missing estimate.
row = next(r for r in source if r["model"]=="3" and r["contrast_group"]=="post_le1")
rest = [r for r in source if r is not row]
for key, replacements in {
    "omitted": [], "duplicate": [row,dict(row,estimate="0.006")],
    "other_study": [dict(row,source_id="H21")], "other_page": [dict(row,page="1030")],
    "other_table": [dict(row,table="3")], "other_term": [dict(row,term="main")]
}.items():
    inputs[key] = rest+replacements
    assert test("models",key,"post_le1",2,3) is None

results = verify_h20(inputs, test, read)
conflict = sources["H20"]["conflict"]
report = results[conflict["from_model"],conflict["to_model"],conflict["term"],conflict["period"]]["author_report"]
assert report["prose"]==conflict["prose"] and report["p"]==conflict["printed_p"]
assert conflict["resolved"] is False

run = subprocess.run(["node",str(HERE/"compare.mjs")],text=True,encoding="utf8",
                     input=json.dumps(dict(inputs=inputs,cases=cases)),capture_output=True,check=True)
actual = json.loads(run.stdout)
assert len(actual)==len(answers)
for case, expected, result in zip(cases, answers, actual):
    assert expected == result, (case,expected,result)
if args.study:
    studies = {
        "H08": [dict(target=i,reference=j,**v) for (i,j),v in pairs.items()],
        "H09": [dict(partner=partner,**compare.child(inputs["H09"],partner)) for partner in (True,False)],
        "H12": [dict(predictor=p,model=m,contrast=c,decision=v,
                     irr=displayed[p,int(m),c][0],mark=displayed[p,int(m),c][1])
                for (p,m,c),v in directions.items()],
        "H20": [dict(from_model=i,to_model=j,term=t,period=p,**v)
                for (i,j,t,p),v in results.items()]
    }
    payload = dict(study=args.study,source=sources[args.study],results=studies[args.study])
    if args.study=="H20":
        payload["reference_changes"] = [
            dict(period=p,**compare.models(source,p,2,4)) for p in model_pairs if p!="pre_le1"
        ]
    print(json.dumps(payload,indent=2))
else:
    print("H08/H09/H12/H20", len(cases), "per language", dict(Counter(case[0] for case in cases)))
