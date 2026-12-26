# Social relationships and health · Questions and rules by study

[한국어](STUDIES.md) · **English** · [日本語](STUDIES.ja.md) · [Español](STUDIES.es.md) · [Português (Brasil)](STUDIES.pt-BR.md)

[Social relationships and health](README.en.md) · [Bibliography](works.tsv) · [Definitions](portable/spec.py) · [Test cases](portable/examples.txt)

Five children who meet the study criteria add five to network size and one to role diversity. What we count changes the result even when the observations stay the same. Each H identifier refers to a bibliographic entry. We give worked examples for 33 of 34 entries and define the identifiers and output codes here. H17 is a counterexample based on an abstract. H32 has bibliographic details only.

Arguments appear in call order. Check for integers from 0 to 10000 before calling the shared functions. Unless specified otherwise, binary flags use no 0 and yes 1, and values outside a rule’s own range return 99. Output 0 has a different meaning in different rules.

## H01

**How much do five children add to role diversity?**

`h01(other_roles, children)` · pp. 9–11

Start with the count of other roles (0–10). Add 1 if at least one child meets the residence or contact criterion. Different numbers of children can yield the same role count. This count alone cannot explain cognitive change.

`h01(3, 5) → 4`

## H02

**Did contact and loneliness decline for the same people?**

`h02(paired, people, first, second, common)` · pp. 480–483 · Tables 2, 4

Supply a person-level linkage flag, sample size N, counts with less contact A and less loneliness B, and overlap C. The bound below gives 1 if feasible, 0 otherwise. Failed linkage, an empty sample or A or B above N gives 99. Mean trends do not identify C.

`max(0, A + B − N) ≤ C ≤ min(A, B)`

`h02(1, 10, 7, 6, 2) → 0` · `h02(1, 10, 7, 6, 3) → 1`

## H03

**Which cognitive score is being classified?**

`h03(raw, score)` · Methods · Table 2 · Note

Enter the raw-score flag and score. Raw MoCA-SA (0–20) returns 0 because the conversion is unspecified. Only estimated MoCA (0–30) is grouped into below 18, 18–22 and 23 or above, coded 1, 2 and 3. These study categories cannot establish a diagnosis.

`h03(1, 15) → 0` · `h03(0, 18) → 2`

## H04

**Does current marital status identify marital history?**

`h04(events, cause, married)` · Methods · Table 2

Enter the number of marital dissolutions, first cause (none 0, divorce 1, widowhood 2) and current marriage status. Add the marriage flag to twice the cause for 0–1 events or to 6 for repeated events. Inconsistent count and cause yield 99. The order of repeated events is lost.

`h04(2, 1, 1) → 7`

## H05

**Can a ratio recover the instrumental-variable estimate for face-to-face contact and cognition?**

`h05(rows_a, rows_b, same_sample, same_model, nonzero)` · Equations 1–3 · Tables 3, 4

The two row counts must be equal and positive. The next flags certify the same sample, the same specification and a nonzero denominator. Return 1 only if all hold, otherwise 0, with 99 for an empty table. Row counts alone cannot recover Table 4.

`h05(4, 4, 0, 1, 1) → 0` · `h05(4, 4, 1, 1, 1) → 1`

## H06

**Do predicted probabilities vary with the direction of visits?**

`h06(incoming, outgoing)` · pp. 598–599, 601–605 · Tables 2, 3 · Figure 1

Enter whether relatives visited Korea and whether children visited their mother's country of origin. Output is the model's predicted probability of maternal suicidal ideation in tenths of a percentage point. A code of 21 means 2.1%. Adjusted group comparisons cannot identify a causal effect of visits.

`h06(1, 1) → 21`

## H07

**Can a discussion network change while its size stays fixed?**

`h07(linked, before_n, after_n, shared)` · Methods · Table 2

Enter the roster linkage flag, counts before and after, then the shared count. Identical rosters give 1, turnover at constant size 2 and a size change 3. Failed linkage or impossible overlap gives 0. Tie quality requires a separate measure.

`h07(1, 3, 3, 0) → 2`

## H08

**How does nonreturn differ from item nonresponse?**

`h08(interview, returned, eligible, answered)` · Tables 2, 4, 6

Enter flags for interview, questionnaire return, item eligibility and response. Nonreturn gives 3. A returned form gives 2 if ineligible, 4 if eligible but unanswered and 5 if answered. No interview or inconsistent input gives 0. These states cannot establish random missingness.

`h08(1, 1, 1, 0) → 4`

## H09

**Who counts as an additional resident in a complex household?**

`h09(partner, child, extra)` · Table 1 · Notes b–f

Enter partner P, own children C and other residents E (none 0, younger 1, adult 2, mixed 3). Mixed ages return 98. If neither a partner nor a child lives there, E of 1 or 2 maps to type 3. Specify how to treat age 18 first because the text and table differ.

`P + C > 0, E ≤ 2 → 100P + 10C + E · P = C = E = 0 → 0`

`h09(0, 0, 1) → 3`

## H10

**When does the partner item enter the denominator?**

`h10(others, answered, linked)` · Methods · Items 1–13 · Tables 1, 2

Start with the other valid items (0–4). Add 1 only when both response and partner linkage are confirmed. A zero denominator leaves the mean undefined. Scoring missing items as zero changes the mean.

`h10(2, 1, 0) → 2` · `h10(2, 1, 1) → 3`

## H11

**Does the number of support functions identify how many people help?**

`h11(functions, helpers)` · pp. 208–210

Compare supported functions F (0–6) and distinct helpers H. Assign one person per function, allowing reuse. The condition below returns 2 if feasible, 1 otherwise and 0 if F exceeds its range. The assignment is hypothetical.

`F = H = 0 ∨ 1 ≤ H ≤ F ≤ 6`

`h11(4, 1) → 2`

## H12

**How should exactly seven types of delinquent behavior be coded?**

`h12(kinds)` · pp. 264–265 · Table 1

Keep counts of 0–6 and pool 8–12 at 6. The published condition above seven leaves 7 unresolved, coded 98. Top coding can conceal differences in counts by visit history.

`h12(7) → 98`

## H13

**Does centering before multiplication change the interaction term?**

`h13(x, y, a, b)` · pp. 5–6 · §4.4 · Tables 2, 3

Enter visit flags x and y for two waves, then synthetic self-esteem scores a and b (0–10). Compare the centered product U at wave one with the product V of centered variables. Decode each two-digit block by subtracting 25 and dividing by 4. Error code 9999. A sex difference needs a separate test.

`4U = 2(xa − yb) · 4V = (x − y)(a − b)`

`h13(1, 0, 5, 5) → 3525`

## H14

**How is the path from work–family conflict through capacity for rest to depression encoded?**

`h14(female, reverse)` · pp. 39–42 · Tables 2–5

Enter the female indicator F and sign-reversal flag R. Multiply the path product by 10⁶ and add 100000. Add 1000000 for women, whose reported interval includes zero. Error code 9999999. Reversal is hypothetical. The sample comprises 303 people, not 303 couples.

`100000 + 1000000F + (1 − 2R)(423 − 363F) × 135`

`h14(1, 0) → 1108100`

## H15

**Whose ties can be inferred from three activities at one site?**

`h15(yes, unknown)` · pp. 256–259 · Note 2 · Table 2

Enter the counts of confirmed and unknown activity types among six at one site. At least three confirmed gives 2. Fewer than three even counting all unknowns gives 1. Otherwise return 3. A sum above six gives 0. Site-level counts cannot identify close pairs.

`h15(2, 1) → 3`

## H16

**Does turning 26 determine insurance coverage?**

`h16(months, enrolled)` · pp. 4–7 · Tables 3, 4

Enter age in months and coverage. Codes 1 and 2 indicate under 312 months, 3 and 4 at least 312. Even codes mean insured. An invalid flag gives 0. Analyses of mental health service use must distinguish the eligibility threshold from actual coverage.

`h16(312, 0) → 3`

## H17

**Can support and demands both be high in a couple?**

`h17(support, demand)` · Chapter 8 · Abstract

Only the abstract was available. This counterexample codes support and demands as low 0 or high 1. Low support gives 4, high support alone 1 and both high 6, where two descriptions overlap. These are our codes. The chapter's classification remains unverified.

`h17(1, 1) → 6`

## H18

**Do people who rest alone prefer to do so?**

`h18(alone, prefers)` · pp. 61–63 · Tables 1, 2

Enter usual solitary rest and preference for it, with 2 for unknown. Return 0 for resting with others, 1 for resting alone without preferring it, 2 for doing so by preference and 98 if unresolved. Companionship alone cannot identify preference.

`h18(1, 1) → 2`

## H19

**Does the interval for an indirect effect through capacity for rest include zero?**

`h19(lower, upper)` · pp. 36–38, 51–52 · Supplementary table 1

Encode the lower and upper limits of the 95% bootstrap interval as integers below. Return 1 if negative, 2 if it includes zero, 3 if positive and 0 for an invalid interval. Cross-sectional data do not establish temporal order.

`z = 1000x + 1000, −1 ≤ x ≤ 1`

`h19(1000, 1060) → 2`

## H20

**Which period anchors the sex difference in depressive symptoms around widowhood?**

`h20(direction, months)` · [`nested`](contrasts/limits/nested.py) · pp. 1022–1030 · Tables 2, 3

Enter continuous marriage 0, before loss 1 or after loss 2, then months from the event. The tens digit gives direction and the units digit the interval from nearest 1 to farthest 4. Continuous marriage with zero months gives 0, the event month 98 and contradictions 99.

`1–12 → 1 · 13–36 → 2 · 37–84 → 3 · ≥85 → 4`

`h20(1, 36) → 12` · `h20(1, 37) → 13` · `h20(2, 84) → 23`

The authors report a significant change in the time coefficient for the year before loss from model 1 to 2 (0.334 → −0.040, p < 0.05). The printed values give an approximate absolute ratio of 2.106. For models 2→3 they report no significant changes for the two periods beyond three years after loss or the female interaction beyond seven years. For women in 7→8 the text excludes the period more than three through seven years before loss but gives p < 0.05 in parentheses. In 32 comparisons across 2→3, 5→6 and 7→8, the printed formula gives a negative radicand. We could not reproduce those test statistics. An unavailable test carries no significance judgment. For men in 5→6, the authors report a significant change only more than seven years before loss. For women in 7→8 they report p < 0.001 at the other pre-loss periods and significance after loss only in the first year (p < 0.05).

## H21

**How is living alone coded when studying cognitive decline?**

`h21(partner, extra)` · p. 97 · Methods · Table 2

Distinguish a co-resident partner P from other residents E. An unknown flag 2 gives 98. Living alone gives 0. Differences in initial cognitive level and rates of change are separate estimands.

`2P + E`

`h21(0, 1) → 1`

## H22

**Is age enough to classify households with grandchildren?**

`h22(child, youngest, oldest)` · pp. 9–10, 14 · Table 2

For households with grandchildren, enter whether a child also resides there, then the youngest and oldest grandchild's ages in completed years. No child present gives 0. With a child, all under 18 gives 1 and all at least 19 gives 2. Age 18 or mixed groups remain unresolved at 98. Reversed ages give 99.

`h22(1, 18, 18) → 98`

## H23

**Does stronger agreement always raise the capacity-for-rest score?**

`h23(item, choice)` · p. 90 · Appendix 1

Enter appendix position (1–19) and printed response c (1–5, strongest agreement 1). Keep c for the six negatively worded items below and use 6−c elsewhere. Applying this to recoded data can reverse the intended direction.

`7, 9, 11, 12, 15, 19`

`h23(7, 1) → 1`

## H24

**How do four dimensions contribute to the overall rest score?**

`h24(autonomy, detachment, anxiety, resources)` · pp. 18–22, 47 · Appendix 2

Supply item sums for autonomy A, detachment D, anxiety X and access to resources R from one person's 19 complete responses. Divide the returned numerator by 19. Sums alone cannot verify identity or completeness.

`A + D + (18 − X) + R · 8 ≤ A ≤ 40 · 3 ≤ D, X ≤ 15 · 5 ≤ R ≤ 25`

`h24(16, 15, 15, 25) → 59`

## H25

**How sensitive are insurance estimates for people with functional limitations to model choice?**

`h25(linear, quadratic, cubic, quartic, local_fit)` · p. 142 · Table 8

Enter linear, quadratic, cubic, quartic and local linear estimates scaled by 10000. The result is the maximum minus the minimum in the same units. Zero is an estimate. This range has no confidence level attached.

`h25(79, 450, 1090, 1252, 932) → 1173`

## H26

**Does a higher score after retirement imply better health?**

`h26(measure, sign_code)` · pp. 12, 21–22 · Table 5

Enter exercise 0, depression 1 or self-rated health 2, followed by unchanged 0, increase 1 or decrease 2. Return unchanged 0, favorable 1 or unfavorable 2. Higher exercise is favorable. Higher scores on both health scales are unfavorable. Compare direction only.

`h26(1, 1) → 2`

## H27

**When do kinship and household membership diverge?**

`h27(kin, home)` · pp. 208–213

Enter kinship and co-residence. Add 1 for separate residences and 2 for nonkin. Code 3 places the person outside both boundaries. This distinction is motivated by a book review. It does not measure actual family support.

`h27(0, 1) → 2`

## H28

**Which everyday contacts count toward social connectedness?**

`h28(kin, home, business)` · p. 388 · Figure XII-19 · Note 2

Enter kinship, co-residence and contact exclusively for work. The last two flags allow unknown 2. Return 1 for nonresident kin, 2 for nonkin with contact beyond work, 0 for exclusion or 99 if required information is missing. Contact and perceived isolation can diverge.

`h28(0, 2, 1) → 0`

## H29

**How does reported rest relate to the ability to rest?**

`h29(enough, barrier, first, second)` · pp. 240–241 · Figure VII-26 · Table VII-2

Sufficient rest and interference take 0 or 1. Autonomy and resources use 1–5, with 0 for missing items only. Reject out-of-range values first with 99. Sufficient rest gives 1. Otherwise, if interference is reported and both items are valid, add 2 to the number scored 4–5. Codes are insufficient 2, borderline 3 and at risk 4. Unclassified cases give 0.

`h29(1, 0, 0, 3) → 1` · `h29(1, 0, 6, 3) → 99` · `h29(0, 1, 0, 3) → 0`

When sufficient rest is reported but interference is unknown, [`printed`](contrasts/trends/contrasts.py) follows the classification order and returns rested. The input check [`diagnose`](portable/validation.py) requires both flags and records a missing value. Do not substitute 0 for an unknown flag when calling the shared function.

## H30

**How many confidants live outside the household?**

`h30(complete, named, home, shared)` · p. 69 · Note 5 · pp. 95, 110

Enter completeness, nominations (at most 5 people), co-resident count and overlap. Subtract only the overlap from nominations. Incomplete lists or impossible overlap give 99. Ties beyond the nomination cap remain unobserved.

`h30(1, 4, 3, 2) → 2`

## H31

**When do both autonomy and resources fall short?**

`h31(autonomy, means)` · pp. 133, 228–229

Enter printed responses for autonomy and access to means (1–5). Both at least 4 gives risk code 2, otherwise 1. Above 5 gives error 0. A missing item 0 gives unresolved 3. H29 uses different criteria. Counts cannot establish individual overlap.

`h31(4, 4) → 2` · `h31(4, 3) → 1`

## H32

**Which network measures does the chapter on aging use?**

pp. 341–366

Only the bibliographic record and page range are available. Without the chapter text, the measures, inputs, outputs and implementation remain open.

## H33

**Does the same companion imply the same meaning of rest?**

`h33(companion, present, missing)` · Chapter 2 · Figures 2-1, 2-2

Enter main companion code (1–6), confirmed dimensions P and unknown dimensions M. Leisure, intimate communication and social participation may overlap. Tens give the minimum P and units the maximum P+M, at most 3. Companion identity alone cannot determine the dimensions.

`h33(1, 2, 1) → 23`

## H34

**Does a larger household imply a different mix of relationships?**

`h34(partner, child, other)` · Methods · Table 10.2 · Supplementary table A10.2

Enter presence of a partner P, own children C and other residents O. Start at 1 with a partner or 5 without, then add C and twice O. Invalid flags give 0. Household size or income can vary within a type.

`5 − 4P + C + 2O`

`h34(0, 1, 1) → 8`

---

[08 · Contributions](../../RESEARCH.md#en-08)

- Writing and translation · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- Prepublication research review · Anthropic Claude Code · `claude-opus-5-6` · `high`

These translations await independent review.
