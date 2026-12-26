# Argumentos de 28 obras en reglas y casos

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Argumentos y contraejemplos ejecutables](../claims/README.es.md) · [TSV](items.tsv)

Esta carpeta vincula con reglas y casos 120 argumentos seleccionados de 28 obras principales. Distingue definiciones, supuestos, resultados empíricos, interpretaciones y nuestras propias decisiones operativas. Junto a un caso que muestra el argumento del autor figura otro en que una observación parecida surge por una razón distinta. Salvo indicación contraria, los datos de entrada son sintéticos. Cuando el autor no ofrece una ecuación, la fórmula es un supuesto añadido por este proyecto.

## Estado de los 120 argumentos

| Estado | Número | Significado |
|---|---:|---|
| `new` | 84 | Se escribió una regla para la versión 07. |
| `kept` | 33 | La regla existente representa bien el argumento y se mantiene. Se añadieron comprobaciones. |
| `explained` | 1 | No es objeto de cálculo y solo se trata en las notas. Las personas observadas en R07 no representan a todas las familias pobres. |
| `held` | 2 | El juicio queda en suspenso porque no se pudo consultar el texto. Son el capítulo 6 de F12 y la ruta de C09. |

[items.tsv](items.tsv) recoge las páginas, la regla y los casos de cada argumento. En 23 obras se consultó completa la edición indicada. F20 se consultó en una reimpresión, F17 en una copia web del capítulo 1, F12 en el capítulo 1 y C12 en el manuscrito de los autores. De C09 solo se consultaron la referencia bibliográfica y las obras citadas.

Para seguir una entrada, sirve de ejemplo F17 c. Se lee la distinción en las [notas](#f17) y se buscan en `items.tsv` la regla `F17.reciprocity` y los nombres de los casos. Los casos y resultados esperados están en [classics.json](classics.json), y la regla, en [classics.py](classics.py) y [classics.mjs](classics.mjs). Lo que se esperaba al ayudar y quién ayudó más tarde se registran por separado. Si no se registró la expectativa, el resultado es `unknown` aunque la ayuda se haya devuelto.

<a name="f06"></a>

## [F06](../../CATALOGUE.md#f06) · Sancionar a solas o en conjunto

Coleman (1988), S102, S105–S107, S110, S116–S118

Las personas perjudicadas por una acción pueden unir fuerzas para sancionarla si están conectadas. Si una de ellas puede hacerlo sola, el cierre no es necesario. Las obligaciones valen según lo fiable que sea la otra persona, y el capital humano de los padres llega al hijo a través de su relación. La suma de fuerzas, el reparto de tareas, el producto y el mínimo son fórmulas nuestras. El autor estimó un modelo aditivo y en la nota 4 lo distingue de una interacción. El cálculo solo se refiere a la posibilidad de una sanción.

Reglas · `F06.sanction` · `F06.credit` · `F06.family` · `F06.invest`

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · Qué se rompe si solo quedan vínculos fuertes

Granovetter (1973), 1361–1366, 1373–1376

Sin tríadas prohibidas, un vínculo fuerte contiguo a otro vínculo fuerte no puede ser un puente local. El autor supone que todo vínculo es fuerte o no existe, y entonces la red se divide en camarillas (1373–1375). Esto presupone que también es fuerte el tercer vínculo que cierra cada tríada. Si es débil, conservar solo los vínculos fuertes no deja necesariamente camarillas. `structure` cuenta dónde falla la condición y las excepciones que resultan, y repite el recuento solo con los vínculos fuertes. `transmission` supone que todos los vínculos transmiten noticias con la misma probabilidad y compara la pérdida al eliminar uno. En un caso la pérdida es mayor con los vínculos débiles. En otro el puente es un vínculo fuerte y el resultado se invierte. En este modelo la posición determina la pérdida.

Reglas · `F02.structure` · `F02.transmission`

Demostraciones · [Bridge](../ports/granovetter/src/Bridge.antt) · [Clique](../ports/granovetter/src/Clique.antt)

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Los pares o lo que indican

Burt (1997), 341–347, 355–356

El autor atribuye el menor valor de la intermediación cuando hay muchos pares a la competencia y la legitimidad. El número de pares es un indicador de ambas. `contingency` examina si queda alguna diferencia según el número de pares entre puestos con igual competencia y legitimidad. Se incluyen un caso en que desaparece y otro en que se mantiene. El autor mide el valor de la intermediación como la correlación entre restricción y éxito dentro de una categoría de puestos, con las diferencias de capital humano constantes (355). Se espera una correlación negativa, y su magnitud es el valor. No es la ganancia de una persona. `brokerage` cuenta por separado las oportunidades y las conexiones realizadas.

Reglas · `F08.contingency` · `F08.category` · `F08.brokerage`

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Reconocimiento, mantenimiento y rendimientos crecientes

Bourdieu (1986, repr.), 21–24

El capital de una red solo puede movilizarse a través de personas que se reconocen mutuamente y mantienen el intercambio. `network` excluye los contactos con reconocimiento unilateral o cuyo intercambio cesó hace tiempo. Un dato de entrada fija qué plazo se considera mantenimiento. El autor sostiene que el trabajo de sociabilidad rinde más a quienes ya tienen más. En `accumulate`, si el rendimiento es proporcional al capital, el mismo trabajo rinde más a quien tiene más. Que la brecha aumente depende también de la parte del capital que perdura. Ambas ecuaciones son nuestras. El autor no ofrece una fórmula para sumar el capital. No se trata el capital que un grupo delega en su representante (23–24).

Reglas · `F20.network` · `F20.accumulate`

<a name="f10"></a>

## [F10](../../CATALOGUE.md#f10) · Fuentes, consecuencias y argumento circular

Portes (1998), 5–9, 15–21

La capacidad de obtener recursos, las personas que los dan y los propios recursos son cosas distintas. `loan` interpreta un préstamo sin prestamista posible como una omisión en la lista. Si se declaró que la lista estaba completa, el registro es contradictorio y se rechaza. `motives` compara cuatro fuentes con el registro y conserva todas las posibles cuando falta información. Si hay a la vez un calendario de devolución y una garantía de la comunidad, prevalece la garantía. Ese orden es una decisión nuestra y no figura en el texto. En `hiring`, el cierre que ayuda a los miembros excluye a los demás. `claim` descarta las definiciones del capital por su resultado. Cumplir sus cuatro condiciones no demuestra un efecto causal.

Reglas · `F10.loan` · `F10.motives` · `F10.hiring` · `F10.claim`

<a name="f11"></a>

## [F11](../../CATALOGUE.md#f11) · Tres proposiciones y rutas con signo

Lin (1999), 470–473, 481–482

Conocer a alguien de estatus alto no equivale a recurrir a esa persona para buscar empleo. `propositions` examina por separado tres proposiciones, sobre los recursos sociales, la posición de origen y la fuerza de los vínculos. También separa el uso de una vía informal del estatus del contacto. `routes` multiplica los signos a lo largo de las flechas de la figura 1. La figura no indica magnitudes, por lo que no se calcula un efecto total.

Reglas · `F11.access` · `F11.routes` · `F11.propositions`

<a name="f12"></a>

## [F12](../../CATALOGUE.md#f12) · Inversión y movilización

Lin (2001), 3

El capítulo 1 concibe el capital social como un recurso invertido y movilizado con la expectativa de un rendimiento (p. 3). `process` solo cuenta como capital los casos en que ha habido inversión y movilización. Que el rendimiento no exista o no se haya observado no cambia el resultado. No fue posible consultar el texto del capítulo 6 ni la tabla 6.1. La comparación empírica entre capital accesible y movilizado queda en suspenso.

Reglas · `F12.process`

<a name="f17"></a>

## [F17](../../CATALOGUE.md#f17) · Quién se beneficia y quién devuelve la ayuda

Putnam (2000), ch. 1

Las conexiones de una persona también pueden afectar a vecinos con pocas conexiones. Las partes privada y compartida de `spillover` son ponderaciones nuestras, y la compartida puede ser negativa. Las dos formas de reciprocidad que distingue el autor residen en lo que se espera al ayudar. Esperar que devuelva la ayuda quien la recibió es reciprocidad específica. Confiar en que alguien ayudará algún día es reciprocidad generalizada. `reciprocity` registra esa expectativa por separado de quién ayudó realmente más tarde. En `membership`, el número de miembros crece y después cae cuando se incorporan menos miembros nuevos, aunque la tasa de abandono sea constante. La curva no permite identificar la causa de un descenso real. La fuente es una copia web del capítulo 1 sin paginación.

Reglas · `F17.spillover` · `F17.reciprocity` · `F17.membership`

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Con quién habría sido posible relacionarse

McPherson, Smith-Lovin & Cook (2001), 419, 429–438

Que haya más vínculos entre personas semejantes de lo esperado no prueba una preferencia. `baselines` evalúa los mismos vínculos frente a toda la población y dentro de una unidad. En este ejemplo, el exceso debido a la separación en unidades desaparece al usar la referencia interna. En `turnover`, las diferencias al formarse los vínculos y al terminar producen el mismo corte transversal. `consolidation` examina si la semejanza en un atributo procede de otro.

Reglas · `R08.baselines` · `R08.turnover` · `R08.consolidation`

Demostraciones · [Homophily](../ports/granovetter/src/Homophily.antt)

<a name="r13"></a>

## [R13](../../CATALOGUE.md#r13) · Primero la visión del mundo o primero las amistades

Vaisey & Lizardo (2010), 1602–1610, Tables 1–2

Los autores examinan ambas direcciones. La tabla 1 es un modelo de Poisson de las amistades posteriores según la visión del mundo previa, y la tabla 2, un logit multinomial de la visión del mundo posterior según las amistades previas. En la tabla 2, ninguna de las tres conductas de las amistades predijo de forma significativa la visión del mundo posterior. Cuanto más densos eran los vínculos entre los adultos del entorno, menos respuestas individualistas hubo (1609). `second` transcribe los coeficientes de la tabla 2 y `published` expresa los de la tabla 1 respecto de otra respuesta de referencia. `forward` y `reverse` son comparaciones ficticias entre personas con el mismo punto de partida y no los modelos del artículo. Si no se publicó el error estándar de la diferencia, no se decide sobre su significación.

Reglas · `R13.forward` · `R13.reverse` · `R13.published` · `R13.second`

<a name="r07"></a>

## [R07](../../CATALOGUE.md#r07) · No pedir ayuda y recibir una negativa

Desmond (2012), 1306–1318, 1327–1329

Cuando la familia no ayudó, se registra por separado si no existía tal pariente, si no se pidió ayuda o si fue denegada. Contar como negativa lo que no se pidió oculta por qué no se pidió. `disposable` registra por separado la novedad, la intimidad, el tiempo compartido, el intercambio y la confianza. Una relación íntima sin confianza sigue siendo visible. Cada dato es el juicio de alguien que ha leído el registro de campo, y el cálculo no puede sustituirlo. El autor presenta el caso como un caso crítico y no como una muestra representativa (1327).

Reglas · `R07.kin` · `R07.disposable`

<a name="r22"></a>

## [R22](../../CATALOGUE.md#r22) · No significativo y no evaluado

Selden & Goodie (2017 proof), 1–2, 7–8, 16–17, Table 2

Los resultados sobre personalidad y redes se mantienen separados por rasgo, medida y estudio. Un mismo estudio puede presentar en una casilla un resultado positivo y otro no significativo (tabla 2, estudio 4). `synthesis` distingue positivo, negativo, no significativo y no evaluado, y no suma los estudios como si fueran votos. La respuesta «no evaluado» solo tiene sentido cuando se introduce la tabla completa. `formation` separa las nominaciones nuevas de las que se mantienen. No cabe suponer que quienes forman más vínculos los conserven durante más tiempo.

Reglas · `R22.synthesis` · `R22.formation`

<a name="r03"></a>

## [R03](../../CATALOGUE.md#r03) · Oportunidad, preferencia y capacidad

Brashears, Brashears & Harder (2020), 356–359, 367–371, Table 2

A quién se puede conocer, a quién se prefiere y cuántas relaciones se pueden manejar se comparan en un mismo diseño. Cada resultado tiene predictores significativos distintos, y `related` transcribe los signos de la tabla 2. El coeficiente de la apertura sobre la densidad, −0,05 (0,007), aparece sin asterisco y se señala aparte. No saber cómo se relacionan los contactos entre sí es un dato ausente y no significa que no haya vínculo. Una diferencia previa al tratamiento no puede ser su efecto. `available` toma como referencia la diversidad esperada por el tamaño de los grupos. Con la misma diversidad observada, la diferencia respecto de esa referencia varía entre la mayoría y la minoría.

Reglas · `R03.together` · `R03.related` · `R03.density` · `R03.order` · `R03.available`

<a name="r05"></a>

## [R05](../../CATALOGUE.md#r05) · Vínculos fuertes o padres e hijos

Wellman & Wortley (1990), 559–567, 573, 580

Los casos ficticios se construyeron de modo que coincidan los vínculos fuertes y la relación entre padres e hijos adultos. `explain` compara relaciones iguales en los demás factores y separa la fuerza, la relación paternofilial y el hecho de ser mujer. Los dos primeros son atributos de la relación y el tercero lo es del miembro de la red. `supply` multiplica la proporción que ayuda por el número de vínculos. El tipo con mayor probabilidad de ayudar puede no ser el que aporta más ayuda. Los datos sintéticos no reproducen las proporciones del artículo.

Reglas · `R05.explain` · `R05.supply`

<a name="f15"></a>

## [F15](../../CATALOGUE.md#f15) · Estar en medio y poner en contacto

Katherine Stovel & Lynette Shaw (2012), 141, 144–146, 149–154

Ocupar una posición entre dos personas no basta para que haya intermediación. `act` distingue al intermediario que transmite algo del catalizador que presenta a las partes y cierra la brecha. Si ambas se conectaron sin constancia de una presentación, no se habla de catalizador. Los autores escriben que los grupos cohesionados recelan de los de fuera (144) y que una ganancia visible despierta sospechas (146). `trust` pone ambas cosas en una misma tabla. La combinación es nuestra y los autores no la formulan como una sola predicción. `depend` mide cómo se debilita la dependencia cuando hay un rodeo. `sides` cuenta, para cada par de grupos, los intercambios a través de un intermediario y los vínculos directos sin él. Dos grupos unidos por el intercambio pueden seguir sin vínculos directos.

Reglas · `F15.act` · `F15.depend` · `F15.trust` · `F15.sides`

<a name="c01"></a>

## [C01](../../CATALOGUE.md#c01) · ¿Hay empresas más allá del máximo?

노혜령 · 황용석 (2018), 258–268, 272–278, 287–288

Las empresas de inversión y distribución se conectan a través de los profesionales de cine que comparten. `project` construye la red con las películas de tres años, obtiene la centralidad de vector propio y la empareja con los espectadores del año siguiente. `stages` transcribe el modelo 3 de las tablas 6 y 7. Los coeficientes (errores estándar) de la centralidad y de su cuadrado son 2,58 (1,96) y −1,64 (1,11) en el primer período, y 2,15 (1,22) y −2,54 (1,38) en el segundo. Los dos del segundo período están en el nivel p < 0,10. Los autores interpretan que ocupar el centro es ventajoso al inicio del mercado y que más tarde una centralidad excesiva se vuelve una carga. La curva estimada para el segundo período alcanza su máximo cuando la centralidad es de 0,423. Dos empresas registraron una centralidad superior a 0,423, con 12 observaciones de empresa y año en total. La centralidad más alta es 0,861 en todo el período y 0,750 en 2011–2016.

Reglas · `C01.project` · `C01.curve` · `C01.stages`

<a name="c02"></a>

## [C02](../../CATALOGUE.md#c02) · De quién procede el estatus

Rossman, Esparza & Bonacich (2010), 34–39, 43–47

Se considera que quienes figuran después en los créditos muestran deferencia hacia quienes figuran antes. `status` refleja también el estatus de quienes muestran deferencia, por lo que un mismo número puede dar puntuaciones distintas. `record` solo cuenta a los miembros del equipo nominados antes de ese año en el mismo oficio. `mediated` examina si la diferencia por experiencia pasa por el estatus. `within` examina si un mismo actor recibe más nominaciones con un equipo reconocido. En un modelo aditivo en el logaritmo de los momios, un aumento conjunto de la probabilidad mayor que la suma de los aumentos separados no indica una interacción. La interpretación de que la rivalidad compensa la ventaja del equipo se basa en un apéndice en línea que no se pudo consultar, por lo que no se calcula.

Reglas · `C02.status` · `C02.record` · `C02.mediated` · `C02.within` · `C02.chances`

<a name="c04"></a>

## [C04](../../CATALOGUE.md#c04) · Quién dice que soy cercano

이연주 · 최승원 (2021), 33–42

Ser nombrado como cercano y nombrar a otros son direcciones opuestas. `directions` cuenta ambas sumas por separado. Si algún estudiante no respondió, las sumas recibidas son solo límites inferiores. En el artículo, solo ser nombrado como cercano se relacionó de forma significativa con interrumpir los estudios (tabla 2, coeficiente −0,103, p 0,025). No fueron significativos nombrar a otros como cercanos (p 0,075), ser nombrado para pedir consejo (0,052) o nombrar a otros para ello (0,141), la cercanía (0,400) y la disposición a consultar (0,777) que declara la propia persona, ni la frecuencia de conversaciones (0,526) y encuentros (0,966). `foretell` transcribe estos resultados de las tablas 2–4.

Reglas · `C04.directions` · `C04.foretell`

<a name="c05"></a>

## [C05](../../CATALOGUE.md#c05) · Un centro distinto para cada problema

김정은 · 이한주 (2021), 923–938

`waves` construye una red dirigida para cada tipo de problema y cada ronda. La flecha va de quien recibió ayuda a quien la prestó. En las tres rondas hubo 46, 56 y 52 vínculos por problemas de estudio, 34, 25 y 24 por problemas de amistad, y 48, 19 y 29 por problemas de pareja (tabla 1). Preguntar y que nadie nombre a nadie no es lo mismo que no preguntar. El centro puede cambiar en un solo problema. Los autores volvieron a examinar en entrevistas a los estudiantes sin vínculos (935, 937). `alone` separa a quienes no tenían ningún problema de quienes lo tenían pero carecían de vínculos en la red de esta clase. No se sabe si recibieron ayuda de fuera.

Reglas · `C05.waves` · `C05.alone`

<a name="c06"></a>

## [C06](../../CATALOGUE.md#c06) · Número y posición

김안나 · 함자영 (2019), 73–79

El número de estudiantes desplazados, el de países conectados y la posición de los países vecinos son magnitudes distintas. La versión 07 no añade reglas. La función existente [`destinations`](../claims/networks/README.es.md#c06) distingue la dirección, los flujos de menos de cinco personas y los países sin datos. El artículo excluye del análisis de llegadas a cuatro países que solo tienen datos de salidas. Esta regla solo admite una matriz sin huecos, por lo que esos datos no pueden introducirse tal cual. Las nuevas comprobaciones abarcan casos en que el número de estudiantes y el de conexiones ordenan los países de forma opuesta y casos que solo difieren en los vecinos de los vecinos.

<a name="c07"></a>

## [C07](../../CATALOGUE.md#c07) · Dónde viven muchos y dónde se mudan muchos

변미리 · 민보경 · 박민진 (2019), 93, 97–115

Los distritos con muchos hogares unipersonales pueden no ser los de más mudanzas. `position` ordena los distritos por separado según los hogares, las llegadas y las salidas de un año. `moves` examina el saldo por edad. Las llegadas de jóvenes y las salidas de mayores pueden compensarse en el total. Se excluyen las mudanzas dentro de un distrito. Los motivos también varían con la edad. En las mudanzas dentro de Seúl, alegó la vivienda el 42,7% entre los 20 y los 39 años, el 61,3% entre los 40 y los 64 y el 74,9% a partir de los 65, y el trabajo, el 31,3%, el 19,7% y el 4,9% (tabla 6). Las mudanzas declaradas no reflejan todas las formas reales de convivencia.

Reglas · `C07.moves` · `C07.position`

<a name="c09"></a>

## [C09](../../CATALOGUE.md#c09) · Rasgos del lugar y rasgos de sus residentes

C09 · C21, 1190 · C22, 1496

Las diferencias de salud entre lugares pueden deberse a diferencias entre las personas que viven en ellos. `composition` examina lo que queda al comparar a personas con rasgos personales iguales. La diferencia restante es candidata a efecto contextual. También puede deberse a rasgos personales no medidos. `pathway` utiliza las correlaciones de la p. 1496 de [C22](../../CATALOGUE.md#c22), citado en este capítulo, para calcular una ruta entre desigualdad, desconfianza y mortalidad. Son relaciones entre estados y no pueden aplicarse a individuos. No fue posible consultar el texto del propio capítulo, y el juicio sobre esta ruta queda en suspenso.

Reglas · `C09.composition` · `C09.pathway`

<a name="c23"></a>

## [C23](../../CATALOGUE.md#c23) · Vínculos densos y control

Sampson (2012), ch. 7, 150–161, 174–178

Los vecinos pueden estar muy conectados sin esperar que los demás actúen. `control` compara cada factor manteniendo igual el otro. La eficacia varía según la tarea. Los hechos se cuentan donde ocurren y no donde viven los residentes implicados. `feedback` es un modelo lineal en el que la desventaja llega a la violencia a través de la eficacia y la violencia reduce a su vez la eficacia. La ecuación es nuestra, y los coeficientes son datos de entrada y no estimaciones del libro. En el libro, los homicidios previos (coeficiente estandarizado −0,12) y la desventaja concentrada (−0,36) se relacionaron negativamente con la eficacia posterior (174–178).

Reglas · `C23.control` · `C23.tasks` · `C23.places` · `C23.feedback`

<a name="c10"></a>

## [C10](../../CATALOGUE.md#c10) · Leer por separado el vínculo y el puente

Kim, Subramanian & Kawachi (2006), Table 5

Con ambos índices en un mismo modelo, el coeficiente del capital de vínculo es −0,151 (intervalo del 95% de −0,220 a −0,082) y el del capital puente, −0,053 (de −0,129 a 0,023). El intervalo del segundo incluye el valor que indica ausencia de diferencia, que es 0 en el logaritmo de los momios y 1 en la razón de momios. La asociación del capital de vínculo con la salud varía según la raza. En el modelo 6, el coeficiente de las personas blancas es −0,196 y el de la interacción para las personas negras, +0,296 (0,107). `race` ofrece la interacción publicada y la suma de los dos coeficientes. `levels` separa el capital de vínculo de la comunidad del propio.

Reglas · `C10.association` · `C10.race` · `C10.levels`

<a name="c12"></a>

## [C12](../../CATALOGUE.md#c12) · Dejarlo juntos o dejarlo después

Christakis & Fowler (2008), 2249–2258, Table S8

`clustering` mantiene fijos la red y el número de fumadores y toma como referencia todas las reubicaciones de estos. La selección de personas parecidas, un entorno compartido y la influencia pueden producir la misma agrupación. `explanations` es un modelo sintético mínimo en el que las tres se separan ante intervenciones distintas. `direction` separa quién nombró a quién y cuándo dejó de fumar cada cual. Los autores consideran que la diferencia según la dirección sugiere influencia. En la tabla S8 del suplemento, el coeficiente (error estándar) del tabaquismo actual de la otra persona es 0,51 (0,19) para la amistad nombrada por el sujeto, 0,66 (0,33) para la amistad mutua, 0,21 (0,27) para quien nombró al sujeto sin ser nombrado y 1,19 (0,12) para el cónyuge. `collective` y `position` miden si grupos enteros dejaron de fumar y si los fumadores están en la periferia de la red.

Reglas · `C12.clustering` · `C12.direction` · `C12.collective` · `C12.position` · `C12.explanations`

<a name="c16"></a>

## [C16](../../CATALOGUE.md#c16) · Menos contacto y menos soledad

Juyeon Kim & Jungtaek Lee (2024), 476–483, Table 4

La soledad puede disminuir al mismo tiempo que el contacto. `apart` comprueba ambos cambios en las mismas personas. Si la puntuación de depresión contiene el ítem de soledad, la correlación aumenta por construcción, por lo que `items` la calcula también sin ese ítem. `periods` transcribe la tabla 4. Antes y durante la pandemia, el coeficiente de la soledad sobre los síntomas depresivos fue 0,409 y 0,705 entre los 45 y los 64 años, 0,633 y 0,607 entre los 65 y los 74, y 0,865 y 0,777 a partir de los 75. Los autores escriben que la relación aumentó en el grupo más joven y se mantuvo similar o disminuyó en los demás (481). Si cada persona se observó una sola vez, `fixed` no calcula la pendiente intraindividual.

Reglas · `C16.items` · `C16.apart` · `C16.fixed` · `C16.periods`

<a name="c15"></a>

## [C15](../../CATALOGUE.md#c15) · Un rol nuevo o más personas

김주연 (2017), 4–17

Tres hijos con los que se mantiene contacto siguen siendo un solo rol. `network` cuenta por separado el tamaño y la diversidad. La explicación centrada en la estimulación intelectual prevé que la puntuación cognitiva suba al añadirse un rol. La centrada en el alivio del estrés prevé una relación negativa o nula. `added` separa a quienes ganaron un rol de quienes solo ganaron más personas en los mismos roles. En el modelo 7 de la tabla 2, el número de roles con la puntuación más alta pasa de 3,35 al inicio a 5,76 a los seis años. Son predicciones a partir de los coeficientes publicados y no un número recomendado para cada persona.

Reglas · `C15.network` · `C15.added` · `C15.trajectory`

<a name="c11"></a>

## [C11](../../CATALOGUE.md#c11) · Cómo se ve la brecha donde hay más confianza

김형용 (2010), 61, 71–73, 79–85

La confianza de un lugar es la media de las respuestas de quienes contestaron allí. `pooled` ofrece también la media sin la propia persona. `composition` examina si persisten diferencias entre lugares una vez igualada la composición individual. El coeficiente de educación × confianza de la tabla 5 es −0,272. El autor escribe que la educación influye menos donde la confianza es alta (83) y lo muestra con probabilidades en la figura 1. `gap` expresa los mismos coeficientes en el logaritmo de los momios y en la probabilidad.

Reglas · `C11.composition` · `C11.gap` · `C11.pooled`

## Comprobaciones

La primera orden compara 381 resultados escritos a mano con Python y con JavaScript, confirma los enlaces de los 120 argumentos y ejecuta las comprobaciones de cada obra. La segunda introduce, uno por uno, 72 errores de lectura verosímiles. No se necesitan paquetes externos.

```sh
python -B references/social-capital/studies/arguments/check.py
python -B references/social-capital/studies/arguments/test_mutations.py
```

- [properties.py](properties.py) pregunta sobre cada obra, con entradas variadas, qué debe cambiar y qué debe permanecer igual. Busca detectar un error compartido por los dos lenguajes y los resultados previstos. También abarca las reglas anteriores.
- [constants.tsv](constants.tsv) reúne las cifras impresas en las obras y las compara con los valores usados en varias carpetas. La columna `read` indica si las leyó en el texto el implementador o el revisor. Solo las filas marcadas `both` se leyeron dos veces por separado. Las que leyó únicamente el revisor se conservan como registro y no se usan en las reglas.
- [test_mutations.py](test_mutations.py) solo da por detectado un error introducido cuando lo contradice una comprobación de esa misma obra.

Estas comprobaciones no detectan una nota cuyo sentido se haya invertido. El mismo implementador escribió las reglas, los casos y las comprobaciones, por lo que un mismo error de lectura puede persistir en los tres. La revisión independiente de la versión 07 encontró errores de este tipo, y se corrigieron.

[classics.py](classics.py) · [ties.py](ties.py) · [fields.py](fields.py) · [health.py](health.py) · [classics.mjs](classics.mjs) · [ties.mjs](ties.mjs) · [fields.mjs](fields.mjs) · [health.mjs](health.mjs)

## Implementación y revisión

| Versión | Función | Herramienta · modelo · nivel de razonamiento |
|---|---|---|
| 06 | Implementación | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Revisión | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Reglas, casos, comprobaciones, notas, traducción y comprobación interna | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Tres revisiones independientes | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Cambios tras la revisión | Anthropic Claude Code · `claude-opus-5-6` · `high` |

El mismo Claude revisó la versión anterior e implementó esta. Codex revisó la versión 07 tres veces. La primera revisión abarcó las 120 entradas y las demás, cuestiones concretas.

Tras la tercera revisión, Opus introdujo correcciones y añadió la implementación de R08 en Rattle. En la versión publicada `03535d7`, la sesión principal de Codex y una sesión de apoyo comprobaron algunos cálculos, parte de la documentación y el código de R08 compatible con Rust. No recompilaron Rattle ni repitieron el cotejo íntegro de las fuentes. [Contribuciones por versión](../../../../RESEARCH.md#es-07)
