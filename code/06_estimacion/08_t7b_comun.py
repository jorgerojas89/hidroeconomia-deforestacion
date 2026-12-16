"""
T7b · utilidades comunes de los análisis exploratorios A1–A7.

Especificación: 03_codigo/05_estimacion/ESPEC_T7b.md (subida a la rama tesis-2.0 antes de estimar).
Importa t7_comun.py sin modificarlo: mismo panel, mismas medidas, mismo WCR de Webb (9.999 réplicas,
semilla 20261119), misma agrupación por sistema A. Lo que se agrega aquí:

- `ajustar`: modelo con pyfixest (CRV1) que guarda la matriz completa (efectos fijos como indicadoras)
  para el bootstrap, con pesos opcionales (WCR sobre las variables multiplicadas por la raíz del peso).
- `prueba`: combinación lineal de coeficientes con p convencional (t con G − 1 gl) y p WCR.
- `wcr_dist`: el mismo algoritmo de t7_comun.wcr, pero devuelve además la distribución de t* (A4).
- `ruta_datos`: lee un archivo de 02_datos; si OneDrive lo tiene solo en la nube y falla
  ("Resource deadlock avoided"), usa la copia de la carpeta indicada en la variable T7B_COPIA.

Uso: los scripts 08_t7b_a*.py cargan este módulo con importlib (el nombre empieza con número).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyfixest as pf
from scipy import stats

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import t7_comun as T  # noqa: E402

COPIA = Path(os.environ["T7B_COPIA"]) if os.environ.get("T7B_COPIA") else None
DATOS = T.ROOT / "02_datos"
TAB, FIG = T.TAB, T.FIG
MEDIDAS, CONTROLES, CLUSTER, FE_ANUAL = T.MEDIDAS, T.CONTROLES, T.CLUSTER, T.FE_ANUAL
SEMILLA_PERM = 20261120
Z80 = stats.norm.ppf(0.80)          # 0,8416
DESTACAR = ["RIO GRANDE", "PAJARITO", "SAN FRANCISCO"]

AZUL, NARANJA, GRIS, TINTA, TINTA2 = "#2a78d6", "#eb6834", "#d9d8d4", "#0b0b0b", "#52514e"
ESTILO = {"font.size": 9, "axes.edgecolor": GRIS, "axes.labelcolor": TINTA2, "xtick.color": TINTA2,
          "ytick.color": TINTA2, "axes.spines.top": False, "axes.spines.right": False,
          "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb"}


def ruta_datos(rel: str) -> Path:
    """Ruta en 02_datos; si no se puede leer y hay copia en T7B_COPIA (mismo nombre de archivo), la copia."""
    p = DATOS / rel
    try:
        with open(p, "rb") as f:
            f.read(1)
        return p
    except OSError:
        if COPIA and (COPIA / Path(rel).name).exists():
            return COPIA / Path(rel).name
        raise


def cargar_anual() -> pd.DataFrame:
    if COPIA:
        T.PANEL = COPIA if (COPIA / "panel_anual.csv").exists() or (COPIA / "panel_anual.parquet").exists() else T.PANEL
    return T.cargar_anual()


def cargar_mensual() -> pd.DataFrame:
    if COPIA:
        T.PANEL = COPIA if (COPIA / "panel_mensual.parquet").exists() or (COPIA / "panel_mensual.csv").exists() else T.PANEL
    return T.cargar_mensual()


def principal(a: pd.DataFrame) -> pd.DataFrame:
    return a[a["obs_principal"].eq(1)].copy()


# --------------------------------------------------------------------------------------
# Estimación
# --------------------------------------------------------------------------------------
def ajustar(df: pd.DataFrame, y: str, regs: list[str], fe: str | None = FE_ANUAL, cluster: str = CLUSTER,
            pesos: str | None = None) -> dict:
    d = df.dropna(subset=[y] + regs + [cluster] + ([pesos] if pesos else [])).copy()
    regs_ok = [r for r in regs if d[r].nunique() > 1]
    fml = f"{y} ~ {' + '.join(regs_ok)}" + (f" | {fe}" if fe else "")
    fit = pf.feols(fml, data=d, vcov={"CRV1": cluster}, weights=pesos)
    nombres = list(fit._coefnames)
    b = pd.Series(np.asarray(fit.coef()), index=nombres)
    V = pd.DataFrame(np.asarray(fit._vcov), index=nombres, columns=nombres)
    cols = [d[[n for n in nombres if n != "Intercept"]].to_numpy(float)]
    if "Intercept" in nombres:
        cols.insert(nombres.index("Intercept"), np.ones((len(d), 1)))
    X = np.column_stack(cols + ([T._dummies(d, fe)] if fe else []))
    yv = d[y].to_numpy(float)
    if pesos:
        s = np.sqrt(d[pesos].to_numpy(float))
        X, yv = X * s[:, None], yv * s
    bx = np.linalg.lstsq(X, yv, rcond=None)[0][: len(nombres)]
    assert np.allclose(bx, b.values, atol=1e-6 * (1 + np.abs(b.values).max())), "indicadoras ≠ pyfixest"
    return {"fit": fit, "d": d, "nombres": nombres, "b": b, "V": V, "X": X, "y": yv,
            "g": d[cluster].to_numpy(), "G": d[cluster].nunique(), "N": int(fit._N),
            "unidades": d["unidad"].nunique(), "omitidos": ";".join(sorted(set(regs) - set(nombres)))}


def wcr_dist(y, X, a, grupos, reps=T.B_REPS, semilla=T.SEMILLA):
    """Igual que t7_comun.wcr; devuelve (t0, p, t*)."""
    g, G = pd.factorize(grupos)[0], len(pd.unique(grupos))
    A = np.linalg.pinv(X.T @ X)
    beta = A @ (X.T @ y)
    w = A @ a
    beta_r = beta - w * (a @ beta) / (a @ w)
    u, u_r = y - X @ beta, y - X @ beta_r
    Xw = X @ w
    c_hat = np.bincount(g, weights=Xw * u, minlength=G)
    t0 = (a @ beta) / np.sqrt((c_hat ** 2).sum())
    s = np.bincount(g, weights=Xw * u_r, minlength=G)
    Q = np.zeros((G, X.shape[1]))
    S = np.zeros((X.shape[1], G))
    for k in range(G):
        idx = g == k
        Q[k] = Xw[idx] @ X[idx]
        S[:, k] = X[idx].T @ u_r[idx]
    H = Q @ A @ S
    Vb = np.random.default_rng(semilla).choice(T._WEBB, size=(G, reps))
    C = s[:, None] * Vb - H @ Vb
    tb = (s @ Vb) / np.sqrt((C ** 2).sum(axis=0))
    return float(t0), float(np.mean(np.abs(tb) >= abs(t0) - 1e-12)), tb


def prueba(A: dict, nombre: str, pesos_lin: dict[str, float], boot: bool = True, dist: bool = False,
           extra: dict | None = None) -> dict:
    base = {"N": A["N"], "unidades": A["unidades"], "G": A["G"], "omitidos": A["omitidos"], **(extra or {})}
    if any(k not in A["nombres"] for k in pesos_lin):
        return {**base, "termino": nombre, "estimado": np.nan, "ee": np.nan, "t": np.nan, "p_conv": np.nan,
                "p_wcb": np.nan, "nota": "término omitido"}
    av = np.array([pesos_lin.get(k, 0.0) for k in A["nombres"]])
    est = float(av @ A["b"].values)
    ee = float(np.sqrt(av @ A["V"].values @ av))
    t = est / ee
    fila = {**base, "termino": nombre, "estimado": est, "ee": ee, "t": t,
            "p_conv": float(2 * stats.t.sf(abs(t), A["G"] - 1)), "p_wcb": np.nan, "nota": ""}
    if boot:
        a_full = np.concatenate([av, np.zeros(A["X"].shape[1] - len(av))])
        t0, p, tb = wcr_dist(A["y"], A["X"], a_full, A["g"])
        fila["p_wcb"] = p
        if dist:
            fila["_t0"], fila["_tb"] = t0, tb
    return fila


def basicas(m: str) -> dict[str, dict[str, float]]:
    return T.pruebas_basicas(m)


def guardar(df: pd.DataFrame, nombre: str, titulo: str, nota: str = "", cols: list[str] | None = None) -> None:
    df = df[[c for c in df.columns if not str(c).startswith("_")]]
    T.guardar(df, nombre, titulo, nota, cols)


def residualizar(Z: np.ndarray):
    """Devuelve una función v -> residuo de v sobre las columnas de Z (proyección ortogonal)."""
    Q, R = np.linalg.qr(Z)
    keep = np.abs(np.diag(R)) > 1e-9 * np.abs(np.diag(R)).max()
    Q = Q[:, keep]
    return lambda v: v - Q @ (Q.T @ v)


def caudal_anual(a: pd.DataFrame, mm: pd.DataFrame) -> pd.DataFrame:
    """Caudal anual de XM por unidad-año en mm sobre la ATCH, fracción en los 4 meses secos propios y
    fracción de la lluvia en esos meses. Solo años con los 12 meses de caudal."""
    q = pd.read_csv(ruta_datos("xm_procesado/aportes_unidad_mensual.csv"), encoding="utf-8-sig")
    q = q[q["caudal_m3s"].notna()].copy()
    q["seg"] = pd.to_datetime(dict(year=q["anio"], month=q["mes"], day=1)).dt.days_in_month * 86400
    q["vol_m3"] = q["caudal_m3s"] * q["seg"]
    sec = mm[["unidad", "anio", "mes", "seca_principal", "lluvia_mm"]]
    q = q.merge(sec, on=["unidad", "anio", "mes"], how="left")
    g = q.groupby(["unidad", "anio"])
    r = g.agg(q_meses=("mes", "nunique"), vol_m3=("vol_m3", "sum"),
              asignacion=("asignacion", lambda s: ";".join(sorted(set(map(str, s)))))).reset_index()
    r["vol_seco_m3"] = g.apply(lambda x: (x["vol_m3"] * x["seca_principal"].fillna(0)).sum()).values
    ll = mm.groupby(["unidad", "anio"]).apply(
        lambda x: pd.Series({"lluvia_seca_frac": (x["lluvia_mm"] * x["seca_principal"]).sum() / x["lluvia_mm"].sum()})
    ).reset_index()
    r = r.merge(ll, on=["unidad", "anio"], how="left")
    area = a.drop_duplicates("unidad").set_index("unidad")["ha_atch"]
    r["q_mm"] = r["vol_m3"] / (r["unidad"].map(area) * 1e4) * 1000
    r["frac_seca_q"] = r["vol_seco_m3"] / r["vol_m3"]
    return r[r["q_meses"].eq(12)]
