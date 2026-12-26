# 調査の無回答と「該当者なし」という回答

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../../README.ja.md) · [TSV](responses.tsv) · [Python](advice.py) · [JavaScript](advice.mjs) · [Perl](advice.pl) · [SQLite](advice.sql) · [SQL DDL](schema.sql)

相談相手を尋ねたところ、AはBとCを、DはBを挙げた。Bは「該当者なし」と答え、Cは無回答だった。Bを挙げた人は少なくとも2人で、Cの回答によっては3人になる。無回答のCにもすでに1人からの指名がある。

| member | outgoing | incoming_observed | incoming_upper |
| --- | ---: | ---: | ---: |
| A | 2 | 0 | 1 |
| B | 0 | 2 | 3 |
| C | UNKNOWN | 1 | 1 |
| D | 1 | 0 | 1 |

入力は2列のTSVで、第1列に現れる人を名簿とする。識別子には半角英数字、下線、ハイフンを使用し、大文字と小文字を区別する。`NONE` と `UNKNOWN` は大文字と小文字を問わず予約語で、回答記号としては大文字のみを認める。重複指名は1件と数える。空行、識別子内の空白、自己指名、名簿外の指名、回答記号と指名の混在はエラーとする。

## 実行方法

`member\tadviser` · LF / CRLF

Python、Node.js、Perl が必要で、SQLite は Python の標準ライブラリから実行する。各実装で正常な入力5件と拒否すべき入力16件を照合する。

```sh
python -B examples/01-advice/check.py
```

[NetworkX](compare_networkx.py) · [検証範囲とAIの担当](../../RESEARCH.md#ja)

[実装と検証](../../RESEARCH.md#ja-01) · OpenAI Codex · `gpt-6.3-astra` · 主セッションでは `high` から `ultra` に切り替えた。補助セッションは3件とも `ultra` を使用した。
