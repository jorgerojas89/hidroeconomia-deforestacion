"""
T8 · 10 · Sensibilidad de Pajarito e intervalo bootstrap de b1 para la valoración (ESPEC_T8_pajarito.md, 1 y 2).

1. Pajarito. P1: solo 2002–2017. P2: dos unidades, 2002–2017 y 2019–2024 (sin 2018), en el mismo sistema A.
   Modelo principal de 4.5 sin cambios, tres medidas; p convencional y WCR de Webb (9.999, semilla 20261119).
2. Intervalo de 95 % de b1 (medida acumulada) por inversión del WCR: valores b0 cuya hipótesis b1 = b0 no se rechaza
   al 5 %. Malla de −10 a 10 en pasos de 0,01; se amplía si el conjunto llega al borde. Se revalúa con los extremos
   y los supuestos de 4.4.

Uso (desde 03_tesis): python3 03_codigo/05_estimacion/10_t8_pajarito_intervalo.py
Salidas en 07_salidas/tablas: t8_pajarito, t8_valoracion_intervalo (.csv/.md)
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

_s = importlib.util.spec_from_file_location("t7b", Path(__file__).with_name("08_t7b_comun.py"))
C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)
U = "PAJARITO"


def variantes(p: pd.DataFrame) -> list[tuple[str, pd.DataFrame]]:
    es, t = p["unidad"].eq(U), p["anio"]
    p1 = p[~es | t.le(2017)]
    p2 = p[~es | t.ne(2018)].copy()
    p2.loc[p2["unidad"].eq(U) & p2["anio"].ge(2019), "unidad"] = U + " I+II"
    return [("principal", p), ("P1: Pajarito solo 2002–2017", p1), ("P2: Pajarito en dos unidades", p2),
            ("sin Pajarito", p[~es])]


def pajarito(p: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for nom_v, d in variantes(p):
        for m, (_, etq, _) in C.MEDIDAS.items():
            A = C.ajustar(d, "fc_pp", [f"D_{m}", f"DE_{m}"] + C.CONTROLES)
            for nom, pes in C.basicas(m).items():
                filas.append(C.prueba(A, nom, pes, extra={"medida": m, "etiqueta": etq, "variante": nom_v}))
    return pd.DataFrame(filas)


def p_de(A: dict, j: int):
    """Devuelve la función b0 -> p del WCR de H0: coeficiente j = b0."""
    a = np.zeros(A["X"].shape[1]); a[j] = 1.0
    return lambda b0: C.wcr_dist(A["y"] - b0 * A["X"][:, j], A["X"], a, A["g"])[1]


def invertir(f, lim=10.0, paso=0.01, alfa=0.05, tope=80.0):
    """Conjunto de b0 no rechazados. Devuelve (lista de tramos, malla, p, límite usado)."""
    val = {}
    while True:
        k = np.arange(-round(lim / paso), round(lim / paso) + 1)
        val.update({i: f(i * paso) for i in k if i not in val})
        pv = np.array([val[i] for i in k])
        ok = pv >= alfa
        if not (ok[0] or ok[-1]) or lim >= tope:
            break
        lim *= 2
    br = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0]))
    return [(k[i] * paso, k[j - 1] * paso) for i, j in zip(br[::2], br[1::2])], k * paso, pv, lim


def valorar(a: pd.DataFrame, b: float, sin: str | None = None) -> dict:
    """Supuestos de 4.4 (07_valoracion.py), sin cambios. Positivo = energía perdida; negativo = ganada."""
    f = a[a["obs_principal"].eq(1) & a["embalse"].eq(0)]
    f = f[f["unidad"].ne(sin)] if sin else f
    h = np.where(f["anio"] % 4 == 0, 8784, 8760)
    e = (-b / 100) * f["def_acum_pct"] * f["cap_mw"] * h
    precio = a.groupby("anio")["precio_bolsa_cop2024_kwh"].first().mean()
    u = f[f["anio"].eq(2024)]
    anual = ((-b / 100) * u["def_acum_pct"] * u["cap_mw"] * 8760).sum() * 1000 * precio / 1e9
    k = np.arange(1, 31)
    tr = np.cumprod(1 / (1 + np.where(k <= 5, 0.095, np.where(k <= 25, 0.064, 0.035)))).sum()
    return {"b1": b, "energia_GWh": e.sum() / 1000,
            "historico_miles_millones": (e * 1000 * f["precio_bolsa_cop2024_kwh"]).sum() / 1e9,
            "anual_miles_millones": anual, "vp30_tramos": anual * tr, "vp30_tasa_3_5": anual * (1.035 ** -k).sum()}


def main() -> None:
    a = C.cargar_anual()
    p = C.principal(a)
    r = pajarito(p)
    C.guardar(r, "t8_pajarito", "T8 · Sensibilidad al cambio de composición de Pajarito",
              "Modelo principal de 4.5. Errores por sistema A; p convencional (t, G − 1 gl) y WCR de Webb (9.999).",
              ["variante", "medida", "termino", "estimado", "ee", "p_conv", "p_wcb", "N", "unidades", "G"])
    A = C.ajustar(p, "fc_pp", ["D_acum_pct", "DE_acum_pct"] + C.CONTROLES)
    j = A["nombres"].index("D_acum_pct")
    tramos, malla, pv, lim = invertir(p_de(A, j))
    ext = [x for t in tramos for x in t]
    filas = [{"escenario": n, "centrales": c, **valorar(a, b, s)}
             for c, s in (("las 12 a filo", None), ("sin San Francisco", "SAN FRANCISCO"))
             for n, b in [("estimado", float(A["b"].iloc[j]))] + [(f"extremo {i + 1}", x) for i, x in enumerate(ext)]]
    txt = "; ".join(f"[{x:.2f}, {y:.2f}]" for x, y in tramos)
    C.guardar(pd.DataFrame(filas), "t8_valoracion_intervalo", "T8 · Intervalo bootstrap de b1 y valoración",
              f"Conjunto de 95 % por inversión del WCR: {txt}. Malla hasta ±{lim:g}. Miles de millones de pesos de 2024; "
              "positivo = pérdida, negativo = ganancia.")
    pd.DataFrame({"b0": malla, "p_wcr": pv}).to_csv(C.TAB / "t8_valoracion_intervalo_malla.csv", index=False)
    print(r[["variante", "medida", "termino", "estimado", "ee", "p_conv", "p_wcb", "N", "unidades"]].round(3).to_string())
    print(txt, lim); print(pd.DataFrame(filas).round(2).to_string())


if __name__ == "__main__":
    main()
