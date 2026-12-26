# Fuerza de los vínculos, restricción, recursos y oportunidades de contacto

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Guía bibliográfica](../../README.es.md) · [Lecturas y comprobaciones numéricas](../theory/README.es.md)

¿Hay un alto grado de homofilia si la mitad de las amistades de una persona pertenece a su propio grupo? Con las mismas amistades, el resultado de la comparación puede invertirse al cambiar el conjunto de contactos potenciales. En cada caso distinguimos la proposición publicada de los supuestos que añadimos para efectuar el cálculo. Los datos son ficticios, salvo en la comprobación de cifras y diagramas publicados.

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · Fuerza de los vínculos y puentes locales

Granovetter (1973), pp. 1361–1365. La hipótesis predice que, cuanto más fuerte sea el vínculo entre dos personas, mayor será la proporción de conocidos en común. Dividimos el número de conocidos en común por el número de personas que conoce al menos una de las dos, excluidas ellas mismas. Si el denominador es cero, la proporción queda indefinida. Para desarrollar su argumento, el autor adopta el supuesto más restrictivo de que nunca se da la «tríada prohibida». Esta se forma cuando una persona mantiene vínculos fuertes con otras dos que carecen de vínculo entre sí.

En `bridge(edges, a, b)`, cada fila representa `[persona, persona, intensidad]`. Suponemos que se han observado todos los vínculos no dirigidos en un momento dado. El valor 1 indica un vínculo débil y el 2, uno fuerte. Un par omitido se considera sin vínculo. Los casos de falta de respuesta pendientes de aclaración incumplen este supuesto. Un vínculo es un puente local si, al retirarlo, el camino más corto entre sus extremos supera los 2 pasos. Si no existe un camino alternativo, el vínculo es un puente y la distancia es infinita. Para los pares que originalmente carecían de vínculo, el resultado de la clasificación es `null`.

- Si no hay tríadas prohibidas y en cualquiera de los extremos de un vínculo fuerte hay otro vínculo fuerte, existe un camino que pasa por la tercera persona. El vínculo examinado no puede ser un puente local.
- El vínculo fuerte de una díada aislada es un puente. Un vínculo débil en un triángulo no es un puente local. En un cuadrado sin diagonales, al retirar cualquier lado queda un camino de longitud 3.

Al asignar a cada par de 4 personas un vínculo ausente, débil o fuerte, se obtienen 729 redes y 4.374 pares por examinar. Ninguno de los 468 pares que cumplían las condiciones anteriores contradijo la conclusión. Esta enumeración no permite estimar la asociación empírica entre la fuerza del vínculo y la proporción de conocidos en común.

**Dos proposiciones distintas.** La hipótesis de la p. 1362 prevé un mayor solapamiento de contactos cuanto más fuerte sea el vínculo. Para operacionalizarla calculamos la media del solapamiento entre pares sin vínculo, con vínculo débil y con vínculo fuerte en una red de cinco personas. Intercambiar solo la fuerza de los vínculos 2–3 y 2–4 cambia las medias de (1/3, 2/3, 5/6) a (1/3, 11/15, 2/3). En ambas redes se excluyen las tríadas prohibidas y cada vínculo fuerte es adyacente a otro vínculo fuerte. Ninguno es un puente local. Sin embargo, en la segunda red el solapamiento medio es mayor entre los vínculos débiles. La condición de cierre no determina el orden de las medias. La tendencia empírica exige datos observados.

[`overlap_contrast()`](check.py)

### ¿Hasta dónde puede llegar una noticia al suprimir un vínculo?

Granovetter (pp. 1365–1366, notas 8 y 11) prevé que suprimir un vínculo débil reduce más, en promedio, la probabilidad de transmisión. Advierte que hay escasa evidencia empírica del supuesto de que disponer de más caminos y de menor longitud favorece la transmisión. Deja abierta la ponderación del tiempo, la intensidad emocional, la intimidad y los servicios recíprocos (p. 1361). La fuerza del vínculo se introduce como dato.

`reach_loss(edges, hops)` permite recorrer una arista por paso. Se elimina un solo vínculo de la red original en cada ensayo y se cuentan los pares no ordenados que dejan de estar al alcance mutuo dentro del límite de pasos. Se devuelven las pérdidas en el orden de entrada y las medias por intensidad. Si no hay vínculos de una categoría, su media queda indefinida.

Dos grupos de tres personas tienen vínculos fuertes entre todos los integrantes de cada grupo y dos vínculos débiles entre los grupos. De los 14 pares conectados en dos pasos como máximo, se pierden en promedio 3 al retirar un vínculo débil y 2/3 de un par al retirar uno fuerte. Con tres pasos, los 15 pares siguen conectados tras retirar cualquier vínculo. Si al principio hay un solo vínculo entre los grupos, al suprimirlo se desconectan 9 pares. El alcance potencial depende del tiempo y de las rutas alternativas. No se estima la probabilidad de transmisión ni se cuentan los caminos.

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Restricción de la red y número de personas que desempeñan el mismo trabajo

Burt (1997), p. 341, figura 1, pp. 345–347, 355 y 358–361. El término `p(i,j)` representa la proporción de la inversión relacional de i que se destina a j. En `constraint(edges, ego)`, cada peso positivo se divide por la suma de los pesos de la persona correspondiente. Sumamos las proporciones directas e indirectas antes de elevar el resultado al cuadrado. Agregamos los términos de los contactos directos y devolvemos `null` para una persona aislada.

`C(i) = Σⱼ (p(i,j) + Σ[q ≠ i,j] p(i,q) × p(q,j))²`

Al reconstruir el diagrama incluimos solo a la persona focal y a sus 5 contactos directos. Asignamos el mismo peso a todos los vínculos no dirigidos. Sin vínculos entre los contactos, el índice de restricción es 1/5. Al añadir los vínculos 1–3, 2–3, 3–5 y 4–5 se obtiene 1931/3600. Al multiplicar por 100, las puntuaciones se presentan como 20,0 y 53,6. De las 1.024 configuraciones posibles entre contactos identificables, 60 dan 53,6 tras el redondeo. La puntuación no basta para reconstruir los vínculos.

El autor predice que la correlación negativa entre la restricción y el éxito relativo se atenúa cuando más personas desempeñan el mismo trabajo. El número de pares es un indicador indirecto de competencia y legitimidad. Para cada categoría laboral, `peer_curve(N, a, b)` predice la magnitud de la correlación mediante `a × Nᵇ`. Cuando N pasa de 24 a 276, la curva C desciende de 0,750 a 0,117 según el texto (8,40, −0,76), y de 0,704 a 0,105 según la fórmula impresa en la figura (8,40, −0,78). Las extrapolaciones superiores a 1 se señalan como inadmisibles para una correlación. Estos cálculos no identifican la probabilidad individual de ascenso ni el efecto causal del número de pares.

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Vínculos movilizables y capital de cada contacto

Bourdieu (1986), reedición en inglés, p. 21. Los datos bibliográficos apuntan a la edición de [Ball (2004)](https://doi.org/10.4324/9780203464106). En este cotejo no se verificó la página correspondiente de la primera edición. El volumen de capital social depende tanto del tamaño de la red que se puede movilizar efectivamente como del capital que posee cada contacto. El autor no especifica una fórmula de agregación.

En `capital(contacts)`, cada fila indica `[identificador del contacto, posibilidad de movilizarlo, cantidad de un solo recurso]`. Exigimos una unidad común y rechazamos los casos en que se desconoce la disponibilidad. Dos contactos que poseen 1 y 9 unidades y dos que poseen 5 y 5 suman lo mismo, 10. El máximo individual es 9 en un caso y 5 en el otro. Con 3 contactos que poseen 1 unidad cada uno, el total desciende a 3. La suma y el máximo son dos medidas propuestas para este ejemplo. No se observan las transferencias efectivas ni las tasas de conversión entre formas de capital.

Si se mantienen las cantidades en 1, 9 y 30 y se habilita el acceso a los recursos del tercer contacto, la suma pasa de 10 a 40 con los mismos tres contactos.

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Homofilia de base y homofilia por encima del nivel de referencia

McPherson, Smith-Lovin y Cook (2001), p. 419 y nota 5, pp. 420 y 433. La homofilia de base (*baseline homophily*) se deriva de la composición del conjunto de contactos posibles. En la homofilia que excede ese nivel (*inbreeding homophily*) pueden intervenir la estructura de las organizaciones y las correlaciones entre atributos, además de las preferencias individuales.

`homophily(candidatos del mismo grupo, candidatos de otros grupos, amistades del mismo grupo, amistades de otros grupos)` excluye a la persona focal. Suponemos que cada candidato tiene la misma probabilidad de entablar amistad. A la proporción observada de amistades del mismo grupo le restamos la proporción de candidatos de ese grupo. Con 1 amistad en cada grupo, la composición (2, 6) da una diferencia de +25 puntos porcentuales y la composición (6, 2), de −25. Esta diferencia es la medida elegida para el ejemplo. Sin amistades, la proporción observada y la diferencia quedan indefinidas.

## Reproducción

[cases.json](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs) · [SQLite](homophily.sql) · [check.py](check.py)

Ejecute la orden desde la raíz del repositorio con Python y Node.js. Los identificadores y los recuentos son enteros no negativos. Los pesos son enteros positivos. Se comparan ambas implementaciones con los resultados previstos en 42 casos. Los 5 casos válidos de R08 también se calculan en SQLite. La tolerancia absoluta es `1e-12`.

```sh
python -B references/social-capital/studies/core/check.py
```

La comprobación opcional [networkx_check.py](networkx_check.py) contrastó 2.916 vínculos de F02 y 1.024 redes de F08 con NetworkX 3.6.1. Al calcular la longitud de los caminos se prescindió de la fuerza de los vínculos. La interpretación de las fuentes y la validez de la medición requieren una evaluación adicional aunque los programas coincidan.

- [Implementación, comentarios, traducción y comprobaciones internas de la versión 06](../../../../RESEARCH.md#es-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisión de la versión 06 e implementación de la 07](../../../../RESEARCH.md#es-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisión independiente de la versión 07](../../../../RESEARCH.md#es-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
