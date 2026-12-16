"""
T7b · A5 · Peso de las centrales (ESPEC_T7b.md, A5; responde a 3.4).

1. Modelo principal ponderado por la capacidad media de la unidad (MW, en su muestra).
2. Sin unidades de capacidad media < 1 MW; aparte, < 10 MW.
3. Influencia por unidad: b1 sin la unidad − b1 con todas (tres medidas), deforestación acumulada en 2024,
   capacidad media, FC medio y peso en la identificación (suma de D residualizado² de la unidad / total;
   D residualizado sobre D×Embalse, controles y efectos fijos).
4. San Francisco: capacidad declarada frente a la generación horaria máxima de cada año (XM).

Salidas: t7b_a5_ponderado_y_muestras, t7b_a5_influencia, t7b_a5_san_francisco (.csv/.md)
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

a = C.cargar_anual()
p = C.principal(a)
cap = p.groupby("unidad")["cap_mw"].mean()
p["w_mw"] = p["unidad"].map(cap)

# 1–2 ---------------------------------------------------------------------------------------------
filas = []
variantes = [("sin ponderar (principal T7)", p, None), ("ponderado por MW medio", p, "w_mw"),
             ("sin unidades < 1 MW", p[p["w_mw"].ge(1)], None), ("sin unidades < 10 MW", p[p["w_mw"].ge(10)], None)]
for nom_v, d, w in variantes:
    for m, (_, etq, _) in C.MEDIDAS.items():
        A = C.ajustar(d, "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES, pesos=w)
        filo_n = d.loc[d["embalse"].eq(0), "unidad"].nunique()
        for nom, pes in C.basicas(m).items():
            filas.append(C.prueba(A, nom, pes, extra={"medida": m, "etiqueta": etq, "variante": nom_v, "unidades_filo": filo_n}))
res = pd.DataFrame(filas)
fuera1 = sorted(cap[cap < 1].index)
fuera10 = sorted(cap[cap < 10].index)
C.guardar(res, "t7b_a5_ponderado_y_muestras", "T7b · A5 · Ponderado por capacidad y sin microcentrales",
          f"Capacidad media de cada unidad en su muestra. < 1 MW: {', '.join(fuera1)}. < 10 MW: {', '.join(fuera10)}. "
          "Errores por sistema A; p CRV1 y WCR de Webb (9.999; con pesos, sobre las variables × raíz del peso).",
          ["variante", "medida", "termino", "estimado", "ee", "p_conv", "p_wcb", "N", "unidades", "unidades_filo", "G"])

# 3 influencia --------------------------------------------------------------------------------------
base = {m: C.ajustar(p, "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES)["b"][f"D_{m}"] for m in C.MEDIDAS}
info = (a[a["anio"].eq(2024)].set_index("unidad")["def_acum_pct"])
f_inf = []
for u in sorted(p["unidad"].unique()):
    du = p[p["unidad"].eq(u)]
    f = {"unidad": u, "tipo": "embalse" if du["embalse"].iloc[0] == 1 else "filo", "sistema_A": du["sistema_geom_A"].iloc[0],
         "cap_mw_media": cap[u], "fc_medio_pp": du["fc_pp"].mean(), "anios": len(du), "def_acum_2024_pct": info.get(u, np.nan),
         "destacada": "sí" if u in C.DESTACAR else ""}
    for m in C.MEDIDAS:
        b_sin = C.ajustar(p[p["unidad"].ne(u)], "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES)["b"].get(f"D_{m}", np.nan)
        f[f"b1_sin_{m}"] = b_sin
        f[f"cambio_b1_{m}"] = b_sin - base[m]
    f_inf.append(f)
inf = pd.DataFrame(f_inf)
# peso en la identificación de b1
d = p.dropna(subset=["fc_pp"] + C.CONTROLES)
Zb = np.column_stack([C.T._dummies(d, C.FE_ANUAL), d[C.CONTROLES].to_numpy(float)])
for m in C.MEDIDAS:
    rz = C.residualizar(np.column_stack([Zb, d[f"DE_{m}"].to_numpy(float)]))
    r = rz(d[f"D_{m}"].to_numpy(float))
    w = pd.Series(r ** 2, index=d["unidad"].values).groupby(level=0).sum()
    inf[f"peso_ident_{m}"] = inf["unidad"].map(w / w.sum())
inf = inf.sort_values("cambio_b1_acum_pct", key=np.abs, ascending=False)
C.guardar(inf, "t7b_a5_influencia", "T7b · A5 · Influencia de cada unidad sobre b1",
          "`cambio_b1_*` = b1 sin la unidad − b1 con todas (b1 acumulado con todas: "
          f"{base['acum_pct']:.3f}; flujo ha: {base['flujo_ha']:.3f}; flujo %: {base['flujo_pct']:.3f}). `peso_ident_*`: "
          "fracción de la varianza de D residualizado (sobre D×Embalse, controles y efectos fijos) que aporta la unidad; "
          "las de embalse aportan 0 a b1 porque su variación la absorbe D×Embalse. Ordenado por |cambio| en el acumulado.")

# 4 San Francisco ----------------------------------------------------------------------------------
gm = pd.read_csv(C.ruta_datos("xm_procesado/gen_max_horaria_anual_xm.csv"), encoding="utf-8-sig").set_index("recurso")
cadena = ["SAN FRANCISCO", "ESMERALDA", "INSULA", "MUNICIPAL"]
sf = []
for u in cadena:
    du = a[a["unidad"].eq(u) & a["anio"].between(2001, 2024)].set_index("anio")
    cod = du["codigo_xm"].dropna().iloc[0] if du["codigo_xm"].notna().any() else u
    fila_gm = None
    for k in [u, str(cod)]:
        if k in gm.index:
            fila_gm = gm.loc[k]
            break
    for t in du.index:
        mx = float(fila_gm.get(str(t), np.nan)) if fila_gm is not None else np.nan
        sf.append({"unidad": u, "anio": t, "cap_mw_xm": du.loc[t, "cap_mw"], "gen_gwh": du.loc[t, "gen_gwh"],
                   "fc": du.loc[t, "fc"], "gen_max_horaria_mw": mx,
                   "max_horaria_sobre_cap": mx / du.loc[t, "cap_mw"] if du.loc[t, "cap_mw"] else np.nan,
                   "fc_con_max_horaria": du.loc[t, "gen_gwh"] * 1000 / (mx * (8784 if t % 4 == 0 else 8760)) if mx else np.nan})
sf = pd.DataFrame(sf)
res_sf = sf.groupby("unidad")[["cap_mw_xm", "gen_max_horaria_mw", "max_horaria_sobre_cap", "fc", "fc_con_max_horaria"]].median()
C.guardar(sf, "t7b_a5_san_francisco", "T7b · A5 · San Francisco y la cadena del Chinchiná: capacidad declarada frente a generación",
          "`gen_max_horaria_mw`: la mayor generación horaria del año en XM (MWh en una hora). Si la central nunca pasa de una "
          "fracción de su capacidad declarada, el FC bajo puede ser capacidad mal declarada. Medianas 2001–2024:\n\n"
          + C.T.a_markdown(res_sf.reset_index(), dec=3))
print(res.round(4).to_string())
print(inf.round(3).to_string())
print(res_sf.round(3).to_string())
print(sf[sf["unidad"].eq("SAN FRANCISCO")].round(3).to_string())
