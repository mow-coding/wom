[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 같은 관계를 다르게 읽는 네 가지 사례

### 세 사람의 소속을 알면 갈등을 조정했는지도 알 수 있을까?

[Stovel과 Shaw](CATALOGUE.md#f15)의 141–142쪽은 갈등을 중재하는 사람, 기존 갈등에서 이익을 얻는 사람, 지배하려고 갈등을 만드는 사람을 구분한다. 157쪽 참고문헌은 1950년판 [「The Triad」](CATALOGUE.md#f19) 145–169쪽을 가리킨다. 이 판본은 종설의 인용을 통해 식별했다. 따로 확인한 [1902년 논문](CATALOGUE.md#f01)과의 문장별 일치는 확인하지 않았다.

143쪽 그림 2는 [Gould와 Fernandez](CATALOGUE.md#f18)의 다른 질문을 다룬다. A → B → C로 정보가 흐르고 A와 C 사이에 직접 관계가 없다고 하자. B가 보내는 A와 같은 집단이면 대표자, 받는 C와 같은 집단이면 문지기다. 여기서 A와 C의 소속은 서로 다르다. 소속을 알아도 B가 왜 행동했는지는 알 수 없다.

### 같은 모임에서 결속과 가교가 공존할 수 있을까?

Putnam은 어떤 경계를 살피느냐에 따라 한 모임이 내부 결속을 다지면서 다른 집단을 잇는 가교 역할도 할 수 있다고 설명한다. 근거는 [F17](CATALOGUE.md#f17)의 2000년판 제1장 온라인 수록본이다. 인쇄본 쪽수는 대조하지 않았다.

가상의 독서 모임에서 세 쌍이 서로 책을 추천했다. 두 쌍은 같은 동네에 살면서 직업 분야가 달랐고, 한 쌍은 다른 동네에 살면서 직업 분야가 같았다. 한 쌍을 한 번씩 세면 같은 동네인 비율도 2/3, 직업 분야가 다른 비율도 2/3이다. 같은 두 쌍이 양쪽에 들어간다. 이 계산으로는 이웃 간 연대가 강해졌는지, 새로운 직업 정보가 오갔는지 알 수 없다.

### 내가 리더로 고른 사람 수와 나를 리더로 고른 사람 수는 같을까?

가상의 모임에서 내가 A와 B를 리더로 지명하고 C만 나를 지명했다고 해 보자. 내가 고른 사람은 2명, 나를 고른 사람은 1명이다. 세 화살표를 모두 뒤집으면 같은 세 사람과 연결돼 있어도 두 수는 1명과 2명으로 바뀐다.

Selden과 Goodie의 종설 [R22](CATALOGUE.md#r22)는 2018년 52권 81–99쪽에 실렸다. 여기서 확인한 2017년 출판 전 조판본의 6쪽 표 2와 8쪽 본문은 외향성이 높을수록 리더로 지명받는 수가 많았고, 남을 지명한 수와의 관련성은 통계적으로 뚜렷하지 않았다고 설명한다. 10쪽은 같은 연구를 반대 방향으로 요약한다. 어느 방향이 맞는지 판단하려면 최종판과 인용된 원연구의 지명 문항과 분석 결과를 대조해야 한다.

### 같은 조사에 나온 세 숫자는 각각 누구를 셌을까?

Sampson의 책 [C23](CATALOGUE.md#c23) 7장은 1995년 시카고 주민 조사를 설명할 때 8,782명(156쪽), 두 시점의 조사를 비교할 때 같은 해의 조사 인원을 8,732명(168쪽)으로 적었다. 두 곳의 차이는 50명이다. 확인한 지면에는 판권면과 미주 본문이 없어 정확한 판본과 차이의 이유를 확인할 수 없다. 어느 한쪽을 오자로 단정하기는 이르다.

1997년 논문 [C08](CATALOGUE.md#c08)은 조사에 참여한 주민 8,782명(919쪽) 중 모든 분석 모형에 필요한 정보가 충분했던 사람이 7,729명이라고 밝힌다(924쪽 주 21). 이 기준은 논문의 분석 표본을 이해하는 데 도움이 되지만 책에서 두 숫자가 50명 차이 나는 이유까지 설명해 주지는 않는다.

세 사람의 소속 조합 27개와 하나 이상 소속이 미상인 37개를 구분한다. 후자는 모두 `unknown`이다. 소속 조합 64개, 두 조건 각각과 동시 충족의 비율 3개, 지명 수 2개, 표본 차이 1개를 합쳐 70개 결과를 대조한다.

[Python](compare.py) · [SQLite](compare.sql)

```sh
python references/social-capital/compare.py
```

[← 한국어](README.md) · [wom](../../README.md) · [04 · OpenAI Codex · `gpt-6.3-astra` · `ultra`](../../RESEARCH.md#ko-04)

<a name="en"></a>

## Four ways to read a relationship

### Can group labels tell us who tried to settle a dispute?

[Stovel and Shaw](CATALOGUE.md#f15), pp. 141–142, distinguish mediating a dispute, benefiting from an existing dispute and creating one to gain control. Their bibliography on p. 157 identifies the 1950 edition of [The Triad](CATALOGUE.md#f19), pp. 145–169. We identified that edition through the review. We have not compared its text line by line with the [1902 article](CATALOGUE.md#f01) we examined separately.

Figure 2 on p. 143 draws on [Gould and Fernandez](CATALOGUE.md#f18) to ask a different question. Information passes A → B → C. A and C belong to different groups and have no direct tie. If B belongs to the sender’s group, B is a representative. If B belongs to the receiver’s group, B is a gatekeeper. Neither label reveals B’s motives.

### Can one group foster both bonding and bridging?

Putnam explains how a group can strengthen bonds along one social boundary while building bridges across another. We consulted the online version of chapter 1 from the 2000 edition of [F17](CATALOGUE.md#f17). We have not checked the page numbers in the printed book.

In a fictional book club, three pairs of members exchanged book recommendations. Two pairs lived in the same neighborhood but worked in different fields. The third pair lived in different neighborhoods and worked in the same field. Counting each pair once, 2/3 shared a neighborhood and 2/3 crossed occupational boundaries. The same two pairs counted toward both shares. These counts cannot tell us whether neighborhood solidarity grew or anyone learned about new job opportunities.

### How many people did I name as leaders, and how many named me?

Imagine I name A and B as leaders and only C names me. I make 2 nominations and receive 1. Reverse all three arrows and the counts become 1 and 2, even though I am still connected to the same three people.

Selden and Goodie’s review [R22](CATALOGUE.md#r22) appeared in volume 52 in 2018, pp. 81–99. In the 2017 article-in-press version we checked, Table 2 on p. 6 and the discussion on p. 8 associate higher extraversion with receiving more leadership nominations. They report no statistically significant association with the number made. The summary on p. 10 reverses the directions for the same research. Resolving the discrepancy requires comparing the final version with the nomination questions and results in the original research.

### Who counts in each of the three figures for the same survey?

In chapter 7 of his book [C23](CATALOGUE.md#c23), Sampson reports 8,782 residents when describing the 1995 Chicago survey (p. 156). When comparing two survey years, he gives 8,732 for 1995 (p. 168). The pages we examined lack the copyright page and the text of the endnotes. We cannot identify the exact edition or explain the difference of 50 people. It would be premature to call either figure a typo.

The 1997 article [C08](CATALOGUE.md#c08) reports that 8,782 residents took part (p. 919) and that 7,729 of them had enough information for all the statistical models (p. 924, note 21). That criterion clarifies who qualified for the analysis in the article. It leaves the difference of 50 in the book unexplained.

Of 64 assignments, 27 have complete affiliations and 37 have at least one missing affiliation and return `unknown`. We check 70 outputs including the two proportions and their intersection, two nomination counts and a sample-size difference.

[Python](compare.py) · [SQLite](compare.sql)

```sh
python references/social-capital/compare.py
```

[← English](README.en.md) · [wom](../../README.en.md) · [04 · OpenAI Codex · `gpt-6.3-astra` · `ultra`](../../RESEARCH.md#en-04)

<a name="ja"></a>

## 関係の読み方を問う四つの事例

### 3人の所属から対立を仲裁した人がわかるか

[Stovel と Shaw](CATALOGUE.md#f15) の141–142頁は、対立を仲裁する人、既存の対立から利益を得る人、支配するために対立を生む人を区別する。157頁の文献表は1950年版の [The Triad](CATALOGUE.md#f19) 145–169頁を指す。この版の特定は総説の引用に基づく。別に確認した[1902年の論文](CATALOGUE.md#f01)との逐語的な照合は行っていない。

143頁の図2は [Gould と Fernandez](CATALOGUE.md#f18) の別の問いを扱う。情報が A → B → C と流れ、AとCの間に直接の関係がなく、所属集団も異なるとする。Bが送り手と同じ集団なら代表者、受け手と同じならゲートキーパーとなる。所属だけではBの動機はわからない。

### 一つの集まりで結束と橋渡しは両立するだろうか？

Putnamは、ある面で仲間の結束を強める集まりが、別の面では集団の境界を越えて人をつなぐこともあると説明する。[F17](CATALOGUE.md#f17)の2000年版第1章をオンライン掲載版で確認した。印刷版のページ番号とは照合していない。

架空の読書会で、会員3組が互いに本を薦めた。2組は同じ地区に住み、職種が異なる。残る1組は住む地区が異なり、職種は同じだ。1組につき1回数えると、同じ地区に住む組の割合は2/3、職種が異なる組の割合も2/3になる。同じ2組が両方に入るからだ。この集計だけでは、近隣の連帯が強まったか、新しい仕事の情報が伝わったかはわからない。

### 私がリーダーに選んだ人数と、私を選んだ人数は同じだろうか

架空のグループで、私がAとBをリーダーに指名し、私を指名したのはCだけだったとしよう。私が選んだのは2人、私を選んだのは1人だ。3本の矢印をすべて逆にすると、つながっている相手は同じ3人でも、人数はそれぞれ1人と2人に変わる。

SeldenとGoodieの総説 [R22](CATALOGUE.md#r22) は2018年の第52巻81–99頁に掲載された。今回確認した2017年の刊行前の組版では、6頁の表2と8頁の本文によると、外向性が高い人ほどリーダーに指名される回数が多く、自分が指名した人数との関連は統計的に有意ではなかった。10頁では同じ研究の要約で方向が逆になっている。どちらが正しいかを判断するには、最終版と引用元の研究の指名に関する設問・分析結果を照合する必要がある。

### 同じ調査に出てくる三つの人数は、それぞれ誰を数えたものか？

Sampsonの著書 [C23](CATALOGUE.md#c23) の第7章では、1995年のシカゴ住民調査を説明する箇所に8,782人（156頁）、二つの調査時点を比較する箇所に同じ1995年の人数として8,732人（168頁）と記されている。差は50人だ。確認できた範囲には奥付や著作権表示のページ、巻末注の本文が含まれておらず、正確な版も差の理由も特定できない。どちらかを誤植と決めつけるのは早い。

1997年の論文 [C08](CATALOGUE.md#c08) によると、調査に参加した住民8,782人（919頁）のうち、すべての分析モデルに必要な情報がそろっていたのは7,729人だった（924頁、注21）。この基準から論文の分析対象はわかるが、著書の二つの人数が50人異なる理由はわからない。

所属の組合せ64通りのうち、27通りは所属がすべて既知で、37通りは少なくとも1人の所属が不明のため `unknown` とする。各条件と両条件を満たす割合の計3件、指名数2件、標本数の差1件を加え、70件を照合する。

[Python](compare.py) · [SQLite](compare.sql)

```sh
python references/social-capital/compare.py
```

[← 日本語](README.ja.md) · [wom](../../README.ja.md) · [04 · OpenAI Codex · `gpt-6.3-astra` · `ultra`](../../RESEARCH.md#ja-04)

<a name="es"></a>

## Cuatro formas de interpretar una relación

### ¿El grupo de cada persona revela quién intentó mediar?

[Stovel y Shaw](CATALOGUE.md#f15), en las pp. 141–142, distinguen entre mediar en un conflicto, aprovechar uno existente y crearlo para dominar. Su bibliografía en la p. 157 remite a [The Triad](CATALOGUE.md#f19), edición de 1950, pp. 145–169. Identificamos la edición a través de la revisión. Falta cotejar su texto línea por línea con el [artículo de 1902](CATALOGUE.md#f01) que consultamos por separado.

La figura 2 de la p. 143 recoge otra pregunta de [Gould y Fernandez](CATALOGUE.md#f18). La información circula de A → B → C. A y C pertenecen a grupos distintos y carecen de vínculo directo. Si B comparte el grupo de quien envía, actúa como representante. Si comparte el grupo de quien recibe, controla la entrada. Desconocemos sus motivos.

### ¿Puede un grupo reforzar la cohesión interna y tender puentes a la vez?

Putnam explica cómo un grupo puede reforzar la cohesión interna según un criterio y tender puentes entre grupos según otro. Consultamos el capítulo 1 de la edición de 2000 de [F17](CATALOGUE.md#f17) en su versión en línea. No cotejamos la paginación de la edición impresa.

En un club de lectura ficticio, tres pares de participantes intercambiaron recomendaciones de libros. En dos pares, ambas personas vivían en el mismo barrio y trabajaban en campos distintos. En el tercero, vivían en barrios distintos y trabajaban en el mismo campo. Al contar cada par una vez, 2/3 compartían barrio y 2/3 cruzaban fronteras profesionales. Los mismos dos pares cumplían ambos criterios. Estas cifras no revelan si aumentó la solidaridad vecinal o si se compartió información sobre nuevas oportunidades de empleo.

### ¿A cuántas personas elegí como líderes y cuántas me eligieron a mí?

Imagina que propongo a A y a B como líderes y que solo C me propone a mí. Hago 2 nominaciones y recibo 1. Al invertir las tres flechas, las cifras pasan a ser 1 y 2, aunque sigo en contacto con las mismas tres personas.

La revisión de Selden y Goodie [R22](CATALOGUE.md#r22) se publicó en 2018 en el volumen 52, pp. 81–99. En la versión en prensa de 2017 que consultamos, la tabla 2 de la p. 6 y el texto de la p. 8 asocian una mayor extraversión con recibir más nominaciones para liderar el grupo. La asociación con el número de nominaciones realizadas no fue estadísticamente significativa. La síntesis de la p. 10 invierte ambas direcciones para la misma investigación. Para resolver la discrepancia hay que contrastar la versión definitiva con las preguntas sobre nominaciones y los resultados del estudio original.

### ¿A quiénes se cuenta en cada una de las tres cifras de una misma encuesta?

En el capítulo 7 de su libro [C23](CATALOGUE.md#c23), Sampson menciona a 8.782 residentes al describir la encuesta de Chicago de 1995 (p. 156). Al comparar dos años de encuesta, indica 8.732 para 1995 (p. 168). Faltan la página de créditos y el texto de las notas finales en el material consultado. No podemos precisar la edición ni explicar la diferencia de 50 personas. Sería prematuro atribuirla a una errata.

Según el artículo de 1997 [C08](CATALOGUE.md#c08), de los 8.782 residentes que participaron en la encuesta (p. 919), se disponía de información suficiente sobre 7.729 para incluirlos en todos los modelos estadísticos (p. 924, nota 21). Este criterio aclara cómo se delimitó la muestra analítica del artículo. La diferencia de 50 personas en el libro sigue sin explicación.

De las 64 combinaciones, 27 tienen afiliaciones completas y 37 presentan al menos una afiliación desconocida, por lo que se clasifican como `unknown`. Se cotejan 70 resultados, incluidas las dos proporciones y su intersección, dos recuentos de nominaciones y una diferencia de tamaño muestral.

[Python](compare.py) · [SQLite](compare.sql)

```sh
python references/social-capital/compare.py
```

[← Español](README.es.md) · [wom](../../README.es.md) · [04 · OpenAI Codex · `gpt-6.3-astra` · `ultra`](../../RESEARCH.md#es-04)

<a name="pt-br"></a>

## Quatro maneiras de interpretar uma relação

### O grupo de cada pessoa revela quem tentou mediar um conflito?

[Stovel e Shaw](CATALOGUE.md#f15), nas pp. 141–142, distinguem mediar um conflito, tirar vantagem de um conflito existente e criar um conflito para dominar. A bibliografia da p. 157 remete à edição de 1950 de [The Triad](CATALOGUE.md#f19), pp. 145–169. Identificamos a edição por meio da revisão. Falta cotejar seu texto linha por linha com o [artigo de 1902](CATALOGUE.md#f01) consultado separadamente.

A figura 2 da p. 143 retoma outra pergunta de [Gould e Fernandez](CATALOGUE.md#f18). A informação segue A → B → C. A e C pertencem a grupos diferentes e não têm ligação direta. Se B pertence ao grupo de quem envia, atua como representante. Se pertence ao grupo de quem recebe, controla a entrada. A posição não revela a intenção de B.

### Um grupo pode fortalecer laços internos e criar pontes ao mesmo tempo?

Putnam explica como um grupo pode reforçar laços internos segundo um critério e criar pontes entre grupos segundo outro. Consultamos a versão on-line do capítulo 1 da edição de 2000 de [F17](CATALOGUE.md#f17). Não conferimos a paginação da edição impressa.

Em um clube de leitura fictício, três duplas trocaram indicações de livros. Em duas delas, as pessoas moravam no mesmo bairro e trabalhavam em áreas diferentes. Na terceira, moravam em bairros diferentes e trabalhavam na mesma área. Contando cada dupla uma vez, vemos que 2/3 moravam no mesmo bairro e 2/3 atuavam em áreas diferentes. As mesmas duas duplas atendiam aos dois critérios. Esses números não revelam se a solidariedade entre vizinhos aumentou ou se circularam informações sobre novas oportunidades de trabalho.

### Quantas pessoas indiquei como líderes e quantas me indicaram?

Imagine que eu indique A e B como líderes e só C me indique. Faço 2 indicações e recebo 1. Se invertermos as três setas, os números passam a ser 1 e 2, embora eu continue ligado às mesmas três pessoas.

A revisão de Selden e Goodie [R22](CATALOGUE.md#r22) saiu em 2018 no volume 52, pp. 81–99. Na versão de 2017 que consultamos, ainda no prelo, a tabela 2 da p. 6 e o texto da p. 8 associam maior extroversão a receber mais indicações para liderar o grupo. A associação com o número de indicações feitas não foi estatisticamente significativa. A síntese da p. 10 inverte as direções ao descrever a mesma pesquisa. Para resolver a divergência, é preciso comparar a versão definitiva com as perguntas sobre as indicações e os resultados do estudo original.

### Quem entra em cada uma das três contagens da mesma pesquisa?

No capítulo 7 do livro [C23](CATALOGUE.md#c23), Sampson menciona 8.782 moradores ao descrever a pesquisa de 1995 em Chicago (p. 156). Ao comparar dois anos da pesquisa, indica 8.732 para 1995 (p. 168). O material consultado não inclui a página de direitos autorais nem o texto das notas finais. Não foi possível identificar a edição exata nem explicar a diferença de 50 pessoas. Seria precipitado atribuí-la a um erro de impressão.

Segundo o artigo de 1997 [C08](CATALOGUE.md#c08), dos 8.782 moradores que participaram da pesquisa (p. 919), 7.729 tinham informações suficientes para entrar em todos os modelos estatísticos (p. 924, nota 21). Esse critério ajuda a entender quem fez parte da amostra analisada no artigo. A diferença de 50 pessoas no livro continua sem explicação.

Das 64 combinações, 27 têm afiliações completas e 37 têm ao menos uma afiliação desconhecida e recebem a classificação `unknown`. Comparam-se 70 resultados, incluindo as duas proporções e a interseção das condições, duas contagens de indicações e uma diferença de tamanho amostral.

[Python](compare.py) · [SQLite](compare.sql)

```sh
python references/social-capital/compare.py
```

[← Português (Brasil)](README.pt-BR.md) · [wom](../../README.pt-BR.md) · [04 · OpenAI Codex · `gpt-6.3-astra` · `ultra`](../../RESEARCH.md#pt-br-04)
