# Arguments and executable counterexamples

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Measurement and inference in social networks](../../README.en.md) · [Catalogue](../../CATALOGUE.md) · [TSV](index.tsv)

Each model varies a premise or constructs different processes compatible with the same observations. The exercises cover selected implications of the cited works. Formalizing entire theories and reproducing analyses of the original data remain separate tasks.

| Cases and limits | ID | Inputs and expected results |
|---|---|---|
| [Core propositions](../core/README.en.md) | [F02](../../CATALOGUE.md#f02) · [F08](../../CATALOGUE.md#f08) · [F20](../../CATALOGUE.md#f20) · [R08](../../CATALOGUE.md#r08) | [JSON](../core/cases.json) · [Python](../core/rules.py) · [JavaScript](../core/rules.mjs) |
| [Resources, support and changing ties](theory/README.en.md) | [F06](../../CATALOGUE.md#f06) · [R05](../../CATALOGUE.md#r05) · [F10](../../CATALOGUE.md#f10) · [F11](../../CATALOGUE.md#f11) · [F12](../../CATALOGUE.md#f12) · [F17](../../CATALOGUE.md#f17) · [R13](../../CATALOGUE.md#r13) · [R07](../../CATALOGUE.md#r07) · [R22](../../CATALOGUE.md#r22) · [R03](../../CATALOGUE.md#r03) | [JSON](theory/cases.json) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) |
| [Brokerage, mobility and network measurement](networks/README.en.md) | [F15](../../CATALOGUE.md#f15) · [C01](../../CATALOGUE.md#c01) · [C02](../../CATALOGUE.md#c02) · [C04](../../CATALOGUE.md#c04) · [C05](../../CATALOGUE.md#c05) · [C06](../../CATALOGUE.md#c06) · [C07](../../CATALOGUE.md#c07) | [JSON](networks/cases.json) · [Python](networks/rules.py) · [JavaScript](networks/rules.mjs) |
| [Neighbourhoods and health](health/README.en.md) | [C09](../../CATALOGUE.md#c09) · [C23](../../CATALOGUE.md#c23) · [C10](../../CATALOGUE.md#c10) · [C12](../../CATALOGUE.md#c12) · [C16](../../CATALOGUE.md#c16) · [C15](../../CATALOGUE.md#c15) · [C11](../../CATALOGUE.md#c11) | [JSON](health/cases.json) · [Python](health/rules.py) · [JavaScript](health/rules.mjs) |

## Interpreting a contrast

In R13 a respondent initially reports 1 friend who engages in a given activity and later reports 0. The friend could have been replaced, the same friend could have changed behaviour, or the report alone could have changed. All three inputs produce identical reports. Matching friend identities reveals turnover. Distinguishing behaviour from perception requires additional evidence.

[R13](theory/README.en.md) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) · [JSON](theory/cases.json)

All inputs are synthetic. Each guide specifies the source location and assumptions. Compare the inputs and expected answers with the Python and JavaScript functions in its folder. Earlier numerical checks are maintained separately.

```sh
python -B references/social-capital/studies/claims/check.py
```

[Python + Node.js](check.py) · [SQLite](../core/homophily.sql) · [Rust · R08](../ports/check.py) · [NetworkX](../core/networkx_check.py) · [05 · Python + JavaScript](../calculations/check.py)

<a name="coverage"></a>

## Source coverage for revision 05

19 of 28 core works were compared with source texts. For 9 the comparison remains open. The levels below describe the reviewer’s access. The table shows the state at the review of revision 05.

**A / B / C / D / E / F** · Entire edition examined / relevant passages / other edition or limited passages / abstract / bibliography or secondary citation / unavailable

After revision 05 was published, Anthropic Claude Code checked the implementation against the sources. `claude-fable-5-2` used `max` for the initial review and `medium` only to stop work and record progress. `claude-opus-5-6` used `high` for further comparisons, counterexamples and the final assessment.

Of the 28 core works, Fable made the first comparison for 7 and Opus for 12. Opus checked the earlier findings for those 7 works and also compared 3 of the 11 additional cases. [Contributions by revision](../../../../RESEARCH.md#en-05)

[05 · TSV](../review-05.tsv) · [05 · c83327f](https://github.com/MOW-Basoon/wom-research/tree/c83327f9821a6bbaa1b7ba86896f985e209d8e30)

| 05 | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 28 | 13 | 2 | 4 | 6 | 2 | 1 |
| +11 | 0 | 3 | 0 | 2 | 6 | 0 |

**D–F · 28** · F12 R03 C01 C02 C05 C07 C09 C15 C11

**D–F · +11** · R23 R24 R31/X03 R15 R32 F04 R28 R30

## Review of revision 06 and implementation of revision 07

The review of revision 06 covered 28 works. It checked the entire stated edition of 23 and another edition or part of 4. The text of C09 could not be checked. Following the findings of that review, revision 07 connects 120 arguments to [rules and cases](../arguments/README.en.md).

| Revision | Role | Tool · model · reasoning effort |
|---|---|---|
| 06 | Implementation | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Review | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Rules, cases, checks, notes, translation and self-checks | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Independent review | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Changes after the review | Anthropic Claude Code · `claude-opus-5-6` · `high` |

The same Claude reviewed the previous revision and implemented this one. The review scope and contributors of revision 07 are in the [research record](../../../../RESEARCH.md#en).

After the third review, Opus made corrections and added the Rattle implementation of R08. On published revision `03535d7`, the lead Codex session and one supporting session checked selected calculations, documentation and the Rust-compatible code for R08. They did not recompile Rattle or repeat the full source review. [Contributions by revision](../../../../RESEARCH.md#en-07)
