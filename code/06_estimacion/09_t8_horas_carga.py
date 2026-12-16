"""
T8 · 09 · Horas a plena carga en las centrales a filo (ESPEC_T8_pajarito.md, sección 3).

Reparte la pérdida de factor de capacidad (100 − FC) entre paradas largas, paradas cortas y carga parcial, y
compara los meses secos con el resto del año. No usa ninguna variable de deforestación.

Uso (desde 03_tesis): python3 -m pip install python-calamine pandas scipy
                      python3 03_codigo/05_estimacion/09_t8_horas_carga.py
Salidas en 07_salidas/tablas: t8_horas_carga, t8_horas_carga_sensibilidad, t8_horas_carga_validacion (.csv/.md)
"""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
D, TAB = ROOT / "02_datos", ROOT / "07_salidas" / "tablas"
CACHE = D / "xm_procesado" / "generacion_horaria_filo.csv.gz"
NOMBRES = {"AMOYA": "AMOYA LA ESPERANZA"}      # nombre de XM antes de nov-2014
EXCLUIR = {("PAJARITO", 2018)}                 # cambia de composición en noviembre
PARADA = 0.01                                  # fracción de la capacidad
BASE = {"plena": 0.90, "larga": 24, "capacidad": "declarada"}
VARIANTES = {"base": BASE, "plena 80 %": {**BASE, "plena": 0.80}, "plena 95 %": {**BASE, "plena": 0.95},
             "parada larga 72 h": {**BASE, "larga": 72}, "capacidad = máxima horaria": {**BASE, "capacidad": "maxima"}}


# ---------------------------------------------------------------- cálculo
def largo_racha(sin: np.ndarray) -> np.ndarray:
    """Para cada hora sin generación, duración total de la racha a la que pertenece (0 en las demás)."""
    sin = np.asarray(sin, bool)
    out = np.zeros(len(sin), int)
    b = np.flatnonzero(np.diff(np.r_[0, sin.astype(int), 0]))
    for i, f in zip(b[::2], b[1::2]):
        out[i:f] = f - i
    return out


def clasificar(h: pd.DataFrame, plena: float, larga: int, capacidad: str) -> pd.DataFrame:
    """h: una unidad, horas consecutivas, con mw (NaN = sin dato), cap_mw, anio."""
    h = h.copy()
    h["sin_dato"] = h["mw"].isna()
    h["g"] = h["mw"].fillna(0.0)
    c = h["cap_mw"] if capacidad == "declarada" else h.groupby("anio")["g"].transform("max")
    h["x"] = np.where(c > 0, h["g"] / c.where(c > 0, np.nan), 0.0)
    sin = h["x"].le(PARADA).to_numpy()
    r = largo_racha(sin)
    h["tipo"] = np.select([sin & (r >= larga), sin, h["x"].ge(plena)], ["larga", "corta", "plena"], "parcial")
    h["perdida"] = 100 * (1 - h["x"])
    return h


def resumir(h: pd.DataFrame) -> dict:
    """h ya clasificada y limitada a la muestra. Los puntos son promedios sobre todas las horas."""
    n = len(h)
    p = h.groupby("tipo")["perdida"].sum().reindex(["larga", "corta", "parcial", "plena"], fill_value=0) / n
    hs = h["tipo"].value_counts().reindex(["larga", "corta", "parcial", "plena"], fill_value=0) / n * 100
    total = p["larga"] + p["corta"] + p["parcial"]
    red = h["tipo"].isin(["corta", "parcial"]) * h["perdida"]
    a = red.groupby([h["anio"], h["seca"]]).mean().unstack()
    dif = (a[1] - a[0]).dropna()
    k, m = len(dif), dif.mean()
    ee = dif.std(ddof=1) / np.sqrt(k)
    q = stats.t.ppf(0.975, k - 1)
    frac = p["larga"] / total if total > 0 else np.nan
    lo, hi = m - q * ee, m + q * ee
    grupo = ("fuera de servicio" if frac >= 0.5 else
             "compatible con falta de agua" if lo > 0 else "carga reducida sin patrón estacional")
    return {"anios": h["anio"].nunique(), "horas": n, "pct_sin_dato": 100 * h["sin_dato"].mean(),
            "fc": 100 * h["x"].mean(), **{f"horas_{t}_pct": hs[t] for t in hs.index},
            "perdida_total": 100 - 100 * h["x"].mean(), **{f"perdida_{t}": p[t] for t in p.index},
            "frac_parada_larga": frac, "dif_seca_resto": m, "ic_inf": lo, "ic_sup": hi,
            "p": 2 * stats.t.sf(abs(m / ee), k - 1) if ee > 0 else np.nan, "grupo": grupo}


def holm(p: pd.Series) -> pd.Series:
    o = p.sort_values()
    aj = (o * np.arange(len(o), 0, -1)).cummax().clip(upper=1)
    return aj.reindex(p.index)


def correr(horas: pd.DataFrame) -> pd.DataFrame:
    """horas: unidad, t, mw, cap_mw, anio, seca, muestra (todas las horas consecutivas de cada unidad)."""
    filas = []
    for v, par in VARIANTES.items():
        for u, h in horas.groupby("unidad", sort=True):
            h = clasificar(h.sort_values("t"), **par)          # rachas sobre la serie completa
            filas.append({"variante": v, "unidad": u, **resumir(h[h["muestra"]])})
    r = pd.DataFrame(filas)
    r["p_holm"] = r.groupby("variante")["p"].transform(holm)
    return r


# ---------------------------------------------------------------- datos
def leer_horas(unidades: set[str]) -> pd.DataFrame:
    if CACHE.exists():
        return pd.read_csv(CACHE, parse_dates=["fecha"])
    partes = []
    for f in sorted((D / "Generacion").glob("*.xls*")):
        m = re.search(r"(20\d\d)", f.name)
        if not m or not 2001 <= int(m.group(1)) <= 2024:
            continue
        crudo = pd.read_excel(f, engine="calamine", header=None, nrows=15)
        fila = next(i for i, r in crudo.iterrows() if str(r.iloc[0]).strip().lower() == "fecha")
        df = pd.read_excel(f, engine="calamine", header=fila)
        df.columns = [str(c).strip() for c in df.columns]
        col = {c: int(float(c)) for c in df.columns if re.fullmatch(r"\d{1,2}(\.0)?", c)}
        assert sorted(col.values()) == list(range(24)), f"{f.name}: horas {sorted(col.values())}"
        df["unidad"] = df["Recurso"].astype(str).str.strip().replace(NOMBRES)
        df = df[df["unidad"].isin(unidades)].rename(columns=col)
        df["fecha"] = pd.to_datetime(df["Fecha"]).dt.normalize()
        df[list(range(24))] = df[list(range(24))].apply(pd.to_numeric, errors="coerce") / 1000     # kWh -> MWh/h
        partes.append(df[["unidad", "Recurso", "fecha"] + list(range(24))])
        print(f.name, len(df))
    g = pd.concat(partes).drop_duplicates(["Recurso", "fecha"])
    g = g.groupby(["unidad", "fecha"])[list(range(24))].sum(min_count=1).reset_index()
    g.columns = [str(c) for c in g.columns]
    g.to_csv(CACHE, index=False)
    return g


def armar() -> tuple[pd.DataFrame, pd.DataFrame]:
    a = pd.read_csv(D / "panel" / "panel_anual.csv")
    a = a[a["obs_principal"].eq(1) & a["tipo"].eq("filo")]
    a = a[[(u, t) not in EXCLUIR for u, t in zip(a["unidad"], a["anio"])]]
    assert a["unidad"].nunique() == 12
    m = pd.read_csv(D / "panel" / "panel_mensual.csv", usecols=["unidad", "mes", "seca_principal"]).drop_duplicates()
    seca = m.dropna().set_index(["unidad", "mes"])["seca_principal"].astype(int)
    g = leer_horas(set(a["unidad"])).set_index(["unidad", "fecha"])
    partes = []
    for u, d in a.groupby("unidad"):
        t = pd.date_range(f"{d['anio'].min()}-01-01", f"{d['anio'].max()}-12-31 23:00", freq="h")
        w = g.loc[u].reindex(pd.date_range(t[0], t[-1].normalize(), freq="D"))
        h = pd.DataFrame({"unidad": u, "t": t, "mw": w[[str(i) for i in range(24)]].to_numpy(float).ravel()})
        h["anio"] = h["t"].dt.year
        h["cap_mw"] = h["anio"].map(d.set_index("anio")["cap_mw"])
        h["muestra"] = h["anio"].isin(d["anio"])
        h["cap_mw"] = h["cap_mw"].ffill()                          # años fuera de la muestra: solo para las rachas
        h["seca"] = [seca[(u, k)] for k in range(1, 13)] @ np.eye(12, dtype=int)[:, h["t"].dt.month.to_numpy() - 1]
        partes.append(h)
    return pd.concat(partes, ignore_index=True), a


def guardar(df: pd.DataFrame, nombre: str, titulo: str, nota: str) -> None:
    df.to_csv(TAB / f"{nombre}.csv", index=False)
    f = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)
    L = [f"# {titulo}", "", nota, "", "| " + " | ".join(df.columns) + " |", "|" + "---|" * df.shape[1]]
    L += ["| " + " | ".join(f(v) for v in r) + " |" for r in df.itertuples(index=False)]
    (TAB / f"{nombre}.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> None:
    horas, a = armar()
    s = horas[horas["muestra"]]
    val = s.assign(x=s["mw"].fillna(0) / s["cap_mw"]).groupby(["unidad", "anio"])["x"].mean().rename("fc_horas").reset_index()
    val = val.merge(a[["unidad", "anio", "fc"]], on=["unidad", "anio"])
    val["dif_pp"] = 100 * (val["fc_horas"] - val["fc"])
    guardar(val[val["dif_pp"].abs() > 0.1], "t8_horas_carga_validacion", "T8 · FC por horas frente al FC del panel",
            f"{len(val)} unidad-año; se listan los que difieren en más de 0,1 puntos. Diferencia máxima: {val['dif_pp'].abs().max():.3f}.")
    r = correr(horas)
    nota = ("Pérdidas en puntos de FC. `dif_seca_resto`: pérdida por carga reducida (parada corta + carga parcial) en los 4 meses "
            "secos menos la del resto del año. Reglas en ESPEC_T8_pajarito.md, sección 3.")
    guardar(r[r["variante"].eq("base")], "t8_horas_carga", "T8 · Horas a plena carga en las centrales a filo", nota)
    guardar(r, "t8_horas_carga_sensibilidad", "T8 · Horas a plena carga: sensibilidades", nota)
    print(r[r["variante"].eq("base")].round(2).to_string())
    print(r.pivot(index="unidad", columns="variante", values="grupo").to_string())
    print(r.groupby(["variante", "grupo"]).size().unstack(fill_value=0).to_string())


if __name__ == "__main__":
    main()
