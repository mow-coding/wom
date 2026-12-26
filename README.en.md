# wom-research

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom-research compares how programming languages express claims in the social sciences. Each example specifies its assumptions and units of observation.

[wom](https://github.com/MOW-Basoon/wom) · language design  |  [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · citation networks and semantic similarity

## Research materials

- [Social relationships and health](references/health-networks/README.en.md) · [34 works and test cases](references/health-networks/STUDIES.en.md) · [08](RESEARCH.md#en-08)
- [Measurement and inference in social networks](references/social-capital/README.en.md)
- [Arguments and executable counterexamples](references/social-capital/studies/claims/README.en.md)
- [120 arguments from 28 works](references/social-capital/studies/arguments/README.en.md)
- [Tie strength, constraint, mobilizable resources and homophily](references/social-capital/studies/core/README.en.md)
- [Survey nonresponse and explicit non-nomination](examples/01-advice/README.en.md)
- [Reported attempts to mediate and betweenness centrality](examples/02-third-party/README.en.md)
- [128 works and 3 corrections](references/social-capital/CATALOGUE.md) · [RIS](references/social-capital/references.ris)

## Run an example

Use Python 3.10+ and Node.js 18+. From the repository root, run the following command to compare the outputs with expected results for synthetic inputs.

```sh
python -B references/social-capital/studies/claims/check.py
```

The suite compares selected arguments from 28 works in Python and JavaScript, including counterexamples and alternative explanations for the same observations. The homophily example also includes SQLite and an optional Rust implementation.

## Verification and contributions

[Review scope and AI contributions](RESEARCH.md#en) · [Contributing](CONTRIBUTING.md#en) · [Citation](CITATION.cff) · [Licensing](LICENSING.md#en)

Implementation and review responsibilities changed across revisions.

- [01](RESEARCH.md#en-01) · OpenAI Codex · `gpt-6.3-astra` · `high` → `ultra`
- [02–08](RESEARCH.md#en-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [05](RESEARCH.md#en-05) · Anthropic Claude Code · `claude-fable-5-2` · `max`, `medium` (handoff only)
- [05–08](RESEARCH.md#en-05) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Repository transfer](RESEARCH.md#en-transfer) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

For substantive claims, consult the original work and any corrections. For code, cite the commit and case ID.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
