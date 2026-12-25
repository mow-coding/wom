# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom is an open research project that compares how programming languages express claims in the social sciences. Each example specifies its assumptions and units of observation. We are investigating cases and verification methods. The syntax of a future language remains open.

## Research materials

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

For substantive claims, consult the original work and any corrections. For code, cite the commit and case ID.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
