"""
T7b · A6 · Hidrología directa (ESPEC_T7b.md, A6; responde a 3.7 y al mecanismo).

Unidades con caudal de XM (aportes_unidad_mensual.csv), años obs_principal con los 12 meses de caudal.
 (a) coeficiente de escorrentía = caudal anual en mm sobre la ATCH / lluvia CHIRPS anual (en %)
 (b) fracción del caudal anual en los 4 meses secos propios de la cuenca (seca_principal; en %)
Cada una ~ D + trasvases de Miel I | unidad + año, todas las unidades y por tipo; variante con lluvia
(anual para a; fracción de lluvia en meses secos para b) y variante sin Miel I. Errores por sistema A (CRV1
y WCR de Webb) y, aparte, por unidad. Esperado: (a) sube, (b) baja con la deforestación.

Salidas: t7b_a6_datos, t7b_a6_hidrologia (.csv/.md)
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

a = C.cargar_anual()
mm = C.cargar_mensual()
p = C.principal(a)
q = C.caudal_anual(a, mm)
x = p.merge(q, on=["unidad", "anio"], how="inner")
x["escorrentia_pct"] = 100 * x["q_mm"] / x["lluvia_mm"]
x["frac_seca_q_pct"] = 100 * x["frac_seca_q"]
x["lluvia_seca_frac_pct"] = 100 * x["lluvia_seca_frac"]

# conteo y huecos
con_q = sorted(q["unidad"].unique())
en_p = p[p["unidad"].isin(con_q)]
hueco = en_p[en_p["hueco_caudal_chinchina"].eq(1)].groupby("unidad").size()
cnt = (en_p.groupby("unidad").size().rename("anios_obs_principal").to_frame()
       .join(x.groupby("unidad").size().rename("anios_con_caudal_completo"))
       .join(hueco.rename("anios_hueco_chinchina")).fillna(0).astype(int).reset_index())
cnt["tipo"] = cnt["unidad"].map(p.drop_duplicates("unidad").set_index("unidad")["embalse"]).map({0: "filo", 1: "embalse"})
cnt["escorrentia_media_pct"] = cnt["unidad"].map(x.groupby("unidad")["escorrentia_pct"].mean())
cnt["frac_seca_media_pct"] = cnt["unidad"].map(x.groupby("unidad")["frac_seca_q_pct"].mean())
cnt["asignacion"] = cnt["unidad"].map(x.groupby("unidad")["asignacion"].agg(lambda s: ";".join(sorted(set(s)))))

filas = []
VARS = {"escorrentia_pct": ("(a) coef. de escorrentía (%)", "lluvia"),
        "frac_seca_q_pct": ("(b) fracción del caudal en meses secos (%)", "lluvia_seca_frac_pct")}
for yv, (ety, ctrl) in VARS.items():
    for grupo, d in [("todas", x), ("filo", x[x["embalse"].eq(0)]), ("embalse", x[x["embalse"].eq(1)]),
                     ("todas sin Miel I", x[x["unidad"].ne("MIEL I")])]:
        for con_ll in [False, True]:
            for cl in ["sistema_geom_A", "unidad"]:
                for m, (_, etq, _) in C.MEDIDAS.items():
                    regs = [f"D_{m}", "trasv_guarino", "trasv_manso"] + ([ctrl] if con_ll else [])
                    A = C.ajustar(d, yv, regs, cluster=cl)
                    filas.append(C.prueba(A, "b(D)", {f"D_{m}": 1.0}, extra={
                        "y": ety, "grupo": grupo, "control_lluvia": "sí" if con_ll else "no",
                        "agrupado_por": cl, "medida": m, "etiqueta": etq}))
res = pd.DataFrame(filas)
C.guardar(cnt, "t7b_a6_datos", "T7b · A6 · Unidades con caudal de XM y años usados",
          "Años obs_principal con los 12 meses de caudal. El hueco del Chinchiná (2018–22: Esmeralda, San Francisco, Ínsula, "
          "Municipal) queda fuera por falta de dato. Miel I: el caudal incluye lo trasvasado desde dic-2010 (Guarinó) y "
          "jun-2013 (Manso) y la ATCH incluye esas áreas todo el periodo: por eso los controles de trasvase.")
C.guardar(res, "t7b_a6_hidrologia", "T7b · A6 · Hidrología directa contra la deforestación",
          "y ~ D + trasvases de Miel I (+ lluvia en la variante) | unidad + año. Escorrentía y fracción seca en %. "
          "Esperado según la hidrología forestal: (a) positivo, (b) negativo. Con pocos sistemas (filo: 3) el WCR por sistema "
          "es poco informativo; se agrega la agrupación por unidad.",
          ["y", "grupo", "control_lluvia", "agrupado_por", "medida", "estimado", "ee", "p_conv", "p_wcb", "N", "unidades", "G"])
print(cnt.round(2).to_string())
print(res[res["agrupado_por"].eq("sistema_geom_A")][["y", "grupo", "control_lluvia", "medida", "estimado", "ee", "p_conv", "p_wcb", "N", "G"]].round(4).to_string())
