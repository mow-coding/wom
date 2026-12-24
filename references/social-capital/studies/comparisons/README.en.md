# Different paths to the same observation

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Guide to social capital and network research](../../README.en.md)

We invented these examples to test how conclusions depend on assumptions.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

The occupational attainment abstract covers 399 employed men. Imagine a second list of the same size. Without knowing the overlap we count between 399 and 798 distinct people. Equal counts establish neither identical membership nor independent samples.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

The abstract studies ties and perceived team psychological safety. Suppose friendship and high perceived safety are binary and we observe (0,0) then (1,1). If each changes once at a different time, the middle state could be (1,0) or (0,1). The endpoints cannot settle the order.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

Following the section on intrahousehold income distribution, pair each income unit with each other unit. Units need not be individuals. Average the unit’s shares of each pair’s combined income. Square the distance of that average from 0.5 and average across units. Incomes of 10, 20 and 40 give about 0.03630, as does doubling every income. For 0, 0 and 10 we leave the index undefined because of 0/0. These shares cannot establish an exchange of housing for care.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

The abstract reports better predictions of social competence when motivation is added to personality traits. For the same three people, change illustrative errors from (1,−1,1) to (0,0,2.5). Total absolute error falls from 3 to 2.5 while total squared error rises from 3 to 6.25. We chose these scoring rules.

### [Python](check.py) · [JavaScript](claims.mjs)

Compare both implementations against the same expectations. Run in this folder.

```sh
python -B check.py
```
