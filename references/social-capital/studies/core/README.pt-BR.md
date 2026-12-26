# Força dos laços, restrição, recursos e oportunidades de contato

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Guia bibliográfico](../../README.pt-BR.md) · [Leituras e verificações numéricas](../theory/README.pt-BR.md)

Se metade das amizades de uma pessoa pertence ao seu próprio grupo, há um alto grau de homofilia? Mesmo sem mudar as amizades, é possível inverter o resultado da comparação ao mudar o conjunto de contatos potenciais. Em cada caso, distinguimos a proposição publicada das hipóteses que acrescentamos para fazer o cálculo. Os dados são fictícios, exceto na conferência de números e diagramas publicados.

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · Força dos laços e pontes locais

Granovetter (1973), p. 1361–1365. A hipótese prevê que, quanto mais forte for o laço entre duas pessoas, maior será a proporção de conhecidos em comum. Dividimos o número de conhecidos em comum pelo número de pessoas conhecidas por pelo menos uma das duas, excluídas elas próprias. Se o denominador for zero, a proporção fica indefinida. Para desenvolver o argumento, o autor adota a hipótese mais restritiva de que nunca ocorre a “tríade proibida”. Nessa tríade, uma pessoa mantém laços fortes com outras duas que não têm laço entre si.

Em `bridge(edges, a, b)`, cada linha representa `[pessoa, pessoa, força]`. Pressupomos a observação completa dos laços não direcionados em um dado momento. O valor 1 indica um laço fraco e o valor 2, um laço forte. Um par omitido é considerado sem laço. A presença de casos de não resposta ainda sem esclarecimento viola esse pressuposto. Um laço é uma ponte local se, após sua remoção, o caminho mais curto entre as extremidades tiver mais de 2 passos. Se não houver caminho alternativo, o laço é uma ponte e a distância é infinita. Para os pares sem laço desde o início, a classificação é `null`.

- Na ausência de tríades proibidas, se uma das extremidades de um laço forte tiver outro laço forte, haverá um caminho que passa pela terceira pessoa. O laço em questão não poderá ser uma ponte local.
- Um laço forte em uma díade isolada é uma ponte. Um laço fraco em um triângulo não é uma ponte local. Em um quadrado sem diagonais, a remoção de qualquer lado deixa um caminho de comprimento 3.

Ao classificar o laço de cada par de 4 pessoas como ausente, fraco ou forte, obtemos 729 redes e 4.374 pares para examinar. Nenhum dos 468 pares que satisfaziam as condições acima contrariou a conclusão. Essa enumeração não permite estimar a associação empírica entre a força do laço e a proporção de conhecidos em comum.

**Duas proposições distintas.** A hipótese da p. 1362 prevê maior sobreposição de contatos à medida que aumenta a força dos laços. Para operacionalizá-la, calculamos a média da sobreposição entre pares sem laço, com laço fraco e com laço forte em uma rede de cinco pessoas. A troca apenas das intensidades dos laços 2–3 e 2–4 muda as médias de (1/3, 2/3, 5/6) para (1/3, 11/15, 2/3). Nas duas redes, não há tríades proibidas e todo laço forte é adjacente a outro laço forte. Nenhum deles é uma ponte local. Na segunda rede, porém, a sobreposição média é maior entre os laços fracos. A condição de fechamento não determina a ordem das médias. A tendência empírica requer dados observacionais.

[`overlap_contrast()`](check.py)

### Até onde uma notícia pode chegar após a remoção de um laço?

Granovetter (p. 1365–1366, notas 8 e 11) prevê que a remoção de um laço fraco provoca, em média, uma redução maior na probabilidade de transmissão. Ressalva que há pouca evidência empírica de que caminhos mais numerosos e mais curtos favoreçam a transmissão. Deixa em aberto a ponderação do tempo, da intensidade emocional, da intimidade e dos serviços recíprocos (p. 1361). A força do laço é um dado de entrada.

`reach_loss(edges, hops)` permite percorrer uma aresta por passo. A cada ensaio remove-se um único laço da rede original e contam-se os pares não ordenados que deixam de se alcançar dentro do limite de passos. A função devolve as perdas na ordem de entrada e as médias por força do laço. Na ausência de laços de uma categoria, a média fica indefinida.

Dois grupos de três pessoas têm laços fortes entre todos os integrantes de cada grupo e dois laços fracos entre os grupos. Dos 14 pares que se alcançam em até dois passos, perdem-se em média 3 ao retirar um laço fraco e 2/3 de um par ao retirar um laço forte. Com três passos, todos os 15 pares continuam conectados após qualquer remoção individual. Se houver inicialmente um único laço entre os grupos, sua remoção desconecta 9 pares. O alcance potencial depende do tempo e dos caminhos alternativos. Não se estima a probabilidade de transmissão nem se contam os caminhos.

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Restrição da rede e número de colegas que exercem a mesma função

Burt (1997), p. 341, figura 1, p. 345–347, 355 e 358–361. O termo `p(i,j)` representa a parcela do investimento relacional de i destinada a j. Em `constraint(edges, ego)`, cada peso positivo é dividido pela soma dos pesos da pessoa correspondente. Somamos as parcelas diretas e indiretas antes de elevar o resultado ao quadrado. Somamos os termos dos contatos diretos e retornamos `null` para uma pessoa isolada.

`C(i) = Σⱼ (p(i,j) + Σ[q ≠ i,j] p(i,q) × p(q,j))²`

Ao reconstruir o diagrama, incluímos apenas a pessoa focal e seus 5 contatos diretos. Atribuímos o mesmo peso a todos os laços não direcionados. Sem laços entre os contatos, o índice de restrição é 1/5. Acrescentando os laços 1–3, 2–3, 3–5 e 4–5, obtemos 1931/3600. Multiplicados por 100, os valores são apresentados como 20,0 e 53,6. Das 1.024 configurações possíveis entre os contatos identificados individualmente, 60 resultam em 53,6 após o arredondamento. A pontuação sozinha não permite reconstruir os laços.

O autor prevê que a correlação negativa entre restrição e sucesso relativo se atenua quando mais pessoas exercem a mesma função. O número de colegas é um indicador indireto de competição e legitimidade. Para cada categoria ocupacional, `peer_curve(N, a, b)` prevê a magnitude da correlação pela expressão `a × Nᵇ`. Quando N passa de 24 para 276, a curva C cai de 0,750 para 0,117 pela fórmula do texto (8,40, −0,76) e de 0,704 para 0,105 pela fórmula impressa na figura (8,40, −0,78). As extrapolações acima de 1 são assinaladas como inadmissíveis para uma correlação. Esses cálculos não identificam a probabilidade individual de promoção nem o efeito causal do número de colegas.

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Laços mobilizáveis e capital de cada contato

Bourdieu (1986), reedição em inglês, p. 21. Os dados bibliográficos sugerem a edição organizada por [Ball (2004)](https://doi.org/10.4324/9780203464106). A página correspondente da primeira edição não foi verificada neste cotejo. O volume de capital social depende tanto do tamanho da rede que se pode efetivamente mobilizar quanto do capital de cada contato. O autor não especifica uma fórmula de agregação.

Em `capital(contacts)`, cada linha indica `[identificador do contato, possibilidade de mobilizá-lo, quantidade de um único recurso]`. Exigimos uma unidade comum e rejeitamos os casos em que se desconhece a disponibilidade. Dois contatos que detêm 1 e 9 unidades e dois que detêm 5 e 5 somam o mesmo total de 10. O máximo individual é 9 no primeiro caso e 5 no segundo. Com 3 contatos que detêm 1 unidade cada, o total cai para 3. A soma e o máximo são medidas propostas para este exemplo. As transferências efetivas e as taxas de conversão entre formas de capital permanecem sem observação.

Mantidas as quantidades em 1, 9 e 30, o acesso aos recursos do terceiro contato eleva a soma de 10 para 40 sem alterar o número de contatos.

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Homofilia de base e homofilia acima do nível de referência

McPherson, Smith-Lovin e Cook (2001), p. 419 e nota 5, p. 420 e 433. A homofilia de base (*baseline homophily*) decorre da composição do conjunto de contatos possíveis. Para a homofilia que excede esse nível (*inbreeding homophily*), podem contribuir a estrutura das organizações e as correlações entre atributos, além das preferências individuais.

`homophily(candidatos do mesmo grupo, candidatos de outros grupos, amizades do mesmo grupo, amizades de outros grupos)` exclui a pessoa focal. Pressupomos que cada candidato tenha a mesma probabilidade de estabelecer uma amizade. Da proporção observada de amizades do mesmo grupo, subtraímos a proporção de candidatos desse grupo. Com 1 amizade em cada grupo, a composição (2, 6) produz uma diferença de +25 pontos percentuais e a composição (6, 2), de −25. Essa diferença é a medida escolhida para o exemplo. Na ausência de amizades, tanto a proporção observada quanto a diferença ficam indefinidas.

## Reprodução

[cases.json](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs) · [SQLite](homophily.sql) · [check.py](check.py)

Execute o comando na raiz do repositório com Python e Node.js. Os identificadores e as contagens são inteiros não negativos. Os pesos são inteiros positivos. Os resultados de ambas as implementações são comparados aos valores esperados em 42 casos. Os 5 casos válidos de R08 também são calculados em SQLite. A tolerância absoluta é `1e-12`.

```sh
python -B references/social-capital/studies/core/check.py
```

A verificação opcional [networkx_check.py](networkx_check.py) comparou 2.916 laços de F02 e 1.024 redes de F08 com o NetworkX 3.6.1. O comprimento dos caminhos foi calculado sem levar em conta a força dos laços. A interpretação das fontes e a validade da mensuração requerem uma avaliação específica, mesmo quando os programas coincidem.

- [Implementação, comentários, tradução e verificações internas da versão 06](../../../../RESEARCH.md#pt-br-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisão da versão 06 e implementação da 07](../../../../RESEARCH.md#pt-br-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisão independente da versão 07](../../../../RESEARCH.md#pt-br-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
