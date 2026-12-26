# wom-research

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom-researchは、社会科学の文献に示された主張を前提条件や観察単位ごとに整理し、複数のプログラミング言語で同じ規則を実装して比較する公開研究リポジトリである。

[wom](https://github.com/MOW-Basoon/wom) · 言語設計  |  [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · 引用関係と意味的類似度

## 研究資料

- [社会関係と健康](references/health-networks/README.ja.md) · [文献34件と検証例](references/health-networks/STUDIES.ja.md) · [08](RESEARCH.md#ja-08)
- [社会ネットワークの測定と推論](references/social-capital/README.ja.md)
- [論文の主張と実行可能な反例](references/social-capital/studies/claims/README.ja.md)
- [28編から選んだ120の議論](references/social-capital/studies/arguments/README.ja.md)
- [紐帯の強さ、制約、動員可能な資源、同類性](references/social-capital/studies/core/README.ja.md)
- [調査の無回答と「該当者なし」という回答](examples/01-advice/README.ja.md)
- [仲介の試みに関する報告と媒介中心性](examples/02-third-party/README.ja.md)
- [文献128件と訂正3件](references/social-capital/CATALOGUE.md) · [RIS](references/social-capital/references.ris)

## 実行方法

Python 3.10 以上と Node.js 18 以上を使用します。リポジトリのルートで次のコマンドを実行すると、架空のデータに対する各実装の出力を期待値と照合できます。

```sh
python -B references/social-capital/studies/claims/check.py
```

28編から選んだ議論をPythonとJavaScriptで照合する。反例や同じ観測結果に対する別の説明も扱う。同類性の事例はSQLiteでも計算でき、Rustによる追加実装もある。

## 検証と参加

[検証範囲とAIの担当](RESEARCH.md#ja) · [参加方法](CONTRIBUTING.md#ja) · [引用情報](CITATION.cff) · [利用条件](LICENSING.md#ja)

実装と検証の担当は版ごとに異なる。

- [01](RESEARCH.md#ja-01) · OpenAI Codex · `gpt-6.3-astra` · `high` → `ultra`
- [02–08](RESEARCH.md#ja-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [05](RESEARCH.md#ja-05) · Anthropic Claude Code · `claude-fable-5-2` · `max`, `medium` (中断・引き継ぎのみ)
- [05–08](RESEARCH.md#ja-05) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [リポジトリの移行](RESEARCH.md#ja-transfer) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究上の主張を引用する際は、原著と訂正の有無を確認してください。コードの引用にはコミットと事例IDを明記してください。

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
