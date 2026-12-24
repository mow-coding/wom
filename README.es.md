# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**¿Podemos cambiar de lenguaje de programación sin alterar el significado de una respuesta a una encuesta?** El primer estudio de wom (se pronuncia «ohm», 옴 en coreano) empieza con cuatro personas y una pregunta que una de ellas dejó sin contestar. Puedes comprobar el razonamiento aquí mismo, sin instalar nada.

La [guía sobre capital social y redes](references/social-capital/README.es.md) reúne 128 obras y tres correcciones. También plantea cómo interpretar un espacio en blanco si el cuestionario admite un solo nombre.

Si [dos contactos](references/social-capital/studies/theory/README.es.md#f20) envían la misma oferta de empleo, hay dos vías y una sola oferta. Examinamos cómo estas distinciones cambian la lectura de 28 estudios.

## ¿Respondieron lo mismo B y C?

Imagina un club de cuatro personas. A cada una le preguntamos «¿A quiénes de las otras tres personas del club pediste consejo el mes pasado?». Pueden dar tantos nombres como quieran. Cada persona mencionada cuenta una sola vez, aunque le hayan pedido consejo a diario.

| Persona | Respuesta registrada | Personas que mencionó | Personas que la mencionaron | Máximo de personas que podrían mencionarla si C respondiera |
| --- | --- | ---: | ---: | ---: |
| A | B y C | 2 | 0 | 1 |
| B | Eligió «a nadie» | 0 | 2 | 3 |
| C | Sin respuesta | Se desconoce | 1 | 1 |
| D | B | 1 | 0 | 1 |

B respondió que **no pidió consejo a nadie más del club**. C dejó la pregunta en blanco. Anotar un cero en ambos casos sería inventar una respuesta para C. Por su parte, A dijo haber pedido consejo a C.

**¿Cuántas personas mencionaron a B?** En los registros disponibles figuran dos, A y D. Si C respondiera, el total podría ser dos o tres. Como nadie puede dar su propio nombre, el número de personas que mencionaron a C seguiría siendo uno. Estos límites describen las respuestas posibles a la encuesta. Por sí solos, dicen poco sobre quién tiene influencia o quién vive en situación de aislamiento.

## La misma regla en cuatro lenguajes

Consulta las [respuestas ficticias](examples/01-advice/responses.tsv). `NONE` indica que la persona eligió «a nadie» y `UNKNOWN` que no respondió. Compara cómo se expresa la regla en [Python](examples/01-advice/advice.py), [JavaScript](examples/01-advice/advice.mjs), [Perl](examples/01-advice/advice.pl) y [SQL para SQLite](examples/01-advice/advice.sql).

Para ejecutar la [comparación](examples/01-advice/check.py) desde la carpeta del repositorio necesitas Python 3.9 o posterior, Node.js 18 o posterior y Perl 5.16 o posterior. Python incluye SQLite. No hace falta instalar paquetes adicionales.

```sh
python examples/01-advice/check.py
```

Antes de ejecutar el programa, imagina que C hubiera elegido «a nadie». ¿Qué cifras cambiarían y para quién? El número de personas mencionadas por C pasaría de desconocido a cero. En la última columna, el máximo bajaría de tres a dos para B y de uno a cero tanto para A como para D. Los nombres ya registrados seguirían siendo los mismos. Comparar los resultados permite comprobar cómo trasladamos la regla a cada lenguaje. Determinar si la pregunta capta el apoyo social sigue siendo tarea de quien investiga.

### Cómo leer la red como matriz

En esta **matriz de adyacencia**, cada fila representa a quien responde y cada columna a una posible fuente de consejo. El 1 en la fila A y columna B indica que A mencionó a B. El 0 significa que no hubo mención, ? indica una respuesta desconocida y – excluye elegir el propio nombre.

| ↓ → | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| A | – | 1 | 1 | 0 |
| B | 0 | – | 0 | 0 |
| C | ? | ? | – | ? |
| D | 0 | 1 | 0 | – |

Si dibujamos solo las flechas registradas, ni B ni C tienen flechas salientes. Por eso guardamos aparte quién respondió. La [comparación con NetworkX](examples/01-advice/compare_networkx.py) prueba las ocho respuestas posibles de C para comprobar los límites.

## Hacia dónde vamos

El proyecto wom nació por iniciativa de una persona que estudia sociología y que profundizó en las redes sociales en una asignatura de la carrera. A largo plazo queremos averiguar cómo pueden expresar una afirmación quienes investigan y la inteligencia artificial para que otras personas puedan examinar sus supuestos y las pruebas que la respaldan. Por ahora, comparamos cómo se expresan las decisiones de investigación en distintos lenguajes. El diseño del nuevo lenguaje y su sintaxis siguen abiertos.

[El segundo caso compara la figura del tercero en Simmel con la centralidad de intermediación](examples/02-third-party/README.es.md). Alguien puede haber intentado mediar y tener una puntuación de cero. ¿Qué nos permite saber la red?

**Propón un caso.** [Abre un hilo en GitHub](https://github.com/mow-coding/wom/issues/new) en el idioma que prefieras. Incluye un ejemplo ficticio, dos interpretaciones plausibles y qué te haría cambiar de opinión. No necesitas escribir código. Evita publicar registros de participantes reales o datos que permitan identificar a alguien. [Diario de investigación y funciones de la IA](RESEARCH.md#es) · [Guía de colaboración](CONTRIBUTING.md#es)

## Reutilización

El código original, los ejemplos de código incluidos en el texto y los datos ficticios se distribuyen bajo [Apache-2.0](LICENSE). Los textos originales y sus traducciones se distribuyen bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Al reutilizar los textos, da crédito a [wom contributors](https://github.com/mow-coding/wom), enlaza la licencia e indica si hiciste cambios. Los materiales de terceros conservan sus propias condiciones. [Alcance y atribución](LICENSING.md#es)
