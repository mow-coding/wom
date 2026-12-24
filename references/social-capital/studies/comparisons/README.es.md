# Distintos caminos a la misma observación

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Guía de lecturas sobre capital social y redes](../../README.es.md)

Usamos ejemplos ficticios para comprobar cómo afectan los supuestos a las conclusiones.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

El resumen sobre logro ocupacional estudia a 399 hombres con empleo. Imaginemos otra lista del mismo tamaño. Sin conocer las coincidencias contamos entre 399 y 798 personas distintas. La igualdad de tamaños no demuestra identidad ni independencia de las muestras.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

El resumen trata los vínculos y la seguridad psicológica percibida en un equipo. Codificamos como binarias la amistad y la percepción de seguridad alta. Observamos (0,0) y después (1,1). Si cada variable cambia una vez en momentos distintos, el estado intermedio puede ser (1,0) o (0,1). Los extremos dejan abierto el orden.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

Según la sección sobre distribución de ingresos en el hogar, emparejamos cada unidad de ingresos con todas las demás. Las unidades pueden incluir varias personas. Para cada unidad promediamos su participación en el ingreso de cada par. Elevamos al cuadrado la distancia de esa media a 0,5 y promediamos entre unidades. Los ingresos 10, 20 y 40 dan aproximadamente 0,03630, igual que si se duplican. Con 0, 0 y 10 el índice queda indefinido por 0/0. No demuestra un intercambio de vivienda por cuidados.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

El resumen indica que incorporar la motivación a la personalidad mejoró la predicción de la competencia social. Para las mismas tres personas pasamos de errores ficticios (1,−1,1) a (0,0,2.5). La suma de errores absolutos baja de 3 a 2,5 y la de errores cuadrados sube de 3 a 6,25. Elegimos estos criterios para el ejemplo.

### [Python](check.py) · [JavaScript](claims.mjs)

Compara las dos implementaciones con los mismos valores esperados. Ejecuta el comando en esta carpeta.

```sh
python -B check.py
```
