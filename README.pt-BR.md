# wom-research

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom-research é um repositório aberto que compara como diferentes linguagens de programação expressam afirmações das ciências sociais. Cada exemplo explicita os pressupostos e as unidades de observação.

[wom](https://github.com/MOW-Basoon/wom) · projeto da linguagem  |  [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · redes de citação e similaridade semântica

## Materiais de pesquisa

- [Relações sociais e saúde](references/health-networks/README.pt-BR.md) · [34 obras e casos de teste](references/health-networks/STUDIES.pt-BR.md) · [08](RESEARCH.md#pt-br-08)
- [Mensuração e inferência em redes sociais](references/social-capital/README.pt-BR.md)
- [Argumentos e contraexemplos executáveis](references/social-capital/studies/claims/README.pt-BR.md)
- [120 argumentos de 28 obras](references/social-capital/studies/arguments/README.pt-BR.md)
- [Força dos laços, restrição, recursos mobilizáveis e homofilia](references/social-capital/studies/core/README.pt-BR.md)
- [Ausência de resposta e declaração explícita de que ninguém foi indicado](examples/01-advice/README.pt-BR.md)
- [Relatos de tentativas de mediação e centralidade de intermediação](examples/02-third-party/README.pt-BR.md)
- [128 obras e 3 correções](references/social-capital/CATALOGUE.md) · [RIS](references/social-capital/references.ris)

## Execução

São necessários Python 3.10 ou superior e Node.js 18 ou superior. Na raiz do repositório, o comando abaixo compara os resultados obtidos com os esperados para dados sintéticos.

```sh
python -B references/social-capital/studies/claims/check.py
```

Comparam-se argumentos de 28 obras em Python e JavaScript, com contraexemplos e explicações alternativas para as mesmas observações. O caso de homofilia inclui implementações em SQLite e, opcionalmente, em Rust.

## Verificação e contribuições

[Escopo da revisão e participação da IA](RESEARCH.md#pt-br) · [Como contribuir](CONTRIBUTING.md#pt-br) · [Citação](CITATION.cff) · [Licenças](LICENSING.md#pt-br)

A distribuição das tarefas de implementação e revisão variou conforme a versão.

- [01](RESEARCH.md#pt-br-01) · OpenAI Codex · `gpt-6.3-astra` · `high` → `ultra`
- [02–08](RESEARCH.md#pt-br-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [05](RESEARCH.md#pt-br-05) · Anthropic Claude Code · `claude-fable-5-2` · `max`, `medium` (apenas encerramento e transição)
- [05–08](RESEARCH.md#pt-br-05) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Transferência do repositório](RESEARCH.md#pt-br-transfer) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

Ao citar resultados, consulte o trabalho original e as eventuais correções. Para citar o código, informe o identificador do commit e o do caso.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
