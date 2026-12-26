# Territorio, relaciones sociales y salud

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../README.es.md) · [05](../../review-05.tsv) · [JSON](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs)

Se distinguen las tesis de los trabajos de los ejemplos construidos para examinarlas. Salvo indicación expresa, las cifras son ficticias. En la revisión de la versión 06 se cotejó el texto completo de C15 y C11. C09 queda en suspenso porque no se pudo consultar su texto. El alcance de la revisión y los participantes de la versión 07 figuran en el [registro de investigación](../../../../../RESEARCH.md#es). Otros argumentos figuran en [Argumentos de 28 obras](../../arguments/README.es.md).

| Fuente y localización | Proposición | Implicación comprobable y límites |
|---|---|---|
| [C09](../../../CATALOGUE.md#c09) · [177–179, 184–187](../../applied/README.es.md#c09) | Los recursos locales pueden beneficiar a quienes no pertenecen a asociaciones mediante el acceso a servicios o las prácticas sociales. | En una población de 10 personas con 6 afiliadas y 8 sanas, el porcentaje de personas sanas entre las no afiliadas puede oscilar entre el 50% y el 100%. Con 2 afiliadas y 6 sanas, oscila entre el 50% y el 75%. Los totales marginales no permiten ordenar las zonas según la salud de sus no afiliados ni identificar efectos indirectos. |
| [C23](../../../CATALOGUE.md#c23) · [152, 155–157](../../applied/README.es.md#c23) | La eficacia colectiva combina cohesión vecinal y expectativas compartidas de actuación. Puede no surgir la necesidad de intervenir. | Un ítem binario por dimensión genera dos proporciones. Si nadie interviene, la tasa queda indefinida con 0 oportunidades y vale cero con 4. La tasa no permite reconstruir las respuestas. |
| [C10](../../../CATALOGUE.md#c10) · [Métodos, tabla 5 (2C)](../../applied/README.es.md#c10) | Se distingue el capital social de vínculo del que tiende puentes y se estima su asociación conjunta con la salud autopercibida. | Se ponderan las proporciones de participantes que cumplen el umbral en grupos homogéneos o heterogéneos. Por separado, los coeficientes publicados del modelo 2C de la tabla 5 implican que, si un solo índice aumenta 1 desviación estándar y lo demás permanece igual, el logaritmo de los momios de percibir la salud como regular o mala difiere en −0,151 para el capital de vínculo y en −0,053 para el capital puente. El intervalo del 95% del segundo (de −0,129 a 0,023) incluye el 0, que indica ausencia de diferencia, por lo que no se suman. La asociación con el capital de vínculo [varía según la raza](../../arguments/README.es.md#c10). Las proporciones no bastan para reconstruir los índices. |
| [C12](../../../CATALOGUE.md#c12) · [2251, 2255 (Fig. 4)](../../applied/README.es.md#c12) | El abandono del tabaco por parte del cónyuge se asoció a una menor probabilidad de fumar. | A y B fuman inicialmente. A deja de fumar en función del entorno. B sigue al entorno o a A e invierte su respuesta en 1 de cada 4 ocasiones. Ambos modelos generan frecuencias conjuntas de abandono (3,1,1,3). Si se fija el abandono de A sin alterar la distribución del entorno, las probabilidades de abandono de B son del 50% y del 75%, respectivamente. Las observaciones no distinguen los mecanismos. |
| [C16](../../../CATALOGUE.md#c16) · [476–481](../../applied/README.es.md#c16) | Se distinguen la frecuencia de contacto y la soledad y se compara la evolución de los síntomas depresivos entre grupos de edad. | La incorporación de una persona con pocos síntomas al grupo de 75 años o más puede reducir en 1 punto la media del grupo mientras la de la cohorte inicial sube 1 punto. En esta última se examinan por separado la reducción del contacto y el aumento de la soledad. Los cálculos descriptivos no reproducen la estimación con efectos fijos individuales. |
| [C15](../../../CATALOGUE.md#c15) · [9–10, 15–16](../../applied/README.es.md#c15) | La relación entre diversidad de roles y función cognitiva puede ser no lineal y variar en el tiempo. | Se exige contacto al menos quincenal con hijos no convivientes y participación al menos mensual en una categoría de asociaciones. Varios hijos que cumplen el criterio cuentan como un solo ámbito. En la curva ficticia, al pasar de 4 a 5 ámbitos la diferencia es −2 o 0 según la ronda. Estas cifras no son estimaciones publicadas ni recomendaciones individuales. Como en la [tabla 2](../../arguments/README.es.md#c15), el máximo se desplaza con el tiempo hacia un número mayor. |
| [C11](../../../CATALOGUE.md#c11) · [71–73, 79–80](../../applied/README.es.md#c11) | El estudio señala una asociación entre la confianza local y la salud tras ajustar por características individuales. | Se promedian las puntuaciones individuales de quienes responden al menos 3 de los 5 ítems de confianza. En dos zonas ficticias las proporciones de mala salud son del 25% y del 75%. Al ponderar por igual ambos estratos, las dos pasan al 50%. El ejemplo ilustra un efecto de composición sin refutar el estudio. |

## Entradas y salidas

- `nonmembers` · Población, personas afiliadas, personas sanas → límites de la proporción de personas sanas entre las no afiliadas.
- `efficacy` · Pares de respuestas sobre cohesión y expectativas, oportunidades e intervenciones → dos proporciones y tasa de intervención.
- `groups` · Participación, semejanza (S) o diferencia (D) en tres dimensiones, peso → proporciones de vínculo, puente y otras. Cambios de los índices por separado → diferencia de logaritmos de los momios para cada índice.
- `cessation` · Los indicadores de abandono de A y B siguen el orden 00, 01, 10 y 11. Siguen las probabilidades de abandono de B al fijar el indicador de A en 0 y en 1.
- `ageing` · Cada fila empareja dos mediciones de edad, síntomas, número de contactos y categoría de soledad de la misma persona.
- `roles` · Las frecuencias 0, 1 y 2 indican menos de una vez al mes, al menos una vez al mes pero menos de una vez cada dos semanas y al menos una vez cada dos semanas. d incluye los demás ámbitos y t indica la ronda. `f(d,t) = (7 + 2t)d − d²`
- `community` · Cada fila contiene ítems de confianza, estrato e indicador de mala salud. Se excluyen de todos los cálculos las respuestas insuficientes.

## [Comprobaciones](check.py)

Ejecutar desde la raíz del repositorio. Python y JavaScript comprueban por separado 35 ejemplos y 384 combinaciones de marginales. `null` indica un valor indefinido o ausente e `invalid` un error de entrada.

```sh
python -B references/social-capital/studies/claims/health/check.py
```

- [Implementación, comentarios, traducción y comprobaciones internas de la versión 06](../../../../../RESEARCH.md#es-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisión de la versión 06 e implementación de la 07](../../../../../RESEARCH.md#es-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisión independiente de la versión 07](../../../../../RESEARCH.md#es-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
