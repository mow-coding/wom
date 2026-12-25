# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom é um projeto aberto de pesquisa que compara como diferentes linguagens de programação representam argumentos das ciências sociais. Cada caso explicita os pressupostos e as unidades de observação. O trabalho atual se concentra nos casos e nos métodos de verificação. A sintaxe de uma futura linguagem permanece em aberto.

## Materiais de pesquisa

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

Ao citar resultados, consulte o trabalho original e as eventuais correções. Para citar o código, informe o identificador do commit e o do caso.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
