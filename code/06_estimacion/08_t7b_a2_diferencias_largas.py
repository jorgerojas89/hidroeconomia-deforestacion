"""
T7b · A2 · Diferencias largas (ESPEC_T7b.md, A2; responde a 3.1).

Una observación por unidad con al menos 3 de 5 años obs_principal en 2001–05 y en 2020–24
(si quedan menos de 15 unidades: 2002–06 y 2019–23).
  ΔFC  = promedio FC (pp) ventana 2 − ventana 1 (años en la muestra)
  ΔD   = acumulado: D(fin ventana 2) − D(fin ventana 1); flujos (ha, %): promedio del flujo anual
         ventana 2 − ventana 1 (el acumulado al final de la ventana no existe para un flujo)
  Δlluvia = promedio de lluvia (miles de mm) ventana 2 − ventana 1 (años en la muestra)
  ΔFC ~ ΔD + Embalse + ΔD×Embalse + Δlluvia, MCO; HC1 y HC3; WCR de Webb por sistema A. Variante sin Miel I.

Salidas: t7b_a2_datos, t7b_a2_diferencias_largas (.csv/.md), figura t7b_a2_diferencias_largas.png
"""
import importlib.util
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

a = C.cargar_anual()
p = C.principal(a)


def construir(v1, v2):
    filas = []
    for u, d in p.groupby("unidad"):
        w1, w2 = d[d["anio"].between(*v1)], d[d["anio"].between(*v2)]
        if len(w1) < 3 or len(w2) < 3:
            continue
        full = a[a["unidad"].eq(u)].set_index("anio")
        f = {"unidad": u, "embalse": int(d["embalse"].iloc[0]), "sistema_geom_A": d["sistema_geom_A"].iloc[0],
             "anios_v1": len(w1), "anios_v2": len(w2), "cap_mw": d["cap_mw"].mean(),
             "dFC": w2["fc_pp"].mean() - w1["fc_pp"].mean(), "dLluvia": w2["lluvia"].mean() - w1["lluvia"].mean(),
             "dD_acum_pct": full.loc[v2[1], "D_acum_pct"] - full.loc[v1[1], "D_acum_pct"],
             "D_acum_fin_v2": full.loc[v2[1], "D_acum_pct"]}
        for m in ["flujo_ha", "flujo_pct"]:
            f[f"dD_{m}"] = full.loc[v2[0]:v2[1], f"D_{m}"].mean() - full.loc[v1[0]:v1[1], f"D_{m}"].mean()
        filas.append(f)
    return pd.DataFrame(filas)


V1, V2 = (2001, 2005), (2020, 2024)
x = construir(V1, V2)
nota_v = f"Ventanas {V1[0]}–{V1[1]} y {V2[0]}–{V2[1]}: {len(x)} unidades."
if len(x) < 15:
    V1, V2 = (2002, 2006), (2019, 2023)
    x = construir(V1, V2)
    nota_v = f"Con 2001–05 y 2020–24 quedaban menos de 15 unidades; se usan {V1[0]}–{V1[1]} y {V2[0]}–{V2[1]}: {len(x)} unidades."

filas = []
for m, (_, etq, _) in C.MEDIDAS.items():
    for variante, dd in [("todas", x), ("sin Miel I", x[x["unidad"].ne("MIEL I")])]:
        dd = dd.copy()
        dd["dD"] = dd[f"dD_{m}"]
        dd["dDE"] = dd["dD"] * dd["embalse"]
        Xdf = sm.add_constant(dd[["dD", "embalse", "dDE", "dLluvia"]])
        X, y = Xdf.to_numpy(float), dd["dFC"].to_numpy(float)
        r1 = sm.OLS(y, Xdf).fit(cov_type="HC1")
        r3 = sm.OLS(y, Xdf).fit(cov_type="HC3")
        G = dd["sistema_geom_A"].nunique()
        for nom, pes in {"b(ΔD) filo": {"dD": 1}, "diferencia embalse": {"dDE": 1},
                         "b(ΔD) embalse (suma)": {"dD": 1, "dDE": 1}, "Δlluvia": {"dLluvia": 1}}.items():
            av = np.array([pes.get(c, 0.0) for c in Xdf.columns])
            est = float(av @ r1.params.values)
            se1 = float(np.sqrt(av @ r1.cov_params().values @ av))
            se3 = float(np.sqrt(av @ r3.cov_params().values @ av))
            df_res = len(dd) - X.shape[1]
            _, p_wcb, _ = C.wcr_dist(y, X, av, dd["sistema_geom_A"].to_numpy())
            filas.append({"medida": m, "etiqueta": etq, "variante": variante, "termino": nom, "estimado": est,
                          "ee_HC1": se1, "p_HC1": 2 * stats.t.sf(abs(est / se1), df_res),
                          "ee_HC3": se3, "p_HC3": 2 * stats.t.sf(abs(est / se3), df_res),
                          "p_wcb_sistema": p_wcb, "N": len(dd), "unidades_filo": int((dd["embalse"] == 0).sum()),
                          "G_sistemas": G, "R2": r1.rsquared})
res = pd.DataFrame(filas)
C.guardar(x, "t7b_a2_datos", "T7b · A2 · Datos de las diferencias largas (una fila por unidad)", nota_v)
C.guardar(res, "t7b_a2_diferencias_largas", "T7b · A2 · Diferencias largas",
          nota_v + " ΔFC en pp; ΔD acumulado en puntos del bosque 2000 perdidos entre el fin de cada ventana; ΔD de flujo = "
          "cambio en el flujo anual promedio (miles de ha o % del bosque 2000). MCO; p con t de N − 5 gl; WCR de Webb "
          "agrupado por sistema A (9.999).")

# figura -------------------------------------------------------------------------------------
plt.rcParams.update(C.ESTILO)
fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
for ax, (m, (_, etq, _)) in zip(axs, C.MEDIDAS.items()):
    for emb, col, lab in [(0, C.AZUL, "Filo"), (1, C.NARANJA, "Embalse")]:
        d = x[x["embalse"].eq(emb)]
        ax.scatter(d[f"dD_{m}"], d["dFC"], s=np.clip(np.sqrt(d["cap_mw"]) * 6, 12, 160), color=col, alpha=0.8,
                   edgecolor="white", linewidth=0.6, label=lab, zorder=3)
        if len(d) >= 3:
            b = np.polyfit(d[f"dD_{m}"], d["dFC"], 1)
            xs = np.linspace(d[f"dD_{m}"].min(), d[f"dD_{m}"].max(), 10)
            ax.plot(xs, np.polyval(b, xs), color=col, lw=1, alpha=0.7)
        for _, r in d.iterrows():
            ax.annotate(r["unidad"].title(), (r[f"dD_{m}"], r["dFC"]), fontsize=6.5, color=C.TINTA2,
                        xytext=(3, 3), textcoords="offset points")
    ax.axhline(0, color=C.GRIS, lw=0.8)
    ax.set_xlabel(("Δ deforestación acumulada " if m == "acum_pct" else "Δ flujo anual promedio ") + f"({etq.split('(')[-1]}")
    ax.set_ylabel("Δ FC (pp)")
ax = axs[0]
ax.legend(frameon=False, loc="best")
fig.suptitle(f"A2 · Diferencias largas: {V2[0]}–{V2[1]} menos {V1[0]}–{V1[1]} (tamaño: capacidad; rectas simples por tipo, "
             "sin controles)", fontsize=9.5, color=C.TINTA)
fig.tight_layout()
fig.savefig(C.FIG / "t7b_a2_diferencias_largas.png", dpi=200)
print(nota_v)
print(res.round(4).to_string())
