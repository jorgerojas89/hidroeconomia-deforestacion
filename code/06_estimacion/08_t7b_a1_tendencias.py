"""
T7b · A1 · Tendencias lineales propias de cada unidad (ESPEC_T7b.md, A1; responde a 3.1 de la evaluación).

Modelo principal + tendencia × indicadora de unidad, tres medidas. Se reporta junto al modelo sin tendencias
y con el diagnóstico de cuánta varianza de D queda después de las tendencias.

Salida: t7b_a1_tendencias (.csv/.md)
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

p = C.principal(C.cargar_anual())
unidades = sorted(p["unidad"].unique())
TR = []
for u in unidades:
    c = "tr_" + "".join(ch if ch.isalnum() else "_" for ch in u)
    p[c] = p["tendencia"] * p["unidad"].eq(u)
    TR.append(c)

filas, diag = [], []
for m, (_, etq, _) in C.MEDIDAS.items():
    for variante, extra in [("sin tendencias (principal T7)", []), ("con tendencia propia por unidad", TR)]:
        A = C.ajustar(p, "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES + extra)
        for nom, pes in C.basicas(m).items():
            filas.append(C.prueba(A, nom, pes, extra={"medida": m, "etiqueta": etq, "variante": variante}))
    # diagnóstico: varianza de D residual tras FE + controles, con y sin tendencias
    d = p.dropna(subset=["fc_pp", f"D_{m}"] + C.CONTROLES)
    Z0 = np.column_stack([C.T._dummies(d, C.FE_ANUAL), d[C.CONTROLES].to_numpy(float)])
    Z1 = np.column_stack([Z0, d[TR].to_numpy(float)])
    v = d[f"D_{m}"].to_numpy(float)
    r0, r1 = C.residualizar(Z0)(v), C.residualizar(Z1)(v)
    diag.append({"medida": m, "etiqueta": etq, "var_D_tras_FE": float(r0 @ r0), "var_D_tras_FE_y_tendencias": float(r1 @ r1),
                 "fraccion_que_queda": float((r1 @ r1) / (r0 @ r0))})

res = pd.DataFrame(filas)
dg = pd.DataFrame(diag)
cols = ["medida", "variante", "termino", "estimado", "ee", "t", "p_conv", "p_wcb", "N", "unidades", "G"]
nota = ("Modelo principal (efectos fijos de unidad y año, lluvia, trasvases de Miel I) con y sin `tendencia × unidad` "
        "(tendencia = año − 2000; pyfixest retira la tendencia colineal con los efectos fijos de año). Errores por sistema A; "
        "p convencional CRV1 (G − 1 gl) y WCR de Webb (9.999). Ituango (2 años) queda ajustada exactamente.\n\n"
        "**Diagnóstico:** fracción de la varianza de D (después de efectos fijos y controles) que queda al agregar las "
        "tendencias propias.\n\n" + C.T.a_markdown(dg, dec=4))
C.guardar(res, "t7b_a1_tendencias", "T7b · A1 · Tendencias lineales propias por unidad", nota, cols)
print(res[cols].round(4).to_string())
print(dg.round(4).to_string())
