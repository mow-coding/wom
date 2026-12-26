# Argumentos e contraexemplos executáveis

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Mensuração e inferência em redes sociais](../../README.pt-BR.md) · [Catálogo](../../CATALOGUE.md) · [TSV](index.tsv)

Cada modelo altera uma premissa ou constrói processos diferentes compatíveis com as mesmas observações. Os exercícios tratam de implicações específicas de cada obra. A formalização de teorias inteiras e a reprodução das análises originais são tarefas distintas.

| Casos e limites | ID | Entradas e resultados esperados |
|---|---|---|
| [Proposições centrais](../core/README.pt-BR.md) | [F02](../../CATALOGUE.md#f02) · [F08](../../CATALOGUE.md#f08) · [F20](../../CATALOGUE.md#f20) · [R08](../../CATALOGUE.md#r08) | [JSON](../core/cases.json) · [Python](../core/rules.py) · [JavaScript](../core/rules.mjs) |
| [Recursos, apoio e mudanças nos laços](theory/README.pt-BR.md) | [F06](../../CATALOGUE.md#f06) · [R05](../../CATALOGUE.md#r05) · [F10](../../CATALOGUE.md#f10) · [F11](../../CATALOGUE.md#f11) · [F12](../../CATALOGUE.md#f12) · [F17](../../CATALOGUE.md#f17) · [R13](../../CATALOGUE.md#r13) · [R07](../../CATALOGUE.md#r07) · [R22](../../CATALOGUE.md#r22) · [R03](../../CATALOGUE.md#r03) | [JSON](theory/cases.json) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) |
| [Intermediação, mobilidade e mensuração de redes](networks/README.pt-BR.md) | [F15](../../CATALOGUE.md#f15) · [C01](../../CATALOGUE.md#c01) · [C02](../../CATALOGUE.md#c02) · [C04](../../CATALOGUE.md#c04) · [C05](../../CATALOGUE.md#c05) · [C06](../../CATALOGUE.md#c06) · [C07](../../CATALOGUE.md#c07) | [JSON](networks/cases.json) · [Python](networks/rules.py) · [JavaScript](networks/rules.mjs) |
| [Vizinhança e saúde](health/README.pt-BR.md) | [C09](../../CATALOGUE.md#c09) · [C23](../../CATALOGUE.md#c23) · [C10](../../CATALOGUE.md#c10) · [C12](../../CATALOGUE.md#c12) · [C16](../../CATALOGUE.md#c16) · [C15](../../CATALOGUE.md#c15) · [C11](../../CATALOGUE.md#c11) | [JSON](health/cases.json) · [Python](health/rules.py) · [JavaScript](health/rules.mjs) |

## Interpretação de um contraste

Em R13, uma pessoa relata inicialmente que 1 amigo realiza certa atividade e depois informa que o número caiu para 0. Pode ter mudado a composição da rede, o comportamento do mesmo amigo ou apenas o relato. Os três cenários produzem os mesmos dados observados. Identificar cada pessoa permite detectar substituições. Para separar mudanças de comportamento e de percepção, são necessárias outras observações.

[R13](theory/README.pt-BR.md) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) · [JSON](theory/cases.json)

Os dados são sintéticos. Cada guia identifica os trechos pertinentes e os pressupostos. É possível cotejar as entradas e os resultados esperados com as funções em Python e JavaScript da mesma pasta. As verificações numéricas anteriores são mantidas separadamente.

```sh
python -B references/social-capital/studies/claims/check.py
```

[Python + Node.js](check.py) · [SQLite](../core/homophily.sql) · [Rust · R08](../ports/check.py) · [NetworkX](../core/networkx_check.py) · [05 · Python + JavaScript](../calculations/check.py)

<a name="coverage"></a>

## Cotejo das fontes da versão 05

Foram cotejadas com os textos 19 das 28 obras principais. Restam 9 pendentes. Os níveis indicam o alcance do cotejo. A tabela mostra a situação na revisão da versão 05.

**A / B / C / D / E / F** · Edição completa / trechos pertinentes / outra versão ou trechos limitados / resumo / referência ou citação indireta / sem verificação

Após a publicação da versão 05, o Anthropic Claude Code comparou a implementação com as fontes. O modelo `claude-fable-5-2` usou `max` na revisão inicial e `medium` apenas para interromper o trabalho e registrar o andamento da revisão. O modelo `claude-opus-5-6` usou `high` para ampliar a comparação, examinar contraexemplos e emitir o parecer final.

Das 28 obras principais, o Fable fez a primeira comparação em 7 e o Opus, em 12. O Opus conferiu os resultados das 7 obras anteriores e comparou também 3 dos 11 casos adicionais. [Contribuições por versão](../../../../RESEARCH.md#pt-br-05)

[05 · TSV](../review-05.tsv) · [05 · c83327f](https://github.com/MOW-Basoon/wom-research/tree/c83327f9821a6bbaa1b7ba86896f985e209d8e30)

| 05 | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 28 | 13 | 2 | 4 | 6 | 2 | 1 |
| +11 | 0 | 3 | 0 | 2 | 6 | 0 |

**D–F · 28** · F12 R03 C01 C02 C05 C07 C09 C15 C11

**D–F · +11** · R23 R24 R31/X03 R15 R32 F04 R28 R30

## Revisão da versão 06 e implementação da 07

A revisão da versão 06 abrangeu 28 obras. De 23 foi consultada por inteiro a edição indicada e de 4, outra edição ou uma parte. O texto de C09 não pôde ser consultado. A partir das observações dessa revisão, a versão 07 vincula 120 argumentos a [regras e casos](../arguments/README.pt-BR.md).

| Versão | Função | Ferramenta · modelo · nível de raciocínio |
|---|---|---|
| 06 | Implementação | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Revisão | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Regras, casos, verificações, notas, tradução e verificação interna | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Revisão independente | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Mudanças após a revisão | Anthropic Claude Code · `claude-opus-5-6` · `high` |

O mesmo Claude revisou a versão anterior e implementou esta. O escopo da revisão e os participantes da versão 07 estão no [registro de pesquisa](../../../../RESEARCH.md#pt-br).

Após a terceira revisão, o Opus fez correções e acrescentou a implementação de R08 em Rattle. Na versão publicada `03535d7`, a sessão principal do Codex e uma sessão de apoio verificaram alguns cálculos, parte da documentação e o código de R08 compatível com Rust. Não recompilaram o Rattle nem refizeram a conferência integral das fontes. [Contribuições por versão](../../../../RESEARCH.md#pt-br-07)
