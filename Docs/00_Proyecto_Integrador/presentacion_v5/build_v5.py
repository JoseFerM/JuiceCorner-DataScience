# -*- coding: utf-8 -*-
"""Construye la versión v5 de la presentación Juice Corner BD.

- Lámina 13: reemplazada por lamina13.pdf (comparación HOY vs ÓPTIMO, sin E2).
- Elimina las siglas E1/E2/E3 del resto de láminas (9, 11, 12, 14, 16),
  cubriendo el texto original y escribiendo el nuevo con las mismas fuentes
  (Oswald / DM Sans) y posiciones calibradas sobre la v4.
"""
from pathlib import Path
import fitz

HERE = Path(__file__).parent
SRC = Path(r"C:\Users\Agents\Downloads\Juice_Corner_BD_-_Descontar_mejor_ganar_mas__corregida_v4_.pdf")
OUT = HERE / "Juice_Corner_BD_-_Descontar_mejor_ganar_mas_v5.pdf"
FONTS = HERE / "fonts"

CREAM, DARK, BODY = "#fbf6ec", "#0f2a1f", "#4a5a52"
MUTED_DARK, ORANGE, LIME, ORANGE_BG = "#bfd3c7", "#f28c28", "#c9e265", "#f28c28"

FONT_FILES = {
    "dms": FONTS / "DMSans-Regular.ttf",
    "dmsb": FONTS / "DMSans-SemiBold.ttf",
    "osm": FONTS / "Oswald-Medium.ttf",
    "ossb": FONTS / "Oswald-SemiBold.ttf",
    "arialbd": Path(r"C:\Windows\Fonts\arialbd.ttf"),
}
FONT_OBJ = {k: fitz.Font(fontfile=str(v)) for k, v in FONT_FILES.items()}


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ensure_fonts(page):
    for k, v in FONT_FILES.items():
        page.insert_font(fontname=k, fontfile=str(v))


def remove_text(page, rects):
    """Quita texto (visible u oculto) sin tocar imágenes ni gráficos."""
    for r in rects:
        page.add_redact_annot(fitz.Rect(r), fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                          graphics=fitz.PDF_REDACT_LINE_ART_NONE)


def cover(page, rect, color):
    page.draw_rect(fitz.Rect(rect), color=None, fill=rgb(color), overlay=True)


def write_runs(page, x, y, runs, size, tracking=0.0, render_mode=0):
    """runs = [(texto, fuente, color)]; escribe en la línea base y. Devuelve x final."""
    for text, font, color in runs:
        if tracking:
            for ch in text:
                page.insert_text((x, y), ch, fontname=font, fontfile=str(FONT_FILES[font]), fontsize=size,
                                 color=rgb(color), render_mode=render_mode)
                x += FONT_OBJ[font].text_length(ch, size) + tracking
        else:
            page.insert_text((x, y), text, fontname=font, fontfile=str(FONT_FILES[font]), fontsize=size,
                             color=rgb(color), render_mode=render_mode)
            x += FONT_OBJ[font].text_length(text, size)
    return x


def wrap_runs(runs, size, max_w):
    """Divide runs [(texto, fuente, color)] en líneas por palabras."""
    words = []
    for text, font, color in runs:
        for i, wd in enumerate(text.split(" ")):
            if not wd:
                continue
            words.append([("" if (i == 0) else " ") + wd, font, color])
    lines, cur, w = [], [], 0
    for wd, font, color in words:
        ww = FONT_OBJ[font].text_length(wd, size)
        if cur and w + ww > max_w:
            lines.append(cur)
            wd = wd.lstrip()
            ww = FONT_OBJ[font].text_length(wd, size)
            cur, w = [], 0
        if wd:
            cur.append((wd, font, color))
            w += ww
    if cur:
        lines.append(cur)
    return lines


doc = fitz.open(SRC)

# ---------- Lámina 9: "E3 tolera..." -> "La política óptima tolera..." (texto vectorial)
p = doc[8]
ensure_fonts(p)
remove_text(p, [(63, 450, 525, 471)])
write_runs(p, 64, 466, [("La política óptima tolera una caída de hasta", "dms", MUTED_DARK),
                        (" 4,29 %", "dms", ORANGE),
                        (" (unas 214.000 unidades).", "dms", MUTED_DARK)], 16)
# Gráfico de tolerancia: se quitan las barras E2/E3 y queda una sola barra (política óptima)
TRACK_X0, TRACK_X1, PT_PER_PCT = 376.0, 876.0, 50.0   # escala original 0-10 %
for (y0, y1), pct in (((240, 307), 4.29), ((345, 412), 8.12)):
    cover(p, (368, y0, 884, y1), "#0f2a1f")
    cy, h = (y0 + y1) / 2, 34
    track_r = fitz.Rect(TRACK_X0, cy - h / 2, TRACK_X1, cy + h / 2)
    p.draw_rect(track_r, color=None, fill=rgb("#2e5244"), radius=(h / 2 / track_r.width, 0.5))
    fill_r = fitz.Rect(TRACK_X0, cy - h / 2, TRACK_X0 + pct * PT_PER_PCT, cy + h / 2)
    p.draw_rect(fill_r, color=None, fill=rgb(ORANGE), radius=(h / 2 / fill_r.width, 0.5))
    label = f"Política óptima · {pct:.2f} %".replace(".", ",")
    write_runs(p, TRACK_X0 + 15, cy + 4.6, [(label, "arialbd", "#0f2a1f")], 13)

# ---------- Lámina 11: "E3: ..." -> "Óptimo: ..." (texto vectorial)
p = doc[10]
ensure_fonts(p)
items = [((86, 283), "2,77 % · holgura 25,09M BDT"),
         ((510, 283), "52,76 % · holgura 11,17M BDT"),
         ((86, 433), "cada rebaja queda en su piso"),
         ((510, 433), "K = 17,12M BDT (en su piso)")]
remove_text(p, [(x - 1, y - 12.6, x + 200, y + 4) for (x, y), _ in items])
for (x, y), txt in items:
    write_runs(p, x, y, [("Óptimo: " + txt, "dms", LIME)], 12.6)

# ---------- Lámina 12: etiqueta "E3 · OPTIMO" -> "ÓPTIMO" y pie de gráfico
p = doc[11]
ensure_fonts(p)
cover(p, (539, 160, 636, 182), CREAM)
write_runs(p, 542 - 0.5, 178.5, [("ÓPTIMO", "arialbd", DARK)], 15.0)
remove_text(p, [(60, 436, 900, 478)])
cover(p, (60, 437, 902, 478), CREAM)
cap = [("Eje horizontal: margen de carta. Eje vertical: rebaja. La política óptima lleva a 0 % los 3 productos "
        "de menos de 45 % y 9 de los 10 intermedios, deja 2 % en el estacional Tropical Mango y da 4 % a los "
        "7 de mayor margen. Rebajas:", "dms", BODY),
       (" 52,38M → 14,15M BDT", "dmsb", DARK), (".", "dms", BODY)]
lines = wrap_runs(cap, 13.82, 834)
assert len(lines) <= 2, lines
for i, ln in enumerate(lines):
    write_runs(p, 64, 452.0 + 19.0 * i, ln, 13.82)

# ---------- Lámina 14: kicker "... · POLÍTICA E3" -> "... · POLÍTICA ÓPTIMA"
p = doc[13]
ensure_fonts(p)
remove_text(p, [(60, 108, 360, 128)])           # capa de texto oculta (OCR)
cover(p, (334, 108, 360, 128), ORANGE_BG)        # tapa "E3"
K_SIZE, K_TRACK = 12.6, 1.73
write_runs(p, 334.7, 124.5, [("ÓPTIMA", "ossb", DARK)], K_SIZE, tracking=K_TRACK)
write_runs(p, 64, 124.5, [("LO QUE SIGNIFICA EN DINERO · POLÍTICA ", "ossb", DARK)],
           K_SIZE, tracking=K_TRACK, render_mode=3)  # invisible: mantiene la búsqueda

# ---------- Lámina 16: recomendación 4 sin E2/E3
p = doc[15]
ensure_fonts(p)
remove_text(p, [(108, 347, 640, 369)])
cover(p, (108, 346, 660, 370), CREAM)
new4 = "Aplicar la política óptima por producto, una vez validada con el piloto."
assert FONT_OBJ["dms"].text_length(new4, 14.8) < 560
write_runs(p, 110, 362.85, [(new4, "dms", DARK)], 14.8)

# ---------- Lámina 13: reemplazo completo
src13 = fitz.open(HERE / "lamina13.pdf")
new = doc.new_page(pno=12, width=960, height=540)
new.draw_rect(new.rect, color=None, fill=rgb(CREAM))
new.show_pdf_page(new.rect, src13, 0, keep_proportion=False)
doc.delete_page(13)

doc.set_metadata({**doc.metadata, "title": "Juice Corner BD — Descontar mejor, ganar más (v5)"})
doc.save(OUT, garbage=3, deflate=True)
print("OK", OUT, doc.page_count)
