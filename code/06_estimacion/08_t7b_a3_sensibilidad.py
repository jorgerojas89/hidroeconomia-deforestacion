"""
T7b · A3 · Sensibilidad hidrológica (ESPEC_T7b.md, A3; responde a 3.2).

1. Por unidad (26), años obs_principal (≥ 8): MCO de FC (pp) sobre la anomalía de lluvia (% de la media,
   `lluvia_anom_pct`); también con tendencia lineal. Verificación: MCO de FC (pp) sobre ln(caudal medio anual)
   en las unidades con serie de XM (años con caudal completo, ≥ 5).
2. Sensible = pendiente sobre la lluvia mayor que la mediana de su tipo.
3. Modelo principal + D×S + D×S×Embalse: efectos en filo / embalse, sensibles / no sensibles.

Salidas: t7b_a3_pendientes, t7b_a3_heterogeneidad (.csv/.md), figura t7b_a3_pendientes.png
"""
import importlib.util
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

p = C.principal(C.cargar_anual())
MIN_LLUVIA, MIN_Q = 8, 5

filas = []
for u, d in p.groupby("unidad"):
    f = {"unidad": u, "tipo": "embalse" if d["embalse"].iloc[0] == 1 else "filo", "embalse": int(d["embalse"].iloc[0]),
         "sistema_geom_A": d["sistema_geom_A"].iloc[0], "n": len(d), "cap_mw": d["cap_mw"].mean(), "fc_medio_pp": d["fc_pp"].mean()}
    dd = d.dropna(subset=["fc_pp", "lluvia_anom_pct"])
    if len(dd) >= MIN_LLUVIA:
        r = sm.OLS(dd["fc_pp"], sm.add_constant(dd[["lluvia_anom_pct"]])).fit()
        rt = sm.OLS(dd["fc_pp"], sm.add_constant(dd[["lluvia_anom_pct", "tendencia"]])).fit()
        f.update({"pend_lluvia": r.params["lluvia_anom_pct"], "ee_lluvia": r.bse["lluvia_anom_pct"],
                  "p_lluvia": r.pvalues["lluvia_anom_pct"], "r_fc_lluvia": dd["fc_pp"].corr(dd["lluvia_anom_pct"]),
                  "pend_lluvia_con_tend": rt.params["lluvia_anom_pct"]})
    dq = d[d["q_anio_completo"].eq(1) & d["q_media_m3s"].gt(0)].dropna(subset=["fc_pp"])
    f["n_caudal"] = len(dq)
    if len(dq) >= MIN_Q:
        lq = np.log(dq["q_media_m3s"])
        r = sm.OLS(dq["fc_pp"], sm.add_constant(lq.rename("ln_q"))).fit()
        f.update({"pend_lnq": r.params["ln_q"], "ee_lnq": r.bse["ln_q"], "p_lnq": r.pvalues["ln_q"],
                  "r_fc_caudal": dq["fc_pp"].corr(dq["q_media_m3s"])})
    filas.append(f)
pend = pd.DataFrame(filas)
med = pend.groupby("tipo")["pend_lluvia"].median()
pend["mediana_tipo"] = pend["tipo"].map(med)
pend["sensible"] = np.where(pend["pend_lluvia"].isna(), np.nan, (pend["pend_lluvia"] > pend["mediana_tipo"]).astype(float))
pend = pend.sort_values(["tipo", "pend_lluvia"], ascending=[True, False])
C.guardar(pend, "t7b_a3_pendientes", "T7b · A3 · Sensibilidad hidrológica por unidad (diagnóstico de validación)",
          f"`pend_lluvia`: pp de FC por punto % de anomalía de lluvia (MCO, ≥ {MIN_LLUVIA} años obs_principal). "
          f"`pend_lnq`: pp de FC por unidad de ln(caudal medio anual de XM), años con caudal completo (≥ {MIN_Q}); "
          "el hueco del Chinchiná 2018–22 queda fuera. `sensible` = pendiente sobre la lluvia mayor que la mediana de su tipo "
          f"(filo {med.get('filo', np.nan):.3f}; embalse {med.get('embalse', np.nan):.3f}). Unidades sin pendiente quedan fuera del modelo.")

# modelo con heterogeneidad ------------------------------------------------------------------------
p = p.merge(pend[["unidad", "sensible"]], on="unidad", how="left")
q = p[p["sensible"].notna()].copy()
fuera = sorted(set(p["unidad"]) - set(q["unidad"]))
res = []
for m, (_, etq, _) in C.MEDIDAS.items():
    D, DE = f"D_{m}", f"DE_{m}"
    q["DS"] = q[D] * q["sensible"]
    q["DSE"] = q["DS"] * q["embalse"]
    A = C.ajustar(q, "fc_pp", [D, DE, "DS", "DSE"] + C.CONTROLES)
    pr = {"filo no sensible (b1)": {D: 1}, "filo sensible (b1 + bS)": {D: 1, "DS": 1},
          "filo: sensible − no sensible (bS)": {"DS": 1},
          "embalse no sensible (b1 + b2)": {D: 1, DE: 1}, "embalse sensible (b1 + b2 + bS + bSE)": {D: 1, DE: 1, "DS": 1, "DSE": 1},
          "embalse: sensible − no sensible (bS + bSE)": {"DS": 1, "DSE": 1}}
    for nom, pes in pr.items():
        res.append(C.prueba(A, nom, pes, extra={"medida": m, "etiqueta": etq}))
res = pd.DataFrame(res)
sens = pend[pend["sensible"].eq(1)].groupby("tipo")["unidad"].apply(lambda s: ", ".join(sorted(s))).to_dict()
C.guardar(res, "t7b_a3_heterogeneidad", "T7b · A3 · Efecto de la deforestación según la sensibilidad hidrológica",
          "Modelo principal + D×S + D×S×Embalse (S = sensible). Errores por sistema A; p CRV1 y WCR de Webb (9.999). "
          f"Fuera por no tener pendiente: {', '.join(fuera) or 'ninguna'}. Sensibles filo: {sens.get('filo', '')}. "
          f"Sensibles embalse: {sens.get('embalse', '')}.",
          ["medida", "termino", "estimado", "ee", "t", "p_conv", "p_wcb", "N", "unidades", "G"])

# figura --------------------------------------------------------------------------------------------
plt.rcParams.update(C.ESTILO)
fig, axs = plt.subplots(1, 2, figsize=(11, 5.6))
for ax, col, xl in [(axs[0], "pend_lluvia", "pp de FC por 1 % de anomalía de lluvia"),
                    (axs[1], "pend_lnq", "pp de FC por unidad de ln(caudal)")]:
    d = pend.dropna(subset=[col]).sort_values(["tipo", col])
    ee = d[col.replace("pend", "ee")]
    y = np.arange(len(d))
    colores = [C.AZUL if t == "filo" else C.NARANJA for t in d["tipo"]]
    ax.errorbar(d[col], y, xerr=1.96 * ee, fmt="none", ecolor=C.GRIS, lw=1, zorder=1)
    ax.scatter(d[col], y, c=colores, s=22, zorder=2)
    ax.set_yticks(y)
    ax.set_yticklabels([u.title() for u in d["unidad"]], fontsize=7)
    ax.axvline(0, color=C.GRIS, lw=0.8)
    ax.set_xlabel(xl)
axs[0].set_title("FC sobre anomalía de lluvia (26 unidades)", fontsize=9, color=C.TINTA)
axs[1].set_title("FC sobre ln(caudal de XM), unidades con serie", fontsize=9, color=C.TINTA)
fig.text(0.01, 0.01, "Azul: filo; naranja: embalse. Barras: IC 95 % (MCO).", fontsize=7.5, color=C.TINTA2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(C.FIG / "t7b_a3_pendientes.png", dpi=200)
print(pend.round(3).to_string())
print(res[["medida", "termino", "estimado", "ee", "p_conv", "p_wcb", "N"]].round(4).to_string())
