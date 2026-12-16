"""
T7b · A7 · Peores meses en las centrales a filo (ESPEC_T7b.md, A7; responde a 3.2).

Por unidad-año (12 unidades de filo, años obs_principal; meses obs_principal_mes): percentil 10 (interpolación
lineal) y mínimo del FC mensual (pp). Variante: sin los meses con mes_sin_registro (se exigen ≥ 9 meses).
Modelo: y ~ D + lluvia | unidad + año (filo: sin interacción ni trasvases), tres medidas. Errores por
sistema A (5) con CRV1 y WCR de Webb; aparte por unidad (12). Referencia: el FC anual en la misma muestra.

Salida: t7b_a7_peores_meses (.csv/.md)
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

a = C.cargar_anual()
p = C.principal(a)
p = p[p["embalse"].eq(0)].copy()
mm = C.cargar_mensual()
mm = mm[mm["obs_principal_mes"].eq(1) & mm["embalse"].eq(0)]
mm = mm.merge(p[["unidad", "anio"]], on=["unidad", "anio"])


def colas(df, nombre):
    g = df.groupby(["unidad", "anio"])["fc_pp"]
    r = pd.DataFrame({f"p10_{nombre}": g.quantile(0.10), f"min_{nombre}": g.min(), f"meses_{nombre}": g.size()})
    return r.reset_index()


c_todos = colas(mm, "todos")
c_reg = colas(mm[mm["mes_sin_registro"].eq(0)], "con_registro")
c_reg.loc[c_reg["meses_con_registro"] < 9, ["p10_con_registro", "min_con_registro"]] = np.nan
x = p.merge(c_todos, on=["unidad", "anio"], how="left").merge(c_reg, on=["unidad", "anio"], how="left")

filas = []
for yv, ety in [("p10_todos", "p10 del FC mensual, todos los meses"), ("min_todos", "mínimo del FC mensual, todos los meses"),
                ("p10_con_registro", "p10, sin meses sin registro"), ("min_con_registro", "mínimo, sin meses sin registro"),
                ("fc_pp", "referencia: FC anual")]:
    for cl in ["sistema_geom_A", "unidad"]:
        for m, (_, etq, _) in C.MEDIDAS.items():
            A = C.ajustar(x, yv, [f"D_{m}", "lluvia"], cluster=cl)
            filas.append(C.prueba(A, "b(D) filo", {f"D_{m}": 1.0}, extra={"y": ety, "agrupado_por": cl, "medida": m, "etiqueta": etq,
                                                                         "media_y": x[yv].mean()}))
res = pd.DataFrame(filas)
C.guardar(res, "t7b_a7_peores_meses", "T7b · A7 · Cola baja del FC mensual en las centrales a filo",
          "y ~ D + lluvia (miles de mm) | unidad + año, 12 unidades de filo. p10 con interpolación lineal sobre los meses del año. "
          "La variante sin meses sin registro exige al menos 9 meses. Errores por sistema A (5 grupos) y por unidad (12); "
          "p CRV1 (G − 1 gl) y WCR de Webb (9.999).",
          ["y", "agrupado_por", "medida", "estimado", "ee", "p_conv", "p_wcb", "media_y", "N", "unidades", "G"])
print(res[["y", "agrupado_por", "medida", "estimado", "ee", "p_conv", "p_wcb", "media_y", "N", "G"]].round(4).to_string())
