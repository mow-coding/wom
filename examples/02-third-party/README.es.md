# Intentos de mediación declarados y centralidad de intermediación

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A, B y C se conocen entre sí. En esta red de tres personas, la centralidad de intermediación de C es cero. Según se informó, cuando surgió un conflicto entre A y B, C intentó ayudar a ambas partes a llegar a un acuerdo por sí mismas. Se desconoce si llegaron a un acuerdo.

Es un ejemplo ficticio. Ponemos a prueba una regla que proponemos para interpretar una cifra. No disponemos de observaciones sobre la frecuencia de los intentos de mediación ni sobre su éxito.

## Qué escribió Simmel

En [la segunda parte de su artículo de 1902](https://doi.org/10.1086/211128), Simmel señala que una tercera persona puede reforzar una relación existente (pp. 166–167). Una persona imparcial puede facilitar un acuerdo y dejar la decisión en manos de las partes (pp. 167–169 y 172–173). Incluso la forma de escuchar puede influir (p. 170). Una tercera persona con autoridad para decidir desempeña otro papel, aunque en la práctica la distinción puede ser difusa.

Leímos los pasajes en la [transcripción de la Universidad de Brock](https://brocku.ca/MeadProject/Simmel/Simmel_1902b.html). El registro de la revista solo nos permitió confirmar los datos bibliográficos. No cotejamos la transcripción con imágenes de las páginas originales. En estos pasajes no aparece ninguna fórmula basada en los caminos más cortos. **La equivalencia que examinamos a continuación es una propuesta nuestra.**

## Una posición en la red y un informe

Mantenemos separados dos registros.

1. **Antes de la disputa.** Una línea indica que dos personas se conocían durante los 30 días anteriores. La red se limita a tres personas y se han observado los tres pares posibles. Las líneas no tienen dirección y cada una mide una unidad.
2. **Durante la disputa.** Un informe independiente indica que C intentó ayudar a A y B a llegar a su propio acuerdo (`yes`), dice expresamente que no lo intentó (`no`) o deja la cuestión sin resolver (`unknown`). El informe puede contener errores. Si no hay informe, la respuesta sigue siendo desconocida.

La puntuación de C es la proporción de los caminos más cortos entre A y B que pasan por C. Excluimos los extremos, usamos la puntuación sin normalizar y asignamos cero a un par sin conexión. En una red de tres personas, si C no puede ser el origen ni el destino del camino, solo queda el par formado por A y B.

| Vínculos previos | Informe sobre C | Puntuación de C | ¿Se cumple que la puntuación es positiva si y solo si el informe dice que sí? |
| --- | --- | ---: | --- |
| AB, AC, BC | Sí | 0 | No. Una puntuación positiva no es necesaria. |
| AC, BC | No | 1 | No. Una puntuación positiva no es suficiente. |
| AB, AC, BC | No | 0 | Sí, en este caso. |
| AC, BC | Se desconoce | 1 | No se puede decidir. |

**Por qué importa la distinción.** La primera y la tercera fila muestran la misma red. Cualquier regla que solo tenga en cuenta esa red dará la misma respuesta en ambos casos. Por tanto, no podrá acertar siempre cuando los informes digan cosas opuestas. Esta conclusión depende de que admitamos ambos informes para una misma red. No nos dice con qué precisión la puntuación predice la conducta en una población concreta.

Si C conoce a ambas partes y descartamos los informes indeterminados, quedan dos redes, con o sin AB. Admitimos tanto «sí» como «no» para cada red. Hay 2 × 2 = 4 maneras de asignar una respuesta fija a cada red. Las probamos todas. Cada una falla en dos de los cuatro casos. La conclusión depende de admitir ambas respuestas para una misma red.

## ¿Qué cambia si las líneas tienen distintas longitudes?

Mantenemos el triángulo y el informe sin cambios. Asignamos una unidad de longitud a AC y otra a BC. Si recorrer AB cuesta una, dos o tres unidades, la puntuación de C será 0, ½ o 1, respectivamente. Cuando cuesta dos, ambos caminos tienen la misma longitud. Estos costes son hipotéticos. Para tratar la intensidad de una amistad como una distancia haría falta una justificación aparte.

## Cómo reproducir la comprobación

Necesitas Python, Node.js y NetworkX. Python incluye SQLite. Ejecuta este comando desde la carpeta raíz del repositorio.

```sh
python examples/02-third-party/check.py
```

Los resultados de [Python](triad.py), [JavaScript](triad.mjs) y [SQL](triad.sql) coinciden con los de referencia en las 24 combinaciones de 8 redes y 3 informes posibles. Para obtener la referencia, [NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html) calcula los caminos más cortos y las puntuaciones. El [programa de comprobación](check.py) compara la predicción con el informe y clasifica cada caso.

En cada implementación hay 8 casos que cumplen la regla, 8 contraejemplos y 8 casos sin resolver. Incluso si siempre predijéramos que C no intentó mediar, obtendríamos los mismos totales. Las cantidades se derivan del diseño del ejercicio y no permiten estimar la precisión de la regla. Las siete comprobaciones adicionales sobre las distancias abarcan cuatro redes ponderadas distintas. Las versiones utilizadas figuran en `SOURCES.md`.

**La siguiente pregunta para un estudio empírico.** Entre las personas que ocupaban la misma posición en la red, ¿a quiénes se les pidió que mediaran, quiénes lo intentaron y quiénes tenían autoridad para decidir? Son tres observaciones distintas.

[Fuentes, comprobación de la edición y aportaciones de la IA](SOURCES.md#es) · [Volver a wom](../../README.es.md)

[Implementación y revisión](../../RESEARCH.md#es-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · la sesión principal y cinco sesiones de apoyo
