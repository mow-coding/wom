# Relaciones sociales y salud · Preguntas y reglas por estudio

[한국어](STUDIES.md) · [English](STUDIES.en.md) · [日本語](STUDIES.ja.md) · **Español** · [Português (Brasil)](STUDIES.pt-BR.md)

[Relaciones sociales y salud](README.es.md) · [Bibliografía](works.tsv) · [Definiciones](portable/spec.py) · [Casos de prueba](portable/examples.txt)

Cinco hijos que cumplen los criterios del estudio añaden cinco personas al tamaño de la red y un solo rol a su diversidad. La elección de la unidad modifica el resultado incluso con las mismas observaciones. Cada identificador H corresponde a una referencia. Presentamos ejemplos para 33 de las 34 entradas. Los identificadores y los códigos de salida son propios del proyecto. H17 es un contraejemplo basado en un resumen. H32 solo incluye datos bibliográficos.

Los argumentos aparecen en el orden de llamada. Antes de llamar a las funciones, compruébese que sean enteros de 0 a 10000. Salvo indicación contraria, los indicadores binarios usan 0 para no y 1 para sí. Los valores fuera del intervalo propio de cada regla devuelven 99 salvo que se indique otro código. El significado de la salida 0 varía según la regla.

## H01

**¿Cuánto aportan cinco hijos a la diversidad de roles?**

`h01(other_roles, children)` · pp. 9–11

Al número de otros roles (0–10) se suma 1 si al menos un hijo cumple el criterio de convivencia o contacto. Distintos números de hijos pueden dar el mismo total de roles. Este recuento por sí solo no explica el cambio cognitivo.

`h01(3, 5) → 4`

## H02

**¿Disminuyeron el contacto y la soledad en las mismas personas?**

`h02(paired, people, first, second, common)` · pp. 480–483 · Tablas 2, 4

Se indican el enlace individual entre mediciones, el tamaño N, las personas con menos contacto A, las que sienten menos soledad B y la intersección C. Si C cumple la desigualdad, se obtiene 1. En caso contrario, 0. Sin enlace, con muestra vacía o si A o B supera N, se obtiene 99. Las medias no determinan C.

`max(0, A + B − N) ≤ C ≤ min(A, B)`

`h02(1, 10, 7, 6, 2) → 0` · `h02(1, 10, 7, 6, 3) → 1`

## H03

**¿A qué escala pertenece la puntuación cognitiva?**

`h03(raw, score)` · Métodos · Tabla 2 · Nota

Se indica si la puntuación es directa y su valor. La puntuación directa de MoCA-SA (0–20) devuelve 0 porque falta la regla de conversión. Solo la estimación de MoCA (0–30) se clasifica en menos de 18, 18–22 y 23 o más, con códigos 1, 2 y 3. Estas categorías del estudio no permiten establecer un diagnóstico.

`h03(1, 15) → 0` · `h03(0, 18) → 2`

## H04

**¿El estado civil actual identifica la trayectoria conyugal?**

`h04(events, cause, married)` · Métodos · Tabla 2

Se introducen el número de disoluciones matrimoniales, la primera causa (ninguna 0, divorcio 1, viudez 2) y si hay matrimonio vigente. Se suma este indicador al doble de la causa para 0–1 sucesos o a 6 para varios. Una incoherencia entre número y causa da 99. Se pierde el orden de las disoluciones sucesivas.

`h04(2, 1, 1) → 7`

## H05

**¿Permite una razón reconstruir la estimación por variables instrumentales del contacto presencial y la cognición?**

`h05(rows_a, rows_b, same_sample, same_model, nonzero)` · Ecuaciones 1–3 · Tablas 3, 4

Los dos recuentos de filas deben ser positivos e iguales. Los tres indicadores siguientes exigen la misma muestra, la misma especificación y un denominador distinto de cero. Solo si se cumplen todas las condiciones se obtiene 1. En otro caso se obtiene 0, salvo una tabla vacía, que da 99. El número de filas no basta para reproducir la tabla 4.

`h05(4, 4, 0, 1, 1) → 0` · `h05(4, 4, 1, 1, 1) → 1`

## H06

**¿Varían las probabilidades predichas según la dirección de las visitas?**

`h06(incoming, outgoing)` · pp. 598–599, 601–605 · Tablas 2, 3 · Figura 1

Se indica si los familiares visitaron Corea y si los hijos visitaron el país de origen de su madre. La probabilidad predicha de ideación suicida materna se expresa en décimas de punto porcentual. El código 21 equivale al 2,1 %. La comparación ajustada entre grupos no identifica un efecto causal de las visitas.

`h06(1, 1) → 21`

## H07

**¿Puede cambiar la composición de la red de confidentes sin cambiar su tamaño?**

`h07(linked, before_n, after_n, shared)` · Métodos · Tabla 2

Se indica si se pudieron vincular las listas, los recuentos anterior y posterior y el número de personas en común. Listas idénticas dan 1, sustitución sin cambio de tamaño 2 y cambio de tamaño 3. Sin enlace o con solapamiento imposible se obtiene 0. La calidad de los vínculos requiere otra medida.

`h07(1, 3, 3, 0) → 2`

## H08

**¿Cómo se distingue la falta de devolución del cuestionario de la omisión de un ítem?**

`h08(interview, returned, eligible, answered)` · Tablas 2, 4, 6

Se indica si hubo entrevista, devolución, elegibilidad para el ítem y respuesta. La falta de devolución da 3. Tras la devolución, el ítem no aplicable da 2, la omisión de un ítem aplicable 4 y la respuesta 5. Sin entrevista o con datos incoherentes se obtiene 0. Esto no establece si los datos faltan al azar.

`h08(1, 1, 1, 0) → 4`

## H09

**¿A quién se cuenta como conviviente adicional en un hogar complejo?**

`h09(partner, child, extra)` · Tabla 1 · Notas b–f

Se indican pareja P, hijos propios C y otros convivientes E (ninguno 0, grupo de menor edad 1, adultos 2, ambos 3). La mezcla da 98. Sin P ni C, los códigos 1 y 2 de E se agrupan en el tipo 3. Hay que fijar el criterio para los 18 años por la discrepancia entre texto y tabla.

`P + C > 0, E ≤ 2 → 100P + 10C + E · P = C = E = 0 → 0`

`h09(0, 0, 1) → 3`

## H10

**¿Cuándo entra en el denominador el ítem sobre la pareja?**

`h10(others, answered, linked)` · Métodos · Ítems 1–13 · Tablas 1, 2

Al número de otros ítems válidos (0–4) se suma 1 solo si constan tanto la respuesta como el vínculo con la pareja. Con denominador cero no hay media definida. Asignar cero a las omisiones altera la media.

`h10(2, 1, 0) → 2` · `h10(2, 1, 1) → 3`

## H11

**¿El número de funciones de apoyo revela cuántas personas ayudan?**

`h11(functions, helpers)` · pp. 208–210

Se comparan las funciones cubiertas F (0–6) y las personas distintas H. Se supone una persona por función, con posibilidad de repetir. La condición inferior da 2 si es factible y 1 si no lo es. F fuera del intervalo da 0. La asignación es hipotética.

`F = H = 0 ∨ 1 ≤ H ≤ F ≤ 6`

`h11(4, 1) → 2`

## H12

**¿Cómo se codifican exactamente siete tipos de conducta desviada?**

`h12(kinds)` · pp. 264–265 · Tabla 1

Se conservan los recuentos de 0–6 y se agrupan los de 8–12 en 6. El criterio publicado de más de siete deja el 7 sin resolver, con código 98. La agrupación superior puede ocultar diferencias según las visitas.

`h12(7) → 98`

## H13

**¿Importa centrar antes o después de formar el producto?**

`h13(x, y, a, b)` · pp. 5–6 · §4.4 · Tablas 2, 3

Se introducen los indicadores de visita x e y de dos mediciones y las puntuaciones ficticias de autoestima a y b (0–10). En la primera medición se comparan el producto centrado U y el producto V de las variables centradas. A cada bloque de dos cifras se le resta 25 y se divide por 4. Error 9999. La diferencia por sexo requiere otra prueba.

`4U = 2(xa − yb) · 4V = (x − y)(a − b)`

`h13(1, 0, 5, 5) → 3525`

## H14

**¿Cómo se representa la vía del conflicto trabajo-familia a la depresión a través de la capacidad para descansar?**

`h14(female, reverse)` · pp. 39–42 · Tablas 2–5

Se indican el grupo de mujeres F y la inversión de signo R. Se multiplica el producto de coeficientes por 10⁶ y se suma 100000. Para las mujeres se añade 1000000 porque el intervalo publicado incluye el cero. Error 9999999. La inversión es hipotética. La muestra reúne a 303 personas, no a 303 parejas.

`100000 + 1000000F + (1 − 2R)(423 − 363F) × 135`

`h14(1, 0) → 1108100`

## H15

**¿Qué vínculos revelan tres actividades en un lugar de reunión?**

`h15(yes, unknown)` · pp. 256–259 · Nota 2 · Tabla 2

De seis tipos de actividad se cuentan los confirmados y los desconocidos en un lugar. Tres o más confirmados dan 2. Si ni contando los desconocidos se llega a tres, se obtiene 1. Si hay duda, 3. Una suma superior a seis da 0. El recuento por lugar no identifica pares de personas cercanas.

`h15(2, 1) → 3`

## H16

**¿Cumplir 26 años determina la cobertura del seguro?**

`h16(months, enrolled)` · pp. 4–7 · Tablas 3, 4

Se introducen la edad en meses y la cobertura. Por debajo de 312 meses se asignan 1 y 2, desde los 312 se asignan 3 y 4. Los pares indican cobertura. Un indicador inválido da 0. El análisis del uso de servicios de salud mental debe distinguir elegibilidad y cobertura efectiva.

`h16(312, 0) → 3`

## H17

**¿Pueden coexistir un apoyo y unas exigencias elevados en la pareja?**

`h17(support, demand)` · Capítulo 8 · Resumen

Solo se consultó el resumen. En este contraejemplo, apoyo y exigencias se codifican como bajos 0 o altos 1. Apoyo bajo da 4, solo apoyo alto 1 y ambos altos 6, al solaparse dos descripciones. Los códigos son nuestros. Falta verificar la clasificación del capítulo.

`h17(1, 1) → 6`

## H18

**¿Quien descansa a solas prefiere hacerlo así?**

`h18(alone, prefers)` · pp. 61–63 · Tablas 1, 2

Se indica si se suele descansar a solas y si se prefiere hacerlo así. El 2 indica dato desconocido. Se devuelve 0 con compañía, 1 a solas sin preferirlo, 2 a solas por preferencia y 98 si no se puede determinar. La compañía no revela la preferencia.

`h18(1, 1) → 2`

## H19

**¿Incluye el cero el intervalo del efecto indirecto a través de la capacidad para descansar?**

`h19(lower, upper)` · pp. 36–38, 51–52 · Tabla suplementaria 1

Se transforman en enteros los límites inferior y superior del intervalo bootstrap del 95 % según la fórmula. Se obtiene 1 si es negativo, 2 si incluye cero, 3 si es positivo y 0 si es inválido. Los datos transversales no establecen el orden temporal.

`z = 1000x + 1000, −1 ≤ x ≤ 1`

`h19(1000, 1060) → 2`

## H20

**¿Qué período sirve de referencia para comparar los síntomas depresivos por sexo en torno a la viudez?**

`h20(direction, months)` · [`nested`](contrasts/limits/nested.py) · pp. 1022–1030 · Tablas 2, 3

Se indica matrimonio continuado 0, antes de la pérdida 1 o después 2 y la distancia en meses. Las decenas indican dirección y las unidades el intervalo, de 1 a 4 por orden de proximidad. Matrimonio continuado con cero meses da 0, el mes del suceso 98 y las contradicciones 99.

`1–12 → 1 · 13–36 → 2 · 37–84 → 3 · ≥85 → 4`

`h20(1, 36) → 12` · `h20(1, 37) → 13` · `h20(2, 84) → 23`

Los autores señalan un cambio significativo del coeficiente temporal del año anterior a la pérdida entre los modelos 1 y 2 (0,334 → −0,040, p < 0,05). Los valores impresos dan una razón absoluta aproximada de 2,106. Entre 2 y 3 no hallaron cambios significativos para los dos períodos posteriores a los tres años de la pérdida ni para la interacción con el indicador de mujer pasados siete años. Para las mujeres en 7→8, el texto excluye el período de más de tres y hasta siete años antes de la pérdida, pero el paréntesis indica p < 0,05. En 32 comparaciones de 2→3, 5→6 y 7→8, el radicando de la fórmula impresa es negativo. No pudimos reproducir esos estadísticos. Esto no permite concluir que los cambios carezcan de significación. Para los hombres en 5→6, los autores señalan un cambio significativo solo más de siete años antes de la pérdida. Para las mujeres en 7→8 indican p < 0,001 en los demás períodos previos y significación tras la pérdida solo en el primer año (p < 0,05).

## H21

**¿Cómo se codifica vivir a solas al estudiar el cambio cognitivo?**

`h21(partner, extra)` · p. 97 · Métodos · Tabla 2

Se distingue la convivencia con la pareja P y con otras personas E. Un dato desconocido 2 da 98. Vivir a solas da 0. Las diferencias de nivel cognitivo inicial y de tasa de cambio son parámetros distintos.

`2P + E`

`h21(0, 1) → 1`

## H22

**¿Basta la edad de los nietos para clasificar la convivencia?**

`h22(child, youngest, oldest)` · pp. 9–10, 14 · Tabla 2

En hogares con nietos se indica si convive algún hijo y las edades mínima y máxima de los nietos en años cumplidos. Sin hijo conviviente se obtiene 0. Con hijo, todos menores de 18 dan 1 y todos de 19 o más dan 2. Los 18 años o la mezcla de grupos quedan en 98. Edades invertidas dan 99.

`h22(1, 18, 18) → 98`

## H23

**¿Un mayor acuerdo siempre eleva la puntuación de capacidad para descansar?**

`h23(item, choice)` · p. 90 · Apéndice 1

Se indican la posición en el apéndice (1–19) y la respuesta impresa c (1–5, máximo acuerdo 1). Para los seis ítems negativos de abajo se conserva c y para los demás se usa 6−c. Repetir la operación en datos recodificados puede invertir el sentido.

`7, 9, 11, 12, 15, 19`

`h23(7, 1) → 1`

## H24

**¿Cómo se combinan las cuatro dimensiones de la capacidad para descansar?**

`h24(autonomy, detachment, anxiety, resources)` · pp. 18–22, 47 · Apéndice 2

Se introducen las sumas de autonomía A, desconexión D, ansiedad X y acceso a recursos R de una misma persona con los 19 ítems completos. Se divide el numerador devuelto por 19. Las sumas no permiten verificar la identidad ni la integridad de las respuestas.

`A + D + (18 − X) + R · 8 ≤ A ≤ 40 · 3 ≤ D, X ≤ 15 · 5 ≤ R ≤ 25`

`h24(16, 15, 15, 25) → 59`

## H25

**¿Cuánto varían las estimaciones sobre el seguro para personas con limitaciones funcionales según el modelo?**

`h25(linear, quadratic, cubic, quartic, local_fit)` · p. 142 · Tabla 8

Se introducen las estimaciones lineal, cuadrática, cúbica, cuártica y lineal local multiplicadas por 10000. Se devuelve el máximo menos el mínimo en la misma escala. El cero es un valor estimado. El rango no es un intervalo de confianza.

`h25(79, 450, 1090, 1252, 932) → 1173`

## H26

**¿Una puntuación mayor tras la jubilación indica mejor salud?**

`h26(measure, sign_code)` · pp. 12, 21–22 · Tabla 5

Se indican ejercicio 0, depresión 1 o salud autopercibida 2 y luego sin cambio 0, aumento 1 o descenso 2. Se devuelve sin cambio 0, favorable 1 o desfavorable 2. El aumento es favorable para el ejercicio y desfavorable en ambas escalas de salud. Solo se compara la dirección.

`h26(1, 1) → 2`

## H27

**¿Cuándo difieren el parentesco y la pertenencia al hogar?**

`h27(kin, home)` · pp. 208–213

Se indican parentesco y convivencia. Se suma 1 si se vive por separado y 2 si no hay parentesco. El 3 indica que se está fuera de ambos ámbitos. Esta distinción se inspira en una reseña y no mide el apoyo familiar efectivo.

`h27(0, 1) → 2`

## H28

**¿Qué contactos cotidianos cuentan como vínculos sociales?**

`h28(kin, home, business)` · p. 388 · Figura XII-19 · Nota 2

Se indican parentesco, convivencia y contacto exclusivamente laboral. Los dos últimos admiten desconocido 2. Se asigna 1 a familiares no convivientes, 2 a no familiares con contacto extralaboral, 0 a exclusiones y 99 si falta información necesaria. Contacto y aislamiento percibido pueden diferir.

`h28(0, 2, 1) → 0`

## H29

**¿Cómo se relacionan el descanso declarado y la posibilidad de descansar?**

`h29(enough, barrier, first, second)` · pp. 240–241 · Figura VII-26 · Tabla VII-2

Descanso suficiente e interferencia se codifican con 0 o 1. Autonomía y recursos usan 1–5 y solo estos ítems admiten 0 por omisión. Primero se rechazan valores fuera de rango con 99. Descanso suficiente da 1. En caso contrario, si hay interferencia y dos respuestas válidas, se suma 2 al número de respuestas 4–5. Insuficiente 2, limítrofe 3, en riesgo 4. Sin clasificar 0.

`h29(1, 0, 0, 3) → 1` · `h29(1, 0, 6, 3) → 99` · `h29(0, 1, 0, 3) → 0`

Si se declara descanso suficiente pero se desconoce la interferencia, [`printed`](contrasts/trends/contrasts.py) sigue el orden de clasificación y devuelve descanso suficiente. El control de entrada [`diagnose`](portable/validation.py) exige ambos indicadores y registra un dato faltante. No se sustituye un indicador desconocido por 0 al llamar a la función común.

## H30

**¿Cuántos confidentes viven fuera del hogar?**

`h30(complete, named, home, shared)` · p. 69 · Nota 5 · pp. 95, 110

Se indican la integridad de las listas, las personas nombradas (máximo 5), los convivientes y las personas en común. Del total nombrado solo se resta la intersección. Listas incompletas o intersección imposible dan 99. Los vínculos más allá del límite quedan sin observar.

`h30(1, 4, 3, 2) → 2`

## H31

**¿Cuándo son insuficientes tanto la autonomía como los recursos?**

`h31(autonomy, means)` · pp. 133, 228–229

Se indican las respuestas sobre autonomía y acceso a medios (1–5). Si ambas son al menos 4, hay riesgo 2. En otro caso, 1. Más de 5 da error 0. Una omisión 0 da indeterminado 3. H29 usa criterios distintos. Los recuentos no identifican a las mismas personas.

`h31(4, 4) → 2` · `h31(4, 3) → 1`

## H32

**¿Qué medidas de red utiliza el capítulo sobre envejecimiento?**

pp. 341–366

Solo se comprobó la referencia bibliográfica y el intervalo de páginas. Sin el texto del capítulo quedan pendientes las medidas, las entradas, las salidas y la implementación.

## H33

**¿La misma compañía implica el mismo significado del descanso?**

`h33(companion, present, missing)` · Capítulo 2 · Figuras 2-1, 2-2

Se indican la compañía principal (1–6), las dimensiones confirmadas P y las desconocidas M. Ocio, comunicación íntima y participación social pueden coexistir. Las decenas dan el mínimo P y las unidades el máximo P+M, hasta 3. La compañía no determina las dimensiones.

`h33(1, 2, 1) → 23`

## H34

**¿Un hogar más numeroso implica una composición relacional distinta?**

`h34(partner, child, other)` · Métodos · Tabla 10.2 · Tabla suplementaria A10.2

Se indica la presencia de pareja P, hijos propios C y otros convivientes O. A 1 con pareja o 5 sin ella se suman C y el doble de O. Indicadores inválidos dan 0. El tamaño del hogar o los ingresos pueden variar dentro de un tipo.

`5 − 4P + C + 2O`

`h34(0, 1, 1) → 8`

---

[08 · Contribuciones](../../RESEARCH.md#es-08)

- Redacción y traducción · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- Revisión de la investigación previa a la publicación · Anthropic Claude Code · `claude-opus-5-6` · `high`

Las traducciones aún no han pasado una revisión independiente.
