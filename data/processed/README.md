# Datos derivados de la versión 2.0

Variables calculadas para repetir la estimación sin volver a procesar los datos originales. No incluye los polígonos de las cuencas ni los certificados del IGAC: cada cuenca se identifica por el número de radicado de su certificado (columna `radicado` de `panel_anual.csv`), con el que se puede solicitar a esa entidad.

| Archivo | Contenido | Filas |
|---|---|---|
| `panel_anual.csv` | Panel unidad-año, 91 unidades, 2001–2024. La muestra de estimación es `obs_principal == 1` (524 filas) | 2.184 |
| `panel_mensual.parquet` | Panel unidad-mes. La muestra es `obs_principal_mes == 1` | 26.208 |
| `diccionario_datos.csv`, `.md` | Definición, unidad, fuente y archivo de origen de cada variable | |
| `conteo_observaciones.csv` | Observaciones de cada especificación | |
| `deforestacion_cuenca_anio.csv` | Bosque en 2000 y pérdida anual y acumulada por cuenca (Hansen et al., v1.12) | |
| `lluvia_cuenca_anio.csv`, `lluvia_cuenca_mes.csv` | Lluvia promedio de la cuenca (CHIRPS v3) | |
| `hectareas_por_unidad.csv`, `sistemas_hidricos.csv` | Área total y compartida de cada cuenca; sistemas hídricos (variantes A y B) | |

## Cómo repetir la estimación

Los programas de `code/06_estimacion/` leen el panel en `02_datos/panel/` y escriben en `07_salidas/`. Desde la raíz del repositorio:

```bash
python3 -m pip install pandas numpy scipy statsmodels pyfixest matplotlib pyarrow
mkdir -p 02_datos/panel
cp data/processed/panel_anual.csv data/processed/panel_mensual.parquet 02_datos/panel/
python3 code/06_estimacion/01_modelo_principal.py
```

Comprobado el 16 de diciembre de 2026 desde una copia limpia del repositorio (Python 3.13, `pyfixest` 0.70.1): los programas `01`, `02`, `03`, `07`, `08_t7b_a1`, `a2`, `a3`, `a7` y `10` corren completos y dan las mismas tablas de `output/tablas/` (diferencia máxima, 0,0008 en un valor p). `08_t7b_a4` y `08_t7b_a5` dan sus tablas principales, pero la última tabla de cada uno necesita archivos de XM procesados (`aportes_unidad_mensual.csv` y `gen_max_horaria_anual_xm.csv`), igual que `05`, `06`, `08_t7b_a6` y `09`. Esos archivos se generan con `code/00_tabla_maestra/` y `code/04_xm/`.

## Fuentes

Hansen et al. (2013), Global Forest Change v1.12; CHIRPS v3 (Funk et al., 2026); XM (generación, capacidad, caudales, precio de bolsa); DANE (índice de precios); IGAC (cuencas certificadas). Cada fuente conserva sus condiciones de uso.
