# Medición e inferencia en redes sociales

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Esta colección examina en qué condiciones los vínculos observados sirven como indicadores de recursos sociales, oportunidades de intermediación o contactos entre grupos. Se distinguen las afirmaciones de las obras originales de los supuestos añadidos para el cálculo.

[128 obras y 3 avisos de corrección](CATALOGUE.md) · [Archivo RIS para gestores bibliográficos](references.ris) · [Inicio de wom](../../README.es.md)

## [Argumentos y contraejemplos ejecutables](studies/claims/README.es.md)

[Fuerza de los vínculos, restricción, recursos movilizables y homofilia](studies/core/README.es.md) compara las proposiciones centrales de cuatro obras. Si la mitad de las amistades pertenece al mismo grupo, una proporción de referencia del 25% o del 75% entre los contactos posibles arroja una diferencia de +25 o −25 puntos porcentuales.

[Ediciones y alcance de la revisión](studies/review-05.tsv) · [Alcance de la revisión y participación de la IA](studies/claims/README.es.md#coverage)

De las 28 obras principales del catálogo, Claude cotejó 19 con los textos originales u otras ediciones para la versión 05. Quedan 9 sin cotejo textual. También se aplazó el dictamen sobre 4 de los 11 ejemplos adicionales. En la revisión de la versión 06 se consultó el texto u otra edición de 27 obras. La versión 07 vincula [120 argumentos](studies/arguments/README.es.md) con reglas y casos. El alcance de la revisión y los participantes de la versión 07 figuran en el [registro de investigación](../../RESEARCH.md#es).

La concordancia entre implementaciones y la fidelidad de la transcripción se comprueban por separado. Se cotejan 7 campos de 5 obras con dos registros de lectura. En 3 pruebas se introduce el mismo error en ambas implementaciones.

[TSV](studies/calculations/source-values.tsv) · [Python](studies/calculations/check.py) · [JavaScript](studies/core/rules.mjs) · [SQLite](studies/core/homophily.sql)

```sh
python -B references/social-capital/studies/core/check.py
python -B references/social-capital/studies/calculations/test_mutations.py
```

Para comparar tipos de entrada y precisión se implementó R08 también en Rust. La prueba opcional requiere un compilador compatible con la edición 2021 y un enlazador.

[Rust](studies/ports/homophily.rs) · [R08](studies/core/README.es.md#r08) · [JSON](studies/core/cases.json)

```sh
python -B references/social-capital/studies/ports/check.py
```

Dos enunciados de F02 y la comparación de R08 también se demostraron en AnTT. Un vínculo fuerte contiguo a otro vínculo fuerte no puede ser un puente, y si el tercer vínculo también es fuerte, los grupos de vínculos fuertes son camarillas. Una red de cuatro personas muestra que puede no ocurrir si el tercero es débil. Una demostración solo muestra que la conclusión se sigue de las premisas. No muestra que las personas actúen así ni que las obras se hayan leído correctamente.

AnTT es el verificador de demostraciones incluido en [Rattle](https://github.com/anthropics/rattle), un lenguaje que Anthropic publicó con fines de investigación en diciembre de 2026. Las demostraciones se verificaron con la revisión `3237c14`, compilada en Linux. No hay ejecutables publicados y es necesario compilarlo, por lo que esta comprobación es opcional.

[Bridge](studies/ports/granovetter/src/Bridge.antt) · [Clique](studies/ports/granovetter/src/Clique.antt) · [Homophily](studies/ports/granovetter/src/Homophily.antt)

```sh
python -B references/social-capital/studies/ports/proofs.py path/to/rattle/antt
```

R08 también está escrito en Rattle. Se compiló solo con AnTT, sin construir el compilador completo de Rattle. Así se obtiene un ejecutable, pero no se demuestra ningún contrato de la función. Tarda unos 17 minutos y usa unos 4 GB de memoria.

[Rattle](studies/ports/homophily.rt)

```sh
python -B references/social-capital/studies/ports/rattle.py path/to/rattle
```

## Unidades de análisis y evidencia

Varios contactos pueden comunicar la misma oferta de empleo. Una lista puede conservar su tamaño aunque cambien todos los nombres. Contamos por separado personas, vínculos y recursos y registramos el momento de la observación.

[Vínculos y recursos](studies/theory/README.es.md) · [Intermediación, movilidad y salud](studies/applied/README.es.md) · [Dirección de las nominaciones y cambios en las listas](studies/bridges/README.es.md) · [Correcciones y cálculos](studies/corrections/README.es.md) · [Distintos caminos a la misma observación](studies/comparisons/README.es.md)

Las dos primeras guías abarcan 14 obras cada una. Busca el código de la obra (por ejemplo, F20) en los resultados. Comprobamos cifras publicadas o ejemplos ficticios bajo supuestos explícitos. No volvimos a analizar los datos originales.

Cuando discrepan texto y tabla conservamos ambas lecturas. Una [corrección](CATALOGUE.md#x03) atribuye el 58% del [resumen](CATALOGUE.md#r31) sobre amistad y felicidad al conjunto de variables del estudio.

[Ejecutar los cálculos principales](studies/calculations/check.py)

```sh
python -B references/social-capital/studies/calculations/check.py
python -B references/social-capital/studies/bridges/check.py
python -B references/social-capital/studies/corrections/check.py
python -B references/social-capital/studies/comparisons/check.py
```

## Elige una pregunta

| Pregunta de investigación | Lecturas relacionadas |
| --- | --- |
| Al buscar empleo, ¿qué diferencia hay entre las personas a las que podría pedir ayuda y las que de hecho me ayudaron? | [Recursos, intermediación y razonamiento circular](concepts.md#es) |
| ¿Qué proporción de los vínculos fuertes brindó apoyo? ¿Por qué cambia el porcentaje al preguntar qué proporción de los vínculos de apoyo era fuerte? | [Denominadores, elección de amistades y cambios en las relaciones](measurement.md#es) |
| ¿Cómo comprobar grupos, dirección de nominaciones y tamaños de muestra? | [Cuatro formas de interpretar una relación](readings.md#es) |
| Si la encuesta solo permite escribir un nombre, ¿cómo registramos los demás vínculos? | [Número de preguntas, límite de nombres y datos faltantes](questions.md#es) · [Encuesta sobre a quién pedir consejo](../../examples/01-advice/README.es.md) |
| Para comparar cuántas personas se mudaron, ¿podemos restar fila por fila las cifras de dos clasificaciones de Seúl? | [Unidades de análisis en estudios urbanos, de roles y de salud](context.md#es) |
| ¿Puede una misma persona ser una fuente de apoyo y también una carga? | [Entrevistas, mapas de redes y contexto](interpretation.md#es) |
| ¿Cambió la conducta de toda una aldea según a quiénes se eligió como primeros destinatarios? | [Experimentos de campo, efectos indirectos y avisos de corrección](trials.md#es) |

## La misma lista de amigos en dos grupos

La figura 2a del [primer artículo de Chetty y sus colegas](CATALOGUE.md#n37) compara la conectividad económica entre zonas. Para las personas por debajo del umbral, toma la proporción de amigos que lo superan y la multiplica por dos. El [segundo artículo](CATALOGUE.md#n38) distingue a quiénes tenemos oportunidad de conocer en un grupo y con quiénes entablamos amistad.

En este ejemplo ficticio, el umbral es la mediana del nivel socioeconómico de **toda la población**. En el grupo somos 20, incluyéndome a mí, que estoy por debajo del umbral. Mis cuatro amigos pertenecen al grupo. Llamemos `p` a la proporción de mis amigos que superan el umbral y `e` a la proporción de todo el grupo que lo supera.

| Grupo | Amigos por encima del umbral | Integrantes por encima del umbral | 2p | Sesgo en la formación de amistades 1 − p/e |
| --- | ---: | ---: | ---: | ---: |
| A | 1/4 | 5/20 | 0,5 | 0 |
| B | 1/4 | 10/20 | 0,5 | 0,5 |

En B, la proporción entre mis amigos es la mitad de la proporción en el grupo. Esa diferencia por sí sola no revela mis preferencias ni permite atribuirme una intención discriminatoria. Aquí `2p` ilustra el caso de una sola persona. Reproducir las estimaciones por zona del estudio exigiría usar la misma población de referencia y el mismo método de agregación.

Comparamos seis casos en [Python](exposure.py) y [SQL](exposure.sql). Si tengo amigos y ninguno supera el umbral, `p = 0`. Si no tengo amigos, el denominador es cero y `p` queda sin definir. Si `e = 0`, tampoco podemos calcular el sesgo. Representamos los valores indefinidos con `null`.

## Si dos amigos se parecen, ¿uno cambió al otro?

Partamos de un [estudio observacional de larga duración](CATALOGUE.md#n01) y examinemos la [tabla 3 de un estudio que utiliza la estatura como contraejemplo](CATALOGUE.md#n02). El coeficiente asociado a la estatura actual del amigo pasa de 0,18 en la columna 2 a 0,01 en la columna 3, que incluye la estatura previa de la propia persona. Al comunicar el resultado hay que indicar también la columna de la tabla.

[Shalizi y Thomas](CATALOGUE.md#n03) muestran que, cuando rasgos no observados influyen tanto en la elección de amigos como en la conducta, las diferencias entre los coeficientes de regresión según quién menciona a quién no bastan para determinar la magnitud de la influencia. [Aral y sus colegas](CATALOGUE.md#n09) emparejan a personas con características observadas similares y analizan qué factores pueden quedar sin controlar. [VanderWeele](CATALOGUE.md#n04) estudia qué intensidad tendría que tener un factor oculto para cambiar la conclusión. Valorar si esa intensidad es plausible requiere otro análisis.

En **nuestro contraejemplo**, dos amigos reciben una invitación conjunta la mitad de las veces. A puede asistir el primer día y B el segundo. En condiciones normales, A asiste si llega la invitación y no asiste si no llega.

| Regla que sigue B | Asistencia habitual de (A, B) | Asistencia de B si hacemos que A falte | Asistencia de B si hacemos que A asista |
| --- | --- | ---: | ---: |
| B asiste si llega la invitación | (0,0) o (1,1), con igual probabilidad | 50 % | 50 % |
| B asiste si asistió A | (0,0) o (1,1), con igual probabilidad | 0 % | 100 % |

Las dos explicaciones dan predicciones distintas cuando cambiamos únicamente la asistencia de A y mantenemos igual lo que ocurre con la invitación. [Python](twins.py) y [JavaScript](twins.mjs) permiten contrastar los cálculos bajo estos supuestos. El ejemplo explora una causa común. No demuestra un teorema general sobre la homofilia ni estima un efecto real.

## De los clásicos a los estudios posteriores

- Compara los vínculos débiles de [Granovetter](CATALOGUE.md#f02) con el [experimento sobre recomendaciones de contactos y cambios de empleo](CATALOGUE.md#n05). Lo que varió al azar fueron las recomendaciones de la plataforma. La relación con la movilidad laboral también cambió según se midiera el vínculo por el número de contactos en común o por la intensidad de la interacción.
- Después de la [revisión sobre homofilia](CATALOGUE.md#r08), observa cuándo se eligieron los amigos y cuándo cambió la conducta en los estudios sobre [tabaquismo](CATALOGUE.md#n31) y [rendimiento académico](CATALOGUE.md#n33). El [modelo de amistad, consejo y preferencias de empleo](CATALOGUE.md#n36) distingue los vínculos entre personas de los que unen a personas con empresas.
- Lee el análisis de [Simmel sobre la tercera persona](CATALOGUE.md#f01), explora [el ejemplo de tres personas ficticias](../../examples/02-third-party/README.es.md) y consulta la [sección sobre medición de Cornwell](CATALOGUE.md#n42). Si dos de mis conocidos no se conocen entre sí, ¿basta eso para concluir que soy su único intermediario?

## Alcance de la lectura y cómo repetir las comprobaciones

Las preguntas guiaron la selección de obras. Una parte importante procede de índices de salud y medicina. La selección no constituye una revisión sistemática de todas las revistas e idiomas. Incluir una obra tampoco implica compartir sus conclusiones. Al final de [cada entrada del catálogo](CATALOGUE.md) se indica qué parte se consultó.

| Código | Alcance | Obras |
| --- | --- | ---: |
| `body` | Se cotejaron los pasajes indicados del texto. | 65 |
| `tables` | Se cotejaron tablas y figuras. | 1 |
| `abstract` | La interpretación se limitó al resumen. | 56 |
| `record` | Solo se comprobó la referencia bibliográfica. No se usó como evidencia de resultados. | 6 |

[Teoría F](foundations.tsv) · [Relaciones R](relationships.tsv) · [Contexto C](contexts.tsv) · [Estudios complementarios N](inference.tsv) · [Avisos de corrección X](notices.tsv). La selección incluye artículos, libros y capítulos. El archivo RIS contiene 131 entradas, incluidos los avisos. Los títulos y los nombres de los autores siguen la forma utilizada en las fuentes citadas. Las [condiciones de uso](../../LICENSING.md#es) no conceden derechos sobre materiales externos.

Ejecuta estos comandos desde la raíz del repositorio con Python 3.9 o posterior y Node.js 18 o posterior. El primero comprueba si hay referencias duplicadas y si los archivos generados están al día. Los otros dos comparan cálculos independientes para cada ejemplo ficticio.

```sh
python references/social-capital/build.py --check
python references/social-capital/exposure.py
python references/social-capital/twins.py
```

Tras modificar las referencias, ejecuta el [generador](build.py) sin `--check`. Esta comprobación no evalúa las conclusiones de las obras ni verifica la disponibilidad actual de los enlaces externos.

La persona responsable de la investigación definió el tema y delimitó el alcance del estudio. Tanto la sesión principal de OpenAI Codex como las tres sesiones de apoyo utilizaron `gpt-6.3-astra` con el nivel de razonamiento `ultra`. Se repartieron la selección de la bibliografía, el cotejo de las afirmaciones con las fuentes, el diseño de los ejemplos, la programación, la traducción y la revisión de su propio trabajo. En el momento de la publicación inicial de la versión 05, las revisiones independientes de Claude y de especialistas externos seguían pendientes. [Registro de investigación y configuración de la IA](../../RESEARCH.md#es)

Tras la publicación de la versión 05, Anthropic Claude Code cotejó la implementación con las fuentes. `claude-fable-5-2` utilizó `max` para la revisión inicial y `medium` solo para interrumpir el trabajo y documentar su estado. `claude-opus-5-6` utilizó `high` para ampliar el cotejo, examinar contraejemplos y emitir el dictamen final. [Alcance del cotejo de fuentes de la versión 05](../../RESEARCH.md#es-05)

- [Revisión de la versión 06 e implementación de la 07](../../RESEARCH.md#es-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisión independiente de la versión 07](../../RESEARCH.md#es-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
