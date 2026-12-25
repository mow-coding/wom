# SPDX-License-Identifier: Apache-2.0
"""Compare selected aggregates and fictional scenarios. No original model is refitted."""
from fractions import Fraction as Q
from math import exp, isfinite, log, sqrt


# C09 - Kawachi and Berkman, Table 8-2. Compare C21 Table 3 and C22 Table 5.
def state():
    # Compare printed odds ratios with a common reference. The two model
    # populations and adjustment sets need not be identical.
    gaps = [Q("1.41")-Q("1.19"), Q("1.14")-Q("1.14")]
    minimum = gaps[0] - Q("0.01")  # allow 0.005 rounding on each side
    assert gaps == [Q(".22"), 0] and minimum == Q(".21")
    # C22: only for a simple intercept model with ordinary errors, 39 states.
    t = -83.17 / 24.24
    corr = t / sqrt(t*t+37)
    assert round(corr, 5) == -.49130
    return {"example": {"differences": gaps, "minimum_first": minimum},
            "conditional_r": corr}


# C23 - Sampson, pp. 156, 168. Printed totals and hypothetical opportunities to intervene.
def neighborhood():
    first = (8782, 8732)
    second = 3105
    gap = first[0] - first[1]
    assert gap == 50
    # Two fictional extremes for independent cross sections. No known
    # finite sampling frame or person-level matches are imposed.
    ratios = [second / n for n in first]
    a = set(range(first[0]))
    overlaps = [len(a & set(range(i, i+second))) for i in (first[0], 0)]
    assert overlaps == [0, second]
    # No intervention observed. No opportunity makes the fraction undefined.
    rates = [0/n if n else None for n in (0, 4)]
    assert rates == [None, 0]
    return {"example": {"printed_gap": gap, "intervention_rates": rates},
            "source_sizes": [*first, second], "size_ratios": ratios, "possible_overlap": overlaps}


# C10 - Kim et al., Table 5. Published coefficients. Assumed estimator correlations.
def contrast():
    # Dependence of coefficient estimates, not correlation of exposures.
    s, t = .035, .039
    effect = Q("-.151") - Q("-.053")
    cutoff = (s*s+t*t-(effect/1.96)**2)/(2*s*t)
    z = [abs(effect)/sqrt(s*s+t*t-2*r*s*t) for r in (0, .5)]
    assert effect == Q("-.098") and [round(v, 2) for v in z] == [1.87, 2.64]
    assert round(cutoff, 4) == .0901
    return {"example": {"difference": effect, "absolute_z": z}, "critical_rho": cutoff}


# C12 - Christakis and Fowler, Figure 4. Reverse the reference under a relative-change reading.
def reversed_change(reduction_pct):
    """Percent change back to the original reference, given a relative reduction."""
    if not isfinite(reduction_pct) or reduction_pct >= 100:
        raise ValueError("Reversal requires a positive denominator")
    return 100 * Q(reduction_pct) / (100 - Q(reduction_pct))


def smoking():
    # Reported reductions and endpoints, spouse and one nomination direction.
    # Swap comparison groups, without reversing the social tie.
    data = ((67, 59, 73), (15, -35, 50))
    increases = [[reversed_change(x) for x in row] for row in data]
    assert reversed_change(0) == 0 and reversed_change(-100) == -50
    try:
        reversed_change(100)
    except ValueError:
        pass
    else:
        raise AssertionError("Reversal from zero must be rejected")
    assert round(float(increases[0][0]), 2) == 203.03 and increases[1][-1] == 100
    return {"example": {"remaining": 100-data[0][0], "reverse_pct": increases[0][0]},
            "source_spouse_pct": data[0], "reversed_endpoints": increases}


# C16 - Kim and Lee, Table 2. Published coefficients and hypothetical panel membership.
def sum_bounds(change, se_a, se_b):
    """SE limits for a coefficient sum. A zero lower bound gives no finite z cap."""
    if not all(map(isfinite, (change, se_a, se_b))) or min(se_a, se_b) < 0:
        raise ValueError("Finite estimate and nonnegative standard errors required")
    lo, hi = abs(se_a - se_b), se_a + se_b
    return [lo, hi], abs(change) / lo if lo else None


def panel():
    # The older group's within-group contrast combines time and interaction.
    change = Q(".4819") + Q("-.4440")
    reference = Q(".3596") + change
    limits, cap = sum_bounds(change, Q(".0560"), Q(".0859"))
    assert change == Q(".0379") and reference == Q(".3975")
    assert limits == [Q(".0299"), Q(".1419")] and cap == Q(379, 299) < Q("1.27")
    # Rounding each printed coefficient and SE to four decimals cannot reach 1.96.
    _, rounded_cap = sum_bounds(change + Q(".0001"), Q(".05605"), Q(".08585"))
    assert rounded_cap == Q(190, 149) < Q("1.96")
    assert sum_bounds(1, 1, 1) == ([0, 2], None)
    try:
        sum_bounds(1, 0, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Negative standard error accepted")
    # Synthetic four-wave allocations with the same totals at every wave.
    population = set(range(3642))
    last = set(range(2816))
    worlds = []
    for first in (0, 1180):
        third = set(range(first, first+2462))
        waves = (population, population, third, last)
        assert [sum(map(len, waves[:3])), len(last), len(set.union(*waves))] == [9746, 2816, 3642]
        worlds.append([len(third & last), len(third-last), len(last-third)])
    assert worlds == [[2462, 0, 354], [1636, 826, 1180]]
    return {"example": {"within_group_change": change, "reference_contrast": reference,
                        "se_bounds": limits, "maximum_abs_z": cap},
            "rounding_cap": rounded_cap, "synthetic_overlap": worlds}


# C15 - Network diversity, pp. 9-10, 15-16. Reported cutoffs, hypothetical contacts and scores.
def diversity():
    # Three nonresident children share one domain. An association is a
    # separate domain. Ordered categories here are illustrative, not raw codes.
    frequency = {"monthly": 1, "fortnightly": 2}
    def qualifies(role, interval):
        threshold = {"child": "fortnightly", "association": "monthly"}[role]
        return frequency[interval] >= frequency[threshold]
    def roles(interval):
        return len({role for role in ["child"] * 3 if qualifies(role, interval)})
    counts = [roles("fortnightly"), roles("monthly"), int(qualifies("association", "monthly"))]
    assert counts == [1, 0, 1]
    # Hypothetical curves over the observed domain. The best number of roles rises with time,
    # the direction of model 7 in Table 2. No fitted optimum is claimed.
    curves = []
    for t in (0, 1):
        y = [7*d-d*d+2*t*d for d in range(9)]
        curves.append([[i for i, v in enumerate(y) if v == max(y)], y[4]-y[3]])
    assert curves == [[[3, 4], 0], [[4, 5], 2]]
    return {"example": {"role_counts": counts}, "synthetic_curves": curves}


# C11 - Neighborhood health, pp. 71-73, 79-80. Synthetic responses and printed intercepts.
def intercept():
    # Two fictional respondents meet the three-answer minimum.
    responses = [[1]*3, [4]*5]
    person_mean = sum(Q(sum(row), len(row)) for row in responses) / len(responses)
    pooled = Q(sum(map(sum, responses)), sum(map(len, responses)))
    assert (person_mean, pooled) == (Q("2.5"), Q("2.875"))
    # Printed expression and alternative using Table 4, model 4.
    lo, hi = log(.2065)-1.8945, log(.2075)-1.8935
    printed, alt = exp(-3.830+1.894), exp(-3.470+1.894)
    assert -3.8305 < -3.8295 < lo < -3.4705 < -3.4695 < hi
    assert (round(printed, 3), round(alt, 3)) == (.144, .207)
    return {"example": {"means": [person_mean, pooled], "values": [printed, alt]},
            "intercept_interval": [lo, hi]}


CLAIMS = {
    "C09": state,
    "C23": neighborhood,
    "C10": contrast,
    "C12": smoking,
    "C16": panel,
    "C15": diversity,
    "C11": intercept,
}


if __name__ == "__main__":
    from pathlib import Path
    from runpy import run_path
    folder = Path(__file__).resolve().parent
    run_path(str(folder.parent / "check.py"))["run_group"](folder.name, CLAIMS)
