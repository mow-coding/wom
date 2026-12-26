# Ten arguments about ties and resources

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Study notes](../../theory/README.en.md) · [Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

A change in reported behavior need not imply a change of friends. R13 constructs three histories with identical counts. Each opening sentence identifies an argument from the cited work. The code checks conditional implications in synthetic examples designed for this project.

<a name="f06"></a>

## [F06](../../../CATALOGUE.md#f06) · Intergenerational closure

[Coleman (1988), S106–S107, S113](../../theory/README.en.md#f06)

When the parents of friends are in contact, they may coordinate supervision.

**Model assumptions** · `closure(friend_parents, contacts)` · Assign one parent per child. Among parent pairs linked by a friendship between their children, count pairs who communicate.

**Contrast and limits** · One parental contact can close 0 or 1 eligible dyads. Unobserved contact data leave closure unknown. Closure guarantees neither sanctions nor school retention.

<a name="r05"></a>

## [R05](../../../CATALOGUE.md#r05) · Tie strength and kinds of support

[Wellman & Wortley (1990), 562, 566–567](../../theory/README.en.md#r05)

People turn to different ties for different forms of support.

**Model assumptions** · `support([[intimate, voluntary, contexts, helps], …])` · A strong tie meets at least 2 criteria among intimacy, voluntary association and contact in at least 3 of 9 settings. Vary the support type for the same 3 ties.

**Contrast and limits** · The emotional support rate among strong ties is 1. The strong-tie share among providers is 2/3. Financial support comes only from outside the strong ties. These are illustrative proportions.

<a name="f10"></a>

## [F10](../../../CATALOGUE.md#f10) · Sources and outcomes

[Portes (1998), 5 n. 2, 6, 19–21](../../theory/README.en.md#f10)

Inferring social capital from assistance received and then invoking it to explain that assistance risks circularity.

**Model assumptions** · `loan([[id, willing, means], …], received)` · For one borrower, record each potential lender’s willingness and means to provide the full amount separately. Exclude pooled loans.

**Contrast and limits** · No loan may mean that nobody was willing or that willingness and means resided in different people. Even when one lender has both, receipt requires a separate observation. If a loan was received although nobody listed could give it, `unlisted` marks the gap in the list.

<a name="f11"></a>

## [F11](../../../CATALOGUE.md#f11) · Access and mobilization

[Lin (1999), 471–473, 480](../../theory/README.en.md#f11)

Reachable positions in a network can differ from the position of the contact mobilized in a job search.

**Model assumptions** · `resources([[id, status], …], used)` · Use a synthetic 0–100 scale. Compare the highest accessible score with the score of one contact actually used.

**Contrast and limits** · With access to a maximum of 80, a job seeker may use a contact scoring 80 or 40, or none. Access does not determine job attainment.

<a name="f12"></a>

## [F12](../../../CATALOGUE.md#f12) · Between and within job search channels

[Lin (2001), 92–93](../../theory/README.en.md#f12)

Using a personal contact and the resources available through that contact raise distinct questions. Independent source comparison for this chapter is pending.

**Model assumptions** · `attainment([[route, status], …])` · Restrict the example to employed people using mutually exclusive formal and personal channels. Split the latter by the status of the helper.

**Contrast and limits** · The high-minus-low status contrast stays at +30 points. Changing the mix of helpers moves the personal-minus-formal contrast from −5 to +2.5. These are descriptive differences among employed people.

<a name="f17"></a>

## [F17](../../../CATALOGUE.md#f17) · Bonding and bridging

[Putnam (2000), ch. 1, web ed., 14](../../theory/README.en.md#f17)

The two dimensions can coexist to varying degrees within a group.

**Model assumptions** · `dimensions([[same_area, cross_job], …])` · Record shared neighborhood and different occupations for each pair. These are our proxies.

**Contrast and limits** · Among 3 ties, 2 can be local and 1 cross occupations, with either 0 or 1 meeting both conditions. Trust and information flow remain unmeasured.

<a name="r13"></a>

## [R13](../../../CATALOGUE.md#r13) · Worldviews and friendship composition

[Vaisey & Lizardo (2010), 1602–1605](../../theory/README.en.md#r13)

The authors hypothesize that friendships at odds with one’s worldview dissolve faster.

**Model assumptions** · `change(before, after) · [id, behavior, report]` · US adolescents reported behavior for up to 5 friends. We add synthetic identities, actual behavior and compatibility with a worldview.

**Contrast and limits** · A reported count can fall from 1 to 0 through replacement, behavior change or reporting change. Reassigning compatibility can reverse the exit-rate contrast with reports held fixed. Leaving the roster need not mean the friendship ended.

<a name="r07"></a>

## [R07](../../../CATALOGUE.md#r07) · Intimacy and exchange in short-lived ties

[Desmond (2012), 1311, 1316–1318, 1328–1329](../../theory/README.en.md#r07)

Brief ties observed in Milwaukee sometimes involved intensive interaction.

**Model assumptions** · `exchange(events) · A>B, B>A` · For one episode between new acquaintances, preserve the order of codes for closeness, substantial time together, directed transfers, promises, withdrawals and observed termination.

**Contrast and limits** · A withdrawn promise supplies no reverse transfer. Observation may stop before the tie ends. Flows in both directions need not have equal value, and these codes cannot classify the tie on their own.

<a name="r22"></a>

## [R22](../../../CATALOGUE.md#r22) · Personality, direction and perception

[Selden & Goodie (2017 proof), 1–2, 6–8, 17](../../theory/README.en.md#r22)

Personality may relate differently to network position and perception of structure.

**Model assumptions** · `perception(ego, nominations, perceived)` · Compare directed nominations with a perceived graph. Contrast A, assigned a high trait level, with the mean of B and C, assigned low levels.

**Contrast and limits** · Transposing the arrows moves the outgoing and incoming contrasts from (−1, +2) to (+2, −1). Perceptions can be held fixed. The nomination record is a reference for comparison. No causal effect of personality follows.

<a name="r03"></a>

## [R03](../../../CATALOGUE.md#r03) · Composition of personal networks

[Brashears, Brashears & Harder (2020), 367–369, 375](../../theory/README.en.md#r03)

Diversity depends on whose differences are measured. The review of revision 06 checked the full text.

**Model assumptions** · `composition(ego, alters)` · Hold the discussion partners’ categories fixed at X, X, X, Y. Compare differences from ego with differences within pairs of alters. The second measure is our contrast.

**Contrast and limits** · Changing ego from X to Y raises the unlike-ego share from 1/4 to 3/4. The unlike-pair share remains 1/2. Neither recall ability nor diversity in the entire network can be inferred.

## Reproduction

Each row contains the reference ID, case name, function arguments and expected result. Both languages check 3 scenarios and 1 invalid input per work, plus 99 perturbations for R05, F12 and R22. A proportion with a zero denominator is undefined. The absolute numerical tolerance is 10⁻¹².

```sh
python -B references/social-capital/studies/claims/theory/check.py
```

- [Implementation, commentary, translation and internal checks for 06](../../../../../RESEARCH.md#en-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Review of 06 and implementation of 07](../../../../../RESEARCH.md#en-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Independent review of 07](../../../../../RESEARCH.md#en-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
