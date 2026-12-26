# Processes compatible with the same observations

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Measurement and inference in social networks](../../README.en.md)

We invented these examples to test how conclusions depend on assumptions.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

The occupational attainment abstract covers 399 employed men. Imagine a second list of the same size. Without knowing the overlap we count between 399 and 798 distinct people. Equal counts establish neither identical membership nor independent samples.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

The abstract studies ties and perceived team psychological safety. Suppose friendship and high perceived safety are binary and we observe (0,0) then (1,1). If each changes once at a different time, the middle state could be (1,0) or (0,1). The endpoints cannot settle the order.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

An income unit may include several people. For each unit, take the mean of its share of combined income across pairings with every other unit. Square the difference between that mean and 0.5, then average across units to obtain Q. The authors explicitly assign Q = 0.25 when one unit earns all the income (section on intrahousehold income distribution).

**Hypothetical case** · Q is about 0.03630 for incomes of (10, 20, 40) and remains the same if all incomes double. For (0, 0, 10), Q = 0.25. If any income is positive, a unit with no income has a mean share of 0 whether we omit pairs that yield 0/0 or assign both units a share of 0 in those pairs. We leave Q undefined when all incomes are 0. The index alone cannot establish whether care was exchanged for housing.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

The abstract reports better predictions of social competence when motivation is added to personality traits. For the same three people, change illustrative errors from (1,−1,1) to (0,0,2.5). Total absolute error falls from 3 to 2.5 while total squared error rises from 3 to 6.25. We chose these scoring rules.

### [Python](check.py) · [JavaScript](claims.mjs)

Compare both implementations against the same expectations. Run in this folder.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Review scope and AI contributions](../../../../RESEARCH.md#en)

[Review stages for revision 05 as a whole](../../../../RESEARCH.md#en-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (initial comparison), `medium` (stopping work and recording progress) · `claude-opus-5-6` · `high` (further comparisons and final assessment)
