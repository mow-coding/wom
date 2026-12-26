# Mensuração e inferência em redes sociais

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Esta coleção examina em que condições os laços observados podem indicar recursos sociais, oportunidades de intermediação ou contatos entre grupos. Distinguem-se as afirmações das obras originais dos pressupostos introduzidos para o cálculo.

[128 obras e 3 avisos de correção](CATALOGUE.md) · [Arquivo RIS para gerenciadores de referências](references.ris) · [Página inicial de wom](../../README.pt-BR.md)

## [Argumentos e contraexemplos executáveis](studies/claims/README.pt-BR.md)

[Força dos laços, restrição, recursos mobilizáveis e homofilia](studies/core/README.pt-BR.md) compara as proposições centrais de quatro obras. Quando metade dos amigos pertence ao mesmo grupo, uma proporção de referência de 25% ou 75% entre os contatos possíveis resulta em uma diferença de +25 ou −25 pontos percentuais.

[Edições e escopo da revisão](studies/review-05.tsv) · [Escopo da revisão e participação da IA](studies/claims/README.pt-BR.md#coverage)

Das 28 obras principais do catálogo, 19 foram cotejadas pelo Claude com os textos originais ou outras edições na versão 05. Em 9 casos o cotejo está pendente. Também foi adiada a avaliação de 4 dos 11 exemplos adicionais. Na revisão da versão 06, foram consultados o texto ou outra edição de 27 obras. A versão 07 vincula [120 argumentos](studies/arguments/README.pt-BR.md) a regras e casos. O escopo da revisão e os participantes da versão 07 estão no [registro de pesquisa](../../RESEARCH.md#pt-br).

A concordância entre implementações e a fidelidade da transcrição são verificadas separadamente. Comparam-se 7 campos de 5 obras com dois registros de leitura. Em 3 testes, introduz-se o mesmo erro nas duas implementações.

[TSV](studies/calculations/source-values.tsv) · [Python](studies/calculations/check.py) · [JavaScript](studies/core/rules.mjs) · [SQLite](studies/core/homophily.sql)

```sh
python -B references/social-capital/studies/core/check.py
python -B references/social-capital/studies/calculations/test_mutations.py
```

O caso R08 também foi implementado em Rust para comparar tipos de entrada e precisão. O teste opcional exige um compilador compatível com a edição 2021 e um vinculador.

[Rust](studies/ports/homophily.rs) · [R08](studies/core/README.pt-BR.md#r08) · [JSON](studies/core/cases.json)

```sh
python -B references/social-capital/studies/ports/check.py
```

Dois enunciados de F02 e a comparação de R08 também foram demonstrados em AnTT. Um laço forte vizinho de outro laço forte não pode ser uma ponte, e, se o terceiro laço também é forte, os grupos de laços fortes são cliques. Uma rede de quatro pessoas mostra que isso pode não ocorrer quando o terceiro é fraco. Uma demonstração mostra apenas que a conclusão decorre das premissas. Não mostra que as pessoas agem assim nem que as obras foram lidas corretamente.

AnTT é o verificador de demonstrações que acompanha o [Rattle](https://github.com/anthropics/rattle), uma linguagem que a Anthropic publicou para pesquisa em dezembro de 2026. As demonstrações foram verificadas com o commit `3237c14`, compilado no Linux. Não há executáveis publicados e é preciso compilá-lo, por isso esta verificação é opcional.

[Bridge](studies/ports/granovetter/src/Bridge.antt) · [Clique](studies/ports/granovetter/src/Clique.antt) · [Homophily](studies/ports/granovetter/src/Homophily.antt)

```sh
python -B references/social-capital/studies/ports/proofs.py path/to/rattle/antt
```

R08 também está escrito em Rattle. Foi compilado apenas com o AnTT, sem construir o compilador completo do Rattle. Isso gera um executável, mas não demonstra nenhum contrato da função. Leva cerca de 17 minutos e usa cerca de 4 GB de memória.

[Rattle](studies/ports/homophily.rt)

```sh
python -B references/social-capital/studies/ports/rattle.py path/to/rattle
```

## Unidades de análise e evidências

Vários contatos podem indicar a mesma vaga. Uma lista pode manter seu tamanho mesmo que todos os nomes mudem. Contamos pessoas, laços e recursos separadamente e registramos o momento da observação.

[Laços e recursos](studies/theory/README.pt-BR.md) · [Intermediação, mobilidade e saúde](studies/applied/README.pt-BR.md) · [Direção das indicações e alterações nas listas](studies/bridges/README.pt-BR.md) · [Correções e conferência de números](studies/corrections/README.pt-BR.md) · [Caminhos diferentes para a mesma observação](studies/comparisons/README.pt-BR.md)

Os dois primeiros guias abrangem 14 obras cada um. Procure o código da obra (por exemplo, F20) nos resultados. Conferimos os números publicados ou exemplos fictícios sob hipóteses explícitas. Não reanalisamos os dados originais.

Quando o texto diverge da tabela, preservamos as duas leituras. Uma [correção](CATALOGUE.md#x03) atribui os 58% do [resumo](CATALOGUE.md#r31) sobre amizade e felicidade ao conjunto das variáveis do estudo.

[Executar os cálculos principais](studies/calculations/check.py)

```sh
python -B references/social-capital/studies/calculations/check.py
python -B references/social-capital/studies/bridges/check.py
python -B references/social-capital/studies/corrections/check.py
python -B references/social-capital/studies/comparisons/check.py
```

## Encontre uma leitura pela pergunta

| Pergunta de pesquisa | Leituras sugeridas |
| --- | --- |
| Na busca por emprego, qual é a diferença entre as pessoas a quem eu poderia pedir ajuda e as que de fato me ajudaram? | [Recursos, intermediação e raciocínio circular](concepts.md#pt-br) |
| Por que a proporção de laços fortes que ofereceram ajuda difere da proporção de laços fortes entre os que ofereceram ajuda? | [Denominadores, escolha de amigos e mudanças nos vínculos](measurement.md#pt-br) |
| Como conferir os grupos, o sentido das indicações e o tamanho da amostra? | [Quatro maneiras de interpretar uma relação](readings.md#pt-br) |
| Se o questionário só permite citar uma pessoa, como registrar os demais vínculos? | [Número de perguntas, limite de indicações e dados ausentes](questions.md#pt-br) · [Questionário sobre pedidos de conselho](../../examples/01-advice/README.pt-BR.md) |
| Para comparar quantas pessoas mudaram de residência, posso subtrair os valores de duas listas de Seul linha por linha, seguindo a ordem de classificação? | [Unidades de análise no estudo de cidades, papéis sociais e saúde](context.md#pt-br) |
| A mesma pessoa pode oferecer apoio e causar sobrecarga? | [Entrevistas, mapas de rede e contexto](interpretation.md#pt-br) |
| A escolha de quem recebeu a sugestão primeiro mudou o comportamento de toda a comunidade? | [Experimentos de campo, efeitos indiretos e avisos de correção](trials.md#pt-br) |

## A mesma lista de amigos em dois grupos

A figura 2a de [Chetty e colegas, parte I](CATALOGUE.md#n37), compara a conectividade econômica entre regiões. Para as pessoas abaixo do limiar, calcula-se o dobro da proporção de amigos acima dele. A [parte II](CATALOGUE.md#n38) distingue as oportunidades de conhecer pessoas no grupo das amizades que se formam ali.

Neste exemplo fictício, o limiar é fixo e corresponde à mediana do nível socioeconômico da **população inteira**. O grupo tem 20 pessoas, inclusive eu, que estou abaixo do limiar. Meus quatro amigos fazem parte do grupo. Chamemos de `p` a proporção de amigos acima do limiar e de `e` a proporção de pessoas acima do limiar no grupo inteiro.

| Grupo | Acima do limiar entre meus amigos | Acima do limiar no grupo inteiro | 2p | Viés na formação de amizades 1 − p/e |
| --- | ---: | ---: | ---: | ---: |
| A | 1/4 | 5/20 | 0,5 | 0 |
| B | 1/4 | 10/20 | 0,5 | 0,5 |

No grupo B, a proporção entre meus amigos é a metade da proporção no grupo inteiro. Só essa diferença não revela preferências pessoais nem intenção de discriminar. Aqui, `2p` descreve uma única pessoa. Para reproduzir as estimativas regionais do artigo, seria preciso adotar também a mesma população de referência e o mesmo método de agregação.

Comparamos seis casos em [Python](exposure.py) e [SQL](exposure.sql). Se tenho amigos, mas nenhum está acima do limiar, `p = 0`. Se não tenho amigos, o denominador é 0 e `p` fica indefinido. Se `e = 0`, o viés fica indefinido. Usamos `null` para os valores que não é possível calcular.

## Quando dois amigos se parecem, um deles mudou o outro?

Comece por um [estudo observacional de longo prazo](CATALOGUE.md#n01) e veja a [tabela 3 de um estudo que usa a altura como contraexemplo](CATALOGUE.md#n02). O coeficiente da altura atual do amigo passa de 0,18 na coluna 2 para 0,01 na coluna 3, que inclui a altura anterior da própria pessoa. Ao descrever o resultado, indique também de qual coluna ele vem.

[Shalizi e Thomas](CATALOGUE.md#n03) mostram que, quando características não observadas afetam tanto a escolha de amigos quanto o comportamento, a diferença entre os coeficientes de regressão conforme quem indicou quem não basta para medir a influência. [Aral e colegas](CATALOGUE.md#n09) comparam pares de pessoas com características observadas semelhantes e discutem os fatores que esse método ainda deixa de fora. [VanderWeele](CATALOGUE.md#n04) investiga quão forte teria de ser um fator oculto para mudar a conclusão. Avaliar se essa intensidade é plausível exige um julgamento à parte.

Em um **contraexemplo que criamos**, um único convite tem chances iguais de chegar aos dois amigos ou de não chegar a nenhum deles. A pode comparecer no primeiro dia e B, no segundo. Em condições habituais, A comparece se o convite chega e falta se ele não chega.

| Regra que B segue | Pares (A, B) observados em condições habituais | Taxa de presença de B se determinarmos que A falte | Taxa de presença de B se determinarmos que A compareça |
| --- | --- | ---: | ---: |
| O convite chegou? | (0,0) ou (1,1), com chances iguais | 50% | 50% |
| A compareceu? | (0,0) ou (1,1), com chances iguais | 0% | 100% |

As explicações levam a previsões diferentes quando mantemos a entrega do convite como estava e alteramos apenas a presença de A. Comparamos os cálculos sob essas hipóteses em [Python](twins.py) e [JavaScript](twins.mjs). O exemplo trata de uma causa comum. Ele não prova um teorema geral sobre homofilia nem estima um efeito real.

## Dos clássicos aos estudos posteriores

- Compare os laços fracos de [Granovetter](CATALOGUE.md#f02) com o [experimento sobre recomendações de contatos e mudanças de emprego](CATALOGUE.md#n05). O que variou aleatoriamente foram as recomendações de conexão da plataforma. A relação com a mobilidade profissional variou conforme a medida escolhida, o número de conhecidos em comum ou a intensidade das interações.
- Depois da [revisão sobre homofilia](CATALOGUE.md#r08), observe nos estudos sobre [tabagismo](CATALOGUE.md#n31) e [desempenho escolar](CATALOGUE.md#n33) quando os participantes escolheram os amigos e quando o comportamento mudou. No [modelo de amizade, aconselhamento e preferências de emprego](CATALOGUE.md#n36), os vínculos entre pessoas diferem dos vínculos entre pessoas e empresas.
- Depois de ler sobre [o papel da 3ª pessoa em Simmel](CATALOGUE.md#f01) e conhecer [três pessoas fictícias](../../examples/02-third-party/README.pt-BR.md), consulte a [seção sobre medidas no estudo de Cornwell](CATALOGUE.md#n42). Se dois conhecidos meus não se conhecem, posso concluir que sou a única pessoa capaz de fazer a ponte entre eles?

## O que conferimos e como repetir as verificações

As perguntas orientaram a seleção das obras. Muitas foram encontradas em bases de saúde e medicina. A seleção não constitui uma revisão sistemática de todos os periódicos e idiomas. Incluir um trabalho não significa concordar com suas conclusões. No [catálogo](CATALOGUE.md), o fim de cada entrada indica o trecho ou registro consultado.

| Marcador | O que conferimos | Obras |
| --- | --- | ---: |
| `body` | Conferimos os trechos indicados do texto. | 65 |
| `tables` | Conferimos tabelas e figuras. | 1 |
| `abstract` | Limitamos a interpretação ao resumo. | 56 |
| `record` | Conferimos apenas os dados bibliográficos. Não os usamos como evidência de resultados. | 6 |

[Teoria F](foundations.tsv) · [Relações R](relationships.tsv) · [Contextos C](contexts.tsv) · [Estudos complementares N](inference.tsv) · [Avisos de correção X](notices.tsv). A seleção inclui artigos, livros e capítulos. O arquivo RIS contém 131 registros, incluindo os avisos. Os títulos e os nomes dos autores seguem a grafia das fontes citadas. Os [termos de uso](../../LICENSING.md#pt-br) não concedem direitos sobre materiais de terceiros.

Na pasta raiz do repositório, use Python 3.9 ou superior e Node.js 18 ou superior. O primeiro comando verifica referências duplicadas e os arquivos gerados. Cada um dos dois seguintes calcula um dos exemplos fictícios de forma independente.

```sh
python references/social-capital/build.py --check
python references/social-capital/exposure.py
python references/social-capital/twins.py
```

Depois de alterar os dados bibliográficos, execute o [gerador](build.py) sem `--check`. A verificação não avalia as conclusões dos artigos nem a disponibilidade atual dos links externos.

A pessoa responsável pela pesquisa definiu o tema e delimitou o escopo do estudo. A sessão principal do OpenAI Codex e as três sessões de apoio utilizaram `gpt-6.3-astra` com o nível de esforço de raciocínio definido como `ultra`. As tarefas foram distribuídas entre as quatro sessões e incluíram a seleção da bibliografia, o cotejo das afirmações com as fontes, a elaboração dos exemplos, a implementação do código, a tradução e a revisão do próprio trabalho. Na data da publicação inicial da versão 05, as revisões independentes do Claude e de pesquisadores externos ainda estavam pendentes. [Registro da pesquisa e configuração da IA](../../RESEARCH.md#pt-br)

Após a publicação da versão 05, o Anthropic Claude Code comparou a implementação com as fontes. O modelo `claude-fable-5-2` usou `max` na revisão inicial e `medium` apenas para interromper o trabalho e registrar o andamento da revisão. O modelo `claude-opus-5-6` usou `high` para ampliar a comparação, examinar contraexemplos e emitir o parecer final. [Abrangência da conferência das fontes da versão 05](../../RESEARCH.md#pt-br-05)

- [Revisão da versão 06 e implementação da 07](../../RESEARCH.md#pt-br-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisão independente da versão 07](../../RESEARCH.md#pt-br-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
