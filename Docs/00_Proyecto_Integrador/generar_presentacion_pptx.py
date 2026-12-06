# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Paleta exacta de "Juice Corner BD — Descontar mejor (1).pdf"
DARK_GREEN = RGBColor(14, 43, 30)       # #0E2B1E
DARK_CARD = RGBColor(22, 60, 43)        # #163C2B
DARK_BORDER = RGBColor(42, 86, 65)      # #2A5641
CREAM = RGBColor(251, 247, 238)         # #FBF7EE
CREAM_CARD = RGBColor(247, 241, 229)    # #F7F1E5
CREAM_BORDER = RGBColor(224, 216, 198)  # #E0D8C6
WHITE = RGBColor(255, 255, 255)
ORANGE = RGBColor(232, 122, 30)         # #E87A1E
ORANGE_LIGHT = RGBColor(246, 168, 88)   # #F6A858
LIME = RGBColor(195, 227, 94)           # #C3E35E
TEXT_MUTED = RGBColor(92, 107, 98)      # #5C6B62
TEXT_CREAM = RGBColor(235, 232, 224)    # #EBE8E0

FONT_DISPLAY = "Impact"
FONT_BODY = "Segoe UI"
MONO = "Cascadia Code"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_citrus_slice(slide, cx, cy, radius, outer_color, inner_color):
    outer = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx - radius), Inches(cy - radius),
        Inches(radius * 2), Inches(radius * 2)
    )
    outer.fill.solid()
    outer.fill.fore_color.rgb = outer_color
    outer.line.fill.background()

    inner_r = radius * 0.86
    inner = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx - inner_r), Inches(cy - inner_r),
        Inches(inner_r * 2), Inches(inner_r * 2)
    )
    inner.fill.solid()
    inner.fill.fore_color.rgb = inner_color
    inner.line.fill.background()

    core_r = radius * 0.14
    core = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx - core_r), Inches(cy - core_r),
        Inches(core_r * 2), Inches(core_r * 2)
    )
    core.fill.solid()
    core.fill.fore_color.rgb = CREAM
    core.line.fill.background()


def add_header(slide, eyebrow, title, dark=True):
    tb_eye = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(10), Inches(0.3))
    tf = tb_eye.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = eyebrow.upper()
    p.font.name = FONT_BODY
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.82), Inches(11.7), Inches(0.7))
    tf = tb_title.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title.upper()
    p.font.name = FONT_DISPLAY
    p.font.size = Pt(33)
    p.font.color.rgb = WHITE if dark else DARK_GREEN


def add_card(slide, left, top, width, height, dark=True, fill_override=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_override if fill_override else (DARK_CARD if dark else CREAM_CARD)
    shape.line.color.rgb = DARK_BORDER if dark else CREAM_BORDER
    shape.line.width = Pt(1)
    return shape


def add_kpi_card(slide, left, top, width, height, big_val, title, desc, dark=True, val_color=ORANGE):
    add_card(slide, left, top, width, height, dark=dark)
    tb = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.2), Inches(width - 0.5), Inches(height - 0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    p1.text = big_val
    p1.font.name = FONT_DISPLAY
    p1.font.size = Pt(32)
    p1.font.color.rgb = val_color

    p2 = tf.add_paragraph()
    p2.text = title.upper()
    p2.font.name = FONT_BODY
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = WHITE if dark else DARK_GREEN
    p2.space_before = Pt(4)

    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.name = FONT_BODY
    p3.font.size = Pt(11)
    p3.font.color.rgb = TEXT_CREAM if dark else TEXT_MUTED
    p3.space_before = Pt(4)


# ==============================================================================
# SLIDE 1: PORTADA (DARK GREEN + CITRUS)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1, DARK_GREEN)
add_citrus_slice(s1, 11.4, 2.1, 2.7, ORANGE, ORANGE_LIGHT)
add_citrus_slice(s1, 10.6, 6.7, 1.9, LIME, RGBColor(218, 238, 145))

tb = s1.shapes.add_textbox(Inches(0.85), Inches(0.85), Inches(7.5), Inches(0.35))
p = tb.text_frame.paragraphs[0]
p.text = "JUICE CORNER BD · PROYECTO INTEGRADOR"
p.font.name = FONT_BODY
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = ORANGE

tb_h1 = s1.shapes.add_textbox(Inches(0.85), Inches(1.45), Inches(7.8), Inches(3.2))
tf = tb_h1.text_frame
tf.word_wrap = True
for idx, (txt, col) in enumerate([
    ("NO HAY QUE VENDER", WHITE),
    ("MÁS. HAY QUE", WHITE),
    ("DESCONTAR MEJOR.", ORANGE),
]):
    p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
    p.text = txt
    p.font.name = FONT_DISPLAY
    p.font.size = Pt(52)
    p.font.color.rgb = col

tb_sub = s1.shapes.add_textbox(Inches(0.85), Inches(4.65), Inches(7.2), Inches(0.9))
tf = tb_sub.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
for txt, col, bld in [
    ("Una regla de descuentos basada en datos que recupera ", TEXT_CREAM, False),
    ("+47.57M BDT", ORANGE, True),
    (" de margen (y +35.20M EBIT) sin tocar precios.", TEXT_CREAM, False),
]:
    r = p.add_run()
    r.text = txt
    r.font.name = FONT_BODY
    r.font.size = Pt(16)
    r.font.bold = bld
    r.font.color.rgb = col

pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.85), Inches(6.05), Inches(5.1), Inches(0.45))
pill.adjustments[0] = 0.5
pill.fill.solid()
pill.fill.fore_color.rgb = LIME
pill.line.fill.background()
p_pill = pill.text_frame.paragraphs[0]
p_pill.text = "Data Warehouse · Estadística · Modelización · LP"
p_pill.font.name = FONT_BODY
p_pill.font.size = Pt(12)
p_pill.font.bold = True
p_pill.font.color.rgb = DARK_GREEN
p_pill.alignment = PP_ALIGN.CENTER


# ==============================================================================
# SLIDE 2: EL DOLOR Y NÚMEROS BASE (CREAM)
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
set_bg(s2, CREAM)
add_header(s2, "El dolor · S₀ Auditado", "Cada semestre regalamos 78.84M BDT", dark=False)

add_kpi_card(s2, 0.8, 1.9, 2.8, 1.9, "4,995,377", "Unidades vendidas", "20 productos en carta", dark=False)
add_kpi_card(s2, 3.82, 1.9, 2.8, 1.9, "1,141.38M", "Ventas brutas (lista)", "BDT a precio de lista", dark=False)
add_kpi_card(s2, 6.84, 1.9, 2.8, 1.9, "1,089.01M", "Subtotal neto", "Antes de cupones", dark=False)
add_kpi_card(s2, 9.86, 1.9, 2.67, 1.9, "7.24%", "Costo de descuento", "Meta: ≤ 5.00% s/ subtotal", dark=False)

add_kpi_card(s2, 0.8, 4.15, 5.8, 2.4, "52.38M (4.81%)", "Descuentos de línea", "Aplicados directamente en la línea de venta sin criterio de margen.", dark=False)
add_kpi_card(s2, 6.84, 4.15, 5.69, 2.4, "26.47M (2.43%)", "Cupones a nivel orden", "38.7% de los pedidos usan cupón (386,527 cupones, 68.48 BDT c/u).", dark=False)


# ==============================================================================
# SLIDE 3: LA EVIDENCIA ESTADÍSTICA (DARK GREEN)
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
set_bg(s3, DARK_GREEN)
add_header(s3, "La evidencia", "El descuento no está comprando margen", dark=True)

add_kpi_card(s3, 0.8, 2.0, 3.7, 3.2, "r = +0.0045", "Correlación cero", "Más descuento no se traduce en más margen. La relación es prácticamente nula.", dark=True)
add_kpi_card(s3, 4.81, 2.0, 3.7, 3.2, "71.4%", "Mal dirigido", "Del descuento por línea cae en productos con margen menor a 60%: los que menos lo aguantan.", dark=True)
add_kpi_card(s3, 8.83, 2.0, 3.7, 3.2, "H = 11.45", "Sí hay diferencias", "Kruskal-Wallis confirma que el margen cambia entre grupos: hay dónde recortar con criterio.", dark=True)

tb_c3 = s3.shapes.add_textbox(Inches(0.8), Inches(5.75), Inches(11.7), Inches(0.5))
p = tb_c3.text_frame.paragraphs[0]
r1 = p.add_run()
r1.text = "Conclusión: "
r1.font.name = FONT_BODY
r1.font.size = Pt(15)
r1.font.bold = True
r1.font.color.rgb = TEXT_CREAM
r2 = p.add_run()
r2.text = "no es un problema de cuánto descontamos, sino de a quién y a qué."
r2.font.name = FONT_BODY
r2.font.size = Pt(15)
r2.font.bold = True
r2.font.color.rgb = ORANGE


# ==============================================================================
# SLIDE 4: ESTADO FINANCIERO S0 (CREAM)
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
set_bg(s4, CREAM)
add_header(s4, "Estado de resultados · S₀", "Con costos reales auditados", dark=False)

tbl_shape4 = s4.shapes.add_table(7, 3, Inches(0.8), Inches(1.95), Inches(11.733), Inches(4.2))
t4 = tbl_shape4.table
for i, w in enumerate([5.733, 3.0, 3.0]):
    t4.columns[i].width = Inches(w)

headers4 = ["Concepto", "BDT", "% s/ ventas netas"]
rows4 = [
    ["Ventas netas (post-cupón)", "1,062.54M", "100.00%"],
    ["(−) COGS real auditado", "−524.46M", "−49.36%"],
    ["Margen bruto post-cupón", "538.09M", "50.64% · meta ≥ 51.75%"],
    ["(−) OPEX: 255.01M fijo + 2% publicidad", "−276.26M", "−26.00%"],
    ["EBIT", "261.82M", "24.64%"],
    ["Punto de equilibrio", "545.52M", "2,564,697 uds"],
]

for c_idx, h in enumerate(headers4):
    cell = t4.cell(0, c_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = DARK_GREEN
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = cell.text_frame.paragraphs[0]
    p.text = h
    p.font.name = FONT_BODY
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.RIGHT if c_idx > 0 else PP_ALIGN.LEFT

for r_idx, r_data in enumerate(rows4, start=1):
    highlight_row = r_idx in (3, 5)
    for c_idx, val in enumerate(r_data):
        cell = t4.cell(r_idx, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(246, 236, 216) if highlight_row else WHITE
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.font.name = FONT_BODY
        p.font.size = Pt(12)
        p.font.bold = highlight_row
        p.font.color.rgb = DARK_GREEN
        p.alignment = PP_ALIGN.RIGHT if c_idx > 0 else PP_ALIGN.LEFT

tb_n4 = s4.shapes.add_textbox(Inches(0.8), Inches(6.4), Inches(11.7), Inches(0.4))
p = tb_n4.text_frame.paragraphs[0]
p.text = "COGS = ingredientes + 12% de merma + empaque. Fuente: DIM_PRODUCTO y PARAM_FINANCIEROS del DW."
p.font.name = FONT_BODY
p.font.size = Pt(11)
p.font.color.rgb = TEXT_MUTED


# ==============================================================================
# SLIDE 5: UNA SOLA FUENTE DE VERDAD - ARQUITECTURA DW (CREAM)
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
set_bg(s5, CREAM)
add_header(s5, "La base · Arquitectura", "Una sola fuente de verdad", dark=False)

# Bloques del flujo
add_kpi_card(s5, 0.8, 2.1, 2.3, 1.5, "OLTP", "Pedidos · Clientes", "Cupones y líneas de venta", dark=False, val_color=DARK_GREEN)
add_kpi_card(s5, 0.8, 3.85, 2.3, 1.5, "COSTOS", "COGS 524.5M", "Ingredientes + 12% merma + empaque", dark=False, val_color=DARK_GREEN)

add_card(s5, 3.55, 2.95, 1.9, 1.55, dark=False, fill_override=LIME)
tb_ssis = s5.shapes.add_textbox(Inches(3.7), Inches(3.25), Inches(1.6), Inches(1.0))
tf = tb_ssis.text_frame
p = tf.paragraphs[0]
p.text = "SSIS"
p.font.name = FONT_DISPLAY
p.font.size = Pt(24)
p.font.color.rgb = DARK_GREEN
p.alignment = PP_ALIGN.CENTER
p2 = tf.add_paragraph()
p2.text = "ETL · SCD tipo 1"
p2.font.name = FONT_BODY
p2.font.size = Pt(11)
p2.font.color.rgb = DARK_GREEN
p2.alignment = PP_ALIGN.CENTER

add_card(s5, 5.9, 2.4, 3.3, 2.65, dark=True, fill_override=DARK_GREEN)
tb_dw = s5.shapes.add_textbox(Inches(6.1), Inches(2.75), Inches(2.9), Inches(2.0))
tf = tb_dw.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "DATA WAREHOUSE"
p.font.name = FONT_DISPLAY
p.font.size = Pt(24)
p.font.color.rgb = ORANGE
p.alignment = PP_ALIGN.CENTER
p2 = tf.add_paragraph()
p2.text = "Estrella Kimball\nHechos · Dimensiones · Vistas\nFACT_ESCENARIO"
p2.font.name = FONT_BODY
p2.font.size = Pt(12)
p2.font.color.rgb = TEXT_CREAM
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(8)

for idx, (lbl, top_y) in enumerate([("R · Estadística", 2.0), ("Python · MCO + LP", 3.25), ("Power BI · Control", 4.5)]):
    add_card(s5, 9.65, top_y, 2.88, 0.95, dark=False, fill_override=ORANGE)
    tb_o = s5.shapes.add_textbox(Inches(9.8), Inches(top_y + 0.25), Inches(2.58), Inches(0.45))
    p = tb_o.text_frame.paragraphs[0]
    p.text = lbl
    p.font.name = FONT_BODY
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

tb_f5 = s5.shapes.add_textbox(Inches(0.8), Inches(6.05), Inches(11.7), Inches(0.5))
p = tb_f5.text_frame.paragraphs[0]
p.text = "Cero CSV sueltos. Todas las fases leen del mismo DW. Validado: 12 medidas idénticas antes y después de la recarga."
p.font.name = FONT_BODY
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = DARK_GREEN


# ==============================================================================
# SLIDE 6: EL CORAZÓN: MODELIZACIÓN MCO (DARK GREEN)
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
set_bg(s6, DARK_GREEN)
add_header(s6, "El corazón · La modelización (MCO)", "Un modelo que dice la verdad, incluso sobre sus límites", dark=True)

add_card(s6, 0.8, 1.85, 11.733, 1.35, dark=True)
tb_f6 = s6.shapes.add_textbox(Inches(1.05), Inches(2.02), Inches(11.2), Inches(1.0))
tf = tb_f6.text_frame
tf.word_wrap = True
p0 = tf.paragraphs[0]
p0.text = "ESPECIFICACIÓN DEL MODELO MCO (n = 160 DÍAS COMPLETOS)"
p0.font.name = FONT_BODY
p0.font.size = Pt(11)
p0.font.bold = True
p0.font.color.rgb = ORANGE
p1 = tf.add_paragraph()
p1.text = "ln(Ventas_t) = β₀ + β₁ · ln(Precio_Efectivo_t) + β₂ · ln(Ratio_Delivery_t) + γ · Controles_t + ε_t"
p1.font.name = MONO
p1.font.size = Pt(13)
p1.font.color.rgb = LIME
p1.space_before = Pt(6)

add_kpi_card(s6, 0.8, 3.55, 3.7, 3.1, "01", "Elasticidad no identificable", "Precio y descuento son constantes por producto. En vez de inventar elasticidad, calculamos el umbral de caída.", dark=True)
add_kpi_card(s6, 4.81, 3.55, 3.7, 3.1, "02", "Delivery bien leído (δ = +0.200)", "Coincide con ln ratio de pedidos (0.199): mide cuántos pedidos, no cuánto gasta cada uno.", dark=True)
add_kpi_card(s6, 8.83, 3.55, 3.7, 3.1, "03", "Datos limpios (n = 160)", "Quitar los 2 días parciales lleva la asimetría de −3.66 a −0.17. Base sólida para el LP.", dark=True)


# ==============================================================================
# SLIDE 7: FORMULACIÓN DE OPTIMIZACIÓN LP E3 (CREAM)
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
set_bg(s7, CREAM)
add_header(s7, "La propuesta · Optimización LP (E3)", "Formulación matemática del modelo (21 variables)", dark=False)

add_card(s7, 0.8, 1.85, 11.733, 1.7, dark=False)
tb_f7 = s7.shapes.add_textbox(Inches(1.05), Inches(2.02), Inches(11.2), Inches(1.4))
tf = tb_f7.text_frame
tf.word_wrap = True
p0 = tf.paragraphs[0]
p0.text = "VARIABLES DE DECISIÓN Y FUNCIÓN OBJETIVO"
p0.font.name = FONT_BODY
p0.font.size = Pt(11)
p0.font.bold = True
p0.font.color.rgb = ORANGE
for line in [
    "Variables (21):  dᵢ ≥ 0 (tasa descuento producto i = 1..20)   |   K ≥ 0 (presupuesto cupones BDT)",
    "Objetivo:       Max Z = Σᵢ [ Pᵢ·(1 − dᵢ) − Cᵢ ] · Qᵢ⁰ − K   (equivale a minimizar gasto promocional)",
]:
    p = tf.add_paragraph()
    p.text = line
    p.font.name = MONO
    p.font.size = Pt(12)
    p.font.color.rgb = DARK_GREEN
    p.space_before = Pt(6)

add_card(s7, 0.8, 3.8, 11.733, 2.8, dark=False)
tb_r7 = s7.shapes.add_textbox(Inches(1.05), Inches(3.98), Inches(11.2), Inches(2.4))
tf = tb_r7.text_frame
tf.word_wrap = True
p0 = tf.paragraphs[0]
p0.text = "RESTRICCIONES LINEALES (4 GRUPOS)"
p0.font.name = FONT_BODY
p0.font.size = Pt(11)
p0.font.bold = True
p0.font.color.rgb = ORANGE
for line in [
    "1) Tope descuento ≤ 5.00% s/ subtotal:   1.05 · Σᵢ (Pᵢ·Qᵢ⁰)·dᵢ + K ≤ 0.05 · Σᵢ (Pᵢ·Qᵢ⁰)",
    "2) Piso margen post-cupón ≥ 51.75% VN:   Z ≥ 0.5175 · [ Σᵢ Pᵢ·Qᵢ⁰·(1 − dᵢ) − K ]",
    "3) Cotas por tramo S₁ (20 productos):    EXCLUIR (0%, 3) · LIMITAR (0–5%, 10) · PROMOVER (4–12%, 7)",
    "4) Banda de cupones focalizados (K):     0.015 · R⁰ ≤ K ≤ 0.025 · R⁰   (R⁰ = 1,141.38M BDT)",
]:
    p = tf.add_paragraph()
    p.text = line
    p.font.name = MONO
    p.font.size = Pt(11.5)
    p.font.color.rgb = DARK_GREEN
    p.space_before = Pt(8)


# ==============================================================================
# SLIDE 8: COMPARATIVA FINANCIERA DETALLADA S0 vs LP E3 (CREAM)
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
set_bg(s8, CREAM)
add_header(s8, "El impacto · Comparativa S₀ vs. LP (E3)", "Todas las metas, cumplidas", dark=False)

tbl_shape8 = s8.shapes.add_table(7, 5, Inches(0.8), Inches(1.95), Inches(11.733), Inches(4.2))
t8 = tbl_shape8.table
for i, w in enumerate([4.333, 1.85, 1.85, 1.95, 1.75]):
    t8.columns[i].width = Inches(w)

headers8 = ["Concepto (Estado de Resultados)", "S₀ Auditado", "E3 LP Óptimo", "Variación vs. S₀", "Meta S₁"]
rows8 = [
    ["Descuentos de Línea", "52.38M", "14.15M", "−38.23M", "—"],
    ["Cupones a Nivel Orden (K)", "26.47M", "17.12M", "−9.35M", "1.5%–2.5% lista"],
    ["Descuentos Totales (% s/ Subt.)", "78.84M (7.24%)", "31.27M (2.77%)", "−47.57M", "≤ 5.00% ✓"],
    ["Ventas Netas (Post-Cupón)", "1,062.54M", "1,110.11M", "+47.57M", "—"],
    ["Margen Bruto Post-Cupón (s/ VN)", "538.09M (50.64%)", "585.66M (52.76%)", "+47.57M (+2.12 pp)", "≥ 51.75% ✓"],
    ["EBIT (Ganancia Final)", "261.82M (24.64%)", "297.03M (26.76%)", "+35.20M", "Reportado ✓"],
]

for c_idx, h in enumerate(headers8):
    cell = t8.cell(0, c_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = DARK_GREEN
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = cell.text_frame.paragraphs[0]
    p.text = h
    p.font.name = FONT_BODY
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.RIGHT if c_idx > 0 else PP_ALIGN.LEFT

for r_idx, r_data in enumerate(rows8, start=1):
    highlight_row = r_idx in (3, 5, 6)
    for c_idx, val in enumerate(r_data):
        cell = t8.cell(r_idx, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(246, 236, 216) if highlight_row else WHITE
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.font.name = FONT_BODY
        p.font.size = Pt(11.5)
        p.font.bold = highlight_row
        p.font.color.rgb = DARK_GREEN
        p.alignment = PP_ALIGN.RIGHT if c_idx > 0 else PP_ALIGN.LEFT


# ==============================================================================
# SLIDE 9: IMPACTO EN DINERO Y RIESGO MEDIDO (ORANGE)
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
set_bg(s9, ORANGE)

tb_eye9 = s9.shapes.add_textbox(Inches(0.85), Inches(0.75), Inches(10), Inches(0.35))
p = tb_eye9.text_frame.paragraphs[0]
p.text = "LO QUE SIGNIFICA EN DINERO · RIESGO MEDIDO"
p.font.name = FONT_BODY
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = DARK_GREEN

tb_big9 = s9.shapes.add_textbox(Inches(0.85), Inches(1.2), Inches(11.5), Inches(2.1))
tf = tb_big9.text_frame
p1 = tf.paragraphs[0]
p1.text = "+47.57M BDT"
p1.font.name = FONT_DISPLAY
p1.font.size = Pt(84)
p1.font.color.rgb = DARK_GREEN
p2 = tf.add_paragraph()
p2.text = "DE MARGEN RECUPERADO (+35.20M EN EBIT)"
p2.font.name = FONT_DISPLAY
p2.font.size = Pt(32)
p2.font.color.rgb = DARK_GREEN

tb_desc9 = s9.shapes.add_textbox(Inches(0.85), Inches(3.55), Inches(11.2), Inches(0.8))
tf = tb_desc9.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Con efectos fijos de producto (19.200 obs), β₁ no es identificable; la política E3 se valida con umbrales de equilibrio (4.29% VN / 8.12% margen) y rango seguro LP (4.00%–11.18%)."
p.font.name = FONT_BODY
p.font.size = Pt(15)
p.font.color.rgb = DARK_GREEN

add_kpi_card(s9, 0.85, 4.65, 3.7, 2.0, "2.77%", "Costo de descuento", "S₀: 7.24% → Meta ≤ 5.00% ✓", dark=True, val_color=LIME)
add_kpi_card(s9, 4.81, 4.65, 3.7, 2.0, "52.76%", "Margen tras cupón", "S₀: 50.64% → Meta ≥ 51.75% ✓", dark=True, val_color=LIME)
add_kpi_card(s9, 8.77, 4.65, 3.7, 2.0, "4.29% / 8.12%", "Umbral de equilibrio", "VN / Margen · Rango seguro 4.00%–11.18%", dark=True, val_color=LIME)


# ==============================================================================
# SLIDE 10: PLAN DE IMPLEMENTACIÓN Y CIERRE (DARK GREEN)
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
set_bg(s10, DARK_GREEN)
add_header(s10, "El plan · Probarlo antes de escalarlo", "Menos descuento a ciegas. Más margen con datos.", dark=True)

steps = [
    ("1", "PILOTO", "Aplicar E3 a una parte de los pedidos, con un grupo control que sigue igual."),
    ("2", "MEDIR", "Seguir en Power BI el costo de descuento, el margen y la caída de volumen vs 4.29% VN / 8.12% margen."),
    ("3", "DECIDIR", "Si el volumen se mantiene dentro del límite, escalar a toda la operación."),
    ("4", "APRENDER", "El piloto genera variación de precio real para re-estimar elasticidad."),
]

for idx, (num, stitle, sdesc) in enumerate(steps):
    left_x = 0.8 + idx * 3.0
    add_kpi_card(s10, left_x, 2.1, 2.75, 3.0, num, stitle, sdesc, dark=True, val_color=ORANGE)

pill10 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.75), Inches(5.4), Inches(0.5))
pill10.adjustments[0] = 0.5
pill10.fill.solid()
pill10.fill.fore_color.rgb = LIME
pill10.line.fill.background()
p10 = pill10.text_frame.paragraphs[0]
p10.text = "Lo que pedimos: luz verde para el piloto E3"
p10.font.name = FONT_BODY
p10.font.size = Pt(13)
p10.font.bold = True
p10.font.color.rgb = DARK_GREEN
p10.alignment = PP_ALIGN.CENTER

output_path = "Presentacion_Completa_JuiceCornerBD.pptx"
prs.save(output_path)
print(f"Presentación generada: {output_path}")
