# -*- coding: utf-8 -*-
"""
Estado de resultados S0 de Juice Corner BD con el COGS auditado de Etapa 1.

Entradas:
- resultados_modelizacion/resumen_productos_e1.csv (ventas reales S0 por producto)
- resultados_modelizacion/costos_productos_bangladesh_real.csv (COGS oficial)

Salidas:
- resultados_modelizacion/productos_oficiales_s0.csv
- resultados_modelizacion/estado_resultados_s0.csv
"""

import os
import pandas as pd

BASE = r"C:\Users\Agents\Documents\3.1proyecto"
OUT = f"{BASE}/resultados_modelizacion"

ventas = pd.read_csv(f"{OUT}/resumen_productos_e1.csv")
costos = pd.read_csv(f"{OUT}/costos_productos_bangladesh_real.csv")

# Cupones S0 a nivel orden (suma exacta de dataset/orders.csv['coupon_discount'])
CUPONES_S0 = 26_467_393.50

df = ventas.merge(
    costos[["product_id", "categoria", "cogs_unitario_bdt", "margen_lista_pct",
            "margen_efectivo_pct", "tramo_margen"]],
    on="product_id",
    how="left",
    validate="one_to_one",
)

if df["cogs_unitario_bdt"].isna().any():
    raise ValueError("Productos sin COGS oficial")

df["cogs_total_bdt"] = df["unidades_vendidas"] * df["cogs_unitario_bdt"]
df["margen_total_bdt"] = df["ingreso_bruto"] - df["cogs_total_bdt"]
df["participacion_unidades_pct"] = df["unidades_vendidas"] / df["unidades_vendidas"].sum() * 100
df["participacion_margen_pct"] = df["margen_total_bdt"] / df["margen_total_bdt"].sum() * 100

productos = df[[
    "product_id", "name", "categoria", "precio_lista", "precio_efectivo",
    "unidades_vendidas", "ingreso_bruto", "desc_linea_total", "desc_pct",
    "cogs_unitario_bdt", "cogs_total_bdt", "margen_lista_pct",
    "margen_efectivo_pct", "tramo_margen", "margen_total_bdt",
    "participacion_unidades_pct", "participacion_margen_pct",
]].rename(columns={
    "name": "producto",
    "precio_lista": "precio_lista_bdt",
    "precio_efectivo": "precio_efectivo_bdt",
    "unidades_vendidas": "unidades",
    "ingreso_bruto": "subtotal_neto_bdt",
    "desc_linea_total": "descuento_linea_bdt",
    "desc_pct": "descuento_linea_pct",
    "margen_total_bdt": "margen_bruto_bdt",
})

productos.to_csv(f"{OUT}/productos_oficiales_s0.csv", index=False, encoding="utf-8-sig")

# -----------------------------------------------------------------------------
# Totales S0
# -----------------------------------------------------------------------------
unidades = float(df["unidades_vendidas"].sum())
subtotal_neto = float(df["ingreso_bruto"].sum())
desc_linea = float(df["desc_linea_total"].sum())
ventas_netas = subtotal_neto - CUPONES_S0
cogs_total = float(df["cogs_total_bdt"].sum())
margen_bruto_pre = subtotal_neto - cogs_total
margen_bruto_post = ventas_netas - cogs_total
descuentos_total = desc_linea + CUPONES_S0
costo_descuentos_pct = descuentos_total / subtotal_neto

assert abs(subtotal_neto - 1_089_008_540.0) < 1.0, f"Subtotal neto inesperado: {subtotal_neto}"
assert abs(desc_linea - 52_376_310.0) < 1.0, f"Descuento de linea inesperado: {desc_linea}"
assert abs(unidades - 4_995_377.0) < 1.0, f"Unidades inesperadas: {unidades}"

filas = []


def add(concepto, valor, base=None, nota="", pct=True):
    filas.append({
        "concepto": concepto,
        "valor_bdt": round(valor, 2),
        "pct_subtotal_neto": round(valor / subtotal_neto * 100, 2) if pct else None,
        "pct_ventas_netas": round(valor / ventas_netas * 100, 2) if pct else None,
        "nota": nota,
    })


add("Ventas brutas a precio de lista", subtotal_neto + desc_linea, "subtotal", "Precio de lista x unidades")
add("(-) Descuentos de linea", -desc_linea, "subtotal", "Descuentos aplicados en la linea de venta")
add("Subtotal neto (base S0)", subtotal_neto, "subtotal", "Antes de cupones")
add("(-) Cupones", -CUPONES_S0, "subtotal", "Cupones a nivel orden")
add("Ventas netas", ventas_netas, "subtotal", "Subtotal neto - cupones")
add("(-) COGS real auditado", -cogs_total, "subtotal", "Ingredientes + 12% merma + empaque")
add("Margen bruto post-cupon", margen_bruto_post, "subtotal", "Ventas netas - COGS")
add("Margen bruto pre-cupon", margen_bruto_pre, "subtotal", "Subtotal neto - COGS")

opex = {}
for pct in (0.20, 0.26, 0.28):
    opex[pct] = ventas_netas * pct
    ebit = margen_bruto_post - opex[pct]
    cm_pct = margen_bruto_post / ventas_netas
    be_bdt = opex[pct] / cm_pct
    be_unidades = be_bdt / (ventas_netas / unidades)
    opex[pct] = {
        "opex_bdt": opex[pct],
        "ebit_bdt": ebit,
        "ebit_pct_ventas": ebit / ventas_netas * 100,
        "be_bdt": be_bdt,
        "be_unidades": be_unidades,
    }

base = opex[0.26]
add("(-) OPEX Opcion A (26%)", -base["opex_bdt"], "ventas", "16% sueldos + 2% publicidad + 2% depreciacion + 6% alquiler/servicios")
add("EBIT (ganancia operativa neta)", base["ebit_bdt"], "ventas", "Margen bruto post-cupon - OPEX 26%")
add("Punto de equilibrio (BDT)", base["be_bdt"], None, "OPEX 26% / margen de contribucion post-cupon")
add("Punto de equilibrio (unidades)", base["be_unidades"], None, "BE BDT / precio neto promedio", pct=False)

resumen = pd.DataFrame(filas)
resumen.to_csv(f"{OUT}/estado_resultados_s0.csv", index=False, encoding="utf-8-sig")

print("=" * 78)
print("ESTADO DE RESULTADOS S0 - JUICE CORNER BD (BDT)")
print("=" * 78)
print(f"Unidades vendidas:            {unidades:>18,.0f}")
print(f"Subtotal neto (post-linea):   {subtotal_neto:>18,.2f}")
print(f"Descuentos de linea:          {desc_linea:>18,.2f}  ({desc_linea/subtotal_neto*100:.2f}%)")
print(f"Cupones:                      {CUPONES_S0:>18,.2f}  ({CUPONES_S0/subtotal_neto*100:.2f}%)")
print(f"Ventas netas:                 {ventas_netas:>18,.2f}")
print(f"COGS real:                    {cogs_total:>18,.2f}  ({cogs_total/subtotal_neto*100:.2f}% subtotal)")
print(f"Margen bruto pre-cupon:       {margen_bruto_pre:>18,.2f}  ({margen_bruto_pre/subtotal_neto*100:.2f}%)")
print(f"Margen bruto post-cupon:      {margen_bruto_post:>18,.2f}  ({margen_bruto_post/subtotal_neto*100:.2f}% subtotal / {margen_bruto_post/ventas_netas*100:.2f}% ventas)")
print(f"Costo total de descuentos:    {descuentos_total:>18,.2f}  ({costo_descuentos_pct*100:.2f}% subtotal)")
print("-" * 78)
print(f"{'OPEX':<10}{'OPEX BDT':>18}{'EBIT BDT':>18}{'EBIT %':>10}{'BE BDT':>18}{'BE unid.':>12}")
for pct in (0.20, 0.26, 0.28):
    o = opex[pct]
    print(f"{pct*100:>6.0f}%  {o['opex_bdt']:>18,.0f}{o['ebit_bdt']:>18,.0f}{o['ebit_pct_ventas']:>9.2f}%{o['be_bdt']:>18,.0f}{o['be_unidades']:>12,.0f}")
print("=" * 78)

tramos = productos["tramo_margen"].value_counts()
print("\nTramos (margen a precio de lista):")
for t in ["<45% (Eliminar/reformular)", "45-60% (Limitar promo)", ">=60% (Mantener/promover)"]:
    print(f"  {t}: {int(tramos.get(t, 0))}")

print(f"\nGenerados:")
print(f"  - {OUT}/productos_oficiales_s0.csv ({len(productos)} filas)")
print(f"  - {OUT}/estado_resultados_s0.csv ({len(resumen)} filas)")
