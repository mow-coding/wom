# Correcciones e interpretación de estimaciones

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Medición e inferencia en redes sociales](../../README.es.md)

Antes de citar una cifra, conviene identificar qué variables explican el resultado, de quién se mide el tiempo y qué grupos y ajustes definen la comparación.

<a name="r31"></a>

## [R31](../../CATALOGUE.md#r31) · ¿La amistad por sí sola explicó el 58% de la varianza de la felicidad?

El resumen de Demir y Weitekamp (2007) puede leerse como si atribuyera esa proporción a la amistad. La corrección de los autores [X03](../../CATALOGUE.md#x03), p. 213, atribuye el 58% de la varianza de las puntuaciones de felicidad al **conjunto de variables del estudio**.

**Ejemplo hipotético.** Comparamos regresiones de mínimos cuadrados ordinarios con constante, los mismos participantes y la misma respuesta. Si al retirar solo las variables de amistad el R² es 0,40 o 0,55 y el modelo completo da 0,58, el incremento es 0,18 o 0,03. Si coinciden, es 0. Rechazamos un descenso del R² ordinario al añadir variables en la misma muestra. El incremento real requiere el modelo reducido correspondiente.

<a name="r15"></a>

## [R15](../../CATALOGUE.md#r15) · ¿Ingresar en otro grupo o permanecer en uno?

McPherson, Popielarz y Drobnic (1992), pp. 159–165. Se recordaron afiliaciones de 1974–1989 y se nombraron hasta 5 contactos en 1989. Podrían haberse conocido tras ingresar. En la tabla 1, modelo 1, otro contacto multiplica la espera hasta la siguiente afiliación por exp(−0,14) ≈ 0,869. Es una razón de tiempos. No indica la probabilidad de ingreso ni la razón de riesgos instantáneos.

Para la permanencia en un grupo, la tabla 2, modelo 1 da exp(0,49) ≈ 1,632 por otro contacto interno y exp(−0,06) ≈ 0,942 por otro externo. En igualdad de condiciones, añadir uno de cada tipo da 1,537. Reemplazar uno externo por uno interno da 1,733.

**Diferencia en la p. 163.** A los 40 años, el término cuadrático es 0,05 × (1600/1000) = 0,08 en la tabla y 0,001 × 1600 = 1,6 en el texto. Al sumar cada uno a 4,76 − 0,06 × 40 y aplicar la exponencial se obtienen unos 11,47 y 52,46 meses. Falta la fórmula original de predicción para resolverlo.

<a name="r32"></a>

## [R32](../../CATALOGUE.md#r32) · ¿Qué ajustes tienen las razones de riesgo de las figuras?

House, Landis y Umberson (1988), pp. 540–544, comparan la mortalidad en los niveles más bajo y más alto de integración social. Las figuras 1 y 2, de hombres y mujeres, ajustan **solo por edad**. En Alameda las razones son 2,44 y 2,81. El resumen multivariable de la p. 541, cercano a 2,0, no ofrece estimaciones por sexo.

Para las mujeres de Tecumseh la figura da 1,97. Restarlo de los extremos del rango 1,5–2,0 da de −0,47 a +0,03. El ajuste no garantiza una reducción. El rango no se identifica como intervalo de confianza.

**Ejemplo hipotético.** Aplicar la razón de los hombres de Alameda a riesgos iniciales del 5% y 10% da 12,2% y 24,4%, diferencias de 7,2 y 14,4 puntos porcentuales. Una salud ya deteriorada podría reducir el contacto. El efecto de aumentarlo sigue incierto.

## Cómo repetir los cálculos

Ejecuta en esta carpeta con Python 3.9 o posterior y Node.js 18 o posterior. [Python](check.py) compara sus resultados con [JavaScript](claims.mjs). Los tres conjuntos coincidieron con una tolerancia absoluta de 10⁻¹². Cada programa rechazó 10 entradas inválidas. No se volvieron a estimar los modelos con los datos originales.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Alcance de la revisión y participación de la IA](../../../../RESEARCH.md#es)

[Etapas de revisión del conjunto de la versión 05](../../../../RESEARCH.md#es-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (cotejo inicial), `medium` (interrupción y registro del estado del trabajo) · `claude-opus-5-6` · `high` (cotejo adicional y dictamen final)
