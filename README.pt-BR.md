# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Podemos mudar de linguagem de programação sem alterar o sentido de uma resposta a um questionário?** O primeiro estudo de wom (pronuncia-se “ohm”, 옴 em coreano) começa com quatro pessoas e uma pergunta que uma delas deixou em branco. Você pode conferir o raciocínio aqui mesmo, sem instalar nada.

O [guia sobre capital social e redes](references/social-capital/README.pt-BR.md) reúne 128 obras e três correções. Também discute como interpretar um campo em branco quando o formulário permite indicar apenas um nome.

Quando [dois contatos](references/social-capital/studies/theory/README.pt-BR.md#f20) enviam a mesma vaga, temos dois caminhos para uma única oportunidade. Examinamos como essas distinções afetam a interpretação de 28 estudos.

## B e C deram a mesma resposta?

Imagine um clube com quatro integrantes. Perguntamos a cada um deles “A quais dos outros três integrantes você pediu conselhos no mês passado?”. Cada um pode citar quantos nomes quiser. Cada pessoa citada conta uma única vez, mesmo que alguém tenha pedido conselhos a ela todos os dias.

| Integrante | Resposta registrada | Pessoas que citou | Pessoas que citaram seu nome | Máximo de pessoas que poderiam citar seu nome se C respondesse |
| --- | --- | ---: | ---: | ---: |
| A | B e C | 2 | 0 | 1 |
| B | Marcou “ninguém” | 0 | 2 | 3 |
| C | Não respondeu | Não se sabe | 1 | 1 |
| D | B | 1 | 0 | 1 |

B respondeu que **não pediu conselhos a nenhum outro integrante do clube**. C deixou a pergunta em branco. Registrar zero nos dois casos seria inventar uma resposta para C. Por sua vez, A disse que pediu conselhos a C.

**Quantas pessoas citaram B?** Nos registros disponíveis, duas pessoas, A e D. Se C respondesse, o total poderia ser dois ou três. Como ninguém pode citar o próprio nome, o número de pessoas que citaram C continuaria sendo um. Esses limites descrevem as respostas possíveis ao questionário. Por si só, dizem pouco sobre quem tem influência ou vive em situação de isolamento.

## A mesma regra em quatro linguagens

Veja as [respostas fictícias](examples/01-advice/responses.tsv). `NONE` indica que a pessoa marcou “ninguém” e `UNKNOWN` indica que ela não respondeu. Compare como a regra foi escrita em [Python](examples/01-advice/advice.py), [JavaScript](examples/01-advice/advice.mjs), [Perl](examples/01-advice/advice.pl) e [SQL para SQLite](examples/01-advice/advice.sql).

Para executar a [comparação](examples/01-advice/check.py) na pasta do repositório, você precisa de Python 3.9 ou superior, Node.js 18 ou superior e Perl 5.16 ou superior. O Python já inclui o SQLite. Não há pacotes extras para instalar.

```sh
python examples/01-advice/check.py
```

Antes de executar o programa, imagine que C tivesse marcado “ninguém”. Quais números mudariam e para quem? O número de pessoas citadas por C, antes desconhecido, passaria a ser zero. Na última coluna, o máximo cairia de três para dois no caso de B e de um para zero nos casos de A e D. Os nomes já registrados continuariam os mesmos. Comparar os resultados ajuda a conferir se conseguimos expressar a mesma regra em cada linguagem. Avaliar se a pergunta capta o apoio social ainda depende do julgamento de quem pesquisa.

### Como ler a rede em uma matriz

Nesta **matriz de adjacência**, cada linha representa quem responde e cada coluna uma possível fonte de conselhos. O 1 na linha A e coluna B indica que A citou B. O 0 significa que não houve menção, ? indica uma resposta desconhecida e – exclui a escolha do próprio nome.

| ↓ → | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| A | – | 1 | 1 | 0 |
| B | 0 | – | 0 | 0 |
| C | ? | ? | – | ? |
| D | 0 | 1 | 0 | – |

Se desenharmos apenas as setas registradas, nem B nem C terão setas de saída. Por isso mantemos à parte a informação de quem respondeu. A [comparação com NetworkX](examples/01-advice/compare_networkx.py) testa as oito respostas possíveis de C para verificar os limites.

## Próximos passos

O projeto wom surgiu por iniciativa de uma pessoa que estuda sociologia e se aprofundou no estudo de redes sociais em uma disciplina do curso. A longo prazo, queremos entender como pesquisadores e inteligência artificial podem expressar uma afirmação de modo que outras pessoas consigam examinar seus pressupostos e as evidências que a sustentam. Por enquanto, comparamos como diferentes linguagens expressam as decisões de pesquisa. Ainda vamos projetar a nova linguagem e definir sua sintaxe.

[O segundo caso compara a figura do terceiro em Simmel com a centralidade de intermediação](examples/02-third-party/README.pt-BR.md). Uma pessoa pode ter tentado mediar um conflito e ter pontuação zero. O que a rede nos permite saber?

**Sugira um caso.** [Abra uma discussão nas issues do GitHub](https://github.com/mow-coding/wom/issues/new) no idioma que preferir. Inclua um exemplo fictício, duas interpretações plausíveis e o que faria você mudar de ideia. Não é preciso escrever código. Preserve a privacidade de quem participa de pesquisas. Não publique registros reais ou informações que permitam identificar alguém. [Diário de pesquisa e funções da IA](RESEARCH.md#pt-br) · [Guia de colaboração](CONTRIBUTING.md#pt-br)

## Reutilização

O código original, os exemplos de código no texto e os dados fictícios usam a licença [Apache-2.0](LICENSE). Os textos originais e suas traduções usam a licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Ao reutilizar os textos, dê crédito a [wom contributors](https://github.com/mow-coding/wom), inclua um link para a licença e indique se fez alterações. Os materiais de terceiros mantêm suas próprias condições de uso. [Escopo e atribuição](LICENSING.md#pt-br)
