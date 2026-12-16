# T8 · Especificación de la sensibilidad de Pajarito, del intervalo bootstrap de la valoración y del diagnóstico de horas a plena carga

Tesis 2.0 · 16 de diciembre de 2026 · escrita **antes de estimar** cualquiera de los tres cálculos y **después de ver los resultados de T7 y T7b**. Son exploratorios: no cambian la especificación principal de 4.5 ni su criterio.

## 1. Sensibilidad de Pajarito

**Origen.** Al escribir el capítulo 3 se encontró que la unidad PAJARITO de XM cambia de composición: hasta el 4-nov-2018 es solo Pajarito I (4,9 MW; cuenca de 9.936 ha) y después es Pajarito I + II (13,2 MW). El panel usa la unión de las dos cuencas (21.938 ha) en todos los años. Pajarito aporta el 67 % de la variación que identifica b1 en la medida acumulada (T7b, A5).

| Elemento | Definición |
|---|---|
| Modelo | El principal de 4.5, sin cambios: efectos fijos de unidad y año, lluvia, trasvases de Miel I, errores por sistema A |
| Medidas | Las tres, en modelos separados |
| Variante P1 | Pajarito solo en 2002–2017; se excluyen sus años 2018–2024 |
| Variante P2 | Pajarito como dos unidades con efecto fijo propio: 2002–2017 y 2019–2024. Se excluye 2018 (cambia de composición en noviembre). Las dos siguen en el sistema Porce III |
| Deforestación | La del panel (unión de las dos cuencas) en las dos variantes |
| Se reporta | b1, b2 y b1 + b2, con p convencional (t, G − 1 gl) y WCR de Webb (9.999 réplicas, semilla 20261119), junto a la estimación principal y a la que excluye Pajarito (ya reportada en T7) |
| Lectura | P1 y P2 dicen si b1 depende del cambio de composición. Ninguna de las dos puede confirmar la hipótesis ni reemplazar la estimación principal |

**Límite.** Las dos variantes mantienen la deforestación medida en la cuenca unida. Medirla solo en la cuenca de Pajarito I antes de 2018 exige otra corrida de Earth Engine y queda como trabajo futuro.

**Salida prevista:** `07_salidas/tablas/t8_pajarito.csv/.md`.

## 2. Intervalo bootstrap de b1 para la valoración (4.4)

Intervalo de 95 % de b1 (medida acumulada, modelo principal) por inversión del *wild cluster restricted bootstrap*: el conjunto de valores b0 para los que la prueba de H0: b1 = b0 no se rechaza al 5 %. Pesos de Webb, 9.999 réplicas, semilla 20261119, errores por sistema A. Malla de b0 de −10 a +10 en pasos de 0,01; si un extremo llega al borde, la malla se amplía y se anota. Si el conjunto no es un solo intervalo, se reporta completo.

La valoración se recalcula con los dos extremos, con los supuestos de 4.4 sin cambios. Un b1 positivo implica energía ganada, no perdida, y se reporta con ese signo. El rango convencional (85–1.458 mil millones de pesos de 2024) se reporta igual.

**Salida prevista:** `07_salidas/tablas/t8_valoracion_intervalo.csv/.md`.

## 3. Diagnóstico de horas a plena carga en las centrales a filo

**Pregunta.** El factor de capacidad (FC) medio de las 12 centrales a filo es de 59 %. ¿Lo que falta para 100 % se debe a paradas largas o a que operan por debajo de su capacidad, y esto último ocurre más en los meses secos?

**Lo que ya se conocía al escribir estas reglas.** El FC anual por central; el porcentaje de horas con generación en los meses secos y la razón entre el FC de los meses secos y el del resto (T7, H2); la generación horaria máxima por año (T7b, A5), y que en San Francisco muchas horas vienen vacías en los archivos de XM. No se había calculado ninguna medida de plena carga, de duración de las paradas ni de la pérdida por carga parcial.

| Elemento | Definición |
|---|---|
| Muestra | Las 12 unidades a filo, en los unidad-año de la muestra principal (`obs_principal` = 1). Se excluye Pajarito 2018, que cambia de composición en noviembre |
| Datos | Generación horaria de XM (`02_datos/Generacion`), sumada por unidad. Capacidad: la del panel anual (`cap_mw`), para que las partes sumen el FC ya publicado |
| Hora sin generación | Vacía, en cero, sin registro del día, o de 1 % de la capacidad o menos. En el FC del panel todas cuentan como cero. Se reporta qué parte viene sin dato |
| Parada larga | 24 horas seguidas o más sin generación |
| Parada corta | Menos de 24 horas seguidas sin generación |
| Plena carga | Generación de 90 % de la capacidad o más |
| Carga parcial | Las demás horas |
| Pérdida de FC | 100 − FC, en puntos, repartida en parada larga, parada corta, carga parcial y un residuo de las horas a plena carga (que puede ser negativo si la generación supera la capacidad) |
| **Carga reducida** | Parada corta + carga parcial. Es la parte que puede reflejar falta de agua |
| Época seca | Los 4 meses secos de cada cuenca (`seca_principal`), igual que en 4.3.3 |
| Diferencia estacional | Para cada central y año, pérdida por carga reducida en los meses secos menos la del resto del año, por hora de calendario. Promedio de los años e intervalo de 95 % con t (años − 1). Se agrega el p ajustado por Holm para las 12 centrales |

**Clasificación de cada central, fijada antes de calcular.** Las proporciones se toman sobre la suma de parada larga, parada corta y carga parcial.

1. *Fuera de servicio*: la parada larga es la mitad o más.
2. *Compatible con falta de agua*: la carga reducida es más de la mitad y la diferencia estacional es positiva, con un intervalo de 95 % que excluye el cero.
3. *Carga reducida sin patrón estacional*: la carga reducida es más de la mitad y no se cumple lo anterior.

**Lectura del conjunto.**

- Si 7 o más centrales quedan en el grupo 1, el FC de 59 % se explica sobre todo por paradas, y la idea de que el agua no las limita sigue siendo posible.
- Si 7 o más quedan en el grupo 2, se corrige el encuadre: el agua sí las limita en parte del año, y la falta de respuesta en A3 se atribuye a que la lluvia y el caudal anuales no captan esa limitación.
- En cualquier otro caso, el resultado es mixto y se describe por central, sin una conclusión general.

**Sensibilidades.** Umbral de plena carga de 80 % y de 95 %. Parada larga desde 72 horas. Capacidad igual a la generación horaria máxima del año en lugar de la declarada, porque en algunos años las dos difieren (en San Francisco coinciden en 21 de 24). Si la clasificación de una central cambia, se informa.

**Límites.** No usa la deforestación y no dice nada sobre su efecto. Una parada larga puede deberse a una sequía, y un mantenimiento puede programarse en los meses secos. La carga parcial puede ser una turbina fuera de servicio en una central con varias. Para separarlo haría falta la disponibilidad declarada de XM, que queda como trabajo futuro. No cambia la especificación principal ni su criterio.

**Código:** `09_t8_horas_carga.py`, publicado junto con esta especificación. **Salida prevista:** `07_salidas/tablas/t8_horas_carga.csv/.md`, `t8_horas_carga_sensibilidad.csv/.md` y `t8_horas_carga_validacion.csv/.md`.
