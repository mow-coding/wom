# 論文の主張と実行可能な反例

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← 社会ネットワークの測定と推論](../../README.ja.md) · [文献目録](../../CATALOGUE.md) · [TSV](index.tsv)

前提を一つ変えたり、同じ観測結果を生む異なる過程を構成したりすることで、各文献の議論から導かれる含意を検討する。理論全体の形式化と元データによる分析の再現は別の課題である。

| 事例と限界 | ID | 入力と期待値 |
|---|---|---|
| [古典の中心命題](../core/README.ja.md) | [F02](../../CATALOGUE.md#f02) · [F08](../../CATALOGUE.md#f08) · [F20](../../CATALOGUE.md#f20) · [R08](../../CATALOGUE.md#r08) | [JSON](../core/cases.json) · [Python](../core/rules.py) · [JavaScript](../core/rules.mjs) |
| [資源、支援と関係の変化](theory/README.ja.md) | [F06](../../CATALOGUE.md#f06) · [R05](../../CATALOGUE.md#r05) · [F10](../../CATALOGUE.md#f10) · [F11](../../CATALOGUE.md#f11) · [F12](../../CATALOGUE.md#f12) · [F17](../../CATALOGUE.md#f17) · [R13](../../CATALOGUE.md#r13) · [R07](../../CATALOGUE.md#r07) · [R22](../../CATALOGUE.md#r22) · [R03](../../CATALOGUE.md#r03) | [JSON](theory/cases.json) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) |
| [仲介、移動とネットワークの測定](networks/README.ja.md) | [F15](../../CATALOGUE.md#f15) · [C01](../../CATALOGUE.md#c01) · [C02](../../CATALOGUE.md#c02) · [C04](../../CATALOGUE.md#c04) · [C05](../../CATALOGUE.md#c05) · [C06](../../CATALOGUE.md#c06) · [C07](../../CATALOGUE.md#c07) | [JSON](networks/cases.json) · [Python](networks/rules.py) · [JavaScript](networks/rules.mjs) |
| [地域と健康](health/README.ja.md) | [C09](../../CATALOGUE.md#c09) · [C23](../../CATALOGUE.md#c23) · [C10](../../CATALOGUE.md#c10) · [C12](../../CATALOGUE.md#c12) · [C16](../../CATALOGUE.md#c16) · [C15](../../CATALOGUE.md#c15) · [C11](../../CATALOGUE.md#c11) | [JSON](health/cases.json) · [Python](health/rules.py) · [JavaScript](health/rules.mjs) |

## 比較例の解釈

R13で、ある行動を取る友人の数が、回答者の報告では1人から0人になったとする。友人の入れ替わり、同じ友人の行動の変化、回答者の報告だけの変化のいずれでも、この観測値になる。友人を個人単位で追跡すれば入れ替わりは区別できるが、行動と認識の変化を区別するには別の観測が必要になる。

[R13](theory/README.ja.md) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) · [JSON](theory/cases.json)

入力には架空のデータを用いた。各解説で原文の該当箇所と前提条件を確認し、同じフォルダの入力と期待値をPythonとJavaScriptの関数と照合できる。既存の数値の検算は別に残した。

```sh
python -B references/social-capital/studies/claims/check.py
```

[Python + Node.js](check.py) · [SQLite](../core/homophily.sql) · [Rust · R08](../ports/check.py) · [NetworkX](../core/networkx_check.py) · [05 · Python + JavaScript](../calculations/check.py)

<a name="coverage"></a>

## 05版の原文照合範囲

主要文献28件のうち19件を原文と照合し、9件は未照合である。以下の区分は検証者が確認した範囲を示す。表は05版の検証時点の状態である。

**A / B / C / D / E / F** · 対象版全体／関連箇所／異版または一部のみ／要旨／書誌・間接引用／未確認

05版の初回公開後、Anthropic Claude Code が原文と実装を照合した。`claude-fable-5-2` は `max` で初期検証を担当し、`medium` は作業の中断と進捗の記録にのみ用いた。`claude-opus-5-6` は `high` で追加の照合と反例の検討を行い、最終判断を報告書にまとめた。

主要28文献のうち、最初の照合を Fable が7件、Opus が12件担当した。Opus は先の7件の指摘を再確認し、追加11事例のうち3件も照合した。 [版ごとの担当記録](../../../../RESEARCH.md#ja-05)

[05 · TSV](../review-05.tsv) · [05 · c83327f](https://github.com/MOW-Basoon/wom-research/tree/c83327f9821a6bbaa1b7ba86896f985e209d8e30)

| 05 | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 28 | 13 | 2 | 4 | 6 | 2 | 1 |
| +11 | 0 | 3 | 0 | 2 | 6 | 0 |

**D–F · 28** · F12 R03 C01 C02 C05 C07 C09 C15 C11

**D–F · +11** · R23 R24 R31/X03 R15 R32 F04 R28 R30

## 06版の検証と07版の実装

06版の検証では28編を対象とした。23編は示した版の全体、4編は異版または一部を確認し、C09は原文を確認できなかった。この検証の指摘に従い、07版では120の議論を[規則と事例](../arguments/README.ja.md)に結びつけた。

| 版 | 担当 | ツール · モデル · 推論水準 |
|---|---|---|
| 06 | 実装 | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | 検証 | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | 規則、事例、検査、解説、翻訳、自己検証 | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | 独立検証 | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | 検証結果の反映 | Anthropic Claude Code · `claude-opus-5-6` · `high` |

同じClaudeが前の版を検証し、今回の版を実装した。07版の検証範囲と担当は[研究記録](../../../../RESEARCH.md#ja)に示した。

第3回の検証後、Opus が修正を加え、R08 を Rattle で実装した。公開版 `03535d7` について、Codex の主セッションと補助セッション1件が計算と文書の一部、R08 の Rust 互換コードを確認した。Rattle の再コンパイルと全原文の再照合は行っていない。 [版ごとの担当記録](../../../../RESEARCH.md#ja-07)
