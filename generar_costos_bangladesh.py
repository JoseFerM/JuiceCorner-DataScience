# -*- coding: utf-8 -*-
"""
Costeo oficial de Juice Corner BD (Dhaka, Bangladesh) en BDT.

Fuente unica de precios: resultados_modelizacion/catalogo_insumos_dhaka_etapa1.csv
(45 insumos auditados: 20 originales vs OC + 23 faltantes + 2 empaques).

Salidas:
- resultados_modelizacion/recetas_bangladesh_real.csv (detalle de las 20 recetas)
- resultados_modelizacion/costos_productos_bangladesh_real.csv (tabla oficial por producto)

Reglas:
- 12% de merma sobre frutas/verduras frescas.
- Empaque mayorista Dhaka: 7 BDT bebidas (ids 1-16) / 12 BDT comida (ids 17-20).
- Tramos de margen a precio de lista: <45% eliminar/reformular, 45-60% limitar, >=60% mantener.
"""

import os
import pandas as pd

BASE = r"C:\Users\Agents\Documents\3.1proyecto"
DATA = f"{BASE}/dataset"
OUT = f"{BASE}/resultados_modelizacion"
CATALOGO = f"{OUT}/catalogo_insumos_dhaka_etapa1.csv"
os.makedirs(OUT, exist_ok=True)

products = pd.read_csv(f"{DATA}/products.csv")
ingredients = pd.read_csv(f"{DATA}/ingredients.csv")
prod_ing = pd.read_csv(f"{DATA}/product_ingredients.csv")
categories = pd.read_csv(f"{DATA}/categories.csv")
catalogo = pd.read_csv(CATALOGO)

# -----------------------------------------------------------------------------
# 1. Catalogo auditado (fuente unica)
# -----------------------------------------------------------------------------
requeridas = {"ingredient_id", "name", "unit", "precio_final_bdt", "nivel_evidencia"}
faltantes = requeridas - set(catalogo.columns)
if faltantes:
    raise ValueError(f"Catalogo sin columnas requeridas: {sorted(faltantes)}")

if catalogo["ingredient_id"].duplicated().any():
    raise ValueError("Catalogo con ingredient_id duplicados")

if catalogo["precio_final_bdt"].isna().any() or (catalogo["precio_final_bdt"] <= 0).any():
    raise ValueError("Catalogo con precios nulos o no positivos")

cost_map = dict(zip(catalogo["ingredient_id"], catalogo["precio_final_bdt"]))
name_map = dict(zip(catalogo["ingredient_id"], catalogo["name"]))
unit_map = dict(zip(catalogo["ingredient_id"], catalogo["unit"]))

# Frutas y verduras frescas sujetas a 12% de merma operativa
FRESCOS_MERMA = {1, 2, 3, 4, 5, 6, 7, 13, 20, 21, 22, 26, 27, 32, 37, 40}

# -----------------------------------------------------------------------------
# 2. Recetas completas y porciones comerciales realistas de Juice Bar en Dhaka
# -----------------------------------------------------------------------------
reemplazos = {
    (5, 5):   (5, 0.100, "Porcion comestible realista de palta (100g pulpa neta en batido)"),
    (6, 7):   (7, 0.060, "Porcion comercial de fresa en mix de berries (60g)"),
    (6, 8):   (8, 0.040, "Porcion comercial de arandano en mix de berries (40g)"),
    (6, 12):  (12, 0.080, "Porcion estandar yogur griego (80g)"),
    (6, 9):   (9, 0.120, "Base liquida leche (120ml)"),
    (7, 9):   (24, 0.100, "Sustituye leche entera por leche de coco segun descripcion"),
    (8, 4):   (4, 0.100, "Ajuste porcion manzana verde (100g) para balancear con kiwi y espinaca"),
    (8, 9):   (28, 0.150, "Sustituye leche entera por leche de almendras (150ml)"),
    (11, 7):  (7, 0.120, "Porcion comercial de fresa en shake (120g)"),
    (11, 10): (10, 0.120, "Porcion helado de vainilla (120ml)"),
    (11, 9):  (30, 0.060, "Sustituye leche por crema de leche (60ml) segun descripcion"),
    (14, 13): (None, 0.0, "Elimina menta (no corresponde a Blue Lagoon Mocktail)"),
    (16, 10): (37, 0.200, "Sustituye helado de vainilla por pina fresca (200g) segun descripcion"),
    (20, 19): (43, 0.015, "Sustituye cheese slice por queso parmesano rallado (15g) segun descripcion"),
}

adiciones = {
    4:  [(21, 0.040, "Faltante: apio (40g)"), (22, 0.015, "Faltante: jengibre (15g)")],
    6:  [(23, 0.040, "Faltante: frambuesas (40g)")],
    7:  [(25, 0.010, "Faltante: semillas de chia (10g)")],
    8:  [(26, 0.060, "Faltante: espinaca (60g)"), (27, 0.060, "Faltante: kiwi (60g)")],
    9:  [(29, 0.020, "Faltante: chispas de chocolate (20g)")],
    11: [(9, 0.120, "Completa base de leche entera (120ml) junto a crema y helado")],
    12: [(31, 0.035, "Faltante: galletas Oreo (35g / ~3 galletas)")],
    13: [(32, 0.060, "Faltante: jugo de lima fresca (60g)"), (33, 0.200, "Faltante: agua con gas/soda (200ml)")],
    14: [(34, 0.025, "Faltante: jarabe Blue Curacao (25ml)"), (32, 0.040, "Faltante: jugo de limon (40g)"), (35, 0.200, "Faltante: Sprite (200ml)")],
    15: [(36, 0.025, "Faltante: jarabe de granadina (25ml)"), (33, 0.200, "Faltante: soda (200ml)")],
    16: [(38, 0.050, "Faltante: crema de coco (50ml)")],
    18: [(39, 1.000, "Faltante: huevo (1 u)"), (40, 0.060, "Faltante: tomate (60g)")],
    19: [(25, 0.010, "Faltante: semillas de chia (10g)")],
    20: [(41, 0.030, "Faltante: crutones (30g)"), (42, 0.035, "Faltante: aderezo Cesar (35ml)")],
}

rec_rows = []
for _, prod in products.iterrows():
    pid = int(prod["id"])
    pname = prod["name"]
    sub_orig = prod_ing[prod_ing["product_id"] == pid]

    lineas = []
    for _, r in sub_orig.iterrows():
        iid = int(r["ingredient_id"])
        qty = float(r["quantity"])
        if (pid, iid) in reemplazos:
            new_iid, new_qty, nota = reemplazos[(pid, iid)]
            if new_iid is None:
                continue
            lineas.append((new_iid, new_qty, "Ajuste/Reemplazo", nota))
        else:
            lineas.append((iid, qty, "Original", "Conservado del dataset original"))

    for new_iid, new_qty, nota in adiciones.get(pid, []):
        lineas.append((new_iid, new_qty, "Agregado", nota))

    costo_frescos = 0.0
    for iid, qty, tipo, nota in lineas:
        if iid not in cost_map:
            raise ValueError(f"Insumo {iid} de {pname} no existe en el catalogo")
        if qty <= 0:
            raise ValueError(f"Cantidad no positiva en {pname} / insumo {iid}")
        c_lin = round(qty * cost_map[iid], 2)
        if iid in FRESCOS_MERMA:
            costo_frescos += c_lin
        rec_rows.append({
            "product_id": pid,
            "product_name": pname,
            "ingredient_id": iid,
            "ingredient_name": name_map[iid],
            "quantity": qty,
            "unit": unit_map[iid],
            "tipo_linea": tipo,
            "cost_per_unit_bdt_dhaka": cost_map[iid],
            "costo_linea_bdt": c_lin,
            "observacion": nota,
        })

    if costo_frescos > 0:
        rec_rows.append({
            "product_id": pid,
            "product_name": pname,
            "ingredient_id": 0,
            "ingredient_name": "Merma fresca (12%)",
            "quantity": 0.12,
            "unit": "factor",
            "tipo_linea": "Merma",
            "cost_per_unit_bdt_dhaka": round(costo_frescos, 2),
            "costo_linea_bdt": round(costo_frescos * 0.12, 2),
            "observacion": "12% desperdicio/cascara en frutas y verduras frescas",
        })

    pkg_id = 44 if pid <= 16 else 45
    rec_rows.append({
        "product_id": pid,
        "product_name": pname,
        "ingredient_id": pkg_id,
        "ingredient_name": name_map[pkg_id],
        "quantity": 1.0,
        "unit": "piece",
        "tipo_linea": "Empaque",
        "cost_per_unit_bdt_dhaka": cost_map[pkg_id],
        "costo_linea_bdt": cost_map[pkg_id],
        "observacion": "Empaque descartable mayorista Chawkbazar Dhaka",
    })

rec_df = pd.DataFrame(rec_rows)
rec_df.to_csv(f"{OUT}/recetas_bangladesh_real.csv", index=False, encoding="utf-8-sig")

# -----------------------------------------------------------------------------
# 3. Tabla oficial por producto
# -----------------------------------------------------------------------------
pi_orig = prod_ing.merge(ingredients[["id", "cost_per_unit"]], left_on="ingredient_id", right_on="id")
pi_orig["c"] = pi_orig["quantity"] * pi_orig["cost_per_unit"]
costo_orig_map = pi_orig.groupby("product_id")["c"].sum().to_dict()
cat_map = dict(zip(categories["id"], categories["name"]))

summary_rows = []
for _, prod in products.iterrows():
    pid = int(prod["id"])
    p_lista = float(prod["price"])
    p_eff = float(prod["discounted_price"]) if pd.notna(prod["discounted_price"]) else p_lista
    c_orig = round(costo_orig_map[pid], 2)

    sub = rec_df[rec_df["product_id"] == pid]
    c_ing = round(sub[sub["tipo_linea"].isin(["Original", "Ajuste/Reemplazo", "Agregado"])]["costo_linea_bdt"].sum(), 2)
    c_merma = round(sub[sub["tipo_linea"] == "Merma"]["costo_linea_bdt"].sum(), 2)
    c_pkg = round(sub[sub["tipo_linea"] == "Empaque"]["costo_linea_bdt"].sum(), 2)
    c_tot = round(c_ing + c_merma + c_pkg, 2)

    m_lista_bdt = round(p_lista - c_tot, 2)
    m_lista_pct = round(m_lista_bdt / p_lista * 100, 2)
    m_eff_bdt = round(p_eff - c_tot, 2)
    m_eff_pct = round(m_eff_bdt / p_eff * 100, 2)
    food_cost_pct = round(c_tot / p_lista * 100, 2)
    m_orig_pct = round((p_lista - c_orig) / p_lista * 100, 2)

    if m_lista_pct < 45:
        tramo = "<45% (Eliminar/reformular)"
    elif m_lista_pct < 60:
        tramo = "45-60% (Limitar promo)"
    else:
        tramo = ">=60% (Mantener/promover)"

    summary_rows.append({
        "product_id": pid,
        "categoria": cat_map.get(int(prod["category_id"]), ""),
        "producto": prod["name"],
        "precio_lista_bdt": p_lista,
        "precio_efectivo_bdt": p_eff,
        "costo_orig_bdt": c_orig,
        "costo_ingred_bdt": c_ing,
        "costo_merma_12pct_bdt": c_merma,
        "costo_empaque_bdt": c_pkg,
        "cogs_unitario_bdt": c_tot,
        "diferencia_costo_bdt": round(c_tot - c_orig, 2),
        "food_cost_pct": food_cost_pct,
        "margen_orig_lista_pct": m_orig_pct,
        "margen_lista_bdt": m_lista_bdt,
        "margen_lista_pct": m_lista_pct,
        "margen_efectivo_bdt": m_eff_bdt,
        "margen_efectivo_pct": m_eff_pct,
        "tramo_margen": tramo,
    })

sum_df = pd.DataFrame(summary_rows)
sum_df.to_csv(f"{OUT}/costos_productos_bangladesh_real.csv", index=False, encoding="utf-8-sig")

# -----------------------------------------------------------------------------
# 4. Validacion y resumen
# -----------------------------------------------------------------------------
assert len(sum_df) == 20, f"Se esperaban 20 productos, hay {len(sum_df)}"
assert len(catalogo) == 45, f"Se esperaban 45 insumos, hay {len(catalogo)}"
assert (sum_df["cogs_unitario_bdt"] > 0).all(), "COGS no positivo"
assert (sum_df["margen_lista_pct"] > 0).all(), "Margen de lista no positivo"

tramos = sum_df["tramo_margen"].value_counts()
print("Generados:")
print(f"  - {OUT}/recetas_bangladesh_real.csv ({len(rec_df)} filas)")
print(f"  - {OUT}/costos_productos_bangladesh_real.csv ({len(sum_df)} filas)")
print(f"\nCatalogo auditado: {len(catalogo)} insumos")
print("Tramos de margen a lista:")
for t in ["<45% (Eliminar/reformular)", "45-60% (Limitar promo)", ">=60% (Mantener/promover)"]:
    print(f"  {t}: {int(tramos.get(t, 0))}")
print(f"\nCOGS total (20 productos): {sum_df['cogs_unitario_bdt'].sum():,.2f} BDT (suma de costos unitarios)")
print(f"Margen lista promedio simple: {sum_df['margen_lista_pct'].mean():.2f}%")
print(f"Food cost promedio simple: {sum_df['food_cost_pct'].mean():.2f}%")
print("\nDetalle:")
print(sum_df[[
    "product_id", "producto", "precio_lista_bdt", "precio_efectivo_bdt",
    "cogs_unitario_bdt", "margen_lista_pct", "margen_efectivo_pct", "tramo_margen"
]].to_string(index=False))
