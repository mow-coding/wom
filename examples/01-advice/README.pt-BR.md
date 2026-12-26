# Ausência de resposta e declaração explícita de que ninguém foi indicado

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../../README.pt-BR.md) · [TSV](responses.tsv) · [Python](advice.py) · [JavaScript](advice.mjs) · [Perl](advice.pl) · [SQLite](advice.sql) · [SQL DDL](schema.sql)

Em uma pesquisa sobre a busca de aconselhamento, A indica B e C, e D indica B. B declara que não pediu conselhos a ninguém e C não responde. B recebe 2 indicações observadas e poderia receber 3 se C respondesse. C já recebeu uma indicação.

| member | outgoing | incoming_observed | incoming_upper |
| --- | ---: | ---: | ---: |
| A | 2 | 0 | 1 |
| B | 0 | 2 | 3 |
| C | UNKNOWN | 1 | 1 |
| D | 1 | 0 | 1 |

A primeira coluna do arquivo TSV de duas colunas define a lista de participantes. Os identificadores distinguem maiúsculas de minúsculas e aceitam letras ASCII, algarismos, hífens e sublinhados. `NONE` e `UNKNOWN` são termos reservados independentemente da caixa e só são aceitos em maiúsculas como respostas. Indicações repetidas contam uma vez. São rejeitadas linhas vazias, espaços, autoindicações, indicações de pessoas fora da lista e respostas incompatíveis.

## Execução

`member\tadviser` · LF / CRLF

São necessários Python, Node.js e Perl. O SQLite é executado pela biblioteca padrão do Python. Cada implementação verifica 5 entradas válidas e rejeita 16 entradas inválidas.

```sh
python -B examples/01-advice/check.py
```

[NetworkX](compare_networkx.py) · [Escopo da revisão e participação da IA](../../RESEARCH.md#pt-br)

[Implementação e revisão](../../RESEARCH.md#pt-br-01) · OpenAI Codex · `gpt-6.3-astra` · A sessão principal passou de `high` para `ultra`. As três sessões de apoio usaram `ultra`.
