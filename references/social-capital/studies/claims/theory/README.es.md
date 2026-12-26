# Diez argumentos sobre vínculos y recursos

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Notas sobre los estudios](../../theory/README.es.md) · [Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

Un cambio en la conducta declarada no implica necesariamente un cambio de amistades. R13 presenta tres trayectorias con recuentos idénticos. La primera frase de cada apartado identifica una cuestión planteada por la obra citada. El código comprueba consecuencias condicionales en ejemplos sintéticos del proyecto.

<a name="f06"></a>

## [F06](../../../CATALOGUE.md#f06) · Cierre intergeneracional

[Coleman (1988), S106–S107, S113](../../theory/README.es.md#f06)

El contacto entre progenitores de niños que son amigos puede facilitar la supervisión conjunta.

**Supuestos del modelo** · `closure(friend_parents, contacts)` · Se asigna un progenitor por menor. Entre los pares de progenitores cuyos hijos son amigos, se cuentan los que se comunican.

**Contraste y límites** · Un solo contacto entre progenitores puede cerrar 0 o 1 de esos pares. Si no se observó el contacto, se desconoce el cierre. El cierre no garantiza la aplicación de sanciones ni la permanencia escolar.

<a name="r05"></a>

## [R05](../../../CATALOGUE.md#r05) · Fuerza de los vínculos y tipos de apoyo

[Wellman & Wortley (1990), 562, 566–567](../../theory/README.es.md#r05)

Las personas recurren a distintos vínculos según el tipo de apoyo.

**Supuestos del modelo** · `support([[intimate, voluntary, contexts, helps], …])` · Un vínculo fuerte cumple al menos 2 criterios entre intimidad, trato voluntario y contacto en al menos 3 de 9 contextos. Se cambia el tipo de apoyo en los mismos 3 vínculos.

**Contraste y límites** · La proporción que presta apoyo emocional entre los vínculos fuertes es 1. La proporción de vínculos fuertes entre los que prestan ese apoyo es 2/3. El apoyo económico procede solo de los otros vínculos. Son proporciones ilustrativas.

<a name="f10"></a>

## [F10](../../../CATALOGUE.md#f10) · Fuentes y resultados

[Portes (1998), 5 n. 2, 6, 19–21](../../theory/README.es.md#f10)

Se incurre en circularidad al definir el capital social por la ayuda recibida y usarlo para explicar su obtención.

**Supuestos del modelo** · `loan([[id, willing, means], …], received)` · Para una persona que solicita un préstamo se registran por separado la voluntad y la capacidad de cada contacto para prestar todo el importe. Se excluyen los préstamos conjuntos.

**Contraste y límites** · Puede faltar el préstamo porque nadie quiere prestar o porque la voluntad y los medios recaen en personas distintas. Aunque coincidan en una persona, la entrega requiere una observación independiente. Si se recibió un préstamo que nadie de la lista podía conceder, `unlisted` señala la omisión en la lista.

<a name="f11"></a>

## [F11](../../../CATALOGUE.md#f11) · Acceso y movilización

[Lin (1999), 471–473, 480](../../theory/README.es.md#f11)

Las posiciones accesibles en la red pueden diferir de la posición del contacto al que se recurre para buscar empleo.

**Supuestos del modelo** · `resources([[id, status], …], used)` · En una escala hipotética de 0 a 100 se compara la puntuación máxima accesible con la de un contacto utilizado.

**Contraste y límites** · Con un máximo de 80 se puede recurrir a un contacto con 80 o 40 puntos, o a ninguno. El acceso no determina el logro ocupacional.

<a name="f12"></a>

## [F12](../../../CATALOGUE.md#f12) · Comparaciones entre vías de búsqueda y dentro de cada vía

[Lin (2001), 92–93](../../theory/README.es.md#f12)

Recurrir a un contacto y disponer de determinados recursos a través de él plantean preguntas distintas. El cotejo independiente del capítulo está pendiente.

**Supuestos del modelo** · `attainment([[route, status], …])` · Entre quienes obtuvieron empleo se distinguen dos vías excluyentes, la formal y la personal. Esta última se divide según el estatus de quien ayudó.

**Contraste y límites** · La diferencia media entre los grupos con contactos de estatus alto y bajo se mantiene en +30 puntos. Un cambio de composición desplaza la diferencia entre la vía personal y la formal de −5 a +2,5. No se estiman probabilidades de empleo ni efectos causales.

<a name="f17"></a>

## [F17](../../../CATALOGUE.md#f17) · Capital social de vínculo y de puente

[Putnam (2000), ch. 1, web ed., 14](../../theory/README.es.md#f17)

Ambas dimensiones pueden coexistir en distinto grado dentro de un grupo.

**Supuestos del modelo** · `dimensions([[same_area, cross_job], …])` · Se registra si las personas de cada par residen en el mismo barrio y si tienen ocupaciones distintas. Son indicadores indirectos elegidos para este ejemplo.

**Contraste y límites** · De 3 vínculos, 2 pueden ser vecinales y 1 unir ocupaciones distintas. La intersección puede contener 0 o 1 vínculo. No se miden la confianza ni la transmisión de información.

<a name="r13"></a>

## [R13](../../../CATALOGUE.md#r13) · Visiones del mundo y composición de las amistades

[Vaisey & Lizardo (2010), 1602–1605](../../theory/README.es.md#r13)

Los autores plantean que las amistades con personas cuya conducta es incompatible con la propia visión del mundo se disuelven antes.

**Supuestos del modelo** · `change(before, after) · [id, behavior, report]` · Adolescentes de Estados Unidos informaron sobre la conducta de hasta 5 amigos. Solo el ejemplo añade identificadores, conductas efectivas y compatibilidad con la visión del mundo.

**Contraste y límites** · El recuento declarado puede bajar de 1 a 0 por sustitución, cambio de conducta o cambio en el informe. Al reasignar la compatibilidad se puede invertir la diferencia entre las tasas de salida sin cambiar los informes. Desaparecer de la lista no implica el fin de la amistad.

<a name="r07"></a>

## [R07](../../../CATALOGUE.md#r07) · Intimidad e intercambio en vínculos de corta duración

[Desmond (2012), 1311, 1316–1318, 1328–1329](../../theory/README.es.md#r07)

En Milwaukee se observaron vínculos breves con interacciones intensas.

**Supuestos del modelo** · `exchange(events) · A>B, B>A` · En un episodio entre dos personas que acaban de conocerse se conserva la secuencia de códigos de intimidad, tiempo compartido considerable, dirección de las transferencias, compromisos, retractaciones y final observado.

**Contraste y límites** · Retirar un compromiso no constituye una transferencia en sentido inverso. El fin de la observación no prueba el fin del vínculo. Las transferencias en ambas direcciones pueden diferir en valor y los códigos no bastan para clasificar el vínculo.

<a name="r22"></a>

## [R22](../../../CATALOGUE.md#r22) · Personalidad, dirección y percepción

[Selden & Goodie (2017 proof), 1–2, 6–8, 17](../../theory/README.es.md#r22)

La personalidad puede relacionarse de manera distinta con la posición en la red y con la percepción de su estructura.

**Supuestos del modelo** · `perception(ego, nominations, perceived)` · Se comparan las nominaciones registradas y las relaciones percibidas. Se contrasta a A, con un nivel alto de un rasgo hipotético, con la media de B y C, con niveles bajos.

**Contraste y límites** · Al invertir las flechas, las diferencias en nominaciones emitidas y recibidas pasan de (−1, +2) a (+2, −1), incluso con la misma percepción. El registro sirve de referencia y no permite inferir efectos causales de la personalidad.

<a name="r03"></a>

## [R03](../../../CATALOGUE.md#r03) · Composición de la red personal

[Brashears, Brashears & Harder (2020), 367–369, 375](../../theory/README.es.md#r03)

La diversidad depende de a quién se compara. En la revisión de la versión 06 se cotejó el texto completo.

**Supuestos del modelo** · `composition(ego, alters)` · Se mantienen fijas las categorías X, X, X, Y de los interlocutores. Se comparan las diferencias respecto de la persona encuestada con las diferencias entre pares de interlocutores. El segundo indicador es una alternativa del proyecto.

**Contraste y límites** · Al cambiar la categoría de la persona encuestada de X a Y, la proporción de contactos distintos de ella pasa de 1/4 a 3/4. La proporción de pares heterogéneos sigue en 1/2. No se infieren la capacidad de recuerdo ni la diversidad de toda la red.

## Reproducción

Cada fila contiene el identificador bibliográfico, el nombre del caso, los argumentos de la función y el resultado esperado. Ambos lenguajes comprueban 3 casos y 1 entrada no válida por obra, además de 99 variaciones de R05, F12 y R22. Las proporciones con denominador cero quedan sin definir. La tolerancia absoluta es de 10⁻¹².

```sh
python -B references/social-capital/studies/claims/theory/check.py
```

- [Implementación, comentarios, traducción y comprobaciones internas de la versión 06](../../../../../RESEARCH.md#es-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisión de la versión 06 e implementación de la 07](../../../../../RESEARCH.md#es-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisión independiente de la versión 07](../../../../../RESEARCH.md#es-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
