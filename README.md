# ¿Cuánto vale el bosque para una hidroeléctrica? — versión 2.0

**El efecto de la deforestación en la generación de energía hidroeléctrica: evidencias en el territorio colombiano**
Jorge Enrique Rojas Sánchez · Tesis de Maestría en Economía, Universidad del Rosario (2019) · versión 2.0 en curso (2026)

🗺️ **Visor interactivo:** https://jorgerojas89.github.io/hidroeconomia-deforestacion/
📦 **Versión publicada en 2019:** etiqueta [`v2019`](https://github.com/jorgerojas89/hidroeconomia-deforestacion/tree/v2019) y carpeta [`legacy_2019/`](legacy_2019/)

> **Estado (diciembre de 2026):** estimación terminada; documento en revisión. **El efecto publicado en 2019 no se confirma** con los datos y el análisis corregidos. Las cifras de 2019 (2,5 % de pérdida y 3 millones de pesos por hectárea) no deben usarse. El visor interactivo todavía muestra los resultados de 2019.

## Qué se encuentra

- **Centrales a filo de agua.** Con la deforestación acumulada, cada punto de bosque perdido se asocia con 1,07 puntos menos de factor de capacidad, pero el resultado no es concluyente: p de 0,03 (convencional), 0,15 (aleatorización) y 0,29 (*bootstrap*). Con la deforestación de cada año no se detecta ningún efecto.
- **Esto no demuestra que el efecto sea nulo.** El diseño solo detectaría efectos mucho mayores que los que sugiere la hidrología forestal.
- **Centrales con embalse.** Que el desmonte aumente el agua disponible queda como hipótesis, no como resultado.

Tablas en [`output/tablas/`](output/tablas/) y figuras en [`output/figuras/`](output/figuras/).

*English summary below.*

---

## Qué es esta versión

La tesis de 2019 estimó que la deforestación de la cuenca reduce la generación de las centrales a filo de agua y no la de las centrales con embalse. Esta versión vuelve a construir la base desde fuentes públicas y cuencas certificadas por el IGAC, y vuelve a estimar.

La pregunta y la hipótesis no cambian. Cambian los datos y la estimación:

| Elemento | 2019 | 2.0 |
|---|---|---|
| Muestra | 60 centrales | 26 unidades con cuenca certificada por el IGAC (12 a filo, 14 con embalse) |
| Periodo | 2001–2015 | 2001–2024 |
| Deforestación | Flujo anual, grilla de 208 m | Flujo y acumulado desde 2000, a 30 m (Hansen GFC v1.12) |
| Lluvia | Interpolación de estaciones IDEAM | CHIRPS v3, promedio de cuenca |
| Cuencas | Delimitación propia con DEM | Delimitación oficial del IGAC, validada con MERIT Hydro |
| Capacidad | Fija | Capacidad efectiva neta de XM, por año |
| Efectos fijos | Planta | Planta y año |
| Errores estándar | Sin agrupar | Agrupados por sistema hídrico, con *wild cluster bootstrap* y aleatorización |

La especificación principal y las pruebas quedaron fijadas antes de estimar (etiqueta [`pre-estimacion`](https://github.com/jorgerojas89/hidroeconomia-deforestacion/tree/pre-estimacion)). Están en [`PLAN.md`](PLAN.md), sección 4.5, con el registro de todos los cambios. Los análisis posteriores se identifican como exploratorios.

## Estructura

```
├── README.md
├── PLAN.md                      # plan de trabajo y especificación fijada
├── data/
│   ├── raw/                     # descargas sin tocar (no se versionan)
│   ├── interim/                 # tablas intermedias (no se versionan)
│   └── processed/               # panel, diccionario y variables por cuenca
├── code/
│   ├── 00_tabla_maestra/        # una fila por central, llave = código de recurso XM
│   ├── 01_cuencas/              # polígonos oficiales del IGAC (no se publican)
│   ├── 02_deforestacion/        # Earth Engine: Hansen, CHIRPS y MERIT por cuenca
│   ├── 03_lluvia/               # vacía: la lluvia se calcula en 02_deforestacion/
│   ├── 04_xm/                   # API de XM: capacidad, aportes, volumen útil, precio
│   ├── 05_panel/                # unión, pruebas de calidad, comparación con 2019
│   ├── 06_estimacion/           # Python + pyfixest
│   └── 07_figuras_tablas/
├── output/
│   ├── tablas/
│   └── figuras/
├── docs/                        # visor web (GitHub Pages)
└── legacy_2019/                 # scripts, datos y README de 2019, sin cambios
```

## Cómo correrlo

**Repetir la estimación.** Basta con los datos de [`data/processed/`](data/processed/). Su README tiene los comandos y dice qué tablas se reproducen.

**Reconstruir los datos desde el comienzo.** Exige pedir los polígonos de las cuencas al IGAC (con los radicados de `panel_anual.csv`), descargar los archivos de XM y tener una cuenta de Google Earth Engine. Los programas de las etapas 00 a 05 se escribieron para la carpeta de trabajo del autor y sus rutas todavía no están adaptadas a este repositorio. Ver [`code/README.md`](code/README.md).

La estimación se hizo en Python con `pyfixest`. El programa equivalente en R (`t7_estimacion.R`) no se ha ejecutado.

## Cómo citar

> Rojas Sánchez, J. E. (2019). *El efecto de la deforestación en la generación de energía hidroeléctrica: evidencias en el territorio colombiano*. Tesis de Maestría en Economía, Universidad del Rosario, Bogotá.

La cita de la versión 2.0 se agregará cuando se publique.

---

## English summary

**How much is a forest worth to a hydropower plant? — version 2.0.** This branch rebuilds the 2019 MSc thesis (Universidad del Rosario) with official IGAC catchments, 30 m Hansen forest loss, CHIRPS rainfall and XM generation data for 26 units, 2001–2024. The specification was fixed before estimation (see `PLAN.md`, section 4.5). **The 2019 effect is not confirmed**, and its figures should not be used. Cumulative forest loss is associated with lower output at run-of-river plants (−1.07 percentage points of capacity factor per point of forest lost), but the result is inconclusive: p = 0.03 (conventional), 0.15 (randomization) and 0.29 (wild cluster bootstrap). Annual forest loss shows no effect. This does not show that the effect is zero: the design could only detect effects much larger than forest hydrology suggests. Derived data are in `data/processed/`; IGAC polygons are not redistributed.

Code: MIT License. Data belong to their original sources (XM, IGAC, IDEAM, UPME, Hansen et al., CHC/UCSB).
