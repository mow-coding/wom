# Nomination direction and roster turnover

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Measurement and inference in social networks](../../README.en.md)

I named one person and three people named me. If I list the same number next time, have my ties stayed the same? Two experiments separate the direction of a nomination from the size and membership of a list.

## Naming someone and being named

<a name="r23"></a>

### [R23](../../CATALOGUE.md#r23) · Who picks the leaders?

Emery, Calvard & Pierce (2013) · [10.1177/1368430212461835](https://doi.org/10.1177/1368430212461835)

**Evidence from the abstract.** A group of 41 students nominated leaders 3 times over 3 months. Higher extraversion and openness went with more nominations received for both task and relationship leadership. Less open students made fewer relationship leader nominations. Expressed in the direction of higher openness, this last association is positive for outgoing nominations. The abstract also addresses conscientiousness and reports patterns in nominations made in relation to agreeableness and neuroticism. This comparison focuses on two traits for which the direction can be checked against the review.

**Comparison with the review.** In the 2017 article in press of [R22](../../CATALOGUE.md#r22), Table 2 on p. 6 and p. 8 agree with the abstract on nominations received for extraversion. The summary on p. 10 reverses the direction. For openness, p. 14 agrees on incoming nominations and the table on outgoing ones. The abstract cannot establish coefficients or significance for outgoing extraversion. Note c on p. 7 says [R27](../../CATALOGUE.md#r27) shares the data. Its focus on emotional abilities provides no independent replication.

**Hypothetical case.** Across three waves, E is named by AB, AB and AC, and names C, C and B. The 6 received and 3 sent nominations involve 3 distinct senders and 2 distinct recipients. Reversing the arrows swaps both pairs of counts.

<a name="r24"></a>

### [R24](../../CATALOGUE.md#r24) · Who chooses friends and who gets chosen?

Selfhout et al. (2010) · [10.1111/j.1467-6494.2010.00625.x](https://doi.org/10.1111/j.1467-6494.2010.00625.x)

**Text and Table 2.** The study followed 205 people in 10 groups across 5 waves. The 4 rounds of nominations after initial personality measurement in [R22](../../CATALOGUE.md#r22), p. 8, count a different interval. On the 1–6 friendship scale, 3 falls short and 4 qualifies. Our example leaves a missing rating unknown. In the SIENA selection model, ego describes the chooser and alter the person chosen. Naming a leader asks a different question.

| Trait | ego | alter |
| --- | ---: | ---: |
| Extraversion | 0.10 (0.01) | 0.01 (0.03) |
| Agreeableness | 0.07 (0.04) | 0.14 (0.01) |

**Check.** Parentheses give standard errors. With printed values, ego minus alter is +0.09 and −0.07 respectively. Allowing estimator correlations from −1 to +1 gives standard errors for the differences of 0.02–0.04 and 0.03–0.05. For agreeableness the absolute difference divided by its standard error ranges from 1.40 to 2.33. An exact test needs the covariance. Coefficients do not count extra friends.

## List size and changes in membership

<a name="r25"></a>

### [R25](../../CATALOGUE.md#r25) · When did a newly listed contact become an acquaintance?

Cornwell, Schumm, Laumann, Kim & Kim (2014) · [10.1093/geronb/gbu037](https://doi.org/10.1093/geronb/gbu037)

**Pages S75, S77–S81.** After 5 years respondents drew up a fresh list before matching it to the earlier one. Of the newly listed contacts, 79.9% had been known for more than 6 years (S80). An old relationship may have become more salient.

**Check of S79.** Of 2261 respondents, 2213 had complete data. Among 780 whose list size was unchanged, 627 (80.4%) changed membership. Adding 1433 whose list size changed gives 2060 (93.1%). If the same outcome could be defined for the 48 missing cases, the full-sample endpoints would be 91.11% and 93.23%.

**Hypothetical case.** With AB on the first list and ABCD as candidates, six two-name lists are possible next. The counts sharing 0, 1 or 2 names are 1, 4 and 1 respectively. Counting possibilities does not assign probabilities.

<a name="r26"></a>

### [R26](../../CATALOGUE.md#r26) · Does filling all five slots exhaust the list?

Cornwell, Schumm, Laumann & Graber (2009) · [10.1093/geronb/gbp042](https://doi.org/10.1093/geronb/gbp042)

**Pages i47–i49.** Roster A asks for up to 5 people with whom the respondent most often discussed important matters over the last 12 months. Those filling every slot were asked if there were others. For 0–5 names, Table 1 on i49 gives 73, 334, 498, 570, 501 and 1029 respondents respectively.

**Check.** The 3005 respondents account for 10189 nominations after multiplying each group size by its list length. The share listing five is 1029/3005 ≈ 34.24%, about 2.56 percentage points below the reported weighted 36.8%. Reproducing that share requires individual weights.

**Hypothetical link between studies.** Assume exactly six candidates A–F and truthful reporting in order of frequency. If ABCDE becomes BCDEF, 0, 1 or 2 people could have gained or lost eligibility. With extra names both times, all six qualified twice, so 0 changed. With none either time, 2 changed. With none initially and an extra later, 1 changed. The real surveys need not have only six candidates.

## Try the calculations

Run this in the directory with Python 3.9 or later and Node.js 18 or later. No packages are required.

```sh
python -B check.py
```

For leadership, `true` means agreement with the abstract on direction and sign, `false` means disagreement and `null` means insufficient evidence. Read task nominations received, relationship nominations received and relationship nominations made, first for extraversion and then for openness.

[Python](check.py) compares the structure and values of all four results with the output of [JavaScript](claims.mjs). The absolute tolerance for decimals is 10⁻¹². Unknown is distinct from 0. All four matched. The comparison starts with signs assigned from reading the sources. The models were not refitted to the original data.

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Review scope and AI contributions](../../../../RESEARCH.md#en)

[Review stages for revision 05 as a whole](../../../../RESEARCH.md#en-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (initial comparison), `medium` (stopping work and recording progress) · `claude-opus-5-6` · `high` (further comparisons and final assessment)
