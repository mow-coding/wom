# Falta de respuesta y declaración explícita de que no se nominó a nadie

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../../README.es.md) · [TSV](responses.tsv) · [Python](advice.py) · [JavaScript](advice.mjs) · [Perl](advice.pl) · [SQLite](advice.sql) · [SQL DDL](schema.sql)

En una encuesta sobre la búsqueda de consejo, A nombra a B y C, y D nombra a B. B declara que no pidió consejo a nadie y C no responde. B recibe 2 nominaciones observadas y podría recibir 3 si C respondiera. C ya ha recibido una nominación.

| member | outgoing | incoming_observed | incoming_upper |
| --- | ---: | ---: | ---: |
| A | 2 | 0 | 1 |
| B | 0 | 2 | 3 |
| C | UNKNOWN | 1 | 1 |
| D | 1 | 0 | 1 |

La primera columna del archivo TSV de dos columnas define la lista de participantes. Los identificadores distinguen mayúsculas y minúsculas y admiten letras ASCII, dígitos, guiones y guiones bajos. `NONE` y `UNKNOWN` se reservan en cualquier combinación de mayúsculas y minúsculas y solo se aceptan en mayúsculas como respuestas. Las nominaciones repetidas se cuentan una vez. Se rechazan las filas vacías, los espacios, las autonominaciones, las nominaciones ajenas a la lista y las respuestas incompatibles.

## Ejecución

`member\tadviser` · LF / CRLF

Se requieren Python, Node.js y Perl. SQLite se ejecuta mediante la biblioteca estándar de Python. Cada implementación verifica 5 entradas válidas y rechaza 16 no válidas.

```sh
python -B examples/01-advice/check.py
```

[NetworkX](compare_networkx.py) · [Alcance de la revisión y participación de la IA](../../RESEARCH.md#es)

[Implementación y revisión](../../RESEARCH.md#es-01) · OpenAI Codex · `gpt-6.3-astra` · La sesión principal pasó de `high` a `ultra`. Las tres sesiones de apoyo utilizaron `ultra`.
