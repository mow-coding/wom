# Relaciones sociales y salud

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

¿Vivir a solas basta para determinar si una persona está socialmente aislada? Preguntar con quién convive, con quién habla de asuntos importantes y a quién puede pedir ayuda permite observar vínculos distintos. Comparamos a quién cuenta cada estudio y qué conclusiones quedan en suspenso cuando falta una respuesta.

[Preguntas y reglas por estudio](STUDIES.es.md) · [34 referencias](works.tsv) · [Cotejo de citas](citation-map.tsv) · [08](../../RESEARCH.md#es-08)

Se consultaron los textos o las páginas pertinentes de 32 de las 34 obras. H17 presenta un contraejemplo basado en el resumen. H32 solo tiene ficha bibliográfica. H28, H29 y H32 carecen de un recuento separado de citas. Para reproducir los resultados empíricos también harían falta los datos originales y los procedimientos de estimación.

## [H29](STUDIES.es.md#h29) · Cuando falta una respuesta sobre el descanso

H29 recibe dos indicadores, uno de descanso suficiente y otro de interferencia con el descanso, y las respuestas a dos ítems sobre la capacidad para descansar. Los ítems se codifican de 1 a 5. El 0 indica falta de respuesta.

```python
from runpy import run_path

h29 = run_path("references/health-networks/portable/spec.py")["h29"]
assert h29(1, 0, 0, 3) == 1
assert h29(0, 1, 0, 3) == 0
assert h29(1, 0, 6, 3) == 99
```

En el primer caso basta la declaración de descanso suficiente. En el segundo falta una respuesta necesaria. En el tercero se rechaza un valor fuera del intervalo antes de clasificar. Cuando se desconoce si hubo interferencia, el diagnóstico de los datos de entrada señala un dato faltante. La regla publicada permite clasificar el caso si la persona declara haber descansado lo suficiente.

[`printed`](contrasts/trends/contrasts.py) · [`diagnose`](portable/validation.py)

## [H20](STUDIES.es.md#h20) · Cambios de coeficiente entre modelos

En el año previo a la pérdida del cónyuge, el coeficiente pasa de 0,334 en el modelo 1 a −0,040 en el modelo 2. Los autores informan de un cambio significativo. El cambio de asteriscos por sí solo no permite deducirlo. En 32 de 40 comparaciones, el radicando de la fórmula impresa sigue siendo negativo aun al tener en cuenta el redondeo. En el caso de las mujeres, entre tres y siete años antes de la pérdida, la exclusión que indica el texto contradice el valor p entre paréntesis.

[H20-tests.tsv](contrasts/limits/H20-tests.tsv) · [check.py](contrasts/limits/check.py)

## Cómo repetir las comprobaciones

Ejecute los comandos desde la raíz del repositorio con Python 3.10 o posterior y Node.js 18 o posterior. Por defecto se ejecutan Python, JavaScript y SQLite. Algunas comprobaciones de herramientas adicionales cotejan resultados guardados.

```sh
python -B references/health-networks/check.py
python -B references/health-networks/contrasts/limits/check.py --study H20
```

## Programas y alcance de las comprobaciones

- [Python, JavaScript, SQL, R, Julia, Rust, C#, Java](portable/) · Se implementó una regla por obra para 33 obras en ocho lenguajes. De los 1.171 casos por lenguaje, 281 tienen resultados esperados definidos a mano. Las versiones parten de una expresión común. Su concordancia no garantiza que la interpretación sea válida. [281](portable/examples.txt) · [check.py](portable/check.py) · [run.json](portable/run.json)
- [Python, JavaScript](rules/coverage.tsv) · Las implementaciones separadas en Python y JavaScript abarcan 87 reglas y 573 casos comunes. Se distingue la evidencia usada para formular la regla de la edición cotejada posteriormente. Otras pruebas examinan modelos de estudios concretos y casos límite a partir de respuestas individuales. [573](rules/examples.jsonl) · [H01–H34](STUDIES.es.md)
- [Rattle](ports/) · [Lean](proofs/) · Se cotejan ejecuciones guardadas de Rattle. Una prueba opcional ejecuta el subconjunto compatible con Rust. Los teoremas de Lean se cumplen bajo los supuestos y las definiciones que se especifican. `python -B references/health-networks/check.py --rust`

### Requisitos para las ejecuciones opcionales

Ejecute cada comando por separado desde este directorio. Sustituya las expresiones entre signos de menor y mayor por las rutas de las herramientas disponibles.

| Comando | Entorno de prueba |
|---|---|
| `python -B portable/check.py --julia <julia>` | Ejecutable de Julia 1.10.14 |
| `python -B portable/check.py --webr <npm-project>` | Directorio de un proyecto npm con webR 0.6.1 y Node.js 24 |
| `python -B portable/check.py --native` | Rust estable y el compilador de C# de .NET Framework 4 en Windows |
| `python -B portable/check.py --java` | Docker con la imagen local de JDK 21 especificada en el código de comprobación |
| `python -B proofs/check.py --lean <lean>` | Ejecutable de Lean 4.8.0. Se comprueban 26 teoremas, 566 cálculos y cinco variantes con errores deliberados. |
| `python -B ports/check.py --stage0 <rattle> --program main.rt` | Linux con la revisión indicada del código fuente y AnTT ya compilado. Se compilan y ejecutan 148 casos sin demostrar contratos. |

[Lean](proofs/run.json) · [Rattle](ports/run.json) · [stage0](ports/check.py) `--unproved`

## Localización de las citas e identificación de las obras

Las 1.545 entradas impresas dan lugar a 1.543 claves tras agrupar dos pares duplicados dentro de sus respectivas listas. De las 137 entradas cuyo uso no pudo confirmarse, nueve son coincidencias provisionales. Cada código indica una posición en una lista. La ausencia de un identificador o de una nota no demuestra que la obra nunca se haya citado.

H01-001 identifica la primera entrada de la lista de H01. Hay 653 entradas con DOI o PMID. Una misma obra puede aparecer en estudios distintos aun después de agrupar los duplicados en cada lista.

[citation-map.tsv](citation-map.tsv) · [citation-counts.tsv](citation-counts.tsv)

## [wom · 08](../../RESEARCH.md#es-08)

- Implementación, traducción y comprobaciones internas · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- Tres rondas de revisión independiente previas a la publicación · Anthropic Claude Code · `claude-opus-5-6` · `high`

Después de la tercera revisión se incorporaron las pruebas estadísticas descritas por los autores y se añadieron contraejemplos. La edición pública y las traducciones se comprobaron internamente. No consta una revisión académica ni lingüística por especialistas humanos.
