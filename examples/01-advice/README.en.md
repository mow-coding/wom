# Survey nonresponse and explicit non-nomination

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../../README.en.md) · [TSV](responses.tsv) · [Python](advice.py) · [JavaScript](advice.mjs) · [Perl](advice.pl) · [SQLite](advice.sql) · [SQL DDL](schema.sql)

In a survey of advice seeking, A names B and C, and D names B. B explicitly reports seeking advice from nobody. C does not respond. B has two observed nominations and could have three if C responded. C already has one incoming nomination.

| member | outgoing | incoming_observed | incoming_upper |
| --- | ---: | ---: | ---: |
| A | 2 | 0 | 1 |
| B | 0 | 2 | 3 |
| C | UNKNOWN | 1 | 1 |
| D | 1 | 0 | 1 |

The two-column TSV uses the first column as the roster. IDs are case-sensitive and consist of ASCII letters, digits, underscores or hyphens. `NONE` and `UNKNOWN` are reserved in any case and valid responses only in uppercase. Repeated nominations count once. Blank lines, whitespace in IDs, self-nominations, unlisted advisers and conflicting response types are rejected.

## Run an example

`member\tadviser` · LF / CRLF

Requires Python, Node.js and Perl. SQLite runs through Python’s standard library. Each implementation checks 5 valid inputs and rejects 16 invalid inputs.

```sh
python -B examples/01-advice/check.py
```

[NetworkX](compare_networkx.py) · [Review scope and AI contributions](../../RESEARCH.md#en)

[Implementation and review](../../RESEARCH.md#en-01) · OpenAI Codex · `gpt-6.3-astra` · The lead session switched from `high` to `ultra`. All three supporting sessions used `ultra`.
