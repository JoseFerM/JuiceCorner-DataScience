"""
modelizacion_mco.py — Fase 3 (Modelización Empresarial I) · Juice Corner BD

Lee los datos de las vistas de JuiceCorner_DW (fuente única) y:
  1. Comprueba qué efectos se pueden identificar con los datos.
  2. Estima un modelo log-lineal MCO descriptivo de la demanda diaria con
     efectos fijos por producto y errores estándar agrupados por producto.
  3. Simula los escenarios E1 (línea base) y E2 (reasignación por tramo de
     margen) con precios, carta y volumen constantes, y calcula el umbral de
     caída de volumen de equilibrio de E2.
  4. Escribe E2 en dbo.FACT_ESCENARIO y deja los resultados en CSV.

Uso:
  python modelizacion_mco.py --server T002-Fila4-23
  python modelizacion_mco.py --csv          (sin SQL Server: usa los CSV del repo)

Requisitos: pandas, numpy, scipy y, para leer el DW, pyodbc
(pip install pyodbc) con el "ODBC Driver 17 for SQL Server" o superior.
"""
import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent
SALIDA = BASE / "resultados_modelizacion"
SALIDA.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# Parámetros de los escenarios (definiciones únicas del Capítulo I)
# ---------------------------------------------------------------------------
TRAMO_FACTOR_E2 = {"EXCLUIR_PROMO": 0.0, "LIMITAR_PROMO": 0.25, "PROMOVER": 0.50}
PENETRACION_CUPON_S0 = 386527 / 1_000_000  # órdenes con cupón / órdenes en S0
PENETRACION_CUPON_E2 = 0.20            # E2: cupones solo en el 20 % de las órdenes
META_DESC_PCT_SUBTOTAL = 5.00
META_MARGEN_PCT_VN = 51.75


# ---------------------------------------------------------------------------
# 1. Carga de datos
# ---------------------------------------------------------------------------
def conectar(server: str, database: str = "JuiceCorner_DW"):
    import pyodbc
    drivers = [d for d in pyodbc.drivers() if "SQL Server" in d]
    driver = next((d for d in ("ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server",
                               "SQL Server Native Client 11.0", "SQL Server") if d in drivers), None)
    if driver is None:
        raise RuntimeError(f"No hay driver ODBC de SQL Server instalado. Disponibles: {pyodbc.drivers()}")
    extra = ";TrustServerCertificate=yes" if "18" in driver else ""
    return pyodbc.connect(f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
                          f"Trusted_Connection=yes{extra}")


def cargar_desde_dw(con):
    q = lambda sql: pd.read_sql(sql, con)
    panel = q("SELECT product_id, fecha, branch_id, tipo_pedido, Q, pedidos, P_lista, D_pct, cupon_pct "
              "FROM dbo.v_panel_diario")
    prod = q("SELECT product_id, producto, precio_lista, cogs_unitario, margen_lista_pct, tramo_margen, "
             "regla_politica_s1, unidades, subtotal_neto_bdt, descuento_linea_bdt, cupones_asignados_bdt, "
             "cogs_total_bdt FROM dbo.v_producto_s0")
    keys = q("SELECT producto_key, product_id_nk AS product_id FROM dbo.DIM_PRODUCTO")
    param = q("SELECT parametro, valor FROM dbo.PARAM_FINANCIEROS").set_index("parametro")["valor"].astype(float)
    return panel, prod.merge(keys, on="product_id"), param


def cargar_desde_csv():
    """Alternativa sin SQL Server: mismos datos desde los CSV del repositorio."""
    p = pd.read_csv(SALIDA / "dataset_regresion_mco.csv", parse_dates=["fecha"])
    p = p[(p.fecha >= "2026-01-12") & (p.fecha <= "2026-06-20")]          # igual que v_panel_diario
    panel = p.rename(columns={"order_type": "tipo_pedido", "Q_it": "Q", "n_ordenes": "pedidos",
                              "P_it_avg": "P_lista", "D_it_avg": "D_pct", "Desc_it_avg": "cupon_pct"})
    b = pd.read_csv(BASE / "base_oficial" / "06_parametros_optimizacion_lp.csv")
    prod = pd.DataFrame({
        "product_id": b.product_id, "producto": b.producto, "precio_lista": b.precio_lista_bdt,
        "cogs_unitario": b.cogs_unitario_bdt, "margen_lista_pct": b.margen_lista_pct,
        "tramo_margen": b.tramo_margen, "regla_politica_s1": b.regla_politica_s1,
        "unidades": b.unidades, "subtotal_neto_bdt": b.subtotal_neto_bdt,
        "descuento_linea_bdt": b.descuento_linea_bdt, "cogs_total_bdt": b.cogs_total_bdt})
    # Sin el DW, el cupón se asigna a cada producto en proporción a su subtotal neto
    prod["cupones_asignados_bdt"] = 26467393.50 * prod.subtotal_neto_bdt / prod.subtotal_neto_bdt.sum()
    prod["producto_key"] = np.nan
    param = pd.Series({"opex_pct_vn": 26.0, "opex_fijo_s0_bdt": 255009875.16, "opex_publicidad_pct": 2.0})
    return panel, prod, param


# ---------------------------------------------------------------------------
# 2. MCO con errores agrupados (implementado con numpy para no depender de statsmodels)
# ---------------------------------------------------------------------------
def mco(y, X, nombres, grupos=None):
    n, k = X.shape
    XtX_inv = np.linalg.pinv(X.T @ X)
    b = XtX_inv @ X.T @ y
    e = y - X @ b
    if grupos is None:                                   # HC1
        meat = (X * e[:, None] ** 2).T @ X
        V = XtX_inv @ meat @ XtX_inv * n / (n - k)
        gl = n - k
    else:                                                # CR1: agrupado por cluster
        meat = np.zeros((k, k))
        for g in np.unique(grupos):
            m = grupos == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(np.unique(grupos))
        V = XtX_inv @ meat @ XtX_inv * (G / (G - 1)) * ((n - 1) / (n - k))
        gl = G - 1
    se = np.sqrt(np.diag(V))
    t = b / se
    p = 2 * stats.t.sf(np.abs(t), gl)
    r2 = 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()
    tabla = pd.DataFrame({"coef": b, "error_std": se, "t": t, "p_valor": p}, index=nombres)
    return tabla, e, r2


def preparar_panel(panel):
    d = panel.copy()
    d["fecha"] = pd.to_datetime(d.fecha)
    d["ln_Q"] = np.log(d.Q)
    d["ln_Q_por_pedido"] = np.log(d.Q / d.pedidos)
    d["delivery"] = (d.tipo_pedido == "delivery").astype(float)
    d["suc_2"] = (d.branch_id == 2).astype(float)
    d["suc_3"] = (d.branch_id == 3).astype(float)
    d["cupon_pct"] = d.cupon_pct.astype(float)
    d["fin_de_semana"] = d.fecha.dt.dayofweek.isin([4, 5]).astype(float)   # viernes y sábado (Bangladesh)
    return d


def identificacion(d):
    """Precio y descuento solo sirven como regresores si varían dentro de cada producto."""
    var = d.groupby("product_id")[["P_lista", "D_pct"]].std().max()
    return {"desv_max_precio_dentro_producto": float(var.P_lista),
            "desv_max_descuento_dentro_producto": float(var.D_pct),
            "precio_identificable": bool(var.P_lista > 1e-9),
            "descuento_identificable": bool(var.D_pct > 1e-9)}


def estimar(d):
    fe = pd.get_dummies(d.product_id, prefix="prod", drop_first=True).astype(float)
    reg = ["delivery", "suc_2", "suc_3", "cupon_pct", "fin_de_semana"]
    X = np.column_stack([np.ones(len(d)), d[reg].values, fe.values])
    nombres = ["const"] + reg + list(fe.columns)
    grupos = d.product_id.values

    # Modelo A: unidades diarias (nivel)
    tA, eA, r2A = mco(d.ln_Q.values, X, nombres, grupos)
    # Modelo B: unidades por pedido (quita el efecto del número de pedidos de cada canal)
    tB, eB, r2B = mco(d.ln_Q_por_pedido.values, X, nombres, grupos)

    _, _, r2_solo_delivery = mco(d.ln_Q.values, np.column_stack([np.ones(len(d)), d.delivery.values]),
                                 ["const", "delivery"])
    jb = stats.jarque_bera(eA)
    from statsmodels.stats.outliers_influence import variance_inflation_factor
    Xr = np.column_stack([np.ones(len(d)), d[reg].values.astype(float)])
    vif = {nombre: float(variance_inflation_factor(Xr, i + 1)) for i, nombre in enumerate(reg)}
    diag = {
        "vif_regresores_A": vif,
        "n_obs": int(len(d)), "dias": int(d.fecha.nunique()), "clusters_producto": int(d.product_id.nunique()),
        "r2_modelo_A": r2A, "r2_modelo_B": r2B, "r2_solo_delivery": r2_solo_delivery,
        "asimetria_residuos_A": float(stats.skew(eA)), "curtosis_exceso_residuos_A": float(stats.kurtosis(eA)),
        "jarque_bera_A": float(jb.statistic), "jarque_bera_p_A": float(jb.pvalue),
        "ln_ratio_pedidos_delivery_salon": float(np.log(
            d[d.delivery == 1].pedidos.sum() / d[d.delivery == 0].pedidos.sum())),
    }
    return tA, tB, diag


# ---------------------------------------------------------------------------
# 3. Escenarios E1 y E2
# ---------------------------------------------------------------------------
def escenarios(prod, param):
    p = prod.copy()
    p["ventas_lista_bdt"] = p.unidades * p.precio_lista
    p["descuento_linea_pct"] = p.descuento_linea_bdt / p.ventas_lista_bdt * 100

    def resumen(df, desc_col, cup_col, nombre):
        vl, dl, cu, cogs = df.ventas_lista_bdt.sum(), df[desc_col].sum(), df[cup_col].sum(), df.cogs_total_bdt.sum()
        sub = vl - dl
        vn = sub - cu
        margen = vn - cogs
        opex = vn * param["opex_pct_vn"] / 100                       # convención A (principal)
        opex_b = param["opex_fijo_s0_bdt"] + vn * param["opex_publicidad_pct"] / 100  # convención B (alternativa)
        r = stats.pearsonr(df[desc_col] / df.ventas_lista_bdt, df.margen_lista_pct)
        return {"escenario": nombre, "ventas_lista_bdt": vl, "descuento_linea_bdt": dl, "cupones_bdt": cu,
                "subtotal_neto_bdt": sub, "ventas_netas_bdt": vn, "cogs_bdt": cogs,
                "costo_descuentos_pct_subtotal": (dl + cu) / sub * 100,
                "margen_post_cupon_bdt": margen, "margen_post_pct_vn": margen / vn * 100,
                "ebit_bdt": margen - opex, "ebit_pct_vn": (margen - opex) / vn * 100,
                "ebit_alt_B_bdt": margen - opex_b, "ebit_alt_B_pct_vn": (margen - opex_b) / vn * 100,
                "r_descuento_margen": r.statistic, "p_r": r.pvalue,
                "productos_menor_45_con_descuento": int(((df.margen_lista_pct < 45) & (df[desc_col] > 0)).sum())}

    e1 = resumen(p, "descuento_linea_bdt", "cupones_asignados_bdt", "E1")
    p["factor_e2"] = p.regla_politica_s1.map(TRAMO_FACTOR_E2)
    if p.factor_e2.isna().any():
        raise ValueError(f"Regla S1 sin factor en E2: {p.loc[p.factor_e2.isna(), 'regla_politica_s1'].unique()}")
    p["descuento_linea_e2"] = p.descuento_linea_bdt * p.factor_e2
    p["cupones_e2"] = p.cupones_asignados_bdt * PENETRACION_CUPON_E2 / PENETRACION_CUPON_S0
    e2 = resumen(p, "descuento_linea_e2", "cupones_e2", "E2")

    # Umbral de equilibrio: caída proporcional de volumen (unidades, ventas, cupones y COGS)
    # que iguala el margen de E2 al de E1. Con todo proporcional: 1 - M1 / M2.
    e2["umbral_caida_volumen_pct"] = (1 - e1["margen_post_cupon_bdt"] / e2["margen_post_cupon_bdt"]) * 100
    e1["umbral_caida_volumen_pct"] = 0.0
    e2["umbral_caida_ventas_netas_pct"] = (1 - e1["ventas_netas_bdt"] / e2["ventas_netas_bdt"]) * 100
    e1["umbral_caida_ventas_netas_pct"] = 0.0
    return pd.DataFrame([e1, e2]), p


def guardar_e2_en_dw(con, p):
    if p.producto_key.isna().any():
        return
    cur = con.cursor()
    cur.execute("DELETE FROM dbo.FACT_ESCENARIO WHERE escenario = 'E2'")
    filas = [("E2", int(r.producto_key), "Reasignación por tramo de margen (45/60) y cupones al 20 %",
              int(r.unidades), float(r.ventas_lista_bdt),
              float(r.descuento_linea_e2 / r.ventas_lista_bdt * 100), float(r.descuento_linea_e2),
              float(r.cupones_e2), float(r.cogs_total_bdt),
              float(r.ventas_lista_bdt - r.descuento_linea_e2 - r.cupones_e2 - r.cogs_total_bdt),
              "modelizacion_mco.py") for r in p.itertuples()]
    cur.executemany(
        "INSERT INTO dbo.FACT_ESCENARIO (escenario, producto_key, descripcion, unidades, ventas_lista_bdt, "
        "descuento_linea_pct, descuento_linea_bdt, cupones_bdt, cogs_bdt, margen_post_cupon_bdt, fuente) "
        "VALUES (?,?,?,?,?,?,?,?,?,?,?)", filas)
    con.commit()


# ---------------------------------------------------------------------------
# 4. Programa principal
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default=os.environ.get("JC_SQL_SERVER", "localhost"))
    ap.add_argument("--csv", action="store_true", help="usar los CSV del repo en lugar del DW")
    a = ap.parse_args()

    con = None
    if a.csv:
        panel, prod, param = cargar_desde_csv()
        fuente = "CSV del repositorio"
    else:
        con = conectar(a.server)
        panel, prod, param = cargar_desde_dw(con)
        fuente = f"JuiceCorner_DW en {a.server}"
    print(f"Fuente de datos: {fuente}")

    d = preparar_panel(panel)
    ident = identificacion(d)
    print("\n1. IDENTIFICACIÓN")
    print(f"   Variación del precio dentro de cada producto:    {ident['desv_max_precio_dentro_producto']:.6f}")
    print(f"   Variación del descuento dentro de cada producto: {ident['desv_max_descuento_dentro_producto']:.6f}")
    if not (ident["precio_identificable"] or ident["descuento_identificable"]):
        print("   Precio y descuento son constantes en cada producto durante todo S0: su efecto queda absorbido")
        print("   por el efecto fijo de producto. NO se puede estimar una elasticidad-precio con estos datos.")

    tA, tB, diag = estimar(d)
    regs = ["delivery", "suc_2", "suc_3", "cupon_pct", "fin_de_semana"]
    print("\n2. MODELO DESCRIPTIVO DE LA DEMANDA DIARIA (efectos fijos de producto, errores agrupados por producto)")
    print(f"   n = {diag['n_obs']:,} celdas producto × día × sucursal × canal; {diag['dias']} días completos")
    for nombre, t, r2 in (("A: ln(unidades)", tA, diag["r2_modelo_A"]),
                          ("B: ln(unidades por pedido)", tB, diag["r2_modelo_B"])):
        print(f"\n   Modelo {nombre}   R² = {r2:.4f}")
        print(t.loc[regs].round(5).to_string())
    print(f"\n   R² con solo la variable delivery: {diag['r2_solo_delivery']:.4f}")
    print(f"   ln(pedidos delivery / pedidos salón) = {diag['ln_ratio_pedidos_delivery_salon']:.4f} "
          f"vs. coeficiente delivery del modelo A = {tA.loc['delivery', 'coef']:.4f}")
    print(f"   Residuos A: asimetría {diag['asimetria_residuos_A']:.3f} "
          f"({'cola a la izquierda' if diag['asimetria_residuos_A'] < 0 else 'cola a la derecha'}), "
          f"curtosis en exceso {diag['curtosis_exceso_residuos_A']:.3f}, JB p = {diag['jarque_bera_p_A']:.4g}")

    esc, p = escenarios(prod, param)
    print("\n3. ESCENARIOS (precios, carta y volumen constantes)")
    cols = ["descuento_linea_bdt", "cupones_bdt", "costo_descuentos_pct_subtotal", "margen_post_cupon_bdt",
            "margen_post_pct_vn", "ebit_bdt", "ebit_pct_vn", "ebit_alt_B_pct_vn", "r_descuento_margen",
            "productos_menor_45_con_descuento", "umbral_caida_volumen_pct", "umbral_caida_ventas_netas_pct"]
    print(esc.set_index("escenario")[cols].T.to_string(float_format=lambda v: f"{v:,.4f}"))
    e2 = esc.set_index("escenario").loc["E2"]
    print(f"\n   Metas (período meta): descuentos <= {META_DESC_PCT_SUBTOTAL} % -> {'CUMPLE' if e2.costo_descuentos_pct_subtotal <= META_DESC_PCT_SUBTOTAL else 'NO CUMPLE'};"
          f" margen >= {META_MARGEN_PCT_VN} % -> {'CUMPLE' if e2.margen_post_pct_vn >= META_MARGEN_PCT_VN else 'NO CUMPLE'}")
    print(f"   E2 deja de superar a E1 si el volumen cae más de {e2.umbral_caida_volumen_pct:.2f} %.")

    umbrales = []
    filas_esc = esc.set_index("escenario")
    for nombre in ("E1", "E2"):
        vn, mg = filas_esc.loc[nombre, "ventas_netas_bdt"], filas_esc.loc[nombre, "margen_post_cupon_bdt"]
        umbrales.append({"escenario": nombre, "ventas_netas_bdt": vn, "margen_post_cupon_bdt": mg})
    e3_path = SALIDA / "estado_resultados_e3.csv"
    if e3_path.exists():
        e3 = pd.read_csv(e3_path).set_index("concepto")
        umbrales.append({"escenario": "E3", "ventas_netas_bdt": float(e3.loc["Ventas netas (post-cupon)", "e3_bdt"]),
                         "margen_post_cupon_bdt": float(e3.loc["Margen bruto post-cupon", "e3_bdt"])})
    ref = umbrales[0]
    tab = pd.DataFrame(umbrales)
    tab["umbral_caida_ventas_netas_pct"] = (1 - ref["ventas_netas_bdt"] / tab.ventas_netas_bdt) * 100
    tab["umbral_caida_margen_pct"] = (1 - ref["margen_post_cupon_bdt"] / tab.margen_post_cupon_bdt) * 100
    tab["umbral_mas_estricto_pct"] = tab[["umbral_caida_ventas_netas_pct", "umbral_caida_margen_pct"]].min(axis=1)
    tab.to_csv(SALIDA / "umbrales_volumen_e1_e2_e3.csv", index=False)
    print("\n4. UMBRALES DE CAÍDA DE VOLUMEN (referencia: situación actual)")
    print(tab.set_index("escenario")[["umbral_caida_ventas_netas_pct", "umbral_caida_margen_pct",
                                       "umbral_mas_estricto_pct"]].round(2).to_string())

    tA.to_csv(SALIDA / "mco_coeficientes_modelo_A.csv")
    tB.to_csv(SALIDA / "mco_coeficientes_modelo_B.csv")
    esc.to_csv(SALIDA / "escenarios_e1_e2.csv", index=False)
    p[["product_id", "producto", "margen_lista_pct", "regla_politica_s1", "descuento_linea_pct",
       "descuento_linea_bdt", "descuento_linea_e2", "cupones_asignados_bdt", "cupones_e2"]].to_csv(
        SALIDA / "politica_descuentos_e2.csv", index=False)
    with open(SALIDA / "mco_diagnosticos.json", "w", encoding="utf-8") as f:
        json.dump({"fuente": fuente, "identificacion": ident, **diag}, f, ensure_ascii=False, indent=2)

    if con is not None:
        guardar_e2_en_dw(con, p)
        print("\n   E2 guardado en dbo.FACT_ESCENARIO.")
        con.close()
    print(f"\nResultados en {SALIDA}")


if __name__ == "__main__":
    main()
