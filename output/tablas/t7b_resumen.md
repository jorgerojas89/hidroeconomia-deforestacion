# T7b · Resumen de los análisis exploratorios A1–A7

16 de diciembre de 2026. Especificación `ESPEC_T7b.md`, subida antes de estimar (commit `386e4bf`, rama `tesis-2.0`). Son análisis exploratorios, propuestos después de ver T7: no cambian la especificación ni el criterio de 4.5, y sus p se leen como familia. b1 = efecto en filo, en pp de FC por punto de bosque 2000 perdido (acumulado). Primer p: convencional (CRV1, G − 1 gl); segundo: WCR de Webb. Todo se corrió como estaba escrito; única exclusión anotada: Ituango (2 años) queda fuera de A3.

## Qué dice cada análisis

| | Resultado (acumulado; los flujos no dan nada en ningún análisis) | Problema |
|---|---|---|
| **A1** Tendencias propias | b1 pasa de −1,07 a **−4,43 (0,046 / 0,017)**; embalse b1 + b2 = +4,33 (0,13 / 0,27). Pero las tendencias se llevan el **95,5 %** de la variación del acumulado: queda solo la curvatura (aceleración o frenada de cada cuenca) | 3.1 |
| **A2** Diferencias largas (16 unidades, 5 filo) | b(ΔD) filo = **+0,55** (HC1 0,35; WCR 0,23): signo contrario. Sin Miel I igual. Río Grande sube 41 pp de FC (capacidad mal declarada) | 3.1 |
| **A3** Sensibilidad hidrológica | El FC de filo casi no responde a la lluvia: mediana de la pendiente 0,07 pp por 1 % de anomalía (embalse 0,34); solo Pajarito y San Francisco con pendiente significativa. Con el caudal: embalse 2–49 pp por unidad de ln Q (mediana 28); filo cerca de 0 salvo Pajarito. **El efecto está en las centrales no sensibles:** filo no sensible −4,59 (0,021 / 0,16); filo sensible −0,96 (0,17 / 0,69) | 3.2 |
| **A4** Aleatorización y efecto mínimo detectable | p de aleatorización de b1 = **0,15** (5.000 permutaciones). Efecto mínimo detectable: 1,2 (2,8 × ee), 1,3 (t de 9 gl), 2,2 (bootstrap), 2,0 (aleatorización) → **≈ 2,2 pp**: el −1,07 es la mitad de lo detectable. La literatura (Bosch y Hewlett 1982, traducida con la pendiente FC–caudal de filo) implica **+0,005 a +0,019 pp** (medianas de filo): positivo y entre 60 y 220 veces más chico que −1,07 | 3.3 |
| **A5** Peso de las centrales | Ponderado por MW: b1 = **+0,98** (0,15 / 0,50). Sin < 1 MW: −0,54 (0,13 / 0,28). Sin < 10 MW (6 filo): **−0,07** (0,95 / 0,95). Pajarito concentra el 67 % de la variación que identifica b1 (sin ella, b1 = −3,15); sin Río Grande, −0,43. **San Francisco no tiene error de capacidad:** 135 MW declarados y generación horaria máxima de 135–150 MW en 21 de 24 años; su FC de 0,23 es real (opera a plena carga solo parte del tiempo) | 3.4 |
| **A6** Hidrología directa (19 unidades, 351 unidad-año) | (a) Escorrentía: **+0,39** pp por punto (0,09 / 0,16), con lluvia +0,44 (0,13 / 0,09): el signo esperado, débil. (b) Fracción del caudal en meses secos: todas +0,06 (0,37 / 0,45); filo **+0,15** (0,05 / 0,14), signo contrario al esperado; embalse 0. Ojo: en 8 unidades el caudal de XM es de la cuenca total o de otra cuenca anidada, no de la captación; el hueco del Chinchiná quita 20 unidad-año | 3.7 y mecanismo |
| **A7** Peores meses (filo) | p10 del FC mensual **−0,74** (0,047 / 0,11); mínimo **−1,22** (0,08 / 0,18); referencia, FC anual en la misma muestra −0,55 (0,09 / 0,18). En proporción a la media, el efecto en el mínimo es unas 5 veces el del promedio. Sin meses sin registro: p10 −0,52 (0,17 / 0,72), mínimo −0,74 (0,016 / 0,20). Ninguno pasa el bootstrap | 3.2 |

## Lectura frente a la evaluación

- **3.1 (tendencia):** no se resuelve a favor. Con tendencias propias el signo se mantiene, pero lo identifica el 4,5 % de la variación (curvatura), y en diferencias largas el signo se invierte. El acumulado no distingue deforestación de otra tendencia por central.
- **3.2 (el FC de filo no es hidrológico):** **confirmado y agravado.** El FC de casi todas las centrales a filo no responde a la lluvia ni al caudal, y el coeficiente negativo sale justo de las que no responden: es difícil que sea un efecto que pase por el agua. A7 sugiere algo en la cola baja, sin pasar el bootstrap.
- **3.3 (pocos grupos):** la aleatorización (0,15) queda entre el p convencional (0,03) y el bootstrap (0,29). El diseño solo detectaría efectos de unos 2 pp por punto, y la hidrología forestal predice efectos anuales cientos de veces menores. "No significativo" aquí significa "sin potencia para el tamaño plausible".
- **3.4 (influencia):** **el −1,07 lo producen las microcentrales.** Con las centrales por encima de 10 MW o ponderando por capacidad desaparece o cambia de signo. San Francisco queda descartada como error de datos; sigue concentrando la valoración porque es grande.
- **3.7 (embalses):** apoyo débil. La escorrentía sube con la deforestación (signo esperado, p 0,09–0,16), y b1 + b2 es positivo con tendencias (+4,3) y ponderado (+1,96; 0,01 / 0,25), pero nada pasa el bootstrap y la fracción seca no baja.

## ¿Sostiene el encuadre de la sección 5?

**Sí, y lo refuerza en los puntos 2 y 3.** (1) La base replicable no cambia. (2) El efecto de 2019 no se confirma: ahora además se sabe que depende de las microcentrales y del tratamiento de la tendencia. (3) Las centrales a filo de la muestra no están limitadas por el agua: A3 lo muestra unidad por unidad y añade que el efecto estimado está en las que no responden a la hidrología. (4) "Más agua en los embalses" queda como hipótesis compatible con los datos (escorrentía al alza), no como resultado.

Hay dos advertencias para el texto. A1 da un coeficiente más negativo y con p bootstrap de 0,017: hay que reportarlo y explicar por qué no se lee como confirmación (identificación por curvatura, en contra A2, A3 y A5). Y con más de 200 pruebas nuevas, algunas p < 0,05 aparecen por azar.

Para avanzar, lo que más ayuda es la muestra ampliada (B1, más potencia y más centrales a filo de más de 10 MW) y la disponibilidad de XM (B3) para separar las paradas del agua.

Tablas: `t7b_a1_tendencias`, `t7b_a2_*`, `t7b_a3_*`, `t7b_a4_*`, `t7b_a5_*`, `t7b_a6_*`, `t7b_a7_peores_meses`. Figuras: `t7b_a2_diferencias_largas.png`, `t7b_a3_pendientes.png`, `t7b_a4_aleatorizacion.png`.
