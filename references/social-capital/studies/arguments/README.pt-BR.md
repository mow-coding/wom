# Argumentos de 28 obras em regras e casos

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Argumentos e contraexemplos executáveis](../claims/README.pt-BR.md) · [TSV](items.tsv)

Esta pasta vincula a regras e casos 120 argumentos selecionados de 28 obras principais. Distingue definições, pressupostos, resultados empíricos, interpretações e nossas próprias escolhas operacionais. Ao lado de um caso que mostra o argumento do autor há outro em que uma observação parecida surge por outra razão. Salvo indicação em contrário, os dados de entrada são sintéticos. Quando o autor não apresenta uma equação, a fórmula é um pressuposto acrescentado por este projeto.

## Situação dos 120 argumentos

| Situação | Número | Significado |
|---|---:|---|
| `new` | 84 | Uma regra foi escrita para a versão 07. |
| `kept` | 33 | A regra existente representa bem o argumento e foi mantida. Foram acrescentadas verificações. |
| `explained` | 1 | Não é objeto de cálculo e é tratado apenas nas notas. As pessoas observadas em R07 não representam todas as famílias pobres. |
| `held` | 2 | O julgamento está em suspenso porque não foi possível consultar o texto. São o capítulo 6 de F12 e o caminho de C09. |

[items.tsv](items.tsv) traz as páginas, a regra e os casos de cada argumento. Em 23 obras, a edição indicada foi consultada por inteiro. F20 foi consultado em uma reimpressão, F17 em uma cópia na web do capítulo 1, F12 no capítulo 1 e C12 no manuscrito dos autores. De C09 foram consultadas apenas a referência bibliográfica e as obras citadas.

Para acompanhar um item, tome F17 c como exemplo. Leia a distinção nas [notas](#f17) e procure em `items.tsv` a regra `F17.reciprocity` e os nomes dos casos. Os casos e resultados esperados estão em [classics.json](classics.json), e a regra, em [classics.py](classics.py) e [classics.mjs](classics.mjs). O que se esperava ao ajudar e quem ajudou depois são registrados separadamente. Se a expectativa não foi registrada, o resultado é `unknown`, mesmo que a ajuda tenha sido retribuída.

<a name="f06"></a>

## [F06](../../CATALOGUE.md#f06) · Sancionar sozinho ou em conjunto

Coleman (1988), S102, S105–S107, S110, S116–S118

Pessoas prejudicadas por uma ação podem unir forças para sancioná-la se estiverem conectadas. Se uma delas consegue fazê-lo sozinha, o fechamento não é necessário. As obrigações valem conforme a confiabilidade da outra pessoa, e o capital humano dos pais chega ao filho por meio da relação entre eles. A soma de forças, a divisão de tarefas, o produto e o mínimo são fórmulas nossas. O autor estimou um modelo aditivo e, na nota 4, o distingue de uma interação. O cálculo trata apenas da possibilidade de uma sanção.

Regras · `F06.sanction` · `F06.credit` · `F06.family` · `F06.invest`

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · O que se rompe quando restam só laços fortes

Granovetter (1973), 1361–1366, 1373–1376

Sem tríades proibidas, um laço forte vizinho de outro laço forte não pode ser uma ponte local. O autor supõe que todo laço é forte ou inexistente, e então a rede se divide em cliques (1373–1375). Isso pressupõe que também seja forte o terceiro laço que fecha cada tríade. Se ele é fraco, manter apenas os laços fortes não deixa necessariamente cliques. `structure` conta onde a condição falha e as exceções resultantes, e refaz a contagem só com os laços fortes. `transmission` supõe que todos os laços transmitem notícias com a mesma probabilidade e compara a perda quando um deles é retirado. Em um caso, a perda é maior com os laços fracos. Em outro, a ponte é um laço forte e o resultado se inverte. Neste modelo, a posição determina a perda.

Regras · `F02.structure` · `F02.transmission`

Demonstrações · [Bridge](../ports/granovetter/src/Bridge.antt) · [Clique](../ports/granovetter/src/Clique.antt)

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Os pares ou o que eles indicam

Burt (1997), 341–347, 355–356

O autor atribui o menor valor da intermediação quando há muitos pares à competição e à legitimidade. O número de pares é um indicador de ambas. `contingency` examina se resta diferença segundo o número de pares entre cargos com competição e legitimidade iguais. Há um caso em que ela desaparece e outro em que permanece. O autor mede o valor da intermediação como a correlação entre restrição e sucesso dentro de uma categoria de cargos, com as diferenças de capital humano mantidas constantes (355). Espera-se uma correlação negativa, e sua magnitude é o valor. Não é o ganho de uma pessoa. `brokerage` conta separadamente as oportunidades e as conexões realizadas.

Regras · `F08.contingency` · `F08.category` · `F08.brokerage`

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Reconhecimento, manutenção e retornos crescentes

Bourdieu (1986, repr.), 21–24

O capital de uma rede só pode ser mobilizado por meio de pessoas que se reconhecem mutuamente e mantêm a troca. `network` exclui contatos com reconhecimento unilateral ou cuja troca cessou há muito tempo. Um dado de entrada define o prazo considerado como manutenção. O autor sustenta que o trabalho de sociabilidade rende mais a quem já tem mais. Em `accumulate`, se o retorno é proporcional ao capital, o mesmo trabalho rende mais a quem tem mais. O aumento da diferença depende também da parcela do capital que permanece. As duas equações são nossas. O autor não apresenta uma fórmula para somar o capital. Não se trata do capital que um grupo delega a seu representante (23–24).

Regras · `F20.network` · `F20.accumulate`

<a name="f10"></a>

## [F10](../../CATALOGUE.md#f10) · Fontes, consequências e argumento circular

Portes (1998), 5–9, 15–21

A capacidade de obter recursos, as pessoas que os fornecem e os próprios recursos são coisas distintas. `loan` interpreta um empréstimo sem credor possível como omissão na lista. Se a lista foi declarada completa, o registro é contraditório e é rejeitado. `motives` compara quatro fontes com o registro e mantém todas as possíveis quando falta informação. Se houver ao mesmo tempo um cronograma de reembolso e uma garantia da comunidade, prevalece a garantia. Essa ordem é uma escolha nossa e não consta do texto. Em `hiring`, o fechamento que ajuda os membros exclui os demais. `claim` descarta definições do capital pelo seu resultado. Cumprir suas quatro condições não demonstra um efeito causal.

Regras · `F10.loan` · `F10.motives` · `F10.hiring` · `F10.claim`

<a name="f11"></a>

## [F11](../../CATALOGUE.md#f11) · Três proposições e caminhos com sinal

Lin (1999), 470–473, 481–482

Conhecer alguém de status alto não é o mesmo que recorrer a essa pessoa na busca de emprego. `propositions` examina separadamente três proposições, sobre os recursos sociais, a posição de origem e a força dos laços. Também separa o uso de uma via informal do status do contato. `routes` multiplica os sinais ao longo das setas da figura 1. A figura não informa magnitudes, por isso não se calcula um efeito total.

Regras · `F11.access` · `F11.routes` · `F11.propositions`

<a name="f12"></a>

## [F12](../../CATALOGUE.md#f12) · Investimento e mobilização

Lin (2001), 3

O capítulo 1 trata o capital social como um recurso investido e mobilizado na expectativa de um retorno (p. 3). `process` só conta como capital os casos em que houve investimento e mobilização. A ausência de retorno ou de sua observação não altera o resultado. Não foi possível consultar o texto do capítulo 6 nem a tabela 6.1. A comparação empírica entre capital acessível e mobilizado fica em suspenso.

Regras · `F12.process`

<a name="f17"></a>

## [F17](../../CATALOGUE.md#f17) · Quem se beneficia e quem retribui a ajuda

Putnam (2000), ch. 1

As conexões de uma pessoa também podem afetar vizinhos com poucas conexões. As partes privada e compartilhada de `spillover` são pesos nossos, e a compartilhada pode ser negativa. As duas formas de reciprocidade que o autor distingue estão no que se espera ao ajudar. Esperar que quem foi ajudado retribua é reciprocidade específica. Confiar que alguém ajudará um dia é reciprocidade generalizada. `reciprocity` registra essa expectativa separadamente de quem de fato ajudou depois. Em `membership`, o número de membros cresce e depois cai quando diminui o número de novos membros, mesmo com taxa de saída constante. A curva não permite identificar a causa de uma queda real. A fonte é uma cópia na web do capítulo 1, sem paginação.

Regras · `F17.spillover` · `F17.reciprocity` · `F17.membership`

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Com quem teria sido possível se relacionar

McPherson, Smith-Lovin & Cook (2001), 419, 429–438

Haver mais laços entre pessoas semelhantes do que o esperado não é prova de preferência. `baselines` avalia os mesmos laços em relação a toda a população e dentro de uma unidade. Neste exemplo, o excesso causado pela separação em unidades desaparece com a referência interna. Em `turnover`, as diferenças na formação e no término dos laços produzem o mesmo corte transversal. `consolidation` examina se a semelhança em um atributo vem de outro.

Regras · `R08.baselines` · `R08.turnover` · `R08.consolidation`

Demonstrações · [Homophily](../ports/granovetter/src/Homophily.antt)

<a name="r13"></a>

## [R13](../../CATALOGUE.md#r13) · Primeiro a visão de mundo ou primeiro os amigos

Vaisey & Lizardo (2010), 1602–1610, Tables 1–2

Os autores examinam as duas direções. A tabela 1 é um modelo de Poisson dos amigos posteriores segundo a visão de mundo anterior, e a tabela 2, um logit multinomial da visão de mundo posterior segundo os amigos anteriores. Na tabela 2, nenhum dos três comportamentos dos amigos previu de forma significativa a visão de mundo posterior. Quanto mais densos os laços entre os adultos ao redor, menos respostas individualistas houve (1609). `second` transcreve os coeficientes da tabela 2, e `published` expressa os da tabela 1 em relação a outra resposta de referência. `forward` e `reverse` são comparações fictícias entre pessoas com o mesmo ponto de partida, e não os modelos do artigo. Quando o erro-padrão da diferença não foi publicado, não se decide sobre a significância.

Regras · `R13.forward` · `R13.reverse` · `R13.published` · `R13.second`

<a name="r07"></a>

## [R07](../../CATALOGUE.md#r07) · Não pedir ajuda e receber uma recusa

Desmond (2012), 1306–1318, 1327–1329

Quando a família não ajudou, registra-se separadamente se não havia tal parente, se a ajuda não foi pedida ou se foi recusada. Contar como recusa o que não foi pedido oculta por que não se pediu. `disposable` registra separadamente a novidade, a intimidade, o tempo compartilhado, a troca e a confiança. Uma relação íntima sem confiança continua visível. Cada item é o julgamento de alguém que leu o registro de campo, e o cálculo não pode substituí-lo. O autor apresenta o caso como um caso crítico, e não como uma amostra representativa (1327).

Regras · `R07.kin` · `R07.disposable`

<a name="r22"></a>

## [R22](../../CATALOGUE.md#r22) · Não significativo e não avaliado

Selden & Goodie (2017 proof), 1–2, 7–8, 16–17, Table 2

Os resultados sobre personalidade e redes são mantidos separados por traço, medida e estudo. Um mesmo estudo pode trazer em uma célula um resultado positivo e outro não significativo (tabela 2, estudo 4). `synthesis` distingue positivo, negativo, não significativo e não avaliado, e não soma os estudos como se fossem votos. A resposta “não avaliado” só tem sentido quando se fornece a tabela inteira. `formation` separa as nomeações novas das que permaneceram. Não se pode supor que quem forma mais laços os mantenha por mais tempo.

Regras · `R22.synthesis` · `R22.formation`

<a name="r03"></a>

## [R03](../../CATALOGUE.md#r03) · Oportunidade, preferência e capacidade

Brashears, Brashears & Harder (2020), 356–359, 367–371, Table 2

Quem se pode conhecer, quem se prefere e quantas relações se consegue administrar são comparados em um mesmo desenho. Cada desfecho tem preditores significativos diferentes, e `related` transcreve os sinais da tabela 2. O coeficiente da abertura sobre a densidade, −0,05 (0,007), aparece sem asterisco e é indicado à parte. Não saber como os contatos se relacionam entre si é um dado ausente e não significa que não haja laço. Uma diferença anterior ao tratamento não pode ser efeito dele. `available` toma como referência a diversidade esperada pelo tamanho dos grupos. Com a mesma diversidade observada, a diferença em relação a essa referência varia entre a maioria e a minoria.

Regras · `R03.together` · `R03.related` · `R03.density` · `R03.order` · `R03.available`

<a name="r05"></a>

## [R05](../../CATALOGUE.md#r05) · Laços fortes ou pais e filhos

Wellman & Wortley (1990), 559–567, 573, 580

Os casos fictícios foram construídos de modo que laços fortes e relações entre pais e filhos adultos coincidam. `explain` compara relações iguais nos demais fatores e separa a força, a relação entre pais e filhos e o fato de ser mulher. Os dois primeiros são atributos da relação, e o terceiro é do membro da rede. `supply` multiplica a proporção que ajuda pelo número de laços. O tipo com maior probabilidade de ajudar pode não ser o que fornece mais ajuda. Os dados sintéticos não reproduzem as proporções do artigo.

Regras · `R05.explain` · `R05.supply`

<a name="f15"></a>

## [F15](../../CATALOGUE.md#f15) · Estar no meio e pôr em contato

Katherine Stovel & Lynette Shaw (2012), 141, 144–146, 149–154

Ocupar uma posição entre duas pessoas não basta para haver intermediação. `act` distingue o intermediário que transmite algo do catalisador que apresenta as partes e fecha a lacuna. Se as duas se conectaram sem registro de uma apresentação, não se fala em catalisador. Os autores escrevem que grupos coesos desconfiam de quem é de fora (144) e que um ganho visível desperta suspeitas (146). `trust` coloca as duas coisas em uma mesma tabela. A combinação é nossa, e os autores não a formulam como uma só previsão. `depend` mede como a dependência enfraquece quando há um desvio. `sides` conta, para cada par de grupos, as trocas por meio de um intermediário e os laços diretos sem ele. Dois grupos unidos pela troca podem continuar sem laços diretos.

Regras · `F15.act` · `F15.depend` · `F15.trust` · `F15.sides`

<a name="c01"></a>

## [C01](../../CATALOGUE.md#c01) · Há empresas além do máximo?

노혜령 · 황용석 (2018), 258–268, 272–278, 287–288

As empresas de investimento e distribuição se conectam por meio dos profissionais de cinema que compartilham. `project` constrói a rede com os filmes de três anos, obtém a centralidade de autovetor e a associa ao público do ano seguinte. `stages` transcreve o modelo 3 das tabelas 6 e 7. Os coeficientes (erros-padrão) da centralidade e de seu quadrado são 2,58 (1,96) e −1,64 (1,11) no primeiro período, e 2,15 (1,22) e −2,54 (1,38) no segundo. Os dois do segundo período estão no nível p < 0,10. Os autores interpretam que estar no centro é vantajoso no início do mercado e que mais tarde uma centralidade excessiva se torna um peso. A curva estimada para o segundo período atinge o ponto de máximo quando a centralidade é de 0,423. Duas empresas apresentaram centralidade superior a 0,423, num total de 12 observações de empresa por ano. A maior centralidade é 0,861 em todo o período e 0,750 em 2011–2016.

Regras · `C01.project` · `C01.curve` · `C01.stages`

<a name="c02"></a>

## [C02](../../CATALOGUE.md#c02) · De quem vem o status

Rossman, Esparza & Bonacich (2010), 34–39, 43–47

Considera-se que quem aparece depois nos créditos demonstra deferência a quem aparece antes. `status` reflete também o status de quem demonstra deferência, de modo que o mesmo número pode gerar pontuações diferentes. `record` conta apenas os membros da equipe indicados antes daquele ano no mesmo ofício. `mediated` examina se a diferença por experiência passa pelo status. `within` examina se um mesmo ator recebe mais indicações com uma equipe reconhecida. Em um modelo aditivo no logaritmo das chances, um aumento conjunto da probabilidade maior que a soma dos aumentos separados não indica interação. A interpretação de que a rivalidade compensa a vantagem da equipe se apoia em um apêndice on-line que não pôde ser consultado, por isso não é calculada.

Regras · `C02.status` · `C02.record` · `C02.mediated` · `C02.within` · `C02.chances`

<a name="c04"></a>

## [C04](../../CATALOGUE.md#c04) · Quem diz que sou próximo

이연주 · 최승원 (2021), 33–42

Ser citado como próximo e citar outras pessoas são direções opostas. `directions` conta as duas somas separadamente. Se algum estudante não respondeu, as somas recebidas são apenas limites inferiores. No artigo, só ser citado como próximo teve relação significativa com interromper os estudos (tabela 2, coeficiente −0,103, p 0,025). Não foram significativos citar outros como próximos (p 0,075), ser citado para pedir conselho (0,052) ou citar outros para isso (0,141), a proximidade (0,400) e a disposição de consultar (0,777) declaradas pela própria pessoa, nem a frequência de conversas (0,526) e encontros (0,966). `foretell` transcreve esses resultados das tabelas 2–4.

Regras · `C04.directions` · `C04.foretell`

<a name="c05"></a>

## [C05](../../CATALOGUE.md#c05) · Um centro diferente para cada problema

김정은 · 이한주 (2021), 923–938

`waves` constrói uma rede direcionada para cada tipo de problema e cada onda. A seta vai de quem recebeu ajuda para quem ajudou. Nas três ondas houve 46, 56 e 52 laços por problemas de estudo, 34, 25 e 24 por problemas de amizade, e 48, 19 e 29 por problemas amorosos (tabela 1). Perguntar e ninguém ser citado não é o mesmo que não perguntar. O centro pode mudar em um único problema. Os autores voltaram a examinar em entrevistas os estudantes sem laços (935, 937). `alone` separa quem não tinha problema de quem tinha, mas não possuía laços na rede desta turma. Não se sabe se recebeu ajuda de fora.

Regras · `C05.waves` · `C05.alone`

<a name="c06"></a>

## [C06](../../CATALOGUE.md#c06) · Número e posição

김안나 · 함자영 (2019), 73–79

O número de estudantes que se deslocaram, o de países conectados e a posição dos países vizinhos são quantidades distintas. A versão 07 não acrescenta regras. A função existente [`destinations`](../claims/networks/README.pt-BR.md#c06) distingue a direção, os fluxos de menos de cinco pessoas e os países sem dados. O artigo exclui da análise de chegadas quatro países que só têm dados de saídas. Esta regra só aceita uma matriz sem lacunas, por isso esses dados não podem ser inseridos como estão. As novas verificações abrangem casos em que o número de estudantes e o de conexões ordenam os países de forma oposta e casos que diferem apenas nos vizinhos dos vizinhos.

<a name="c07"></a>

## [C07](../../CATALOGUE.md#c07) · Onde muitos moram e onde muitos se mudam

변미리 · 민보경 · 박민진 (2019), 93, 97–115

Os distritos com muitos domicílios unipessoais podem não ser os de mais mudanças. `position` ordena os distritos separadamente pelo número de domicílios, pelas chegadas e pelas saídas de um ano. `moves` examina o saldo por idade. As chegadas de jovens e as saídas de idosos podem se compensar no total. Excluem-se as mudanças dentro de um distrito. Os motivos também variam com a idade. Nas mudanças dentro de Seul, a moradia foi citada por 42,7% entre 20 e 39 anos, 61,3% entre 40 e 64 e 74,9% a partir dos 65, e o trabalho, por 31,3%, 19,7% e 4,9% (tabela 6). As mudanças declaradas não mostram todos os arranjos reais de moradia.

Regras · `C07.moves` · `C07.position`

<a name="c09"></a>

## [C09](../../CATALOGUE.md#c09) · Características do lugar e dos moradores

C09 · C21, 1190 · C22, 1496

As diferenças de saúde entre lugares podem vir de diferenças entre as pessoas que moram neles. `composition` examina o que resta ao comparar pessoas com características pessoais iguais. A diferença restante é candidata a efeito contextual. Também pode vir de características pessoais não medidas. `pathway` usa as correlações da p. 1496 de [C22](../../CATALOGUE.md#c22), citado neste capítulo, para calcular um caminho entre desigualdade, desconfiança e mortalidade. São relações entre estados e não podem ser aplicadas a indivíduos. Não foi possível consultar o texto do próprio capítulo, e o julgamento sobre esse caminho fica em suspenso.

Regras · `C09.composition` · `C09.pathway`

<a name="c23"></a>

## [C23](../../CATALOGUE.md#c23) · Laços densos e controle

Sampson (2012), ch. 7, 150–161, 174–178

Vizinhos podem estar densamente conectados sem esperar que os outros ajam. `control` compara cada fator mantendo o outro igual. A eficácia varia conforme a tarefa. Os eventos são contados onde ocorrem, e não onde moram os residentes envolvidos. `feedback` é um modelo linear em que a desvantagem chega à violência por meio da eficácia e a violência, por sua vez, reduz a eficácia. A equação é nossa, e os coeficientes são dados de entrada, e não estimativas do livro. No livro, os homicídios anteriores (coeficiente padronizado −0,12) e a desvantagem concentrada (−0,36) tiveram relação negativa com a eficácia posterior (174–178).

Regras · `C23.control` · `C23.tasks` · `C23.places` · `C23.feedback`

<a name="c10"></a>

## [C10](../../CATALOGUE.md#c10) · Ler vínculo e ponte separadamente

Kim, Subramanian & Kawachi (2006), Table 5

Com os dois índices em um mesmo modelo, o coeficiente do capital de vínculo é −0,151 (intervalo de 95% de −0,220 a −0,082) e o do capital de ponte, −0,053 (de −0,129 a 0,023). O intervalo do segundo inclui o valor que indica ausência de diferença, que é 0 no logaritmo das chances e 1 na razão de chances. A associação do capital de vínculo com a saúde varia conforme a raça. No modelo 6, o coeficiente das pessoas brancas é −0,196 e o da interação para as pessoas negras, +0,296 (0,107). `race` apresenta a interação publicada e a soma dos dois coeficientes. `levels` separa o capital de vínculo da comunidade do próprio.

Regras · `C10.association` · `C10.race` · `C10.levels`

<a name="c12"></a>

## [C12](../../CATALOGUE.md#c12) · Parar juntos ou parar depois

Christakis & Fowler (2008), 2249–2258, Table S8

`clustering` mantém fixos a rede e o número de fumantes e toma como referência todas as realocações destes. A seleção de pessoas parecidas, um ambiente compartilhado e a influência podem produzir o mesmo agrupamento. `explanations` é um modelo sintético mínimo em que as três se separam sob intervenções diferentes. `direction` separa quem citou quem e quando cada um parou de fumar. Os autores consideram que a diferença conforme a direção sugere influência. Na tabela S8 do suplemento, o coeficiente (erro-padrão) do tabagismo atual da outra pessoa é 0,51 (0,19) para o amigo citado pelo sujeito, 0,66 (0,33) para amigos mútuos, 0,21 (0,27) para quem citou o sujeito sem ser citado e 1,19 (0,12) para o cônjuge. `collective` e `position` medem se grupos inteiros pararam de fumar e se os fumantes estão na periferia da rede.

Regras · `C12.clustering` · `C12.direction` · `C12.collective` · `C12.position` · `C12.explanations`

<a name="c16"></a>

## [C16](../../CATALOGUE.md#c16) · Menos contato e menos solidão

Juyeon Kim & Jungtaek Lee (2024), 476–483, Table 4

A solidão pode diminuir ao mesmo tempo que o contato. `apart` verifica as duas mudanças nas mesmas pessoas. Se a pontuação de depressão contém o item de solidão, a correlação aumenta por construção, por isso `items` também a calcula sem esse item. `periods` transcreve a tabela 4. Antes e durante a pandemia, o coeficiente da solidão sobre os sintomas depressivos foi 0,409 e 0,705 entre 45 e 64 anos, 0,633 e 0,607 entre 65 e 74, e 0,865 e 0,777 a partir dos 75. Os autores escrevem que a relação aumentou no grupo mais jovem e ficou semelhante ou diminuiu nos demais (481). Se cada pessoa foi observada uma única vez, `fixed` não calcula a inclinação intraindividual.

Regras · `C16.items` · `C16.apart` · `C16.fixed` · `C16.periods`

<a name="c15"></a>

## [C15](../../CATALOGUE.md#c15) · Um papel novo ou mais pessoas

김주연 (2017), 4–17

Três filhos com quem se mantém contato continuam sendo um só papel. `network` conta separadamente o tamanho e a diversidade. A explicação centrada na estimulação intelectual prevê que a pontuação cognitiva suba quando se acrescenta um papel. A centrada no alívio do estresse prevê uma relação negativa ou nula. `added` separa quem ganhou um papel de quem ganhou apenas mais pessoas nos mesmos papéis. No modelo 7 da tabela 2, o número de papéis com a maior pontuação passa de 3,35 no início para 5,76 após seis anos. São previsões a partir dos coeficientes publicados, e não um número recomendado a cada pessoa.

Regras · `C15.network` · `C15.added` · `C15.trajectory`

<a name="c11"></a>

## [C11](../../CATALOGUE.md#c11) · Como a diferença aparece onde há mais confiança

김형용 (2010), 61, 71–73, 79–85

A confiança de um lugar é a média das respostas de quem respondeu ali. `pooled` apresenta também a média sem a própria pessoa. `composition` examina se restam diferenças entre lugares depois de igualada a composição individual. O coeficiente de educação × confiança da tabela 5 é −0,272. O autor escreve que a educação influi menos onde a confiança é alta (83) e mostra isso com probabilidades na figura 1. `gap` expressa os mesmos coeficientes no logaritmo das chances e na probabilidade.

Regras · `C11.composition` · `C11.gap` · `C11.pooled`

## Verificações

O primeiro comando compara 381 resultados escritos à mão com Python e com JavaScript, confirma os vínculos dos 120 argumentos e executa as verificações de cada obra. O segundo introduz, um a um, 72 erros de leitura plausíveis. Não são necessários pacotes externos.

```sh
python -B references/social-capital/studies/arguments/check.py
python -B references/social-capital/studies/arguments/test_mutations.py
```

- [properties.py](properties.py) pergunta sobre cada obra, com entradas variadas, o que deve mudar e o que deve permanecer igual. Procura detectar um erro compartilhado pelas duas linguagens e pelos resultados esperados. Também abrange as regras anteriores.
- [constants.tsv](constants.tsv) reúne os números impressos nas obras e os compara com os valores usados em várias pastas. A coluna `read` indica se foram lidos no texto pelo implementador ou pelo revisor. Só as linhas marcadas `both` foram lidas duas vezes separadamente. As que apenas o revisor leu ficam como registro e não são usadas nas regras.
- [test_mutations.py](test_mutations.py) só considera detectado um erro introduzido quando uma verificação da mesma obra o contradiz.

Essas verificações não detectam uma nota cujo sentido tenha sido invertido. O mesmo implementador escreveu as regras, os casos e as verificações, de modo que um mesmo erro de leitura pode persistir nos três. A revisão independente da versão 07 encontrou erros desse tipo, e eles foram corrigidos.

[classics.py](classics.py) · [ties.py](ties.py) · [fields.py](fields.py) · [health.py](health.py) · [classics.mjs](classics.mjs) · [ties.mjs](ties.mjs) · [fields.mjs](fields.mjs) · [health.mjs](health.mjs)

## Implementação e revisão

| Versão | Função | Ferramenta · modelo · nível de raciocínio |
|---|---|---|
| 06 | Implementação | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Revisão | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Regras, casos, verificações, notas, tradução e verificação interna | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Três revisões independentes | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Mudanças após a revisão | Anthropic Claude Code · `claude-opus-5-6` · `high` |

O mesmo Claude revisou a versão anterior e implementou esta. O Codex revisou a versão 07 três vezes. A primeira revisão abrangeu os 120 itens e as demais, questões específicas.

Após a terceira revisão, o Opus fez correções e acrescentou a implementação de R08 em Rattle. Na versão publicada `03535d7`, a sessão principal do Codex e uma sessão de apoio verificaram alguns cálculos, parte da documentação e o código de R08 compatível com Rust. Não recompilaram o Rattle nem refizeram a conferência integral das fontes. [Contribuições por versão](../../../../RESEARCH.md#pt-br-07)
