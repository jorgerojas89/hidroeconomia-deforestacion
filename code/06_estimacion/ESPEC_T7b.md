# T7b · Especificación de los análisis exploratorios A1–A7

Tesis 2.0 · 20 de noviembre de 2026 · escrita **antes de estimar** cualquiera de estos análisis.

**Origen.** Propuestos en la evaluación como jurado (`claude/EVALUACION_20nov.md`, secciones 3 y 4) **después de ver los resultados de T7**. Son exploratorios: no cambian la especificación principal de 4.5 ni su criterio. Se registran en el registro de cambios de 4.5 (20-nov-2026) y esta especificación se sube a la rama `tesis-2.0` antes de correr el código. Si un análisis no se puede hacer como está escrito, el script lo anota y usa la variante que se indica aquí.

Lo único que se miró de los datos para escribir esta especificación: el número de unidades con observaciones en cada ventana (A2: 16 con 2001–05 y 2020–24), la capacidad media de cada unidad (A5) y la lista de unidades con caudal de XM (A6). Ninguna regresión.

---

## 0. Reglas comunes

| Elemento | Definición |
|---|---|
| Muestra | `obs_principal == 1` (524 unidad-año, 26 unidades, 10 sistemas A), salvo que el análisis diga otra cosa |
| Variable dependiente | FC en puntos porcentuales (`fc × 100`) |
| Medidas de deforestación | Siempre las tres, en modelos separados: acumulado (% del bosque 2000), flujo del año (miles de ha) y flujo del año (% del bosque 2000), como en `t7_comun.MEDIDAS` |
| Modelo base | `FC = b1·D + b2·D×Embalse + b3·Lluvia + c1·TrasvGuarinó + c2·TrasvManso + mu_i + lambda_t + e` (el modelo principal de T7) |
| Errores | Agrupados por `sistema_geom_A`. p convencional: CRV1 de `pyfixest`, t con G − 1 gl. p bootstrap: *wild cluster restricted bootstrap* de `t7_comun.wcr` (pesos de Webb, 9.999 réplicas, semilla 20261119) |
| Software | Python con `pyfixest` (código en `03_codigo/05_estimacion/08_t7b_*.py`, que importa `t7_comun.py` sin modificarlo) |
| Salidas | Tablas `07_salidas/tablas/t7b_*` (CSV y Markdown); figuras `07_salidas/figuras/t7b_*`; resumen `07_salidas/tablas/t7b_resumen.md` |
| Familia de pruebas | Los p de A1–A7 se reportan como una familia exploratoria; ninguno se lee suelto ni cambia el criterio de 4.5 |

---

## A1. Tendencias lineales propias (responde a 3.1)

- **Modelo:** el modelo base más `tendencia × indicadora de unidad` para cada unidad (`tendencia = año − 2000`). La suma de las tendencias de unidad es colineal con los efectos fijos de año; `pyfixest` retira la que sobra. Ituango (2 años) queda ajustada exactamente por su efecto fijo y su tendencia: no aporta a b1.
- **Se reporta:** b1, b2, b1 + b2 con p convencional y bootstrap, para las tres medidas, junto al modelo sin tendencias.
- **Diagnóstico adjunto:** fracción de la varianza de D (después de efectos fijos de unidad y año y controles) que queda después de agregar las tendencias propias. Dice cuánta variación le queda al acumulado para identificar b1.
- **Lectura prevista:** si b1 del acumulado se mantiene, la tendencia común no lo explica; si cae a cero o cambia de signo, el resultado de T7 compara pendientes y no se distingue de otra tendencia por central.

## A2. Diferencias largas (responde a 3.1)

- **Muestra:** una observación por unidad con al menos 3 de 5 años `obs_principal == 1` en cada ventana: 2001–2005 y 2020–2024 (16 unidades: 5 filo, 11 embalse). Si quedan menos de 15, se usan 2002–2006 y 2019–2023 y se reporta.
- **Variables:**
  - ΔFC = promedio del FC (pp) en 2020–24 menos promedio en 2001–05, sobre los años disponibles.
  - ΔD, acumulado: deforestación acumulada (%) al final de la segunda ventana (2024) menos la del final de la primera (2005), tomada del panel aunque el año no esté en la muestra (la deforestación existe para todos los años).
  - ΔD, flujos (ha y %): el acumulado al final de cada ventana no existe para un flujo; se usa el promedio del flujo anual en la segunda ventana menos el de la primera (aceleración de la deforestación). Esta es la variante para las medidas de flujo.
  - Δlluvia = promedio de la lluvia anual (miles de mm) en la segunda ventana menos en la primera.
- **Regresión:** `ΔFC ~ ΔD + Embalse + ΔD×Embalse + Δlluvia`, MCO. Errores robustos HC1 (también HC3 por el tamaño de muestra) y WCR de Webb agrupado por sistema A (9.999 réplicas). Se reportan b(ΔD) en filo, la diferencia de embalse y la suma.
- **Miel I:** su trasvase empieza en 2010–2013, así que ΔFC incluye el agua trasvasada. Variante sin Miel I.
- **Gráfico:** `t7b_a2_diferencias_largas.png`, ΔFC contra ΔD acumulado, con el nombre de cada central y color por tipo, más paneles para los dos flujos.

## A3. Sensibilidad hidrológica (responde a 3.2)

- **Pendiente por unidad (las 26):** MCO de FC (pp) sobre la anomalía de lluvia en % de la media de la unidad (`lluvia_anom_pct`), en sus años `obs_principal == 1`; se exige al menos 8 años. También se reporta la misma pendiente con tendencia lineal y la correlación.
- **Verificación con caudal:** en las unidades con serie de XM, MCO de FC (pp) sobre ln(caudal medio anual, `q_media_m3s`), con años `q_anio_completo == 1` (el hueco del Chinchiná 2018–22 queda fuera solo).
- **Sensible:** pendiente sobre la lluvia mayor que la mediana de las pendientes de su tipo (filo o embalse). Unidades sin pendiente (menos de 8 años: Ituango) quedan fuera del modelo de A3, anotado.
- **Modelo:** base más `D×S` y `D×S×Embalse` (S = sensible). Se reportan cuatro efectos: filo no sensible (b1), filo sensible (b1 + bS), embalse no sensible (b1 + b2), embalse sensible (b1 + b2 + bS + bSE), y las diferencias sensible − no sensible dentro de filo (bS) y de embalse (bS + bSE). p convencional y bootstrap.
- **Tabla de pendientes por unidad** (`t7b_a3_pendientes`): diagnóstico de validación del modelo, con n, pendiente y error sobre la lluvia, pendiente sobre ln caudal, correlación FC–caudal y clasificación.

## A4. Aleatorización y efecto mínimo detectable (responde a 3.3)

- **Permutación:** se reasignan las trayectorias completas de deforestación 2001–2024 (y sus tres medidas a la vez) entre unidades del mismo tipo (las 12 de filo entre sí; las 14 de embalse entre sí). Cada unidad recibe la trayectoria de otra en los años en que ella está en la muestra; FC, lluvia, trasvases y años no cambian. 5.000 permutaciones, semilla 20261120. En cada una se reestima el modelo base (álgebra de Frisch-Waugh-Lovell con la misma CRV1; el script comprueba que reproduce el t de `pyfixest` en los datos reales) y se guarda el t de b1 y el de b1 + b2.
- **p de aleatorización:** (1 + #{|t perm| ≥ |t obs|}) / (1 + 5.000), por medida.
- **Efecto mínimo detectable (5 %, dos colas, 80 % de potencia):**
  1. Convencional: (t crítico con G − 1 gl + 0,84) × error CRV1 de b1 (≈ 2,8 × error con muchos grupos; con 9 gl es mayor).
  2. Bootstrap: (percentil 95 de |t*| de la distribución WCR + 0,84) × error sin corrección, que refleja la cola gruesa con pocos grupos.
  3. Aleatorización: (percentil 95 de |t perm| + 0,84) × error CRV1.
  Se reporta el mayor como referencia.
- **Comparación:** en puntos de FC por punto de deforestación acumulada, frente a −1,07 y frente a lo que implica la literatura: Bosch y Hewlett (1982) hallan 10–40 mm/año más de caudal por cada 10 % de la cuenca deforestada (40 en pino y eucalipto; 10–25 en latifoliadas y matorral). Traducción: 1 punto del bosque 2000 perdido = `bosque2000_pct_cuenca`/100 puntos de la cuenca → 1–4 mm por punto de cuenca × esa fracción → en % del caudal medio de la unidad (escorrentía en mm de A6, o lluvia × 0,5 donde no hay caudal) → × pendiente de FC sobre ln caudal de A3 (mediana de filo). Es un orden de magnitud, no una predicción; el signo esperado para el caudal anual es positivo.

## A5. Peso de las centrales (responde a 3.4)

- **Ponderada:** modelo base con pesos = capacidad media de la unidad en su muestra (MW). WCR con las variables multiplicadas por la raíz del peso.
- **Sin microcentrales:** sin unidades de capacidad media < 1 MW (sale Río Grande y Guacaica) y, aparte, < 10 MW (salen además Riofrío, Municipal, Porce III Menor, Caracolí y Pajarito; quedan 6 filo).
- **Influencia:** para cada unidad, b1 sin ella menos b1 con todas (tres medidas), su deforestación acumulada en 2024, su capacidad media, su FC medio y su peso en la identificación (suma de D residualizado al cuadrado de la unidad sobre el total). Se destacan Río Grande, Pajarito y San Francisco.
- **San Francisco:** capacidad declarada en XM frente a la generación horaria máxima de cada año (`gen_max_horaria_anual_xm.csv`), la generación anual y la capacidad de las otras centrales de la cadena del Chinchiná. Se dice si hay error de capacidad y de qué tamaño; no se corrige el panel.

## A6. Hidrología directa (responde a 3.7 y al mecanismo)

- **Muestra:** unidades con caudal de XM (`aportes_unidad_mensual.csv`, 19 unidades), años `obs_principal == 1` con los 12 meses de caudal. El hueco del Chinchiná 2018–2022 (Esmeralda, San Francisco, Ínsula, Municipal) queda fuera por falta de dato y se cuenta en la tabla; Miel I lleva los controles de trasvase y una variante sin Miel I.
- **(a) Coeficiente de escorrentía anual:** caudal en mm = Σ_mes (caudal m³/s × segundos del mes) / área ATCH (m², `ha_atch` × 10⁴) × 1.000, dividido por la lluvia CHIRPS anual (mm).
- **(b) Fracción seca:** caudal de los 4 meses secos propios de la cuenca (`seca_principal` del panel mensual) sobre el caudal del año.
- **Regresión:** cada una sobre D, con efectos fijos de unidad y año y los controles de trasvase de Miel I, para todas las unidades y por tipo (filo y embalse por separado). Variante con la lluvia anual (a) o la fracción de lluvia en los meses secos (b). Errores por sistema A, p convencional y WCR; con pocos sistemas (filo: 3) se agrega agrupación por unidad y se advierte.
- **Esperado según la hidrología forestal:** (a) sube con la deforestación; (b) baja.

## A7. Peores meses (responde a 3.2)

- **Muestra:** las 12 unidades de filo, años `obs_principal == 1`; meses del panel mensual con `obs_principal_mes == 1`.
- **Variables:** percentil 10 (interpolación lineal sobre los meses del año) y mínimo del FC mensual (pp) de cada unidad-año.
- **Modelo:** el modelo principal restringido a filo (sin interacción con embalse, que es 0; sin trasvases, que son 0): `FC_p10 ~ D + Lluvia + mu_i + lambda_t`, lo mismo para el mínimo, las tres medidas. Errores por sistema A (5 grupos), WCR; también agrupados por unidad.
- **Con y sin meses sin registro:** la variante excluye los meses con `mes_sin_registro == 1` antes de calcular p10 y mínimo (se exigen al menos 9 meses).
- **Referencia:** el mismo modelo con el FC anual promedio en filo, para comparar el efecto en la cola con el del promedio.

---

## Resumen

`t7b_resumen.md`, una página: qué dice cada análisis sobre los problemas 3.1, 3.2, 3.3, 3.4 y 3.7 de la evaluación, y si sostiene o no el encuadre de su sección 5.
