# Argumentos y contraejemplos ejecutables

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Medición e inferencia en redes sociales](../../README.es.md) · [Catálogo](../../CATALOGUE.md) · [TSV](index.tsv)

Cada modelo modifica una premisa o construye procesos distintos compatibles con las mismas observaciones. Los ejercicios abordan implicaciones concretas de cada obra. La formalización de teorías completas y la reproducción de los análisis originales quedan fuera de este alcance.

| Casos y límites | ID | Entradas y resultados previstos |
|---|---|---|
| [Proposiciones centrales](../core/README.es.md) | [F02](../../CATALOGUE.md#f02) · [F08](../../CATALOGUE.md#f08) · [F20](../../CATALOGUE.md#f20) · [R08](../../CATALOGUE.md#r08) | [JSON](../core/cases.json) · [Python](../core/rules.py) · [JavaScript](../core/rules.mjs) |
| [Recursos, apoyo y cambios en los vínculos](theory/README.es.md) | [F06](../../CATALOGUE.md#f06) · [R05](../../CATALOGUE.md#r05) · [F10](../../CATALOGUE.md#f10) · [F11](../../CATALOGUE.md#f11) · [F12](../../CATALOGUE.md#f12) · [F17](../../CATALOGUE.md#f17) · [R13](../../CATALOGUE.md#r13) · [R07](../../CATALOGUE.md#r07) · [R22](../../CATALOGUE.md#r22) · [R03](../../CATALOGUE.md#r03) | [JSON](theory/cases.json) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) |
| [Intermediación, movilidad y medición de redes](networks/README.es.md) | [F15](../../CATALOGUE.md#f15) · [C01](../../CATALOGUE.md#c01) · [C02](../../CATALOGUE.md#c02) · [C04](../../CATALOGUE.md#c04) · [C05](../../CATALOGUE.md#c05) · [C06](../../CATALOGUE.md#c06) · [C07](../../CATALOGUE.md#c07) | [JSON](networks/cases.json) · [Python](networks/rules.py) · [JavaScript](networks/rules.mjs) |
| [Entorno residencial y salud](health/README.es.md) | [C09](../../CATALOGUE.md#c09) · [C23](../../CATALOGUE.md#c23) · [C10](../../CATALOGUE.md#c10) · [C12](../../CATALOGUE.md#c12) · [C16](../../CATALOGUE.md#c16) · [C15](../../CATALOGUE.md#c15) · [C11](../../CATALOGUE.md#c11) | [JSON](health/cases.json) · [Python](health/rules.py) · [JavaScript](health/rules.mjs) |

## Interpretación de un contraste

En R13, una persona declara primero que 1 de sus amistades realiza una actividad y después que la cifra es 0. Puede haber cambiado la composición de la red, la conducta de la misma amistad o únicamente lo declarado. Los tres supuestos generan los mismos datos observados. Identificar a cada persona permite detectar sustituciones. Para distinguir cambios de conducta y de percepción se necesitan observaciones adicionales.

[R13](theory/README.es.md) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) · [JSON](theory/cases.json)

Los datos son sintéticos. Cada guía identifica los pasajes pertinentes y los supuestos. Las entradas y los resultados previstos se pueden cotejar con las funciones de Python y JavaScript de la misma carpeta. Las comprobaciones numéricas anteriores se conservan por separado.

```sh
python -B references/social-capital/studies/claims/check.py
```

[Python + Node.js](check.py) · [SQLite](../core/homophily.sql) · [Rust · R08](../ports/check.py) · [NetworkX](../core/networkx_check.py) · [05 · Python + JavaScript](../calculations/check.py)

<a name="coverage"></a>

## Cotejo de las fuentes de la versión 05

Se cotejaron 19 de las 28 obras principales con los textos. Quedan 9 pendientes. Los niveles reflejan el alcance del cotejo. La tabla muestra la situación en la revisión de la versión 05.

**A / B / C / D / E / F** · Edición completa / pasajes pertinentes / otra versión o fragmentos limitados / resumen / referencia o cita indirecta / sin verificar

Tras la publicación de la versión 05, Anthropic Claude Code cotejó la implementación con las fuentes. `claude-fable-5-2` utilizó `max` para la revisión inicial y `medium` solo para interrumpir el trabajo y documentar su estado. `claude-opus-5-6` utilizó `high` para ampliar el cotejo, examinar contraejemplos y emitir el dictamen final.

De las 28 obras principales, Fable realizó el primer cotejo de 7 y Opus el de 12. Opus verificó los hallazgos de esas 7 obras y cotejó también 3 de los 11 casos adicionales. [Contribuciones por versión](../../../../RESEARCH.md#es-05)

[05 · TSV](../review-05.tsv) · [05 · c83327f](https://github.com/MOW-Basoon/wom-research/tree/c83327f9821a6bbaa1b7ba86896f985e209d8e30)

| 05 | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 28 | 13 | 2 | 4 | 6 | 2 | 1 |
| +11 | 0 | 3 | 0 | 2 | 6 | 0 |

**D–F · 28** · F12 R03 C01 C02 C05 C07 C09 C15 C11

**D–F · +11** · R23 R24 R31/X03 R15 R32 F04 R28 R30

## Revisión de la versión 06 e implementación de la 07

La revisión de la versión 06 abarcó 28 obras. De 23 se consultó completa la edición indicada y de 4, otra edición o una parte. No se pudo consultar el texto de C09. A partir de las observaciones de esa revisión, la versión 07 vincula 120 argumentos con [reglas y casos](../arguments/README.es.md).

| Versión | Función | Herramienta · modelo · nivel de razonamiento |
|---|---|---|
| 06 | Implementación | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Revisión | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Reglas, casos, comprobaciones, notas, traducción y comprobación interna | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Revisión independiente | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Cambios tras la revisión | Anthropic Claude Code · `claude-opus-5-6` · `high` |

El mismo Claude revisó la versión anterior e implementó esta. El alcance de la revisión y los participantes de la versión 07 figuran en el [registro de investigación](../../../../RESEARCH.md#es).

Tras la tercera revisión, Opus introdujo correcciones y añadió la implementación de R08 en Rattle. En la versión publicada `03535d7`, la sesión principal de Codex y una sesión de apoyo comprobaron algunos cálculos, parte de la documentación y el código de R08 compatible con Rust. No recompilaron Rattle ni repitieron el cotejo íntegro de las fuentes. [Contribuciones por versión](../../../../RESEARCH.md#es-07)
