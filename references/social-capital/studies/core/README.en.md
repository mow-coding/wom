# Tie strength, constraint, resources and opportunities for contact

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Catalogue guide](../../README.en.md) · [Related readings and numerical checks](../theory/README.en.md)

Does having half your friends in your own group indicate strong homophily? The same friendships can yield opposite conclusions as the pool of potential contacts changes. Each case separates a published claim from the assumptions needed to compute an example. Inputs are synthetic except where we check published numbers or reconstruct a diagram.

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · Tie strength and local bridges

Granovetter (1973), pp. 1361–1365. The hypothesis predicts greater overlap in the acquaintances of people with stronger ties. We divide the number of shared acquaintances by the number known to either person, excluding the pair themselves. The ratio is undefined if the denominator is zero. For the argument, the author makes the stronger assumption that a “forbidden triad” never occurs. Such a triad consists of two strong ties sharing an endpoint and no tie between the other two people.

Each row for `bridge(edges, a, b)` is `[person, person, strength]`. We assume complete observation of undirected ties at one point in time. A weak tie is 1, a strong tie 2 and an omitted pair has no tie. Unresolved nonresponse violates this assumption. If removing a tie leaves a shortest path of more than 2 steps between its endpoints, it is a local bridge. A bridge has no alternative path and its span is infinite. For an initially absent tie, bridge status is `null`.

- In the absence of forbidden triads, a strong tie with another strong tie at either end admits a path through the third person. The focal tie cannot be a local bridge.
- A strong tie in an isolated dyad is a bridge. A weak tie in a triangle is not a local bridge. In a square with no diagonals, removing any side leaves a path of length 3.

Coding each pair of 4 people as absent, weak or strong gives 729 networks and 4,374 pair checks. None of the 468 pairs meeting the stated conditions violated the implication. This enumeration cannot estimate the empirical association between strength and overlap.

**Two distinct claims.** The overlap hypothesis on p. 1362 predicts greater overlap as ties become stronger. We operationalize this tendency by averaging dyadic overlap for absent, weak and strong ties in a five-person network. Exchanging only the strengths of ties 2–3 and 2–4 changes the means from (1/3, 2/3, 5/6) to (1/3, 11/15, 2/3). Both networks lack forbidden triads, and every strong tie has an adjacent strong tie. In both, no strong tie is a local bridge. Yet weak ties have higher mean overlap in the second network. Closure alone does not imply an ordering of the means. The empirical tendency requires observational evidence.

[`overlap_contrast()`](check.py)

### How far can news travel after the loss of a tie?

Granovetter (pp. 1365–1366, notes 8 and 11) predicts a greater average reduction in transmission probability upon removal of a weak tie. He notes the scarcity of evidence for the assumption that more numerous, shorter paths facilitate transmission. He leaves the weights of time, emotional intensity, intimacy and reciprocal services unspecified (p. 1361). We take strength as an input.

`reach_loss(edges, hops)` allows one edge per step. Starting from the original network each time, it removes a single tie and counts previously reachable unordered pairs that can no longer reach one another within the allotted steps. It returns losses in input order and means by tie strength. The mean is undefined for a strength with no ties.

Two groups of three have strong ties within each group and two weak ties between groups. Of 14 pairs within two steps, deleting a weak tie costs 3 pairs on average, compared with 2/3 of a pair for a strong tie. Allow three steps and all 15 pairs remain reachable after any single deletion. If only one tie initially connects the groups, removing it disconnects 9 pairs. This measure captures the dependence of potential reach on time and alternative routes. It estimates neither transmission probabilities nor path counts.

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Network constraint and the number of peers

Burt (1997), p. 341, Figure 1, pp. 345–347, 355 and 358–361. Let `p(i,j)` be the share of person i’s relational investment allocated to j. In `constraint(edges, ego)`, each positive weight is divided by the sum of weights for that person. Direct and indirect shares are added before squaring. We sum over direct contacts and return `null` for an isolate.

`C(i) = Σⱼ (p(i,j) + Σ[q ≠ i,j] p(i,q) × p(q,j))²`

Our reading of the diagram retains only ego and 5 direct contacts, with equal weights on undirected ties. With no ties among the contacts, constraint is 1/5. Adding 1–3, 2–3, 3–5 and 4–5 gives 1931/3600. Multiplying by 100 yields displayed scores of 20.0 and 53.6. Of the 1,024 possible labelled configurations among the contacts, 60 display 53.6. The score alone cannot identify the ties.

Burt predicts a weaker negative correlation between constraint and relative success when more people do the same work. The number of peers proxies competition and legitimacy. For a job category, `peer_curve(N, a, b)` predicts the magnitude of the correlation as `a × Nᵇ`. As N rises from 24 to 276, curve C falls from 0.750 to 0.117 using the text (8.40, −0.76) and from 0.704 to 0.105 using the figure label (8.40, −0.78). Extrapolations above 1 are flagged as inadmissible correlations. These calculations do not identify an individual’s promotion probability or a causal effect of peer count.

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Mobilizable ties and the capital of each contact

Bourdieu (1986), English reprint, p. 21. The bibliographic evidence suggests [Ball, ed. (2004)](https://doi.org/10.4324/9780203464106). The corresponding page in the first edition was not verified in this comparison. The volume of social capital depends jointly on the size of the network one can actually mobilize and the capital held by each contact. The author specifies no aggregation formula.

Each row for `capital(contacts)` is `[contact ID, mobilizable, amount of one resource]`. We require a common unit and reject unknown availability. Two contacts holding 1 and 9 units or 5 and 5 units have the same total of 10. The largest holding is 9 in one case and 5 in the other. With 3 contacts holding 1 each, the total falls to 3. The sum and the maximum are alternative illustrative summaries. Actual transfers and conversion rates between forms of capital remain unobserved.

Hold the three amounts at 1, 9 and 30. Making the last contact’s resources accessible raises the sum from 10 to 40 with the same three contacts.

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Baseline and inbreeding homophily

McPherson, Smith-Lovin & Cook (2001), p. 419 and note 5, pp. 420 and 433. Baseline homophily arises from the composition of the opportunity set. Inbreeding homophily measures similarity beyond that baseline. Organizational structure and correlations between attributes can contribute alongside individual preferences.

`homophily(same_pool, other_pool, same_ties, other_ties)` excludes ego. Assuming equal chances of friendship for each candidate, we subtract the same-group share in the pool from the observed share among friends. With 1 friend in each group, a pool of (2, 6) yields +25 percentage points and a pool of (6, 2) yields −25 percentage points. This difference is our choice of measure. With no friends, both the observed proportion and the difference are undefined.

## Reproduction

[cases.json](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs) · [SQLite](homophily.sql) · [check.py](check.py)

Run from the repository root with Python and Node.js. Identifiers and counts are nonnegative integers. Graph weights are positive integers. Each implementation is checked against the specified outputs for 42 cases. SQLite also evaluates the 5 valid R08 cases. The absolute tolerance is `1e-12`.

```sh
python -B references/social-capital/studies/core/check.py
```

The optional [networkx_check.py](networkx_check.py) compared 2,916 F02 edges and 1,024 F08 networks with NetworkX 3.6.1. Path length ignores tie strength. Agreement between programs leaves source interpretation and measurement validity open to review.

- [Implementation, commentary, translation and internal checks for 06](../../../../RESEARCH.md#en-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Review of 06 and implementation of 07](../../../../RESEARCH.md#en-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Independent review of 07](../../../../RESEARCH.md#en-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
