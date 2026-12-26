# SPDX-License-Identifier: Apache-2.0
"""Compare explicit Lean evidence with the current source and selected Python cases."""
import argparse
import hashlib
import json
from itertools import product
from pathlib import Path
import re
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "Health.lean"
REPORT = HERE / "run.json"
MUTATIONS = {
    "agreement_direction": ("6 - printed x", "printed x"),
    "omit_quartic": ("spread 79 450 1090 1252 932", "spread 79 450 1090 1090 932"),
    "work_is_private": ("| .privateOther => (0,1)", "| .privateOther => (0,1)\n  | .workOnly => (0,1)"),
    "neutral_insufficient": ("Nat.ble (printed x) 3", "Nat.ble (printed x) 2"),
    "web_wrong_item": ("(not (enough first))", "(not (enough _second))")
}


def sha(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def witnesses():
    """Construct 566 ground propositions from finite Python rules and printed cells.

    The item order is H23 appendix 1. H24 requires the same respondents and
    complete responses to all 19 items. H29 permits missing flags in Lean,
    while the integer projection accepts observed binary flags only.
    """
    rules = runpy.run_path(str(HERE.parent / "portable" / "spec.py"))
    names = ["", ".one", ".two", ".three", ".four", ".five"]

    def flag(b):
        return "none" if b is None else f"(some {str(b).lower()})"

    cases = {"H23_H24": [], "H25": [], "H28": [], "H29": [], "H31": []}
    groups = ((7, 8, 9, 10, 11, 12, 15, 19), (4, 5, 6), (1, 2, 3), (13, 14, 16, 17, 18))
    assert sorted(i for group in groups for i in group) == list(range(1, 20))
    for i, r in product(range(1, 20), range(1, 6)):
        sums = [sum(rules["h23"](j, r if j == i else 3) for j in group) for group in groups]
        total = rules["h24"](*sums)
        q = f"(fun i => if Nat.beq i {i} then {names[r]} else .three)"
        cells = ",".join(map(str, sums))
        cases["H23_H24"].append(f"example : Scale.align {q} = ⟨{cells}⟩ ∧ "
            f"Scale.total true (Scale.align {q}) = some {total} := ⟨rfl,rfl⟩")

    # H25, tables 8, 5 and 9, in units of 1/10,000. With and without
    # functional limitations. The calculation tests rounding, not estimation.
    for t8, den, rep in [((79, 450, 1090, 1252, 932), 882, 10272),
                         ((186, 93, 341, 184, 196), 1063, 1749)]:
        value = rules["h25"](*t8)
        args = " ".join(map(str,t8))
        num = t8[-1]
        cases["H25"].append(f"example : Specification.spread {args} = {value} := rfl")
        cases["H25"].append(f"example : Specification.separated {num} {den} {rep} := by unfold Specification.separated; decide")

    def code(b):
        return 2 if b is None else int(b)

    for kin, home, work in product((True,False), (None,True,False), (None,True,False)):
        contact = rules["h28"](int(kin), code(home), code(work))
        expression = f"Contact.classify {str(kin).lower()} {flag(home)} {flag(work)}"
        if contact == 99:
            proof = f"example : {expression} = none := rfl"
        else:
            role = (".cohabitingKin" if home else ".kin") if kin else (".workOnly" if work else ".privateOther")
            a, b = [(0, 0), (1, 0), (0, 1)][contact]
            proof = f"example : {expression} = some {role} ∧ Contact.counts {role} = ({a},{b}) := ⟨rfl,rfl⟩"
        cases["H28"].append(proof)

    def available(x):
        return "none" if x is None else f"(some (Rest.enough {names[x]}))"

    labels = ("none", "some .rested", "some .insufficient", "some .border", "some .risk")
    for e, b, x, y in product((None,False,True), (None,False,True), [None,*range(1,6)], [None,*range(1,6)]):
        if e is None or b is None:
            # The partial-information rule gives priority to an explicit
            # report of sufficient rest, even when the barrier is unknown.
            index = int(e is True)
        else:
            index = rules["h29"](int(e), int(b), x or 0, y or 0)
        result = labels[index]
        cases["H29"].append(f"example : Rest.label {flag(e)} {flag(b)} {available(x)} {available(y)} = {result} := rfl")

    for x, y, z in product(range(1,6), repeat=3):
        result = str(rules["h31"](x, z) == 2).lower()
        cases["H31"].append(f"example : Rest.webRisk {names[x]} {names[y]} {names[z]} = {result} := rfl")
    return cases


def lean_run(exe, source, names, examples):
    def execute(text):
        return subprocess.run([exe,"--stdin"],input=text,encoding="utf8",capture_output=True,
                              cwd=HERE,timeout=90)
    version = subprocess.check_output([exe,"--version"],encoding="utf8",timeout=20).strip()
    result = execute(source+"\n"+examples)
    assert result.returncode == 0, (result.stdout[:1200],result.stderr[:300])
    lines = result.stdout.splitlines()
    for name in names:
        assert f"'{name}' does not depend on any axioms" in lines, name
    assert len(lines) == len(names) and not result.stderr
    errors = {}
    for key,(old,new) in MUTATIONS.items():
        assert source.count(old)==1
        mutated = execute(source.replace(old,new))
        assert mutated.returncode == 1 and "error:" in mutated.stdout, (key,mutated.stdout[:400])
        errors[key] = next(s for s in mutated.stdout.splitlines() if "error:" in s)
    return dict(version=version, exit_code=result.returncode, axiom_report=lines, rejected=errors)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    cli = argparse.ArgumentParser()
    cli.add_argument("--lean",help="Local Lean 4 executable. Omit to verify the saved report only.")
    cli.add_argument("--record",action="store_true")
    args = cli.parse_args()
    if args.record and not args.lean:
        cli.error("recording requires --lean")
    source = SOURCE.read_text(encoding="utf8")
    names = []
    for ns,block in re.findall(r"namespace (Scale|Rest|Specification|Contact)\n(.*?)\nend \1",source,re.S):
        names += ["Wom."+ns+"."+n for n in re.findall(r"^theorem (\w+)",block,re.M)]
    assert len(names) == len(re.findall(r"^theorem ",source,re.M)) == 26
    cases = witnesses()
    lines = ["#print axioms "+name for name in names] + ["namespace Wom"]
    examples = "\n".join(lines+[s for group in cases.values() for s in group]+["end Wom"])
    keys = dict(source_sha256_lf=sha(source),examples_sha256_lf=sha(examples),
                mutations_sha256=sha(json.dumps(MUTATIONS,sort_keys=True)),
                case_counts={k:len(v) for k,v in cases.items()})
    assert sum(keys["case_counts"].values()) == 566
    if args.lean:
        run = lean_run(args.lean,source,names,examples)
        if args.record:
            REPORT.write_bytes((json.dumps({**keys,**run},ensure_ascii=False,indent=2)+"\n").encode("utf8"))
    else:
        run = json.loads(REPORT.read_text(encoding="utf8"))
        assert all(run[k]==v for k,v in keys.items()) and run["exit_code"]==0
        assert run["axiom_report"] == [f"'{s}' does not depend on any axioms" for s in names]
        assert set(run["rejected"])==set(MUTATIONS) and all("error:" in e for e in run["rejected"].values())
    print("Lean", "executed" if args.lean else "saved report only",len(names),"theorems,",
          sum(keys["case_counts"].values()),"cross-checks,",len(MUTATIONS),"rejected mutations")


if __name__=="__main__":
    main()
