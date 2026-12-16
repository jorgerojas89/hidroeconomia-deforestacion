# Diccionario de datos del panel (T6)

Generado por `03_codigo/04_panel/construir_panel.py`. `panel`: anual, mensual o ambos.

| variable | definicion | unidad_medida | fuente | archivo_origen | panel |
|---|---|---|---|---|---|
| unidad | Unidad de análisis: central o grupo de centrales que XM reporta juntas | texto | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| anio | Año calendario | año | — | — | ambos |
| mes | Mes calendario | 1–12 | — | — | mensual |
| codigo_xm | Código de recurso de XM | texto | XM (Sinergox / API XM) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| nombre | Nombre de la central | texto | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| muestra_principal | 1 si la unidad está en la muestra principal (IGAC ok, sin acueducto) | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| tipo | Tipo de central: embalse o filo (incluye embalse por cadena) | texto | Tabla maestra (T2), decisiones de Jorge | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| embalse | Indicadora de embalse (propio o por cadena); 0 = filo de agua. Variable de la especificación 4.5 | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| embalse_por_cadena | 1 si es embalse porque la regula un embalse aguas arriba de su cadena (Riogrande I, Río Grande, Ínsula; decisión T5-3) | 0/1 | XM (Sinergox / API XM); decisión de Jorge | 02_datos/xm_procesado/regulacion_unidad.csv | ambos |
| unidad_cadena | Unidad cuyo embalse regula a la unidad por cadena | texto | XM (Sinergox / API XM) | 02_datos/xm_procesado/regulacion_unidad.csv | anual |
| tipo_regulacion | filo, embalse propio o embalse por cadena | texto | XM (Sinergox / API XM) | 02_datos/xm_procesado/regulacion_unidad.csv | anual |
| regulacion_dias | Regulación continua: capacidad útil del embalse / aporte medio, en días de aporte almacenables. 0 en filo; vacío en Ínsula (cadena sin embalse en XM). Prueba secundaria (decisión T5-1) | días | XM (Sinergox / API XM) (CapaUtilDiarMasa, AporCaudal) | 02_datos/xm_procesado/regulacion_unidad.csv | ambos |
| regulacion_anios | Igual que regulacion_dias, en años | años | XM (Sinergox / API XM) | 02_datos/xm_procesado/regulacion_unidad.csv | anual |
| sistema_geom_A | Sistema hídrico, variante A (10 sistemas): agrupación de errores de la especificación principal | texto | IGAC ATCH, análisis T3 | 02_datos/cuencas_igac/sistemas_hidricos.csv | ambos |
| sistema_geom_B | Sistema hídrico, variante B (14 sistemas): verificación (4.3.9) | texto | IGAC ATCH, análisis T3 | 02_datos/cuencas_igac/sistemas_hidricos.csv | ambos |
| dentro_de | Unidad cuya ATCH contiene a esta (cuencas anidadas) | texto | IGAC ATCH, análisis T3 | 02_datos/cuencas_igac/sistemas_hidricos.csv | anual |
| radicado | Radicado del certificado IGAC de la cuenca | texto | IGAC, certificados de delimitación TSE (ATCH) | 02_datos/cuencas_igac/cuencas_atch_unidad.csv | anual |
| n_proyectos | Número de proyectos IGAC unidos en la unidad | conteo | IGAC, certificados de delimitación TSE (ATCH) | 02_datos/cuencas_igac/cuencas_atch_unidad.csv | anual |
| ha_atch | Área de la cuenca ATCH (unión de proyectos) | ha | IGAC, certificados de delimitación TSE (ATCH) | 02_datos/cuencas_igac/cuencas_atch_unidad.csv | anual |
| area_ee_ha | Área de la cuenca medida en Earth Engine (área real de píxel) | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| ha_exclusivas | Hectáreas de la ATCH que no comparte con otra unidad de la muestra (valoración sin doble conteo) | ha | Análisis T3 | 02_datos/cuencas_igac/hectareas_por_unidad.csv | anual |
| ha_compartidas_con_otras | Hectáreas de la ATCH compartidas con otras unidades de la muestra | ha | Análisis T3 | 02_datos/cuencas_igac/hectareas_por_unidad.csv | anual |
| frac_compartida | Fracción de la ATCH compartida | 0–1 | Análisis T3 | 02_datos/cuencas_igac/hectareas_por_unidad.csv | anual |
| bosque2000_ha | Bosque en 2000 dentro de la cuenca (treecover2000 ≥ 30 %) | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| bosque2000_pct_cuenca | Bosque 2000 como % del área de la cuenca | % | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| gen_gwh | Generación anual (vacía antes del inicio en XM y después de la salida) | GWh | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| gen_mwh | Generación mensual (0 en meses sin registro dentro de la operación, decisión T5-4) | MWh | XM (Sinergox / API XM) | 02_datos/xm_procesado/generacion_mensual_unidad.csv | mensual |
| dias_con_generacion | Días del año con registro de generación | días | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| dias_con_registro | Días del mes con registro de generación | días | XM (Sinergox / API XM) | 02_datos/xm_procesado/generacion_mensual_unidad.csv | mensual |
| dias_mes | Días del mes | días | — | — | mensual |
| cap_mw | Capacidad efectiva neta declarada en XM, promedio del periodo | MW | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv / 02_datos/xm_procesado/generacion_mensual_unidad.csv | ambos |
| fuente_cap | Origen del dato de capacidad (diaria XM o primer valor de 2007 hacia atrás) | texto | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| cap_retropolada | 1 si la capacidad del año es el primer valor de XM (2007) llevado hacia atrás | 0/1 | Construida en T6 | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| fc | Factor de capacidad = generación / (capacidad × horas del periodo). Variable dependiente de 4.5. Se conserva si pasa de 1 | fracción | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv / 02_datos/xm_procesado/generacion_mensual_unidad.csv | ambos |
| fc_cap_observada | FC con la capacidad observada (percentil 99 de la generación horaria) cuando supera la declarada. Solo referencia | fracción | XM (Sinergox / API XM) | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| gen_anual_desde_mensual | 1 si XM no tiene registro en todo el año y la generación anual se tomó como la suma mensual (0), regla T5-4 (Caracolí 2021–2022) | 0/1 | Construida en T6 | 02_datos/xm_procesado/generacion_mensual_unidad.csv | anual |
| fc_horas_operacion | FC calculado sobre las horas en operación del año (igual a fc en años completos). Para años parciales | fracción | Construida en T6 | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv | anual |
| def_acum_pct | Medida A: pérdida de bosque acumulada 2001–t como % del bosque de 2000 de la cuenca | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_acum_ha | Pérdida de bosque acumulada 2001–t | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha | Medida B: pérdida de bosque en el año t | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_flujo_pct | Medida B: pérdida de bosque en el año t como % del bosque de 2000 | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_acum_pct_l1 | Rezago 1: def_acum_pct del año t−1 (0 si t−1 < 2001, por definición del acumulado) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_flujo_ha_l1 | Rezago 1: def_flujo_ha del año t−1 (vacío si t−1 < 2001) | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_flujo_pct_l1 | Rezago 1: def_flujo_pct del año t−1 (vacío si t−1 < 2001) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | ambos |
| def_acum_pct_l2 | Rezago 2: def_acum_pct del año t−2 (0 si t−2 < 2001, por definición del acumulado) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha_l2 | Rezago 2: def_flujo_ha del año t−2 (vacío si t−2 < 2001) | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_pct_l2 | Rezago 2: def_flujo_pct del año t−2 (vacío si t−2 < 2001) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_acum_pct_l3 | Rezago 3: def_acum_pct del año t−3 (0 si t−3 < 2001, por definición del acumulado) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha_l3 | Rezago 3: def_flujo_ha del año t−3 (vacío si t−3 < 2001) | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_pct_l3 | Rezago 3: def_flujo_pct del año t−3 (vacío si t−3 < 2001) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_acum_pct_f1 | Adelanto 1 (placebo 4.3.4): def_acum_pct del año t+1 (vacío si t+1 > 2024) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha_f1 | Adelanto 1 (placebo): def_flujo_ha del año t+1 | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_pct_f1 | Adelanto 1 (placebo): def_flujo_pct del año t+1 | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_acum_pct_f2 | Adelanto 2 (placebo 4.3.4): def_acum_pct del año t+2 (vacío si t+2 > 2024) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha_f2 | Adelanto 2 (placebo): def_flujo_ha del año t+2 | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_pct_f2 | Adelanto 2 (placebo): def_flujo_pct del año t+2 | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_acum_pct_f3 | Adelanto 3 (placebo 4.3.4): def_acum_pct del año t+3 (vacío si t+3 > 2024) | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_ha_f3 | Adelanto 3 (placebo): def_flujo_ha del año t+3 | ha | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| def_flujo_pct_f3 | Adelanto 3 (placebo): def_flujo_pct del año t+3 | % del bosque 2000 | Hansen et al. GFC v1.12 (Earth Engine) | 02_datos/earth_engine/deforestacion_cuenca_anio.csv | anual |
| lluvia_mm | Precipitación promedio de la cuenca (anual o mensual) | mm | CHIRPS v3 diario (Earth Engine) | 02_datos/earth_engine/lluvia_cuenca_anio.csv / 02_datos/earth_engine/lluvia_cuenca_mes.csv | ambos |
| lluvia_media_mm | Media anual 2001–2024 de la cuenca | mm | CHIRPS v3 diario (Earth Engine) | 02_datos/earth_engine/lluvia_cuenca_anio.csv | anual |
| lluvia_anom_mm | Anomalía: lluvia − media 2001–2024 (anual) o − climatología del mes (mensual) | mm | CHIRPS v3 diario (Earth Engine); T6 | 02_datos/earth_engine/lluvia_cuenca_anio.csv / 02_datos/earth_engine/lluvia_cuenca_mes.csv | ambos |
| lluvia_anom_pct | Anomalía en % de la media (anual) o de la climatología del mes (mensual) | % | CHIRPS v3 diario (Earth Engine); T6 | 02_datos/earth_engine/lluvia_cuenca_anio.csv / 02_datos/earth_engine/lluvia_cuenca_mes.csv | ambos |
| lluvia_clim_mm | Climatología mensual de la cuenca: media 2001–2024 del mes | mm | CHIRPS v3 diario (Earth Engine); T6 | 02_datos/earth_engine/lluvia_cuenca_mes.csv | mensual |
| seca_cuenca_4m | Época seca propia de la cuenca: los 4 meses de menor lluvia en la climatología 2001–2024 (CHIRPS) | 0/1 | CHIRPS v3 diario (Earth Engine); T6 | 02_datos/earth_engine/lluvia_cuenca_mes.csv | mensual |
| seca_nal_dic_mar | Época seca nacional fija: diciembre a marzo | 0/1 | Construida en T6 | — | mensual |
| seca_principal | Época seca principal de la prueba 4.3.3 = seca_cuenca_4m (decisión T6, 18-nov); robustez: seca_nal_dic_mar | 0/1 | Construida en T6 | 02_datos/earth_engine/lluvia_cuenca_mes.csv | mensual |
| oni | Índice ONI (El Niño 3.4): promedio del año (anual) o valor del trimestre centrado en el mes (mensual) | °C | NOAA CPC | 02_datos/xm_procesado/oni_anual.csv / 02_datos/xm_procesado/oni_mensual.csv | ambos |
| meses_nino | Meses del año con ONI ≥ 0,5 | meses | NOAA CPC | 02_datos/xm_procesado/oni_anual.csv | anual |
| meses_nina | Meses del año con ONI ≤ −0,5 | meses | NOAA CPC | 02_datos/xm_procesado/oni_anual.csv | anual |
| precio_bolsa_corriente_kwh | Precio de bolsa nacional promedio (pesos corrientes) | COP/kWh | XM (Sinergox / API XM) (PrecBolsNaci) | 02_datos/xm_procesado/precio_bolsa_anual.csv / 02_datos/xm_procesado/precio_bolsa_mensual.csv | ambos |
| factor_a_pesos_2024 | Factor IPC para llevar a pesos de 2024 (IPC 2024 / IPC del año) | factor | DANE, variación anual del IPC dic-dic (índice de fin de año encadenado) | 02_datos/xm_procesado/ipc_anual.csv | anual |
| precio_bolsa_cop2024_kwh | Precio de bolsa en pesos constantes de 2024. Sale del modelo principal (efectos fijos de año); sirve para la valoración | COP de 2024/kWh | XM (Sinergox / API XM); IPC | 02_datos/xm_procesado/precio_bolsa_anual.csv / 02_datos/xm_procesado/precio_bolsa_mensual.csv / 02_datos/xm_procesado/ipc_anual.csv | ambos |
| caudal_m3s | Caudal medio mensual de la unidad (aportes XM; ver asignación) | m³/s | XM (Sinergox / API XM) (AporCaudal) | 02_datos/xm_procesado/aportes_unidad_mensual.csv | mensual |
| asignacion_caudal | Cómo se asignó el caudal: directa, cuenca_total, propuesta, proxy_anidada | texto | T5 | 02_datos/xm_procesado/aportes_unidad_mensual.csv / 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | ambos |
| vol_util_m3_prom | Volumen útil promedio del mes de los embalses de la unidad | m³ | XM (Sinergox / API XM) (VoluUtilDiarMasa) | 02_datos/xm_procesado/volumen_util_unidad_mensual.csv | mensual |
| usar_prueba_mecanismo | 1 si la serie de caudal de la unidad entra a la prueba 4.3.6 (T5) | 0/1 | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_anio_completo | 1 si el año de caudal tiene los 12 meses | 0/1 | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_meses | Meses con caudal en el año | meses | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_dias | Días con caudal en el año | días | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_media_m3s | Caudal medio anual | m³/s | XM (Sinergox / API XM) | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| cv_mensual | Coeficiente de variación de los caudales mensuales del año | adimensional | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| cv_diario | Coeficiente de variación de los caudales diarios del año. Medida principal de la prueba 4.3.6 (decisión T6, 18-nov) | adimensional | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_min_mes_rel | Caudal del mes más bajo / caudal medio del año | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_max_mes_rel | Caudal del mes más alto / caudal medio del año | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_p10_rel | Percentil 10 del caudal diario / media del año | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q_p90_rel | Percentil 90 del caudal diario / media del año | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| razon_p90_p10 | Percentil 90 / percentil 10 del caudal diario | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| q7min_rel | Mínimo de la media móvil de 7 días / media del año (caudal base). Segunda medida de la prueba 4.3.6 (decisión T6, 18-nov) | razón | T5 | 02_datos/xm_procesado/variabilidad_caudal_unidad_anio.csv | anual |
| fc_mayor_1 | 1 si el FC pasa de 1 (se conserva; robustez 4.3.8 sin esas observaciones) | 0/1 | Construida en T6 | 02_datos/tabla_maestra/panel_xm_unidad_anio.csv / 02_datos/xm_procesado/generacion_mensual_unidad.csv | ambos |
| mes_sin_registro | 1 si el mes no tiene registro de generación en XM y se tomó como 0 (decisión T5-4; robustez que los excluye) | 0/1 | T5 | 02_datos/xm_procesado/generacion_mensual_unidad.csv | mensual |
| n_meses_sin_registro | Meses del año con mes_sin_registro = 1 | meses | T5 | 02_datos/xm_procesado/generacion_mensual_unidad.csv | anual |
| anio_con_mes_sin_registro | 1 si el año tiene al menos un mes sin registro | 0/1 | Construida en T6 | 02_datos/xm_procesado/generacion_mensual_unidad.csv | anual |
| anio_nino | 1 en 2009–2010, 2015–2016 y 2023–2024 (robustez 4.3.5) | 0/1 | Plan 4.3.5 | — | ambos |
| antes_inicio_xm | 1 antes del primer registro de generación en XM (antes de la entrada en operación; si entrada_real_anterior = 1, XM aún no reportaba la planta) | 0/1 | XM (Sinergox / API XM) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| entrada_real_anterior | 1 si la fecha de entrada es 'o antes': la planta operaba antes de que XM la reportara | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| despues_fin | 1 después de la última generación en XM de una unidad que salió del panel (Sonsón desde 2023) | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | ambos |
| frac_anio_operacion | Fracción del año entre el inicio en XM y la salida | 0–1 | Construida en T6 | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| anio_parcial | 1 si la unidad operó (o XM la reportó) solo parte del año: año de entrada, Sonsón 2022, 2003 de Caracolí, Riofrío y Sonsón | 0/1 | Construida en T6 | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| mes_entrada | 1 en el mes de entrada si empezó después del día 1 | 0/1 | Construida en T6 | 02_datos/tabla_maestra/tabla_maestra.csv | mensual |
| hueco_caudal_chinchina | 1 en Esmeralda, San Francisco, Ínsula y Municipal 2018–2022: XM sin caudales de la cadena (generación sí hay) | 0/1 | T5 | 02_datos/xm_procesado/aportes_unidad_mensual.csv | ambos |
| miel_trasvase_guarino | Miel I: trasvase Guarinó activo (desde dic-2010). Anual: fracción del año; mensual: 0/1. 0 en las demás unidades. Control en todas las especificaciones (decisión T6, 18-nov) | 0–1 | T5 (DESV. GUARINO en XM) | 02_datos/xm_procesado/aportes_unidad_mensual.csv | ambos |
| miel_trasvase_manso | Miel I: trasvase Manso activo (desde jun-2013, primer caudal en XM). Anual: fracción del año; mensual: 0/1. Control en todas las especificaciones (decisión T6, 18-nov) | 0–1 | T5 (DESV. MANSO en XM) | 02_datos/xm_procesado/aportes_unidad_mensual.csv | ambos |
| sonson_sin_generar | Sonsón sin generación desde mayo de 2022 (último registro: 26-abr-2022). Anual: fracción del año | 0–1 | XM (Sinergox / API XM) | 02_datos/xm_procesado/generacion_mensual_unidad.csv | ambos |
| obs_base_acum | 1 si la unidad-año es de la muestra principal, opera y tiene FC, def_acum_pct, lluvia y sistema A | 0/1 | Construida en T6 | — | anual |
| obs_base_flujo | Igual que obs_base_acum con def_flujo_pct | 0/1 | Construida en T6 | — | anual |
| obs_principal | Observación de la estimación principal tras las decisiones de T6 (años parciales, Miel I) | 0/1 | Construida en T6 | — | anual |
| obs_principal_mes | Unidad-mes de la estimación mensual (época seca): obs_base_mes sin el mes de entrada parcial | 0/1 | Construida en T6 | — | mensual |
| obs_base_mes | 1 si la unidad-mes es de la muestra principal, opera y tiene FC, lluvia, deforestación y sistema A | 0/1 | Construida en T6 | — | mensual |
| igac_ok | 1 si la delimitación IGAC está en estado ok | 0/1 | IGAC, certificados de delimitación TSE (ATCH) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| igac_en_cola | 1 si la delimitación está en revisión (Rev) | 0/1 | IGAC, certificados de delimitación TSE (ATCH) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| acueducto | 1 si es planta de acueducto (excluida) | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| incluir_analisis | Marca de inclusión de la tabla maestra | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| muestra_2019 | 1 si la central estaba en la muestra de 2019 | 0/1 | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| fecha_entrada | Fecha de entrada (inicio de generación en XM; 'o antes' si XM no la reportaba antes) | texto | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| anio_inicio_xm | Año del primer registro de generación en XM | año | XM (Sinergox / API XM) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
| anio_fin_panel | Último año en el panel para unidades que salieron (Sonsón 2022) | año | Tabla maestra (T2) | 02_datos/tabla_maestra/tabla_maestra.csv | anual |
