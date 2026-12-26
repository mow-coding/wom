# SPDX-License-Identifier: Apache-2.0
"""Additional comparisons of printed estimates. No individual-level inference."""
from math import isfinite


def path(table, target, reference):
    """H08. Rates are percentages. Tests use the labels in Table 2 and Results."""
    if not all(type(i) is int and 1 <= i <= 6 for i in (target, reference)) or target == reference:
        return None
    t = table["nonreturn_pct"][target - 1]
    r = table["nonreturn_pct"][reference - 1]
    # A contrast against path 1 is not the Scheffe test.
    p = table["p_vs_1"][max(target, reference) - 1] if 1 in (target, reference) else None
    bounds = table["scheffe_upper"]
    upper = bounds.get(f"{target}-{reference}", bounds.get(f"{reference}-{target}"))
    return dict(watch=target in table["watch"], delta_pp=round(t - r, 2),
                vs_overall_pp=round(t - table["overall"], 2), global_p=table["global_p"],
                vs_1_p=p, scheffe_p_below=upper)


def child(table, partner):
    """H09. Own children, no additional household members."""
    if type(partner) is not bool:
        return None
    values = table["partner_child" if partner else "single_child"]
    gains, losses, marginal = [], [], []
    for name, (beta, mark) in zip(table["columns"], values, strict=True):
        if mark == "‡":
            marginal.append(name)
        if mark in ("*", "**", "***"):
            favorable = beta < 0 if name in ("demand", "disorder") else beta > 0
            (gains if favorable else losses).append(name)
    return dict(reference="partner_only" if partner else "alone", gains=gains, losses=losses,
                marginal=marginal, hypothesis=None)


def theory(irr, mark, interaction):
    """H12. Apply only to a visit coefficient or visit x self-esteem ratio."""
    if (type(irr) not in (int, float) or not isfinite(irr) or irr <= 0 or
            mark not in ("", "†", "*", "**", "***") or type(interaction) is not bool):
        return None
    if mark in ("", "†"):
        return "insufficient_at_05"
    if irr == 1:
        return None
    if interaction:
        return "ratio_decreases" if irr < 1 else "ratio_increases"
    return "strain_direction" if irr > 1 else "support_or_control_direction"


def models(rows, period, first, second):
    """H20. Female × period interaction in CES-D points. M3 and M4 change one thing each."""
    if type(first) is not int or type(second) is not int or (first, second) not in ((2, 3), (2, 4)):
        return None

    def cell(model, when):
        found = [r for r in rows if r["source_id"] == "H20" and r["page"] == "1027"
                 and r["table"] == "2" and r["term"] == "interaction"
                 and r["model"] == str(model) and r["contrast_group"] == when]
        return found[0] if len(found) == 1 else None

    a, b = cell(first, period), cell(second, period)
    if not a or not b:
        return None
    beta, other = float(a["estimate"]), float(b["estimate"])
    if second == 3:
        # Same continuing-marriage reference. No covariance or reconstructed p-value.
        return dict(change="controls", reference="stable",
                    full=beta, full_se=float(a["se"]), full_mark=a["stars"],
                    reduced=other, reduced_se=float(b["se"]), reduced_mark=b["stars"],
                    reduced_minus_full=round(other - beta, 3), difference_test=None)
    baseline = cell(2, "pre_le1")
    if period == "pre_le1" or not baseline:
        return None
    return dict(change="reference", stable=beta,
                rebased=round(beta - float(baseline["estimate"]), 3),
                printed=other, se=float(b["se"]), mark=b["stars"])
