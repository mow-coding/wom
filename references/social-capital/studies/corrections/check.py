"""Small conditional calculations, not fits of the published models."""
from math import exp, isclose, isfinite
from pathlib import Path
import json
import subprocess


def increment(reduced, full, *, same_rows=True, same_outcome=True,
              nested=True, ordinary_r2=True):
    """Unweighted OLS with an intercept, nonconstant outcome, identical rows."""
    if not all((same_rows, same_outcome, nested, ordinary_r2)):
        raise ValueError("incomparable models")
    for r in (reduced, full):
        if type(r) not in (float, int) or not isfinite(r) or not 0 <= r <= 1:
            raise ValueError("invalid R squared")
    if reduced > full:
        raise ValueError("adding columns cannot lower ordinary in-sample R squared")
    return full - reduced


def organizations():
    # R15. Conditional time multipliers, not hazards. Age 40 is illustrative.
    age = 40
    terms = [.05*(age**2/1000), .001*age**2]
    return {"time": [exp(b) for b in (-.14, .49, -.06, .49-.06, .49-(-.06))],
            "ageTerm": terms,
            "months": [exp(4.76-.06*age+term) for term in terms]}


def health():
    # R32. Keep observed figure estimates distinct from hypothetical risks.
    def apply_rr(base):
        if not 0 < base <= 1/2.44:
            raise ValueError("need a positive baseline and valid comparison risk")
        risk = 2.44*base
        return [risk*100, (risk-base)*100]

    # The multivariable summaries for Tecumseh are ranges, not confidence limits.
    # Differences are (summary endpoint minus figure), not paired estimates.
    rows = [(3.87, 2., 3.), (1.97, 1.5, 2.)]
    for x in (0, .5):
        try:
            apply_rr(x)
        except ValueError:
            continue
        raise ValueError("invalid baseline accepted")
    return {"riskPctAndDifferencePp": [apply_rr(p) for p in (.05, .10)],
            "rangeMinusFigure": [[lo-fig, hi-fig] for fig, lo, hi in rows]}


def compare(expected, actual, where="results"):
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or expected.keys() != actual.keys():
            raise ValueError(where + " keys differ")
        for key in expected:
            compare(expected[key], actual[key], where+"."+key)
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(expected) != len(actual):
            raise ValueError(where + " lengths differ")
        for i, (a, b) in enumerate(zip(expected, actual)):
            compare(a, b, f"{where}[{i}]")
    elif type(actual) not in (int, float) or not isclose(
            expected, actual, abs_tol=1e-12, rel_tol=0):
        raise ValueError(f"{where}: {expected} != {actual}")


def main():
    for a, b, conditions in [
        (.58, .40, {}), (-.01, .58, {}), (.40, 1.01, {}), (None, .58, {}),
        (.40, .58, {"same_rows": False}), (.40, .58, {"same_outcome": False}),
        (.40, .58, {"nested": False}), (.40, .58, {"ordinary_r2": False}),
    ]:
        try:
            increment(a, b, **conditions)
        except ValueError:
            continue
        raise ValueError("invalid comparison accepted")
    values = {"R31_X03": [increment(x, .58) for x in (.40, .55, .58)],
              "R15": organizations(), "R32": health()}
    compare([.18, .03, 0], values["R31_X03"])
    compare([.08, 1.6], values["R15"]["ageTerm"])
    compare([.869, 1.632, .942, 1.537, 1.733], [round(x, 3) for x in values["R15"]["time"]])
    compare([11.47, 52.46], [round(x, 2) for x in values["R15"]["months"]])
    compare([[12.2, 7.2], [24.4, 14.4]], values["R32"]["riskPctAndDifferencePp"])
    compare([[-1.87, -.87], [-.47, .03]], values["R32"]["rangeMinusFigure"])
    js = Path(__file__).with_name("claims.mjs").resolve()
    proc = subprocess.run(["node", str(js)], check=True, stdout=subprocess.PIPE,
                          encoding="utf-8", timeout=15)
    compare(values, json.loads(proc.stdout))
    print(json.dumps(values))
    print("3 paired calculations passed. Each language rejected 10 invalid inputs.")


if __name__ == "__main__":
    main()
