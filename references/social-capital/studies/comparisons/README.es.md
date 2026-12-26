# Procesos compatibles con las mismas observaciones

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Medición e inferencia en redes sociales](../../README.es.md)

Usamos ejemplos ficticios para comprobar cómo afectan los supuestos a las conclusiones.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

El resumen sobre logro ocupacional estudia a 399 hombres con empleo. Imaginemos otra lista del mismo tamaño. Sin conocer las coincidencias contamos entre 399 y 798 personas distintas. La igualdad de tamaños no demuestra identidad ni independencia de las muestras.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

El resumen trata los vínculos y la seguridad psicológica percibida en un equipo. Codificamos como binarias la amistad y la percepción de seguridad alta. Observamos (0,0) y después (1,1). Si cada variable cambia una vez en momentos distintos, el estado intermedio puede ser (1,0) o (0,1). Los extremos dejan abierto el orden.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

Una unidad de ingresos puede comprender a varias personas. Para cada unidad se calcula la proporción que le corresponde de los ingresos conjuntos al emparejarla con cada una de las demás unidades. Se promedian esas proporciones, se eleva al cuadrado la diferencia entre el promedio y 0,5 y se promedian los cuadrados entre todas las unidades para obtener Q. El apartado sobre la distribución de los ingresos dentro del hogar especifica que Q = 0,25 cuando una sola unidad percibe todos los ingresos.

**Caso hipotético** · Para los ingresos (10, 20, 40), Q vale aproximadamente 0,03630 y se mantiene al duplicar todos los ingresos. Para (0, 0, 10), Q = 0,25. Si alguna unidad tiene ingresos positivos, la proporción media de cada unidad sin ingresos es 0 tanto si se omiten los pares que dan 0/0 como si se asigna a ambas unidades de esos pares una proporción de 0. Cuando todos los ingresos son 0, en este ejemplo se deja Q sin definir. El índice por sí solo no permite determinar si se intercambiaron cuidados por alojamiento.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

El resumen indica que incorporar la motivación a la personalidad mejoró la predicción de la competencia social. Para las mismas tres personas pasamos de errores ficticios (1,−1,1) a (0,0,2.5). La suma de errores absolutos baja de 3 a 2,5 y la de errores cuadrados sube de 3 a 6,25. Elegimos estos criterios para el ejemplo.

### [Python](check.py) · [JavaScript](claims.mjs)

Compara las dos implementaciones con los mismos valores esperados. Ejecuta el comando en esta carpeta.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Alcance de la revisión y participación de la IA](../../../../RESEARCH.md#es)

[Etapas de revisión del conjunto de la versión 05](../../../../RESEARCH.md#es-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (cotejo inicial), `medium` (interrupción y registro del estado del trabajo) · `claude-opus-5-6` · `high` (cotejo adicional y dictamen final)
