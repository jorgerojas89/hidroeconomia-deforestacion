"""
T7b · A4 · Inferencia por aleatorización y efecto mínimo detectable (ESPEC_T7b.md, A4; responde a 3.3).

Aleatorización: se reasignan las trayectorias completas de deforestación 2001–2024 (las tres medidas a la vez)
entre unidades del mismo tipo (12 filo entre sí, 14 embalse entre sí), 5.000 veces, semilla 20261120.
Cada permutación reestima el modelo principal por Frisch-Waugh-Lovell con la misma CRV1 por sistema A
(el factor de corrección se calibra con pyfixest en los datos reales; el script comprueba b y t).
p = (1 + #{|t perm| ≥ |t obs|}) / (1 + 5.000), para b1 y b1 + b2.

Efecto mínimo detectable (5 %, dos colas, 80 %):
  convencional  (t_{0,975; G−1} + z_0,80) × ee CRV1      (y la regla 2,8 × ee)
  bootstrap     (p95 de |t*| WCR + z_0,80) × ee sin corrección (el de la escala del t del WCR)
  aleatorización (p95 de |t perm| + z_0,80) × ee CRV1
Comparación con −1,07 y con Bosch y Hewlett (1982): 10–40 mm/año de caudal por cada 10 puntos de la cuenca
deforestada, traducido a pp de FC con la pendiente FC ~ ln(caudal) de A3 (mediana de filo). Necesita A3.

Salidas: t7b_a4_aleatorizacion, t7b_a4_mde, t7b_a4_literatura (.csv/.md), figura t7b_a4_aleatorizacion.png
"""
import importlib.util
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)

R_PERM = 5000
a = C.cargar_anual()
p = C.principal(a).dropna(subset=["fc_pp"] + C.CONTROLES + [f"D_{m}" for m in C.MEDIDAS]).reset_index(drop=True)
N, g = len(p), pd.factorize(p[C.CLUSTER])[0]
G = g.max() + 1
Z = np.column_stack([C.T._dummies(p, C.FE_ANUAL), p[C.CONTROLES].to_numpy(float)])
res_z = C.residualizar(Z)
yt = res_z(p["fc_pp"].to_numpy(float))
emb = p["embalse"].to_numpy(float)

# trayectorias completas por unidad (todas las filas del panel, no solo la muestra)
TRAY = {m: a.pivot_table(index="unidad", columns="anio", values=f"D_{m}") for m in C.MEDIDAS}


def b_t(Dv, factor=1.0):
    Xt = np.column_stack([res_z(Dv), res_z(Dv * emb)])
    XtX_inv = np.linalg.inv(Xt.T @ Xt)
    b = XtX_inv @ (Xt.T @ yt)
    u = yt - Xt @ b
    sc = np.zeros((G, 2))
    np.add.at(sc, g, Xt * u[:, None])
    V = factor * XtX_inv @ (sc.T @ sc) @ XtX_inv
    s = np.array([1.0, 1.0])
    return b, np.array([b[0] / np.sqrt(V[0, 0]), (s @ b) / np.sqrt(s @ V @ s)]), V


filas_p, filas_mde, dist_t = [], [], {}
unid = p["unidad"].to_numpy()
anio = p["anio"].to_numpy()
filo = sorted(p.loc[p["embalse"].eq(0), "unidad"].unique())
embs = sorted(p.loc[p["embalse"].eq(1), "unidad"].unique())
rng = np.random.default_rng(C.SEMILLA_PERM)
PERMS = []
for _ in range(R_PERM):
    mp = dict(zip(filo, rng.permutation(filo)))
    mp.update(dict(zip(embs, rng.permutation(embs))))
    PERMS.append(mp)

for m, (_, etq, _) in C.MEDIDAS.items():
    D = p[f"D_{m}"].to_numpy(float)
    A = C.ajustar(p, "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES)
    b_raw, _, V_raw = b_t(D)
    assert np.allclose(b_raw, A["b"][[f"D_{m}", f"DE_{m}"]].values, atol=1e-8), "FWL ≠ pyfixest"
    factor = A["V"].loc[f"D_{m}", f"D_{m}"] / V_raw[0, 0]
    _, t_obs, _ = b_t(D, factor)
    t_pf = A["b"][f"D_{m}"] / np.sqrt(A["V"].loc[f"D_{m}", f"D_{m}"])
    assert abs(t_obs[0] - t_pf) < 1e-6, "t calibrado ≠ pyfixest"
    tray = TRAY[m]
    tp = np.empty((R_PERM, 2))
    for k, mp in enumerate(PERMS):
        donante = np.array([mp[u] for u in unid])
        Dp = tray.to_numpy()[tray.index.get_indexer(donante), tray.columns.get_indexer(anio)]
        tp[k] = b_t(Dp, factor)[1]
    dist_t[m] = tp
    for j, nom in enumerate(["b1 (filo)", "b1 + b2 (embalse)"]):
        filas_p.append({"medida": m, "etiqueta": etq, "termino": nom, "estimado": [A["b"][f"D_{m}"], A["b"][f"D_{m}"] + A["b"][f"DE_{m}"]][j],
                        "t_obs": t_obs[j], "p_aleatorizacion": (1 + np.sum(np.abs(tp[:, j]) >= abs(t_obs[j]) - 1e-12)) / (1 + R_PERM),
                        "p95_abs_t_perm": np.quantile(np.abs(tp[:, j]), 0.95), "permutaciones": R_PERM})
    # MDE de b1
    f1 = C.prueba(A, "b1", {f"D_{m}": 1.0}, dist=True)
    ee = f1["ee"]
    tcrit = stats.t.ppf(0.975, A["G"] - 1)
    ee_wcb = abs(f1["estimado"] / f1["_t0"])
    c_boot = np.quantile(np.abs(f1["_tb"]), 0.95)
    c_perm = np.quantile(np.abs(tp[:, 0]), 0.95)
    mdes = {"2,8 × ee CRV1": 2.8 * ee, "convencional (t G−1)": (tcrit + C.Z80) * ee,
            "bootstrap WCR": (c_boot + C.Z80) * ee_wcb, "aleatorización": (c_perm + C.Z80) * ee}
    filas_mde.append({"medida": m, "etiqueta": etq, "b1": f1["estimado"], "ee_CRV1": ee, "t_critico_G-1": tcrit,
                      "p95_abs_t_WCR": c_boot, "ee_escala_WCR": ee_wcb, "p95_abs_t_perm": c_perm,
                      **{f"MDE {k}": v for k, v in mdes.items()}, "MDE_referencia (mayor)": max(mdes.values())})

perm = pd.DataFrame(filas_p)
mde = pd.DataFrame(filas_mde)
C.guardar(perm, "t7b_a4_aleatorizacion", "T7b · A4 · Inferencia por aleatorización",
          f"Trayectorias completas de deforestación permutadas entre unidades del mismo tipo, {R_PERM} veces (semilla "
          f"{C.SEMILLA_PERM}). Estadístico: t CRV1 por sistema A del modelo principal. p = (1 + #|t*| ≥ |t|)/(1 + R).")
C.guardar(mde, "t7b_a4_mde", "T7b · A4 · Efecto mínimo detectable de b1 (5 %, dos colas, 80 % de potencia)",
          "En pp de FC por unidad de la medida (acumulado: por punto % del bosque 2000 perdido). `MDE_referencia` = el "
          "mayor de los cuatro. Comparar con b1 = −1,07 del acumulado (T7).")

# literatura -------------------------------------------------------------------------------------------
pend = pd.read_csv(C.TAB / "t7b_a3_pendientes.csv")
pend_f = pend[pend["tipo"].eq("filo")]
s_lnq = pend_f["pend_lnq"].median()
mm = C.cargar_mensual()
qa = C.caudal_anual(a, mm).groupby("unidad")["q_mm"].mean()
fil = (C.principal(a).groupby("unidad").agg(embalse=("embalse", "first"), bosque_pct=("bosque2000_pct_cuenca", "first"),
                                             lluvia_mm=("lluvia_mm", "mean")).reset_index())
fil = fil[fil["embalse"].eq(0)].copy()
fil["q_mm"] = fil["unidad"].map(qa)
fil["fuente_q"] = np.where(fil["q_mm"].notna(), "XM", "0,5 × lluvia")
fil["q_mm"] = fil["q_mm"].fillna(0.5 * fil["lluvia_mm"])
for nivel, mm_por_pp in [("bajo (10 mm por 10 pp)", 1.0), ("alto (40 mm por 10 pp)", 4.0)]:
    fil[f"dQ_mm {nivel}"] = mm_por_pp * fil["bosque_pct"] / 100
    fil[f"dlnQ {nivel}"] = fil[f"dQ_mm {nivel}"] / fil["q_mm"]
    fil[f"dFC_pp {nivel}"] = fil[f"dlnQ {nivel}"] * s_lnq
C.guardar(fil, "t7b_a4_literatura", "T7b · A4 · Efecto implicado por la literatura en las centrales a filo",
          "Por punto % del bosque 2000 perdido: caudal anual +1 a +4 mm por punto de la cuenca deforestada (Bosch y Hewlett "
          "1982: 10–40 mm/año por cada 10 %), × fracción de la cuenca con bosque en 2000; en % del caudal medio (XM o 0,5 × "
          f"lluvia); × pendiente mediana de FC sobre ln(caudal) en filo (A3: {s_lnq:.2f} pp). Orden de magnitud; signo "
          "esperado positivo para el caudal anual. Mediana de filo: "
          f"{fil['dFC_pp bajo (10 mm por 10 pp)'].median():.4f} a {fil['dFC_pp alto (40 mm por 10 pp)'].median():.4f} pp.")

# figura -----------------------------------------------------------------------------------------------
plt.rcParams.update(C.ESTILO)
fig, axs = plt.subplots(1, 3, figsize=(12, 3.6))
for ax, (m, (_, etq, _)) in zip(axs, C.MEDIDAS.items()):
    t_o = perm.loc[perm["medida"].eq(m) & perm["termino"].eq("b1 (filo)"), "t_obs"].iloc[0]
    pv = perm.loc[perm["medida"].eq(m) & perm["termino"].eq("b1 (filo)"), "p_aleatorizacion"].iloc[0]
    ax.hist(dist_t[m][:, 0], bins=60, color=C.GRIS, edgecolor="white")
    ax.axvline(t_o, color=C.AZUL, lw=1.6)
    ax.set_title(f"{etq}\nt observado {t_o:.2f}; p aleatorización {pv:.3f}", fontsize=8.5, color=C.TINTA)
    ax.set_xlabel("t de b1 con trayectorias permutadas")
fig.tight_layout()
fig.savefig(C.FIG / "t7b_a4_aleatorizacion.png", dpi=200)
print(perm.round(4).to_string())
print(mde.round(3).T.to_string())
print(fil.round(4).to_string())
