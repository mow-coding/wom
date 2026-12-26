# Relações sociais e saúde · Perguntas e regras por estudo

[한국어](STUDIES.md) · [English](STUDIES.en.md) · [日本語](STUDIES.ja.md) · [Español](STUDIES.es.md) · **Português (Brasil)**

[Relações sociais e saúde](README.pt-BR.md) · [Referências](works.tsv) · [Definições](portable/spec.py) · [Casos de teste](portable/examples.txt)

Cinco filhos que atendem aos critérios do estudo acrescentam cinco pessoas ao tamanho da rede e apenas um papel à diversidade. A escolha da unidade muda o resultado mesmo com as mesmas observações. Cada identificador H corresponde a uma referência. Apresentamos exemplos para 33 das 34 entradas. Os identificadores e códigos de saída foram definidos pelo projeto. H17 é um contraexemplo baseado em um resumo. H32 contém apenas dados bibliográficos.

Os argumentos seguem a ordem de chamada. Antes de usar as funções, verifique se são inteiros de 0 a 10000. Salvo indicação em contrário, os indicadores binários usam 0 para não e 1 para sim. Valores fora da faixa de cada regra retornam 99, salvo indicação de outro código. O significado da saída 0 varia conforme a regra.

## H01

**Quanto cinco filhos acrescentam à diversidade de papéis?**

`h01(other_roles, children)` · p. 9–11

Ao número de outros papéis (0–10), soma-se 1 se ao menos um filho atender ao critério de coabitação ou contato. Famílias com números diferentes de filhos podem ter a mesma contagem de papéis. Essa contagem, por si só, não explica a mudança cognitiva.

`h01(3, 5) → 4`

## H02

**O contato e a solidão diminuíram entre as mesmas pessoas?**

`h02(paired, people, first, second, common)` · p. 480–483 · Tabelas 2, 4

Informam-se o pareamento individual entre ondas, o tamanho N, as pessoas com menos contato A, as que sentem menos solidão B e a interseção C. Se C satisfaz a desigualdade, o resultado é 1. Caso contrário, 0. Sem pareamento, com amostra vazia ou se A ou B supera N, o resultado é 99. As médias não determinam C.

`max(0, A + B − N) ≤ C ≤ min(A, B)`

`h02(1, 10, 7, 6, 2) → 0` · `h02(1, 10, 7, 6, 3) → 1`

## H03

**A qual escala pertence o escore cognitivo?**

`h03(raw, score)` · Métodos · Tabela 2 · Nota

Informa-se se o escore é bruto e qual o seu valor. O escore bruto do MoCA-SA (0–20) retorna 0 por falta de uma regra de conversão. Apenas o MoCA estimado (0–30) é classificado em menos de 18, 18–22 e 23 ou mais, com códigos 1, 2 e 3. Essas categorias do estudo não permitem estabelecer um diagnóstico.

`h03(1, 15) → 0` · `h03(0, 18) → 2`

## H04

**O estado conjugal atual identifica a trajetória conjugal?**

`h04(events, cause, married)` · Métodos · Tabela 2

Informam-se o número de dissoluções conjugais, a primeira causa (nenhuma 0, divórcio 1, viuvez 2) e se há casamento vigente. Soma-se esse indicador ao dobro da causa para 0–1 evento ou a 6 para eventos repetidos. Incoerência entre número e causa produz 99. Perde-se a ordem das dissoluções sucessivas.

`h04(2, 1, 1) → 7`

## H05

**Uma razão permite recuperar a estimativa por variáveis instrumentais do contato presencial e da cognição?**

`h05(rows_a, rows_b, same_sample, same_model, nonzero)` · Equações 1–3 · Tabelas 3, 4

As duas contagens de linhas devem ser positivas e iguais. Os três indicadores seguintes exigem a mesma amostra, a mesma especificação e denominador diferente de zero. O resultado é 1 se todas as condições forem atendidas e 0 caso contrário. Tabela vazia retorna 99. O número de linhas não basta para reproduzir a tabela 4.

`h05(4, 4, 0, 1, 1) → 0` · `h05(4, 4, 1, 1, 1) → 1`

## H06

**As probabilidades preditas variam conforme a direção das visitas?**

`h06(incoming, outgoing)` · p. 598–599, 601–605 · Tabelas 2, 3 · Figura 1

Informa-se se os parentes visitaram a Coreia e se os filhos visitaram o país de origem da mãe. A probabilidade predita de ideação suicida materna é expressa em décimos de ponto percentual. O código 21 equivale a 2,1%. A comparação ajustada entre grupos não identifica um efeito causal das visitas.

`h06(1, 1) → 21`

## H07

**A composição da rede de confidentes pode mudar sem alteração do tamanho?**

`h07(linked, before_n, after_n, shared)` · Métodos · Tabela 2

Informa-se se foi possível vincular as listas, as contagens anterior e posterior e o número de pessoas em comum. Listas idênticas dão 1, substituição sem mudança de tamanho dá 2 e mudança de tamanho dá 3. Sem vínculo entre listas ou com sobreposição impossível, o resultado é 0. A qualidade dos laços exige outra medida.

`h07(1, 3, 3, 0) → 2`

## H08

**Como distinguir a não devolução do questionário da falta de resposta a um item?**

`h08(interview, returned, eligible, answered)` · Tabelas 2, 4, 6

Informa-se se houve entrevista, devolução, elegibilidade para o item e resposta. A não devolução dá 3. Após a devolução, item não aplicável dá 2, omissão de item aplicável dá 4 e resposta dá 5. Sem entrevista ou com dados incoerentes, o resultado é 0. A classificação não determina se os dados faltam ao acaso.

`h08(1, 1, 1, 0) → 4`

## H09

**Quem conta como morador adicional em um domicílio complexo?**

`h09(partner, child, extra)` · Tabela 1 · Notas b–f

Informam-se parceiro P, filhos próprios C e outros moradores E (nenhum 0, grupo mais jovem 1, adultos 2, ambos 3). A combinação dá 98. Na ausência de P e C, os códigos 1 e 2 de E formam o tipo 3. A divergência entre texto e tabela exige definir como tratar os 18 anos.

`P + C > 0, E ≤ 2 → 100P + 10C + E · P = C = E = 0 → 0`

`h09(0, 0, 1) → 3`

## H10

**Quando o item sobre o parceiro entra no denominador?**

`h10(others, answered, linked)` · Métodos · Itens 1–13 · Tabelas 1, 2

Ao número de outros itens válidos (0–4), soma-se 1 apenas se houver resposta e vínculo confirmado com o parceiro. Com denominador zero, a média fica indefinida. Atribuir zero às omissões altera a média.

`h10(2, 1, 0) → 2` · `h10(2, 1, 1) → 3`

## H11

**O número de funções de apoio revela quantas pessoas ajudam?**

`h11(functions, helpers)` · p. 208–210

Comparam-se as funções atendidas F (0–6) e o número de pessoas distintas H. Supõe-se uma pessoa por função, podendo a mesma pessoa desempenhar várias funções. A condição abaixo dá 2 se for viável e 1 caso contrário. F fora do intervalo dá 0.

`F = H = 0 ∨ 1 ≤ H ≤ F ≤ 6`

`h11(4, 1) → 2`

## H12

**Como codificar exatamente sete tipos de comportamento desviante?**

`h12(kinds)` · p. 264–265 · Tabela 1

Mantêm-se as contagens de 0–6 e agrupam-se as de 8–12 em 6. O critério publicado de mais de sete deixa o 7 indefinido, com código 98. O agrupamento no limite superior pode ocultar diferenças segundo o histórico de visitas.

`h12(7) → 98`

## H13

**O resultado muda ao centralizar antes ou depois da multiplicação?**

`h13(x, y, a, b)` · p. 5–6 · §4.4 · Tabelas 2, 3

Informam-se os indicadores de visita x e y de duas ondas e os escores fictícios de autoestima a e b (0–10). Na primeira onda, comparam-se o produto centralizado U e o produto V das variáveis centralizadas. Subtraem-se 25 de cada bloco de dois dígitos e divide-se o resultado por 4. Erro 9999. A diferença por sexo exige teste próprio.

`4U = 2(xa − yb) · 4V = (x − y)(a − b)`

`h13(1, 0, 5, 5) → 3525`

## H14

**Como representar o caminho do conflito trabalho-família até a depressão por meio da capacidade de descansar?**

`h14(female, reverse)` · p. 39–42 · Tabelas 2–5

Informam-se o indicador de sexo feminino F e a inversão do sinal R. Multiplica-se o produto dos coeficientes por 10⁶ e soma-se 100000. Para as mulheres, acrescenta-se 1000000 porque o intervalo publicado inclui zero. Erro 9999999. A inversão é hipotética. A amostra reúne 303 pessoas, não 303 casais.

`100000 + 1000000F + (1 − 2R)(423 − 363F) × 135`

`h14(1, 0) → 1108100`

## H15

**Que laços se podem inferir de três atividades em um local de encontro?**

`h15(yes, unknown)` · p. 256–259 · Nota 2 · Tabela 2

Entre seis tipos de atividade em um local, contam-se os confirmados e os desconhecidos. Três ou mais confirmados dão 2. Se nem contando os desconhecidos se chega a três, o resultado é 1. Na dúvida, 3. Soma acima de seis dá 0. O total por local não identifica quais pessoas são próximas.

`h15(2, 1) → 3`

## H16

**Completar 26 anos determina a cobertura do seguro?**

`h16(months, enrolled)` · p. 4–7 · Tabelas 3, 4

Informam-se a idade em meses e a cobertura. Abaixo de 312 meses usam-se 1 e 2, a partir de 312 usam-se 3 e 4. Códigos pares indicam cobertura. Indicador inválido dá 0. A análise do uso de serviços de saúde mental deve distinguir elegibilidade e cobertura efetiva.

`h16(312, 0) → 3`

## H17

**O apoio e as exigências do parceiro podem ser altos ao mesmo tempo?**

`h17(support, demand)` · Capítulo 8 · Resumo

Só foi possível consultar o resumo. Neste contraexemplo, apoio e exigências recebem 0 se baixos ou 1 se altos. Apoio baixo dá 4, apenas apoio alto dá 1 e ambos altos dão 6, quando duas descrições se sobrepõem. Os códigos são nossos. A classificação do capítulo permanece sem verificação.

`h17(1, 1) → 6`

## H18

**Quem descansa a sós prefere fazê-lo assim?**

`h18(alone, prefers)` · p. 61–63 · Tabelas 1, 2

Informa-se se a pessoa costuma descansar a sós e se prefere fazê-lo assim. O código 2 indica dado desconhecido. Retorna-se 0 com companhia, 1 a sós sem essa preferência, 2 a sós por preferência e 98 em caso de dúvida. A companhia não revela a preferência.

`h18(1, 1) → 2`

## H19

**O intervalo do efeito indireto por meio da capacidade de descansar inclui zero?**

`h19(lower, upper)` · p. 36–38, 51–52 · Tabela suplementar 1

Convertem-se em inteiros os limites inferior e superior do intervalo bootstrap de 95% pela fórmula abaixo. O resultado é 1 se negativo, 2 se inclui zero, 3 se positivo e 0 se inválido. Dados transversais não estabelecem a ordem temporal.

`z = 1000x + 1000, −1 ≤ x ≤ 1`

`h19(1000, 1060) → 2`

## H20

**Qual período serve de referência para comparar sintomas depressivos por sexo em torno da viuvez?**

`h20(direction, months)` · [`nested`](contrasts/limits/nested.py) · p. 1022–1030 · Tabelas 2, 3

Informam-se casamento mantido 0, antes da perda 1 ou depois 2 e a distância em meses. A dezena indica a direção e a unidade, o intervalo, do mais próximo 1 ao mais distante 4. Casamento mantido com zero meses dá 0, o mês do evento 98 e contradições 99.

`1–12 → 1 · 13–36 → 2 · 37–84 → 3 · ≥85 → 4`

`h20(1, 36) → 12` · `h20(1, 37) → 13` · `h20(2, 84) → 23`

Os autores relatam mudança significativa no coeficiente temporal do ano anterior à perda entre os modelos 1 e 2 (0,334 → −0,040, p < 0,05). Os valores impressos dão uma razão em valor absoluto de aproximadamente 2,106. De 2 para 3, não relataram mudanças significativas para os dois períodos além de três anos após a perda nem para a interação com o indicador de sexo feminino após sete anos. Para as mulheres em 7→8, o texto exclui o período de mais de três e até sete anos antes da perda, mas indica p < 0,05 entre parênteses. Em 32 comparações de 2→3, 5→6 e 7→8, o radicando da fórmula impressa é negativo. Não foi possível reproduzir essas estatísticas de teste. Isso não permite concluir que as mudanças sejam estatisticamente não significativas. Para os homens em 5→6, os autores relatam mudança significativa apenas mais de sete anos antes da perda. Para as mulheres em 7→8, relatam p < 0,001 nos demais períodos anteriores e significância após a perda apenas no primeiro ano (p < 0,05).

## H21

**Como se codifica morar só ao estudar a mudança cognitiva?**

`h21(partner, extra)` · p. 97 · Métodos · Tabela 2

Distingue-se a coabitação com o parceiro P e com outros moradores E. Dado desconhecido 2 dá 98. Morar só dá 0. As diferenças no nível cognitivo inicial e na taxa de mudança são parâmetros distintos.

`2P + E`

`h21(0, 1) → 1`

## H22

**A idade dos netos basta para classificar a coabitação?**

`h22(child, youngest, oldest)` · p. 9–10, 14 · Tabela 2

Em domicílios com netos informa-se se algum filho também mora ali e as idades mínima e máxima dos netos em anos completos. Sem filho residente o código é 0. Com filho, todos abaixo de 18 dão 1 e todos com 19 ou mais dão 2. Idade de 18 ou grupos mistos ficam em 98. Idades invertidas dão 99.

`h22(1, 18, 18) → 98`

## H23

**Maior concordância sempre eleva o escore de capacidade de descansar?**

`h23(item, choice)` · p. 90 · Apêndice 1

Informam-se a posição no apêndice (1–19) e a resposta impressa c (1–5, concordância máxima 1). Para os seis itens negativos abaixo, mantém-se c. Para os demais, usa-se 6−c. Reaplicar a regra a dados recodificados pode inverter o sentido.

`7, 9, 11, 12, 15, 19`

`h23(7, 1) → 1`

## H24

**Como combinar as quatro dimensões da capacidade de descansar?**

`h24(autonomy, detachment, anxiety, resources)` · p. 18–22, 47 · Apêndice 2

Informam-se as somas de autonomia A, desligamento D, ansiedade X e acesso a recursos R da mesma pessoa com os 19 itens respondidos. Divide-se o numerador retornado por 19. As somas não comprovam a identidade nem a completude das respostas.

`A + D + (18 − X) + R · 8 ≤ A ≤ 40 · 3 ≤ D, X ≤ 15 · 5 ≤ R ≤ 25`

`h24(16, 15, 15, 25) → 59`

## H25

**Quanto as estimativas sobre seguro para pessoas com limitações funcionais variam conforme o modelo?**

`h25(linear, quadratic, cubic, quartic, local_fit)` · p. 142 · Tabela 8

Informam-se as estimativas linear, quadrática, cúbica, quártica e linear local multiplicadas por 10000. Retorna-se a diferença entre máximo e mínimo na mesma escala. Zero é uma estimativa. A amplitude não constitui um intervalo de confiança.

`h25(79, 450, 1090, 1252, 932) → 1173`

## H26

**Um escore maior após a aposentadoria indica melhora na saúde?**

`h26(measure, sign_code)` · p. 12, 21–22 · Tabela 5

Informam-se exercício 0, depressão 1 ou saúde autoavaliada 2 e depois estabilidade 0, aumento 1 ou redução 2. O resultado é estabilidade 0, favorável 1 ou desfavorável 2. O aumento é favorável para exercício e desfavorável nas duas escalas de saúde. Compara-se apenas a direção.

`h26(1, 1) → 2`

## H27

**Quando o parentesco e a residência no domicílio divergem?**

`h27(kin, home)` · p. 208–213

Informam-se parentesco e coabitação. Soma-se 1 se as pessoas moram separadas e 2 se não há parentesco. O código 3 indica que a pessoa está fora dos dois âmbitos. A distinção se baseia em uma resenha e não mede o apoio familiar efetivo.

`h27(0, 1) → 2`

## H28

**Quais contatos cotidianos contam como vínculos sociais?**

`h28(kin, home, business)` · p. 388 · Figura XII-19 · Nota 2

Informam-se parentesco, coabitação e contato exclusivamente profissional. Os dois últimos admitem desconhecido 2. Atribui-se 1 a parentes não residentes, 2 a não parentes com contato fora do trabalho, 0 a exclusões e 99 se faltar informação necessária. Contato e isolamento percebido podem divergir.

`h28(0, 2, 1) → 0`

## H29

**Como se relacionam o descanso declarado e as condições para descansar?**

`h29(enough, barrier, first, second)` · p. 240–241 · Figura VII-26 · Tabela VII-2

Descanso suficiente e interferência recebem 0 ou 1. Autonomia e recursos usam 1–5, com 0 para omissão apenas nesses itens. Primeiro se rejeitam valores fora da faixa com 99. Descanso suficiente dá 1. Caso contrário, havendo interferência e duas respostas válidas, soma-se 2 ao número de respostas 4–5. Insuficiente 2, limítrofe 3, em risco 4. Sem classificação 0.

`h29(1, 0, 0, 3) → 1` · `h29(1, 0, 6, 3) → 99` · `h29(0, 1, 0, 3) → 0`

Quando se declara descanso suficiente mas se desconhece a interferência, [`printed`](contrasts/trends/contrasts.py) segue a ordem de classificação e retorna descanso suficiente. A verificação de entrada [`diagnose`](portable/validation.py) exige ambos os indicadores e registra dado ausente. Não se substitui um indicador desconhecido por 0 ao chamar a função comum.

## H30

**Quantos confidentes moram fora do domicílio?**

`h30(complete, named, home, shared)` · p. 69 · Nota 5 · p. 95, 110

Informam-se a completude das listas, as pessoas indicadas (máximo 5), os moradores e as pessoas em comum. Do total indicado subtrai-se apenas a interseção. Listas incompletas ou interseção impossível dão 99. Os laços além do limite permanecem sem observação.

`h30(1, 4, 3, 2) → 2`

## H31

**Quando faltam autonomia e recursos ao mesmo tempo?**

`h31(autonomy, means)` · p. 133, 228–229

Informam-se as respostas sobre autonomia e acesso a meios (1–5). Ambas a partir de 4 indicam risco 2. Caso contrário, 1. Acima de 5 há erro 0. Omissão 0 dá indeterminado 3. H29 usa critérios diferentes. As contagens não permitem identificar as mesmas pessoas.

`h31(4, 4) → 2` · `h31(4, 3) → 1`

## H32

**Que medidas de rede o capítulo sobre envelhecimento utiliza?**

p. 341–366

Só se verificaram a referência bibliográfica e o intervalo de páginas. Sem o texto do capítulo, ficam pendentes as medidas, as entradas, as saídas e a implementação.

## H33

**A mesma companhia implica o mesmo sentido do descanso?**

`h33(companion, present, missing)` · Capítulo 2 · Figuras 2-1, 2-2

Informam-se a companhia principal (1–6), as dimensões confirmadas P e as desconhecidas M. Lazer, comunicação íntima e participação social podem coexistir. A dezena dá o mínimo P e a unidade, o máximo P+M, até 3. A companhia não determina as dimensões.

`h33(1, 2, 1) → 23`

## H34

**Um domicílio maior implica outra composição de relações?**

`h34(partner, child, other)` · Métodos · Tabela 10.2 · Tabela suplementar A10.2

Informa-se a presença de parceiro P, filhos próprios C e outros moradores O. Parte-se de 1 com parceiro ou 5 sem parceiro e somam-se C e o dobro de O. Indicadores inválidos dão 0. O tamanho do domicílio ou a renda podem variar dentro de um tipo.

`5 − 4P + C + 2O`

`h34(0, 1, 1) → 8`

---

[08 · Contribuições](../../RESEARCH.md#pt-br-08)

- Redação e tradução · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- Revisão da pesquisa antes da publicação · Anthropic Claude Code · `claude-opus-5-6` · `high`

As traduções ainda não passaram por revisão independente.
