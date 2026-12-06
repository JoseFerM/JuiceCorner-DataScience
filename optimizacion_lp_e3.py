"""Optimización Lineal (Fase 5 — Escenario E3) para Juice Corner BD.

Resuelve la política óptima de descuentos diferenciados (20 productos + cupones K)
manteniendo constantes el volumen por producto (Q_i^0), los precios de lista (P_i)
y la composición de la carta, usando exclusivamente la base oficial auditada.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linprog

BASE_DIR = Path("base_oficial")
OUT_DIR = Path("resultados_modelizacion")


def resolver_politica_lp() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Formula y resuelve el modelo LP simplificado de 21 variables."""
    lp_df = (
        pd.read_csv(BASE_DIR / "06_parametros_optimizacion_lp.csv")
        .sort_values("product_id")
        .reset_index(drop=True)
    )
    with open(BASE_DIR / "base_financiera_auditada.json", encoding="utf-8") as f:
        bf = json.load(f)

    s0 = bf["resultados_s0"]
    n = len(lp_df)
    p = lp_df["precio_lista_bdt"].to_numpy(dtype=float)
    c = lp_df["cogs_unitario_bdt"].to_numpy(dtype=float)
    q0 = lp_df["unidades"].to_numpy(dtype=float)
    regla = lp_df["regla_politica_s1"].to_numpy()
    seasonal = lp_df["is_seasonal"].to_numpy(dtype=bool)

    r0 = p * q0
    r0_total = float(r0.sum())
    cogs_total = float((c * q0).sum())

    # Cotas por tramo S1:
    # - EXCLUIR_PROMO (<45%): 0% fijo
    # - LIMITAR_PROMO (45-60%): 0-5% (2-5% en estacionales)
    # - PROMOVER (>=60%): 4-12% (piso comercial para sostener tracción)
    d_min = np.where(
        regla == "PROMOVER",
        0.04,
        np.where((regla == "LIMITAR_PROMO") & seasonal, 0.02, 0.0),
    )
    d_max = lp_df["d_max_sugerido"].to_numpy(dtype=float)

    # Variables: [d_1..d_20, K]
    # Max Z = sum((P_i*(1-d_i) - C_i)*Q0_i) - K  <=>  Min sum(R0_i*d_i) + K
    c_obj = np.concatenate([r0, [1.0]])

    # Restricción 1: Descuento total <= 5.00% del subtotal neto
    # sum(R0_i*d_i) + K <= 0.05 * (R0_total - sum(R0_i*d_i))
    # Restricción 2: Piso de rentabilidad: margen post-cupón >= 51.75% de las ventas netas
    # 0.4825 * (R0_total - sum(R0_i*d_i) - K) >= COGS_total
    a_ub = [
        np.concatenate([1.05 * r0, [1.0]]),
        np.concatenate([0.4825 * r0, [0.4825]]),
    ]
    b_ub = [
        0.05 * r0_total,
        0.4825 * r0_total - cogs_total,
    ]

    # Banda de cupones focalizados: 1.5% - 2.5% de las ventas a lista
    bounds = [(float(d_min[i]), float(d_max[i])) for i in range(n)] + [
        (0.015 * r0_total, 0.025 * r0_total)
    ]

    res = linprog(c_obj, A_ub=a_ub, b_ub=b_ub, bounds=bounds, method="highs")
    if res.status != 0:
        raise RuntimeError(f"El solver LP no convergió: {res.message}")

    d_opt = res.x[:n]
    k_opt = float(res.x[n])

    desc_linea = float((r0 * d_opt).sum())
    desc_total = desc_linea + k_opt
    subt = r0_total - desc_linea
    ventas_netas = subt - k_opt
    margen_pre = subt - cogs_total
    margen_post = ventas_netas - cogs_total
    opex = 0.26 * ventas_netas
    ebit = margen_post - opex

    politica_df = pd.DataFrame(
        {
            "product_id": lp_df["product_id"],
            "producto": lp_df["producto"],
            "categoria": lp_df["categoria"],
            "is_seasonal": lp_df["is_seasonal"],
            "regla_politica_s1": lp_df["regla_politica_s1"],
            "precio_lista_bdt": p,
            "cogs_unitario_bdt": c,
            "unidades_constantes": q0.astype(int),
            "d_min_pct": d_min * 100,
            "d_max_pct": d_max * 100,
            "d_s0_pct": lp_df["descuento_linea_pct"],
            "d_opt_e3_pct": np.round(d_opt * 100, 4),
            "descuento_linea_s0_bdt": lp_df["descuento_linea_bdt"],
            "descuento_linea_e3_bdt": np.round(r0 * d_opt, 2),
            "margen_bruto_s0_bdt": lp_df["margen_bruto_bdt"],
            "margen_bruto_e3_bdt": np.round((p * (1.0 - d_opt) - c) * q0, 2),
        }
    )

    er_df = pd.DataFrame(
        [
            ("Ventas brutas a precio de lista", s0["ventas_brutas_lista_bdt"], r0_total),
            ("(-) Descuentos de linea", -s0["descuentos_linea_bdt"], -desc_linea),
            ("Subtotal neto", s0["subtotal_neto_bdt"], subt),
            ("(-) Cupones a nivel orden", -s0["cupones_bdt"], -k_opt),
            ("Ventas netas (post-cupon)", s0["ventas_netas_bdt"], ventas_netas),
            ("(-) COGS real auditado", -s0["cogs_real_auditado_bdt"], -cogs_total),
            ("Margen bruto pre-cupon", s0["margen_bruto_pre_cupon_bdt"], margen_pre),
            ("Margen bruto post-cupon", s0["margen_bruto_post_cupon_bdt"], margen_post),
            ("(-) OPEX (26% ventas netas)", -s0["opex_26pct_bdt"], -opex),
            ("EBIT (ganancia operativa neta)", s0["ebit_bdt"], ebit),
        ],
        columns=["concepto", "s0_bdt", "e3_bdt"],
    )
    er_df["variacion_bdt"] = er_df["e3_bdt"] - er_df["s0_bdt"]

    # Análisis de sensibilidad: rango seguro de rebaja para productos PROMOVER (4% a techo seguro)
    mask_prom = regla == "PROMOVER"
    r0_prom = float(r0[mask_prom].sum())
    d_base = d_opt.copy()
    d_base[mask_prom] = 0.0
    desc_base_no_prom = float((r0 * d_base).sum())

    # Techo por Restricción 1 (desc <= 5% subtotal):
    # 1.05 * (desc_base_no_prom + r0_prom * d_p) + k_opt <= 0.05 * r0_total
    techo_r1 = (0.05 * r0_total - k_opt - 1.05 * desc_base_no_prom) / (1.05 * r0_prom)
    # Techo por Restricción 2 (margen >= 51.75% ventas netas):
    # 0.4825 * (r0_total - desc_base_no_prom - r0_prom * d_p - k_opt) >= cogs_total
    techo_r2 = (r0_total - desc_base_no_prom - k_opt - cogs_total / 0.4825) / r0_prom
    techo_seguro = float(min(techo_r1, techo_r2, 0.12))

    niveles_prom = sorted({0.04, 0.06, 0.08, 0.10, round(techo_seguro, 6), 0.12})
    sens_rows = []
    for d_p in niveles_prom:
        d_vec = d_base.copy()
        d_vec[mask_prom] = d_p
        dl = float((r0 * d_vec).sum())
        dt = dl + k_opt
        st = r0_total - dl
        vn = st - k_opt
        mp = vn - cogs_total
        pct_desc = dt / st * 100
        pct_margen = mp / vn * 100
        cumple = (pct_desc <= 5.00 + 1e-9) and (pct_margen >= 51.75 - 1e-9)
        sens_rows.append(
            {
                "d_promover_pct": round(d_p * 100, 2),
                "descuento_total_pct_subtotal": round(pct_desc, 2),
                "margen_post_cupon_pct_ventas_netas": round(pct_margen, 2),
                "ventas_netas_bdt": round(vn, 2),
                "margen_post_cupon_bdt": round(mp, 2),
                "cumple_metas": cumple,
            }
        )
    sens_df = pd.DataFrame(sens_rows)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    politica_df.to_csv(OUT_DIR / "politica_descuentos_e3.csv", index=False)
    er_df.to_csv(OUT_DIR / "estado_resultados_e3.csv", index=False)
    sens_df.to_csv(OUT_DIR / "sensibilidad_promover_e3.csv", index=False)

    print("=== OPTIMIZACIÓN LP ESCENARIO E3 (21 VARIABLES) ===")
    print(f"Descuento total s/ subtotal : {desc_total/subt*100:.2f}% (S0: {s0['descuento_total_pct_subtotal']:.2f}%)")
    print(f"Margen post-cupón s/ subt.  : {margen_post/subt*100:.2f}% (S0: {s0['margen_bruto_post_cupon_pct_subtotal']:.2f}%)")
    print(f"Margen post-cupón s/ VN     : {margen_post/ventas_netas*100:.2f}% (S0: {s0['margen_bruto_post_cupon_pct_ventas_netas']:.2f}%)")
    print(f"EBIT s/ ventas netas        : {ebit/ventas_netas*100:.2f}% (S0: {s0['ebit_pct_ventas_netas']:.2f}%)")
    print(f"Rango seguro PROMOVER       : 4.00% a {techo_seguro*100:.2f}% (tope por margen >= 51.75%)")
    print(f"Archivos exportados en      : {OUT_DIR}/politica_descuentos_e3.csv, estado_resultados_e3.csv y sensibilidad_promover_e3.csv")

    return politica_df, er_df


if __name__ == "__main__":
    resolver_politica_lp()
