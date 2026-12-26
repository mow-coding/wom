# Measurement and inference in social networks

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

This collection examines when observed ties can indicate social resources, brokerage opportunities or contact between groups. The examples distinguish claims in the literature from assumptions added for computation.

[128 works and 3 correction notices](CATALOGUE.md) · [RIS for reference managers](references.ris) · [Back to wom](../../README.en.md)

## [Arguments and executable counterexamples](studies/claims/README.en.md)

[Tie strength, constraint, mobilizable resources and homophily](studies/core/README.en.md) compares central claims in four works. If half of one’s friends are in the same group, a baseline of 25% or 75% among eligible contacts yields a gap of +25 or −25 percentage points.

[Editions and review coverage](studies/review-05.tsv) · [Review scope and AI contributions](studies/claims/README.en.md#coverage)

Of 28 core works selected from the catalogue, 19 were compared with source passages or other editions by Claude for revision 05. Source comparison is pending for 9. Judgement was also deferred on 4 of 11 additional examples. The review of revision 06 checked the text or another edition of 27 works. Revision 07 connects [120 arguments](studies/arguments/README.en.md) to rules and cases. The review scope and contributors of revision 07 are in the [research record](../../RESEARCH.md#en).

Cross-language agreement and transcription accuracy are checked separately. Seven fields from 5 works are compared against two sets of readings. Three tests introduce the same error in both implementations.

[TSV](studies/calculations/source-values.tsv) · [Python](studies/calculations/check.py) · [JavaScript](studies/core/rules.mjs) · [SQLite](studies/core/homophily.sql)

```sh
python -B references/social-capital/studies/core/check.py
python -B references/social-capital/studies/calculations/test_mutations.py
```

R08 has a Rust implementation to compare input types and precision. The optional test requires a Rust compiler supporting the 2021 edition and a linker.

[Rust](studies/ports/homophily.rs) · [R08](studies/core/README.en.md#r08) · [JSON](studies/core/cases.json)

```sh
python -B references/social-capital/studies/ports/check.py
```

Two statements of F02 and the comparison in R08 are also proved in AnTT. A strong tie next to another strong tie cannot be a bridge, and if the third tie is strong as well, groups of strong ties are cliques. A network of four people shows that this can fail when the third tie is weak. A proof shows only that the conclusion follows from its premises. It does not show that people behave so or that the works were read correctly.

AnTT is the proof checker that comes with [Rattle](https://github.com/anthropics/rattle), a language Anthropic released for research in December 2026. The proofs were checked with commit `3237c14`, built on Linux. There are no published binaries and it has to be built, so this check is optional.

[Bridge](studies/ports/granovetter/src/Bridge.antt) · [Clique](studies/ports/granovetter/src/Clique.antt) · [Homophily](studies/ports/granovetter/src/Homophily.antt)

```sh
python -B references/social-capital/studies/ports/proofs.py path/to/rattle/antt
```

R08 is also written in Rattle. It was compiled with AnTT alone, without building the whole Rattle compiler. This produces an executable and proves no contract of the function. It takes about 17 minutes and 4 GB of memory.

[Rattle](studies/ports/homophily.rt)

```sh
python -B references/social-capital/studies/ports/rattle.py path/to/rattle
```

## Units and evidence

Several contacts can pass on the same job opening. A list can keep its length even if every name changes. We count people, ties and resources separately and specify the time of observation.

[Ties and resources](studies/theory/README.en.md) · [Brokerage, mobility and health](studies/applied/README.en.md) · [Nominations and changing lists](studies/bridges/README.en.md) · [Corrections and numerical checks](studies/corrections/README.en.md) · [Different paths to the same observation](studies/comparisons/README.en.md)

Each of the first two guides covers 14 works. Find a study’s ID (for example, F20) in the output below. The checks use reported figures or synthetic examples under stated assumptions. We did not reanalyse the original data.

When text and tables disagree we keep both readings. A [correction](CATALOGUE.md#x03) attributes the 58% in a friendship and happiness [abstract](CATALOGUE.md#r31) to all study variables together.

[Run the main calculations](studies/calculations/check.py)

```sh
python -B references/social-capital/studies/calculations/check.py
python -B references/social-capital/studies/bridges/check.py
python -B references/social-capital/studies/corrections/check.py
python -B references/social-capital/studies/comparisons/check.py
```

## Start with a question

| Question | Reading guide |
| --- | --- |
| Who could have helped me find work, and who actually did? | [Resources, brokerage and circular explanations](concepts.md#en) |
| How often do strong ties provide support? How much support comes from strong ties? | [Denominators, friendship choices and change](measurement.md#en) |
| How do we check group membership, nomination direction and sample size? | [Four ways to read a relationship](readings.md#en) |
| If the form allows only one name, how do we record other ties? | [Survey questions, nomination limits and missing data](questions.md#en) · [Advice survey](../../examples/01-advice/README.en.md) |
| Can we subtract two rankings of moves in Seoul row by row? | [Units of analysis in cities, social roles and health](context.md#en) |
| Can someone be a source of both help and stress? | [Interviews, network maps and context](interpretation.md#en) |
| Did the choice of the first recipients change behavior across a village? | [Field experiments, spillovers and corrections](trials.md#en) |

## The same four friends in two groups

In [Chetty et al. I](CATALOGUE.md#n37), Fig. 2a, the authors compare places by doubling the share of above-median friends among people below the median. [Part II](CATALOGUE.md#n38) distinguishes opportunities to meet people in a group from patterns of friendship within it.

In this fictional example, the cutoff is the median socioeconomic status of the **whole population**. I am below it. Each group has 20 members including me. All four of my friends belong to the group. Let `p` be the share of my friends above the cutoff and `e` the share of all group members above it.

| Group | Friends above cutoff | Members above cutoff | 2p | Friending bias 1 − p/e |
| --- | ---: | ---: | ---: | ---: |
| A | 1/4 | 5/20 | 0.5 | 0 |
| B | 1/4 | 10/20 | 0.5 | 0.5 |

In B the share among my friends is half the group share. This gap alone cannot establish preference or intent to discriminate. Here `2p` describes one person. Reproducing an area estimate would also require matching the study population and aggregation procedure.

[Python](exposure.py) and [SQL](exposure.sql) compare six cases. With friends but none above the cutoff, `p = 0`. With no friends the denominator is zero, so `p` is undefined. If `e = 0`, the bias is undefined. The output uses `null` for undefined values.

## When friends look alike, did one change the other?

Start with a [longitudinal study](CATALOGUE.md#n01), then look at [Table 3 of a study using height as a plausibility check](CATALOGUE.md#n02). The coefficient on a friend’s current height is 0.18 in column 2 and 0.01 in column 3, which includes the respondent’s previous height. A claim about a coefficient needs a column reference.

[Shalizi and Thomas](CATALOGUE.md#n03) show how an unobserved trait affecting both tie selection and behavior can make directional differences in regression coefficients insufficient to identify influence. [Aral et al.](CATALOGUE.md#n09) match people on observed characteristics and discuss factors that could remain. [VanderWeele](CATALOGUE.md#n04) asks how strong hidden factors would have to be to change an inference. Judging whether such values are plausible takes further evidence.

**Our counterexample** uses a shared invitation that arrives half the time. A can attend on day one and B on day two. Normally A attends exactly when the invitation arrives.

| B’s rule | Observed (A, B) | B’s attendance if we set A absent | B’s attendance if we set A present |
| --- | --- | ---: | ---: |
| Attend if invited | (0,0) or (1,1), equally likely | 50% | 50% |
| Attend if A attended | (0,0) or (1,1), equally likely | 0% | 100% |

The explanations diverge when we change A’s attendance alone, leaving the invitation unchanged. [Python](twins.py) and [JavaScript](twins.mjs) check the arithmetic. This example covers a single common cause. It neither proves a general theorem about homophily nor estimates a real effect.

## From a classic to later studies

- Compare [Granovetter on weak ties](CATALOGUE.md#f02) with the [experiment on recommendations and job mobility](CATALOGUE.md#n05). The platform varied connection recommendations at random. The pattern of job mobility depended on whether tie strength was measured by mutual contacts or interaction intensity.
- After the [review of homophily](CATALOGUE.md#r08), ask when friendships formed and when behavior changed in studies of [smoking](CATALOGUE.md#n31) and [grades](CATALOGUE.md#n33). A [model of friendship, advice and job preferences](CATALOGUE.md#n36) distinguishes person-to-person ties from links between people and firms.
- Read [Simmel on the third party](CATALOGUE.md#f01) and our [three-person example](../../examples/02-third-party/README.en.md), then turn to [Cornwell’s measures](CATALOGUE.md#n42). If two acquaintances do not know each other, am I necessarily their only intermediary?

## Coverage and checks

We selected works by research question. Health and medical indexes feature heavily, so this guide does not provide systematic coverage across journals or languages. Inclusion does not imply endorsement. Each [catalogue entry](CATALOGUE.md) ends with a locator.

| Label | Material checked | Works |
| --- | --- | ---: |
| `body` | Specified passages in the article, chapter or book | 65 |
| `tables` | Tables and figures | 1 |
| `abstract` | Interpretation restricted to the abstract | 56 |
| `record` | Bibliographic information only. No results inferred | 6 |

[Foundations F](foundations.tsv) · [Relationships R](relationships.tsv) · [Contexts C](contexts.tsv) · [Further studies N](inference.tsv) · [Separate notices X](notices.tsv). The guide includes journal articles, books and chapters. The RIS file contains all 131 entries including the notices. Titles and author names follow the cited records. Our [licenses](../../LICENSING.md#en) grant no rights over third-party works.

Run these commands from the repository root with Python 3.9+ and Node.js 18+. The first checks for duplicates and stale generated files. The next two check the fictional examples across implementations.

```sh
python references/social-capital/build.py --check
python references/social-capital/exposure.py
python references/social-capital/twins.py
```

After editing the source tables, run the [builder](build.py) without `--check`. It cannot establish whether a paper’s conclusions hold or external links currently resolve.

The researcher defined the topic and scope. The lead OpenAI Codex session and three supporting sessions all used `gpt-6.3-astra` with reasoning effort set to `ultra`. They shared responsibility for selecting studies, checking claims against sources, designing examples, writing code, translating the text and checking their own work. At the time of the initial release of 05, independent reviews by Claude and by external researchers were still pending. [Research log and AI settings](../../RESEARCH.md#en)

After revision 05 was published, Anthropic Claude Code checked the implementation against the sources. `claude-fable-5-2` used `max` for the initial review and `medium` only to stop work and record progress. `claude-opus-5-6` used `high` for further comparisons, counterexamples and the final assessment. [Source coverage in revision 05](../../RESEARCH.md#en-05)

- [Review of 06 and implementation of 07](../../RESEARCH.md#en-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Independent review of 07](../../RESEARCH.md#en-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
