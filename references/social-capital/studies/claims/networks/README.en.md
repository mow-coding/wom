# Measuring brokerage opportunities, status and mobility

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Brokerage, mobility and health](../../applied/README.en.md)

Each entry pairs a reported argument with a synthetic contrast designed for this project. The calculations isolate the implications of changing an assumption. They do not refit the published models.

The review of revision 06 compared all seven works with their texts. The online appendix of C02 could not be checked. The review scope and contributors of revision 07 are in the [research record](../../../../../RESEARCH.md#en). Further arguments are in [Arguments of 28 works](../../arguments/README.en.md).

<a name="f15"></a>

## [F15](../../../CATALOGUE.md#f15) · Ties and brokerage acts

Stovel and Shaw argue that acquaintances may be brought together for a new purpose and that a broker’s role may persist after a specific opportunity ends. (pp. 141, 145–146)

`opportunities` · For one pair, distinguish eligible projects, direct collaboration before and after, and introductions. A pair already collaborating on A starts working on B. The opportunity on B closes while C remains open. The same transition can occur without an introduction, so two network snapshots cannot establish that brokerage took place.

<a name="c01"></a>

## [C01](../../../CATALOGUE.md#c01) · An inverted U over which range?

Prior-year eigenvector centrality of film investment and distribution companies was positively associated with admissions per release in the earlier period. The later period showed a reported inverted U. (pp. 264–268, 276–278)

`support` · With the later coefficients, the endpoint slopes of 2.15x − 2.54x² imply an interior peak on the observed range [0, 0.861] of Table 3 and only decline on the hypothetical interval [0.5, 1]. A lag other than 1 year leaves the comparison undefined. Only two companies lie above the peak at 0.423 and both coefficients are significant only at p < 0.10, so the peak cannot serve as an industry threshold. The difference between the two periods is [compared separately](../../arguments/README.en.md#c01).

<a name="c02"></a>

## [C02](../../../CATALOGUE.md#c02) · Individual status and team history

An actor’s status derived from billing order and the nomination histories of colleagues were both associated with the actor’s nomination. (pp. 36–39, 43)

`billing` · Count arcs per film from actors billed later to those billed earlier over the previous 5 years. Applying the current top-10 outcome restriction to earlier casts can reduce the first actor’s incoming count from 10 to 9. Raising counts of previously nominated co-stars and writers and the director indicator from 0 to 1 each gives a conditional log-odds difference of 1.746. Arc counts do not reproduce alpha centrality. Team selection remains a rival explanation.

<a name="c04"></a>

## [C04](../../../CATALOGUE.md#c04) · Incoming ratings and first interruption

A higher sum of closeness ratings from peers who named a student for consultation was associated with a lower estimated hazard of first interruption of enrollment. (pp. 36–41)

`retention` · Two nominations can yield a sum of 5 or 2. Relative to score 0, holding covariates fixed, the hazard ratio is exp(−0.103 × sum). Missing ratings preserve the count alone. A student returning after an interruption in term 2 and one observed continuously enrolled through term 2 have equal follow-up to the endpoint, but only the latter is right-censored.

<a name="c05"></a>

## [C05](../../../CATALOGUE.md#c05) · Domains of help seeking

The most frequently nominated students differed between academic matters and peer relations. (pp. 926–927, 930–931)

`nominations` · In each roster a row index identifies the nominator and its entries identify nominees. Rank positive incoming counts using dense ranks. Even if the leaders differ, the first 2 ranks can contain the same two students. This is our ranking convention. Nominations do not document help delivered.

<a name="c06"></a>

## [C06](../../../CATALOGUE.md#c06) · Student mobility and knowledge exchange

International student flows inform a core–periphery account of knowledge networks. Enrollment volumes and network positions are measured separately. (pp. 73–79, 82–86)

`destinations` · In a complete fictional matrix, rows are origins and columns are destinations. With a threshold of 5, two destinations can each receive 12 students from 1 qualifying origin yet have 0 or 1 two-step paths via that origin. Return paths are excluded. These path counts do not estimate beta centrality or establish knowledge transfer or rising inequality.

<a name="c07"></a>

## [C07](../../../CATALOGUE.md#c07) · Mobility and spatial boundaries

Some districts exhibit large inflows and outflows among moves registered by the household head alone. Registration alone cannot establish solitary residence. (pp. 97–99, 103–107)

`moves` · Exclude moves within districts and filings that include other household members. Between districts in one city, 9 arrivals and 11 departures yield a balance of −2. Including 5 external arrivals changes it to +3. This balance pertains to selected registrations and cannot measure total population change.

---

[Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

Run from the repository root. Both implementations are checked against expected answers for 36 cases. Absolute tolerance for decimal results is `1e-12`. `null` marks an unavailable result and `invalid` denotes an input outside the specified domain.

```sh
python -B references/social-capital/studies/claims/networks/check.py
```

- [Implementation, commentary, translation and internal checks for 06](../../../../../RESEARCH.md#en-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Review of 06 and implementation of 07](../../../../../RESEARCH.md#en-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Independent review of 07](../../../../../RESEARCH.md#en-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
