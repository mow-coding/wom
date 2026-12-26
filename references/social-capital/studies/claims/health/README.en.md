# Place, social relations and health

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../README.en.md) · [05](../../review-05.tsv) · [JSON](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs)

The source claims are separate from the constructed tests. Numbers are synthetic unless identified as published. The review of revision 06 checked the full text of C15 and C11. C09 remains on hold because its text could not be checked. The review scope and contributors of revision 07 are in the [research record](../../../../../RESEARCH.md#en). Further arguments are in [Arguments of 28 works](../../arguments/README.en.md).

| Source and location | Claim | Testable implication and limit |
|---|---|---|
| [C09](../../../CATALOGUE.md#c09) · [177–179, 184–187](../../applied/README.en.md#c09) | Local resources may reach nonmembers through access to services or changes in behavior. | In a population of 10 with 6 members and 8 healthy residents, 50–100% of nonmembers could be healthy. With 2 members and 6 healthy residents the range is 50–75%. The margins identify neither the ranking of nonmembers’ health nor spillover effects. |
| [C23](../../../CATALOGUE.md#c23) · [152, 155–157](../../applied/README.en.md#c23) | Collective efficacy combines neighborhood cohesion and shared expectations of action. Intervention may be unnecessary. | One binary item per dimension yields two proportions. With no interventions, the rate is undefined for 0 opportunities and zero for 4. Neither rate recovers the item responses. |
| [C10](../../../CATALOGUE.md#c10) · [Methods, Table 5 (2C)](../../applied/README.en.md#c10) | Bonding and bridging social capital are distinct community measures examined jointly in relation to individual self-rated health. | Compute weighted shares of qualifying respondents with homogeneous or heterogeneous groups. Separately, apply the published coefficients in Table 5, model 2C, to changes in the composite indices. A rise of 1 standard deviation in one index, all else equal, corresponds to a difference in the log odds of fair or poor health of −0.151 for bonding and −0.053 for bridging. The 95% interval for bridging (−0.129 to 0.023) includes 0, the value of no difference, so the two are not added. The association with bonding [differs by race](../../arguments/README.en.md#c10). Group shares alone cannot recover either index. |
| [C12](../../../CATALOGUE.md#c12) · [2251, 2255 (Fig. 4)](../../applied/README.en.md#c12) | A spouse quitting was associated with a lower likelihood of smoking. | Both initially smoke. A quits according to the environment. B follows the environment or A, reversing that response in 1 of 4 trials. Both models give joint cessation counts (3,1,1,3). Setting A to quit while preserving the environment distribution gives B probabilities of 50% and 75% respectively. Observations alone cannot distinguish the mechanisms. |
| [C16](../../../CATALOGUE.md#c16) · [476–481](../../applied/README.en.md#c16) | The study separates contact frequency from loneliness and compares depressive symptom trajectories across age groups. | An entrant with few symptoms can lower the mean for those aged 75 and over by 1 point while the baseline cohort’s mean rises by 1. We also track those reporting fewer contacts or increased loneliness separately in the baseline cohort. These summaries do not reproduce the individual fixed-effects estimates. |
| [C15](../../../CATALOGUE.md#c15) · [9–10, 15–16](../../applied/README.en.md#c15) | The association between role diversity and cognitive functioning may be nonlinear and vary over time. | Count nonresident children contacted at least fortnightly as a single domain and a club category attended at least monthly as another. Two qualifying children still contribute one domain. In the synthetic curve, moving from 4 to 5 domains changes the score by −2 or 0 depending on the wave. These are neither published estimates nor individual recommendations. As in [Table 2](../../arguments/README.en.md#c15), the peak moves to a higher number over time. |
| [C11](../../../CATALOGUE.md#c11) · [71–73, 79–80](../../applied/README.en.md#c11) | The study reports an association between area trust and health after adjustment for individual characteristics. | Average personal trust means for respondents answering at least 3 of 5 items. Two synthetic areas have poor-health proportions of 25% and 75%. Giving both strata equal weight yields 50% in each area. This illustrates compositional confounding without contradicting the study. |

## Inputs and outputs

- `nonmembers` · Population, members, healthy residents → lower and upper bounds on the healthy proportion among nonmembers.
- `efficacy` · Paired responses on cohesion and expectations, opportunity and action counts → two response proportions and the intervention rate.
- `groups` · Participation, similarity (S) or difference (D) on three dimensions, weight → bonding, bridging and other shares. Separate index changes → log-odds difference for each index.
- `cessation` · Joint quitting indicators for A and B are ordered 00, 01, 10, 11. The next two values are B’s probabilities of quitting with A’s indicator set to 0 and 1.
- `ageing` · Each row pairs a person’s two ages, symptom scores, contact counts and loneliness categories across waves.
- `roles` · Frequencies 0, 1, 2 mean below monthly, at least monthly but below fortnightly, and at least fortnightly. The domain count d includes other qualifying roles. Wave is t. `f(d,t) = (7 + 2t)d − d²`
- `community` · Rows contain trust items, stratum and poor-health indicator. This example excludes insufficient responders from all summaries.

## [Checks](check.py)

Run from the repository root. Python and JavaScript each check 35 examples and 384 combinations of margins. `null` marks an undefined value or missing item. `invalid` denotes an input error.

```sh
python -B references/social-capital/studies/claims/health/check.py
```

- [Implementation, commentary, translation and internal checks for 06](../../../../../RESEARCH.md#en-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Review of 06 and implementation of 07](../../../../../RESEARCH.md#en-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Independent review of 07](../../../../../RESEARCH.md#en-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
