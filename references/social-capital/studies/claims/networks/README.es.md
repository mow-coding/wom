# Medición de las oportunidades de intermediación, el estatus y la movilidad

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Intermediación, movilidad y salud](../../applied/README.es.md)

Cada sección presenta un argumento de la bibliografía y un contraste con datos sintéticos diseñado para este proyecto. Se examinan las consecuencias de modificar un supuesto. No se han vuelto a estimar los modelos con los datos originales.

En la revisión de la versión 06 se cotejaron las siete obras con sus textos. No se pudo consultar el apéndice en línea de C02. El alcance de la revisión y los participantes de la versión 07 figuran en el [registro de investigación](../../../../../RESEARCH.md#es). Otros argumentos figuran en [Argumentos de 28 obras](../../arguments/README.es.md).

<a name="f15"></a>

## [F15](../../../CATALOGUE.md#f15) · Vínculos y actos de intermediación

Stovel y Shaw sostienen que dos personas que ya se conocen pueden recurrir a la intermediación para un nuevo fin. El papel del intermediario puede persistir tras agotarse una oportunidad concreta. (pp. 141, 145–146)

`opportunities` · Para una misma díada se distinguen los proyectos posibles, la colaboración directa antes y después y las presentaciones realizadas. Si quienes colaboraban en A empiezan a colaborar en B, se agota la oportunidad en B y permanece la de C. El cambio también puede ocurrir sin presentación. Observar la red en dos momentos no basta para identificar el acto de intermediación.

<a name="c01"></a>

## [C01](../../../CATALOGUE.md#c01) · La U invertida y el intervalo observado

La centralidad de vector propio de las empresas de inversión y distribución cinematográfica del año anterior se asoció con la asistencia media por estreno. Se informó de una relación positiva en el primer período y de una U invertida en el segundo. (pp. 264–268, 276–278)

`support` · Con los coeficientes del segundo período, las pendientes de 2,15x − 2,54x² en los extremos indican un máximo interior en el intervalo observado [0; 0,861] de la tabla 3 y un descenso continuo en el intervalo hipotético [0,5; 1]. Si el desfase no es de 1 año, se suspende el cálculo. Solo dos empresas superan el máximo de 0,423 y ambos coeficientes alcanzan únicamente el nivel p < 0,10, por lo que el máximo no sirve como umbral sectorial. La diferencia entre los dos períodos se [compara por separado](../../arguments/README.es.md#c01).

<a name="c02"></a>

## [C02](../../../CATALOGUE.md#c02) · Estatus individual e historial del equipo

Tanto el estatus derivado del orden de los créditos como las nominaciones previas del equipo se asociaron con la nominación del intérprete. (pp. 36–39, 43)

`billing` · En cada película de los 5 años previos se cuentan los arcos desde quienes aparecen más tarde en los créditos hacia quienes figuran antes. Extender a los repartos anteriores la restricción de los 10 primeros papeles puede reducir de 10 a 9 el grado de entrada de quien encabeza el reparto. Si los recuentos de colegas de reparto y guionistas con nominaciones previas y el indicador correspondiente de dirección pasan de 0 a 1, la diferencia condicional en el logaritmo de los momios es de 1,746. Contar arcos no reproduce la centralidad alfa. La selección del equipo sigue siendo una explicación posible.

<a name="c04"></a>

## [C04](../../../CATALOGUE.md#c04) · Valoraciones recibidas y primera interrupción de los estudios

Una mayor suma de las valoraciones de cercanía otorgadas por quienes señalaron al estudiante como persona de consulta se asoció con un menor riesgo instantáneo estimado de primera interrupción. (pp. 36–41)

`retention` · Dos nominaciones pueden sumar 5 o 2 puntos. A igualdad de covariables, la razón de riesgos instantáneos respecto a una puntuación de 0 es exp(−0,103 × suma). Si falta una valoración, solo se conserva el recuento. Interrumpir los estudios en el segundo semestre y retomarlos después da el mismo tiempo de análisis que continuar hasta el fin del seguimiento en el segundo semestre. Solo este último caso presenta censura por la derecha.

<a name="c05"></a>

## [C05](../../../CATALOGUE.md#c05) · Ámbitos de la búsqueda de ayuda

Las alumnas que recibieron más nominaciones variaron según se tratara de problemas académicos o de relaciones entre compañeras. (pp. 926–927, 930–931)

`nominations` · En cada lista, el índice de la fila identifica a quien nomina y los elementos identifican a las personas nominadas. Se ordenan los recuentos positivos sin saltar posiciones tras un empate. Aunque difiera el primer puesto, las 2 primeras posiciones pueden incluir a las mismas dos alumnas. La regla de ordenación es nuestra. Las nominaciones no acreditan la prestación de ayuda.

<a name="c06"></a>

## [C06](../../../CATALOGUE.md#c06) · Movilidad estudiantil e intercambio de conocimientos

La movilidad internacional del alumnado sirve para estudiar el centro y la periferia de las redes de conocimiento. Se distinguen el volumen de estudiantes y la posición en la red. (pp. 73–79, 82–86)

`destinations` · En una matriz sintética completa las filas indican orígenes y las columnas destinos. Con un umbral de 5 estudiantes, un destino que recibe a 12 desde 1 origen que supera o iguala el umbral puede tener 0 o 1 caminos de dos pasos a través de ese origen. Se excluyen los retornos. Este recuento no estima la centralidad beta ni demuestra transferencia de conocimientos o un aumento de la desigualdad.

<a name="c07"></a>

## [C07](../../../CATALOGUE.md#c07) · Movilidad y delimitación espacial

En los registros de mudanzas en los que solo figura la persona cabeza de hogar hay distritos con numerosas entradas y salidas. El registro no determina si esa persona vive sola. (pp. 97–99, 103–107)

`moves` · Se excluyen las mudanzas dentro de un distrito y las que incluyen a otros miembros del hogar. Entre distritos de una misma ciudad, 9 entradas y 11 salidas dan un saldo de −2. Al incluir 5 entradas externas el saldo pasa a +3. El saldo de estos registros no mide el cambio demográfico total.

---

[Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

El comando se ejecuta desde la raíz del repositorio. Se contrastan por separado ambas implementaciones con los resultados previstos para 36 casos. La tolerancia absoluta es de `1e-12`. Se usa `null` cuando no se dispone de un resultado e `invalid` para entradas fuera del dominio especificado.

```sh
python -B references/social-capital/studies/claims/networks/check.py
```

- [Implementación, comentarios, traducción y comprobaciones internas de la versión 06](../../../../../RESEARCH.md#es-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisión de la versión 06 e implementación de la 07](../../../../../RESEARCH.md#es-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisión independiente de la versión 07](../../../../../RESEARCH.md#es-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
