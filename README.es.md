# wom-research

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom-research es un repositorio abierto que compara cómo se expresan las afirmaciones de las ciencias sociales en distintos lenguajes de programación. Cada ejemplo especifica los supuestos y las unidades de observación.

[wom](https://github.com/MOW-Basoon/wom) · diseño del lenguaje  |  [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · redes de citación y similitud semántica

## Materiales de investigación

- [Relaciones sociales y salud](references/health-networks/README.es.md) · [34 obras y casos de prueba](references/health-networks/STUDIES.es.md) · [08](RESEARCH.md#es-08)
- [Medición e inferencia en redes sociales](references/social-capital/README.es.md)
- [Argumentos y contraejemplos ejecutables](references/social-capital/studies/claims/README.es.md)
- [120 argumentos de 28 obras](references/social-capital/studies/arguments/README.es.md)
- [Fuerza de los vínculos, restricción, recursos movilizables y homofilia](references/social-capital/studies/core/README.es.md)
- [Falta de respuesta y declaración explícita de que no se nominó a nadie](examples/01-advice/README.es.md)
- [Intentos de mediación declarados y centralidad de intermediación](examples/02-third-party/README.es.md)
- [128 obras y 3 correcciones](references/social-capital/CATALOGUE.md) · [RIS](references/social-capital/references.ris)

## Ejecución

Se requieren Python 3.10 o posterior y Node.js 18 o posterior. Este comando se ejecuta desde la raíz del repositorio y compara los resultados obtenidos con los previstos para datos sintéticos.

```sh
python -B references/social-capital/studies/claims/check.py
```

Se comparan argumentos de 28 obras en Python y JavaScript, con contraejemplos y explicaciones alternativas de las mismas observaciones. El caso de homofilia incluye implementaciones en SQLite y, de forma opcional, en Rust.

## Verificación y contribuciones

[Alcance de la revisión y participación de la IA](RESEARCH.md#es) · [Cómo contribuir](CONTRIBUTING.md#es) · [Citación](CITATION.cff) · [Licencias](LICENSING.md#es)

La distribución de las tareas de implementación y revisión varió según la versión.

- [01](RESEARCH.md#es-01) · OpenAI Codex · `gpt-6.3-astra` · `high` → `ultra`
- [02–08](RESEARCH.md#es-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [05](RESEARCH.md#es-05) · Anthropic Claude Code · `claude-fable-5-2` · `max`, `medium` (solo cierre y traspaso)
- [05–08](RESEARCH.md#es-05) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Traslado del repositorio](RESEARCH.md#es-transfer) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

Para citar un resultado, consulte la obra original y sus correcciones. Para citar el código, indique el identificador del commit y el del caso.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
