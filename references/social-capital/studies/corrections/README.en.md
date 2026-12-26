# Corrections and interpretation of estimates

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Measurement and inference in social networks](../../README.en.md)

Before citing a number, check which variables explain the outcome, whose time is measured and which groups and adjustments define a comparison.

<a name="r31"></a>

## [R31](../../CATALOGUE.md#r31) · Did friendship alone explain 58% of the variance in happiness?

The abstract of Demir and Weitekamp (2007) can be read as attributing that share to friendship. The authors’ correction [X03](../../CATALOGUE.md#x03), p. 213, assigns 58% of the variance in happiness scores to **all study variables together**.

**Hypothetical check.** Compare ordinary least squares models with an intercept on identical people and outcomes. If removing only the friendship variables gives R² of 0.40 or 0.55 and the full model gives 0.58, the increments are 0.18 or 0.03. Equal fits give 0. We reject a drop in ordinary in-sample R² when adding variables. The actual increment requires the corresponding reduced model.

<a name="r15"></a>

## [R15](../../CATALOGUE.md#r15) · Joining another group or staying in one?

McPherson, Popielarz and Drobnic (1992), pp. 159–165. Participants recalled memberships for 1974–1989 and listed up to 5 contacts in 1989. They may have met after joining. In Table 1, model 1, one additional contact multiplies the wait until the next joining by exp(−0.14) ≈ 0.869. This time ratio gives neither a joining probability nor a hazard ratio.

For duration in a particular group, Table 2, model 1 gives exp(0.49) ≈ 1.632 for an additional insider and exp(−0.06) ≈ 0.942 for an additional outsider. Holding other conditions fixed, adding one of each gives 1.537. Replacing an outsider with an insider gives 1.733.

**Discrepancy on p. 163.** At age 40 the table gives 0.05 × (1600/1000) = 0.08 for the squared term and the text gives 0.001 × 1600 = 1.6. Add each to 4.76 − 0.06 × 40 and exponentiate to get about 11.47 and 52.46 months. The original prediction formula is needed to resolve this.

<a name="r32"></a>

## [R32](../../CATALOGUE.md#r32) · What do the mortality ratios in the figures adjust for?

House, Landis and Umberson (1988), pp. 540–544, compare mortality at the lowest versus highest social integration. Figures 1 and 2, for men and women, adjust **only for age**. Alameda ratios are 2.44 and 2.81 respectively. The multivariable summary of about 2.0 on p. 541 gives no separate estimates by sex.

For Tecumseh women the figure gives 1.97. Subtracting this from the reported range of 1.5–2.0 gives −0.47 to +0.03. A decrease with adjustment is not guaranteed. The range is not identified as a confidence interval.

**Hypothetical case.** Applying only the ratio for Alameda men to baseline risks of 5% and 10% gives 12.2% and 24.4%, differences of 7.2 and 14.4 percentage points. Poor health may already have reduced contact. The effect of increasing contact remains uncertain.

## Repeat the calculations

Run in this directory with Python 3.9 or later and Node.js 18 or later. [Python](check.py) compares its results with [JavaScript](claims.mjs). All three sets agreed within an absolute tolerance of 10⁻¹². Both programs rejected 10 invalid inputs each. The models were not refitted to the original data.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Review scope and AI contributions](../../../../RESEARCH.md#en)

[Review stages for revision 05 as a whole](../../../../RESEARCH.md#en-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (initial comparison), `medium` (stopping work and recording progress) · `claude-opus-5-6` · `high` (further comparisons and final assessment)
