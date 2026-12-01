# -*- coding: utf-8 -*-
"""
Actualiza JUICE_FIN_NOV2026.xlsx con la base financiera auditada de Etapa 1:
- products: 20 productos con COGS real, margenes, tramos 45/60, OPEX 26% y 8 indicadores.
- ingredients: 45 insumos del catalogo auditado, stock corregido (sin x1000).
- Estado_Resultados: P&L S0, sensibilidad OPEX 20/26/28 y meta S1.
- Supuestos: supuestos clave y fuentes.

La plantilla cualitativa original (filas 37-60 de products) se conserva intacta.
"""

import os
from datetime import datetime

import pandas as pd
from openpyxl import load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

BASE = r"C:\Users\Agents\Documents\3.1proyecto"
OUT = f"{BASE}/resultados_modelizacion"
XLSX = f"{BASE}/Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx"

productos = pd.read_csv(f"{OUT}/productos_oficiales_s0.csv")
catalogo = pd.read_csv(f"{OUT}/catalogo_insumos_dhaka_etapa1.csv")
ingredientes_orig = pd.read_csv(f"{BASE}/dataset/ingredients.csv")

wb = load_workbook(XLSX)
ws = wb["products"]
ws_ing = wb["ingredients"]

# -----------------------------------------------------------------------------
# Estilos
# -----------------------------------------------------------------------------
AZUL = "1F4E78"
AZUL_CLARO = "D9E1F2"
AMARILLO = "FFF2CC"
VERDE_CLARO = "E2EFDA"
ROJO = "FFC7CE"

thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEADER_FILL = PatternFill("solid", fgColor=AZUL)
SECTION_FILL = PatternFill("solid", fgColor=AZUL_CLARO)
TOTAL_FILL = PatternFill("solid", fgColor=AMARILLO)
GOOD_FILL = PatternFill("solid", fgColor="C6EFCE")
WARN_FILL = PatternFill("solid", fgColor="FFEB9C")
BAD_FILL = PatternFill("solid", fgColor=ROJO)

HEADER_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BOLD = Font(name="Calibri", size=10, bold=True)
NORMAL = Font(name="Calibri", size=10)
SMALL = Font(name="Calibri", size=9, italic=True, color="595959")
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color=AZUL)

CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")

FMT_BDT = '#,##0.00'
FMT_BDT0 = '#,##0'
FMT_PCT = '0.00%'


def section(sheet, row, first_col, last_col, text):
    cell = sheet.cell(row=row, column=first_col, value=text)
    cell.font = BOLD
    cell.fill = SECTION_FILL
    cell.alignment = LEFT
    sheet.merge_cells(start_row=row, start_column=first_col, end_row=row, end_column=last_col)
    for col in range(first_col, last_col + 1):
        c = sheet.cell(row=row, column=col)
        c.fill = SECTION_FILL
        c.border = BORDER


# -----------------------------------------------------------------------------
# 1. Hoja products: tabla de 20 productos
# -----------------------------------------------------------------------------
old = {}
for r in range(2, 22):
    pid = ws.cell(row=r, column=1).value
    old[pid] = {
        "category_id": ws.cell(row=r, column=2).value,
        "description": ws.cell(row=r, column=4).value,
    }

headers = [
    "id", "category_id", "name", "description", "costo (COGS BDT)", "price (lista BDT)",
    "discounted_price (efectivo BDT)", "margen_lista_%", "margen_efectivo_%", "tramo",
    "unidades_vendidas", "subtotal_neto_bdt", "costo_total_bdt", "margen_bruto_bdt",
    "participacion_unidades_%", "participacion_margen_%", "descuento_linea_bdt",
]
for c, h in enumerate(headers, start=1):
    cell = ws.cell(row=1, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER
ws.row_dimensions[1].height = 32

for i, row in productos.iterrows():
    r = i + 2
    pid = int(row["product_id"])
    p_lista = float(row["precio_lista_bdt"])
    p_eff = float(row["precio_efectivo_bdt"])
    cogs = float(row["cogs_unitario_bdt"])
    units = int(row["unidades"])
    subtotal = float(row["subtotal_neto_bdt"])
    desc_linea = float(row["descuento_linea_bdt"])

    ws.cell(row=r, column=1, value=pid)
    ws.cell(row=r, column=2, value=old.get(pid, {}).get("category_id"))
    ws.cell(row=r, column=3, value=row["producto"])
    ws.cell(row=r, column=4, value=old.get(pid, {}).get("description"))
    ws.cell(row=r, column=5, value=round(cogs, 2))
    ws.cell(row=r, column=6, value=round(p_lista, 2))
    ws.cell(row=r, column=7, value=round(p_eff, 2) if abs(p_eff - p_lista) > 0.001 else None)
    ws.cell(row=r, column=8, value=f"=(F{r}-E{r})/F{r}")
    ws.cell(row=r, column=9, value=f"=IF(G{r}=\"\",(F{r}-E{r})/F{r},(G{r}-E{r})/G{r})")
    ws.cell(row=r, column=10, value=f"=IF(H{r}<0.45,\"<45%\",IF(H{r}<0.6,\"45-60%\",\">=60%\"))")
    ws.cell(row=r, column=11, value=units)
    ws.cell(row=r, column=12, value=round(subtotal, 2))
    ws.cell(row=r, column=13, value=f"=K{r}*E{r}")
    ws.cell(row=r, column=14, value=f"=L{r}-M{r}")
    ws.cell(row=r, column=15, value=f"=K{r}/SUM($K$2:$K$21)")
    ws.cell(row=r, column=16, value=f"=N{r}/SUM($N$2:$N$21)")
    ws.cell(row=r, column=17, value=round(desc_linea, 2))

    for c in range(1, 18):
        cell = ws.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c in (3, 4) else CENTER
    for c in (5, 6, 7, 12, 13, 14, 17):
        ws.cell(row=r, column=c).number_format = FMT_BDT
    for c in (8, 9, 15, 16):
        ws.cell(row=r, column=c).number_format = FMT_PCT
    ws.cell(row=r, column=11).number_format = FMT_BDT0
    ws.row_dimensions[r].height = 32

ws.conditional_formatting.add(
    "J2:J21",
    FormulaRule(formula=['$J2="<45%"'], fill=BAD_FILL, font=Font(color="9C0006", bold=True)),
)
ws.conditional_formatting.add(
    "J2:J21",
    FormulaRule(formula=['$J2="45-60%"'], fill=WARN_FILL, font=Font(color="9C6500", bold=True)),
)
ws.conditional_formatting.add(
    "J2:J21",
    FormulaRule(formula=['$J2=">=60%"'], fill=GOOD_FILL, font=Font(color="006100", bold=True)),
)
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:Q21"

for col, w in {
    "A": 5, "B": 9, "C": 27, "D": 52, "E": 14, "F": 13, "G": 17, "H": 13,
    "I": 15, "J": 20, "K": 13, "L": 17, "M": 16, "N": 16, "O": 14, "P": 14, "Q": 16,
}.items():
    ws.column_dimensions[col].width = w

# -----------------------------------------------------------------------------
# 2. OPEX (filas 22-27)
# -----------------------------------------------------------------------------
section(ws, 22, 3, 5, "OPEX (Opcion A) sobre ventas netas")

opex_rows = [
    (23, 16, "sueldos y costo de produccion"),
    (24, 2, "publicidad"),
    (25, 2, "depreciaciones"),
    (26, 6, "alquiler / servicios / operacion (consolidado)"),
]
for r, pct, label in opex_rows:
    ws.cell(row=r, column=2, value="OPEX" if r == 23 else None)
    ws.cell(row=r, column=3, value=pct)
    ws.cell(row=r, column=4, value=label)
    ws.cell(row=r, column=3).number_format = '0"%"'
    for c in range(2, 6):
        cell = ws.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c in (2, 4) else CENTER

ws.cell(row=27, column=2, value="Total")
ws.cell(row=27, column=3, value="=SUM(C23:C26)")
ws.cell(row=27, column=4, value='="OPEX total Opcion A ("&C27&"% de ventas netas)"')
ws.cell(row=27, column=5, value='=C23&"% + "&C24&"% + "&C25&"% + "&C26&"%"')
for c in range(2, 6):
    cell = ws.cell(row=27, column=c)
    cell.font = BOLD
    cell.fill = TOTAL_FILL
    cell.border = BORDER
    cell.alignment = LEFT if c in (2, 4, 5) else CENTER
ws.cell(row=27, column=3).number_format = '0"%"'

# -----------------------------------------------------------------------------
# 3. Indicadores (filas 28-36)
# -----------------------------------------------------------------------------
for c, h in enumerate(["Indicador", "Formula / lectura", "Valor S0", "Meta S1"], start=3):
    cell = ws.cell(row=28, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER

indicadores = [
    (29, "Costo variable unitario promedio", "COGS total / unidades vendidas", "=SUM(M2:M21)/SUM(K2:K21)", FMT_BDT, "<= 105,00 BDT"),
    (30, "Margen bruto unitario (post-cupon)", "Margen bruto post-cupon / unidades vendidas", "=Estado_Resultados!B11/SUM(K2:K21)", FMT_BDT, ">= 110,00 BDT"),
    (31, "Margen bruto post-cupon (% subtotal neto)", "Margen bruto post-cupon / subtotal neto", "=Estado_Resultados!C11", FMT_PCT, ">= 50,50%"),
    (32, "Costo porcentual (COGS / ventas netas)", "COGS total / ventas netas", "=-Estado_Resultados!B10/Estado_Resultados!B9", FMT_PCT, "<= 48,50%"),
    (33, "Margen bruto total (post-cupon)", "Ventas netas - COGS total", "=Estado_Resultados!B11", FMT_BDT0, ">= 550 M BDT"),
    (34, "Punto de equilibrio (BDT)", "OPEX / margen de contribucion post-cupon", "=Estado_Resultados!B14", FMT_BDT0, "<= 50,5% ventas (<= 2,51M uds)"),
    (35, "Utilidad operativa (EBIT)", "Margen bruto post-cupon - OPEX", "=Estado_Resultados!B13", FMT_BDT0, ">= 265 M BDT"),
    (36, "EBIT % de ventas netas", "EBIT / ventas netas", "=Estado_Resultados!D13", FMT_PCT, ">= 25,00%"),
]
for r, label, formula_txt, value_formula, fmt, target in indicadores:
    ws.cell(row=r, column=3, value=label)
    ws.cell(row=r, column=4, value=formula_txt)
    ws.cell(row=r, column=5, value=value_formula)
    ws.cell(row=r, column=6, value=target)
    for c in range(3, 7):
        cell = ws.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c in (3, 4) else CENTER
    ws.cell(row=r, column=5).number_format = fmt
    ws.cell(row=r, column=5).font = BOLD

# -----------------------------------------------------------------------------
# 4. Hoja ingredients (45 insumos, stock corregido)
# -----------------------------------------------------------------------------
ing_headers = [
    "id", "name", "unit", "current_stock", "reorder_level", "cost_per_unit",
    "is_active", "created_at", "grupo", "origen", "nivel_evidencia",
    "fuente_precio_final", "rango_mercado_bdt",
]
for c, h in enumerate(ing_headers, start=1):
    cell = ws_ing.cell(row=1, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER
ws_ing.row_dimensions[1].height = 30

stock_map = {
    int(r["id"]): (float(r["current_stock"]), float(r["reorder_level"]))
    for _, r in ingredientes_orig.iterrows()
}

for i, row in catalogo.iterrows():
    r = i + 2
    iid = int(row["ingredient_id"])
    stock, reorder = stock_map.get(iid, (0.0, 0.0))
    values = [
        iid, row["name"], row["unit"], stock, reorder, float(row["precio_final_bdt"]),
        True, datetime(2025, 12, 1, 10, 0), row.get("grupo"), row.get("origen"),
        row.get("nivel_evidencia"), row.get("fuente_precio_final"), row.get("rango_mercado_bdt"),
    ]
    for c, v in enumerate(values, start=1):
        cell = ws_ing.cell(row=r, column=c, value=v)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c in (2, 9, 10, 11, 12, 13) else CENTER
    ws_ing.cell(row=r, column=4).number_format = '#,##0.000'
    ws_ing.cell(row=r, column=5).number_format = '#,##0.000'
    ws_ing.cell(row=r, column=6).number_format = FMT_BDT
    ws_ing.cell(row=r, column=8).number_format = 'yyyy-mm-dd hh:mm'
    ws_ing.row_dimensions[r].height = 36

ws_ing.freeze_panes = "A2"
ws_ing.auto_filter.ref = f"A1:M{1 + len(catalogo)}"
for col, w in {
    "A": 6, "B": 38, "C": 8, "D": 13, "E": 13, "F": 12, "G": 9,
    "H": 17, "I": 14, "J": 30, "K": 18, "L": 45, "M": 16,
}.items():
    ws_ing.column_dimensions[col].width = w

nota_row = len(catalogo) + 3
ws_ing.cell(row=nota_row, column=1, value="Stock corregido: el dataset original usa 120.5 kg, no 120,500 (error de importacion x1000).")
ws_ing.cell(row=nota_row, column=1).font = SMALL
ws_ing.merge_cells(start_row=nota_row, start_column=1, end_row=nota_row, end_column=13)
ws_ing.cell(row=nota_row + 1, column=1, value="Insumos 21-45: stock inicial no modelado (0); precios del catalogo auditado Dhaka.")
ws_ing.cell(row=nota_row + 1, column=1).font = SMALL
ws_ing.merge_cells(start_row=nota_row + 1, start_column=1, end_row=nota_row + 1, end_column=13)

# -----------------------------------------------------------------------------
# 5. Hoja Estado_Resultados
# -----------------------------------------------------------------------------
if "Estado_Resultados" in wb.sheetnames:
    del wb["Estado_Resultados"]
ws_er = wb.create_sheet("Estado_Resultados")

ws_er["A1"] = "JUICE CORNER BD - ESTADO DE RESULTADOS S0 (BDT)"
ws_er["A1"].font = TITLE_FONT
ws_er.merge_cells("A1:D1")
ws_er["A2"] = "Base: 4.995.377 unidades | Subtotal neto 1.089.008.540 BDT | Cupones 26.467.393,50 BDT"
ws_er["A2"].font = SMALL
ws_er.merge_cells("A2:D2")

for c, h in enumerate(["Concepto", "BDT", "% subtotal neto", "% ventas netas"], start=1):
    cell = ws_er.cell(row=4, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER

er_rows = [
    (5, "Ventas brutas a precio de lista", "=B7-B6", "=B5/$B$7", None),
    (6, "(-) Descuentos de linea", "=-SUM(products!Q2:Q21)", "=B6/$B$7", None),
    (7, "Subtotal neto (base S0)", "=SUM(products!L2:L21)", "=B7/$B$7", None),
    (8, "(-) Cupones", -26467393.50, "=B8/$B$7", None),
    (9, "Ventas netas", "=B7+B8", "=B9/$B$7", "=B9/$B$9"),
    (10, "(-) COGS real auditado", "=-SUM(products!M2:M21)", "=B10/$B$7", None),
    (11, "Margen bruto post-cupon", "=B9+B10", "=B11/$B$7", "=B11/$B$9"),
    (12, '="(-) OPEX Opcion A ("&products!C27&"%)"', "=-B9*(products!C27/100)", None, "=B12/$B$9"),
    (13, "EBIT (ganancia operativa neta)", "=B11+B12", None, "=B13/$B$9"),
    (14, "Punto de equilibrio (BDT)", "=-B12/(B11/B9)", None, None),
    (15, "Punto de equilibrio (unidades)", "=B14/(B9/SUM(products!K2:K21))", None, None),
]
for r, label, bdt, pct_sub, pct_ven in er_rows:
    ws_er.cell(row=r, column=1, value=label)
    ws_er.cell(row=r, column=2, value=bdt)
    ws_er.cell(row=r, column=3, value=pct_sub)
    ws_er.cell(row=r, column=4, value=pct_ven)
    for c in range(1, 5):
        cell = ws_er.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c == 1 else RIGHT
    ws_er.cell(row=r, column=2).number_format = FMT_BDT0
    if pct_sub:
        ws_er.cell(row=r, column=3).number_format = FMT_PCT
    if pct_ven:
        ws_er.cell(row=r, column=4).number_format = FMT_PCT
    if r in (11, 13):
        for c in range(1, 5):
            ws_er.cell(row=r, column=c).font = BOLD
            ws_er.cell(row=r, column=c).fill = TOTAL_FILL
    if r == 7:
        for c in range(1, 5):
            ws_er.cell(row=r, column=c).fill = PatternFill("solid", fgColor=VERDE_CLARO)

section(ws_er, 17, 1, 4, "Sensibilidad del OPEX")
for c, h in enumerate(["Escenario", "OPEX BDT", "EBIT BDT", "EBIT % ventas"], start=1):
    cell = ws_er.cell(row=18, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER
for r, label, pct in [(19, "20% (Excel original)", 0.20), (20, "26% (base recomendada)", 0.26), (21, "28% (sensibilidad alta)", 0.28)]:
    ws_er.cell(row=r, column=1, value=label)
    ws_er.cell(row=r, column=2, value=f"=$B$9*{pct}")
    ws_er.cell(row=r, column=3, value=f"=$B$11-B{r}")
    ws_er.cell(row=r, column=4, value=f"=C{r}/$B$9")
    for c in range(1, 5):
        cell = ws_er.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c == 1 else RIGHT
    ws_er.cell(row=r, column=2).number_format = FMT_BDT0
    ws_er.cell(row=r, column=3).number_format = FMT_BDT0
    ws_er.cell(row=r, column=4).number_format = FMT_PCT
    if pct == 0.26:
        for c in range(1, 5):
            ws_er.cell(row=r, column=c).fill = TOTAL_FILL
            ws_er.cell(row=r, column=c).font = BOLD

section(ws_er, 23, 1, 4, "Meta S1 (mismo volumen, precios de lista y carta)")
for c, h in enumerate(["KPI", "S0 observado", "Meta S1", "Regla"], start=1):
    cell = ws_er.cell(row=24, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER
metas = [
    (25, "Costo total de descuentos / subtotal neto", "=-(B6+B8)/B7", "<= 5,00%", "Tope duro de politica"),
    (26, "Margen bruto post-cupon / subtotal neto", "=B11/B7", ">= 50,50%", "Piso de rentabilidad"),
    (27, "EBIT / ventas netas", "=D13", ">= 25,00%", "Piso operativo"),
    (28, "Productos con margen de lista <45%", '=COUNTIF(products!H2:H21,"<"&0.45)', "0 en promocion", "Eliminar o reformular"),
]
for r, kpi, s0, s1, regla in metas:
    ws_er.cell(row=r, column=1, value=kpi)
    ws_er.cell(row=r, column=2, value=s0)
    ws_er.cell(row=r, column=3, value=s1)
    ws_er.cell(row=r, column=4, value=regla)
    for c in range(1, 5):
        cell = ws_er.cell(row=r, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT if c in (1, 3, 4) else RIGHT
    if r in (25, 26, 27):
        ws_er.cell(row=r, column=2).number_format = FMT_PCT
    else:
        ws_er.cell(row=r, column=2).number_format = FMT_BDT0

ws_er["A30"] = "Nota: meta S1 calculada con OPEX 26% y el COGS auditado; el ahorro de descuentos se reinvierte en margen, no en volumen."
ws_er["A30"].font = SMALL
ws_er.merge_cells("A30:D30")

for col, w in {"A": 45, "B": 18, "C": 18, "D": 18}.items():
    ws_er.column_dimensions[col].width = w
ws_er.freeze_panes = "A5"

# -----------------------------------------------------------------------------
# 6. Hoja Supuestos
# -----------------------------------------------------------------------------
if "Supuestos" in wb.sheetnames:
    del wb["Supuestos"]
ws_su = wb.create_sheet("Supuestos")
ws_su["A1"] = "SUPUESTOS CLAVE - ETAPA 1 (BASE FINANCIERA)"
ws_su["A1"].font = TITLE_FONT
ws_su.merge_cells("A1:C1")

for c, h in enumerate(["Supuesto", "Valor", "Fuente / nota"], start=1):
    cell = ws_su.cell(row=3, column=c, value=h)
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = CENTER
    cell.border = BORDER

supuestos = [
    ("Periodo S0", "162 dias (11/01/2026 - 21/06/2026)", "Dataset transaccional", None),
    ("Unidades vendidas", "=SUM(products!K2:K21)", "resumen_productos_e1.csv", FMT_BDT0),
    ("Subtotal neto", "=Estado_Resultados!B7", "Ventas post-descuento de linea, antes de cupones", FMT_BDT),
    ("Descuentos de linea", "=-Estado_Resultados!B6", "4,81% del subtotal neto", FMT_BDT),
    ("Cupones", "=-Estado_Resultados!B8", "2,43% del subtotal neto; suma exacta de orders.csv", FMT_BDT),
    ("Costo total de descuentos", "=-(Estado_Resultados!B6+Estado_Resultados!B8)", "7,24% del subtotal neto", FMT_BDT),
    ("COGS real auditado", "=-Estado_Resultados!B10", "catalogo_insumos_dhaka_etapa1.csv + recetas", FMT_BDT),
    ("Margen bruto pre-cupon", "=Estado_Resultados!B7+Estado_Resultados!B10", "51,84% del subtotal neto", FMT_BDT),
    ("Margen bruto post-cupon", "=Estado_Resultados!B11", "49,41% del subtotal neto / 50,64% de ventas netas", FMT_BDT),
    ("OPEX base", "=products!C27/100", "16% sueldos + 2% publicidad + 2% depreciacion + 6% alquiler/servicios", FMT_PCT),
    ("EBIT", "=Estado_Resultados!B13", "24,64% de ventas netas", FMT_BDT),
    ("Punto de equilibrio (BDT)", "=Estado_Resultados!B14", "OPEX / margen de contribucion post-cupon", FMT_BDT0),
    ("Punto de equilibrio (unidades)", "=Estado_Resultados!B15", "Equilibrio BDT / precio neto promedio", FMT_BDT0),
    ("Meta S1", "Descuentos <=5,00%; margen post-cupon >=50,50%; EBIT >=25,00%", "Volumen, precios de lista y carta constantes", None),
    ("Blueberries", "950 BDT/kg", "Pulpa/pure B2B, no arandano fresco retail", None),
    ("Fuente de precios", "45 insumos auditados", "OC del dataset + Chaldal/Shwapno/Karwan Bazar/Chawkbazar", None),
]
for i, (k, v, nota, fmt) in enumerate(supuestos, start=4):
    ws_su.cell(row=i, column=1, value=k)
    ws_su.cell(row=i, column=2, value=v)
    ws_su.cell(row=i, column=3, value=nota)
    for c in range(1, 4):
        cell = ws_su.cell(row=i, column=c)
        cell.font = NORMAL
        cell.border = BORDER
        cell.alignment = LEFT
    if fmt:
        ws_su.cell(row=i, column=2).number_format = fmt

for col, w in {"A": 32, "B": 52, "C": 60}.items():
    ws_su.column_dimensions[col].width = w
ws_su.freeze_panes = "A4"

# -----------------------------------------------------------------------------
# 7. Guardar
# -----------------------------------------------------------------------------
wb.calculation.fullCalcOnLoad = True
wb.save(XLSX)

print(f"Excel actualizado: {XLSX}")
print(f"Hojas: {wb.sheetnames}")
print(f"Productos: {len(productos)} | Insumos: {len(catalogo)}")
