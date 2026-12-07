# -*- coding: utf-8 -*-
"""Genera lamina13.html: comparación HOY vs ÓPTIMO (sin E1/E2/E3).
Cifras: Informe Final / optimizacion_lp_e3.py (162 días, 20 productos)."""
from pathlib import Path

OUT = Path(__file__).with_name("lamina13.html")

CREAM, DARK, BODY = "#fbf6ec", "#0f2a1f", "#4a5a52"
ORANGE_TXT, ORANGE, GREY, LIME = "#b4570a", "#f28c28", "#a99f8b", "#c9e265"
GREY_TXT, AXIS = "#8a8170", "#d9d1bf"

W = 228  # ancho útil del gráfico dentro de la tarjeta


def sx(v, lo, hi):
    return (v - lo) / (hi - lo) * W


def track(lo, hi, hoy, opt, meta, zone_side, ticks):
    """Dumbbell: punto gris (hoy) -> punto naranja (óptimo) sobre zona que cumple la meta."""
    xm, xh, xo = sx(meta, lo, hi), sx(hoy, lo, hi), sx(opt, lo, hi)
    zx, zw = (0, xm) if zone_side == "below" else (xm, W - xm)
    cy = 20
    direction = 1 if xo > xh else -1
    arrow_end = xo - direction * 18
    t = "".join(
        f'<text x="{sx(v, lo, hi):.1f}" y="50" text-anchor="{anc}" class="tk{" tkm" if bold else ""}">{lab}</text>'
        for v, lab, anc, bold in ticks
    )
    return f'''<svg width="{W}" height="56" viewBox="0 0 {W} 56" overflow="visible">
  <rect x="{zx:.1f}" y="{cy-11}" width="{zw:.1f}" height="22" rx="3" fill="{LIME}" fill-opacity=".38"/>
  <line x1="0" y1="{cy}" x2="{W}" y2="{cy}" stroke="{AXIS}" stroke-width="3" stroke-linecap="round"/>
  <line x1="{xm:.1f}" y1="{cy-15}" x2="{xm:.1f}" y2="{cy+15}" stroke="{DARK}" stroke-width="1.4" stroke-dasharray="3 2.5"/>
  <line x1="{xh:.1f}" y1="{cy}" x2="{arrow_end:.1f}" y2="{cy}" stroke="{ORANGE}" stroke-width="2.6"/>
  <path d="M{arrow_end:.1f},{cy-5} L{arrow_end + direction*7:.1f},{cy} L{arrow_end:.1f},{cy+5} Z" fill="{ORANGE}"/>
  <circle cx="{xh:.1f}" cy="{cy}" r="7" fill="{GREY}" stroke="{CREAM}" stroke-width="2"/>
  <circle cx="{xo:.1f}" cy="{cy}" r="8.5" fill="{ORANGE}" stroke="{CREAM}" stroke-width="2"/>
  {t}
</svg>'''


ICON_OK = f'<svg width="10" height="10" viewBox="0 0 10 10"><path d="M1.5 5.2 L4 7.6 L8.6 2.4" fill="none" stroke="{LIME}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NO = f'<svg width="10" height="10" viewBox="0 0 10 10"><path d="M2.2 2.2 L7.8 7.8 M7.8 2.2 L2.2 7.8" fill="none" stroke="#8a5a3c" stroke-width="1.7" stroke-linecap="round"/></svg>'

cards = [
    dict(
        label="COSTO DE DESCUENTOS", sub="% del subtotal neto · meta ≤ 5,00 %",
        hoy="7,24 %", opt="2,77 %", delta="−4,47 pp",
        svg=track(0, 8, 7.24, 2.77, 5.0, "below",
                  [(0, "0 %", "start", False), (5, "meta 5 %", "middle", True), (8, "8 %", "end", False)]),
        chip_hoy=("No cumple", False), chip_opt=("Cumple", True),
    ),
    dict(
        label="MARGEN TOTAL", sub="% de las ventas netas · meta ≥ 51,75 %",
        hoy="50,64 %", opt="52,76 %", delta="+2,12 pp",
        svg=track(50, 53.5, 50.64, 52.76, 51.75, "above",
                  [(50, "50 %", "start", False), (51.75, "meta 51,75 %", "middle", True), (53.5, "53,5 %", "end", False)]),
        chip_hoy=("No cumple", False), chip_opt=("Cumple", True),
    ),
    dict(
        label="VENTAS NETAS", sub="millones de BDT · meta: no bajan",
        hoy="1.062,5M", opt="1.110,1M", delta="+4,48 %",
        svg=track(1020, 1130, 1062.54, 1110.11, 1062.54, "above",
                  [(1020, "1.020M", "start", False), (1062.54, "piso = hoy", "middle", True), (1130, "1.130M", "end", False)]),
        chip_hoy=("Línea base", None), chip_opt=("Cumple", True),
    ),
]


def chip(who, text, ok):
    icon = ICON_OK if ok else (ICON_NO if ok is False else "")
    cls = "chip ok" if ok else "chip"
    return f'<span class="{cls}"><b>{who}</b>{icon}{text}</span>'


def card_html(i, c):
    left = 64 + i * (264 + 20)
    return f'''
<div class="card" style="left:{left}px">
  <div class="clabel">{c["label"]}</div>
  <div class="csub">{c["sub"]}</div>
  <div class="nums">
    <div class="col"><div class="who g">HOY</div><div class="v vh">{c["hoy"]}</div></div>
    <div class="arr">→</div>
    <div class="col"><div class="who o">ÓPTIMO</div><div class="v vo">{c["opt"]}</div></div>
    <div class="delta">{c["delta"]}</div>
  </div>
  <div class="trk">{c["svg"]}</div>
  <div class="chips">{chip("Hoy", *c["chip_hoy"])}{chip("Óptimo", *c["chip_opt"])}</div>
</div>'''


html = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Lámina 13 — Hoy vs Óptimo</title>
<style>
@font-face {{ font-family:"Oswald"; src:url("fonts/Oswald.ttf") format("truetype"); font-weight:200 700; }}
@font-face {{ font-family:"DM Sans"; src:url("fonts/DMSans.ttf") format("truetype"); font-weight:100 1000; }}
@page {{ size: 960px 540px; margin: 0; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ width:960px; height:540px; background:{CREAM}; -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
.slide {{ position:relative; width:960px; height:540px; overflow:hidden; font-family:"DM Sans"; font-variation-settings:"opsz" 9; color:{DARK}; }}
.kicker {{ position:absolute; left:64px; top:62px; font:500 14px/16px "Oswald"; letter-spacing:2.1px; color:{ORANGE_TXT}; text-transform:uppercase; }}
.title {{ position:absolute; left:64px; top:84px; font:600 36px/48px "Oswald"; color:{DARK}; text-transform:uppercase; letter-spacing:0; }}
.legend {{ position:absolute; right:64px; top:63px; display:flex; gap:16px; align-items:center; font:500 11.5px "DM Sans"; color:{BODY}; }}
.legend span {{ display:flex; align-items:center; gap:6px; }}
.dot {{ width:11px; height:11px; border-radius:50%; display:inline-block; }}
.zone {{ width:18px; height:10px; border-radius:2px; background:{LIME}; opacity:.6; display:inline-block; }}
.card {{ position:absolute; top:148px; width:264px; height:210px; padding:13px 18px 0; background:#fffbf3; border:1px solid #e3d9c4; border-radius:6px; }}
.clabel {{ font:600 14px/16px "Oswald"; letter-spacing:1.4px; color:{DARK}; }}
.csub {{ font:400 11px/14px "DM Sans"; color:{BODY}; margin-top:3px; }}
.nums {{ position:relative; display:flex; align-items:flex-end; gap:10px; margin-top:9px; height:48px; }}
.who {{ font:500 10px/12px "Oswald"; letter-spacing:1.6px; }}
.who.g {{ color:{GREY_TXT}; }} .who.o {{ color:{ORANGE_TXT}; }}
.v {{ font-family:"Oswald"; font-weight:600; line-height:1; margin-top:2px; }}
.vh {{ font-size:24px; color:{GREY_TXT}; }}
.vo {{ font-size:30px; color:{ORANGE_TXT}; }}
.arr {{ font:400 20px "DM Sans"; color:{ORANGE}; padding-bottom:3px; }}
.delta {{ position:absolute; right:0; top:0; font:700 11px/1 "DM Sans"; color:{DARK}; background:{LIME}; padding:4px 6px; border-radius:3px; }}
.trk {{ margin-top:11px; }}
.tk {{ font:400 9.5px "DM Sans"; fill:#7d867c; }}
.tkm {{ font-weight:700; fill:{DARK}; }}
.chips {{ display:flex; gap:6px; margin-top:4px; }}
.chip {{ display:inline-flex; align-items:center; gap:4px; font:500 10px/1 "DM Sans"; color:#6b6457; background:#efe8d9; padding:5px 7px; border-radius:3px; white-space:nowrap; }}
.chip b {{ font-weight:700; margin-right:2px; }}
.chip.ok {{ background:{DARK}; color:#e9f3c4; }}
.band {{ position:absolute; left:64px; top:372px; width:832px; height:82px; background:{DARK}; border-radius:6px; display:flex; }}
.stat {{ flex:1; padding:13px 22px 0; border-right:1px solid #2e5244; }}
.stat:last-child {{ border-right:0; }}
.sv {{ font:600 27px/1 "Oswald"; }}
.sv small {{ font-size:15px; font-weight:500; margin-left:4px; }}
.sl {{ font:400 11.5px/15px "DM Sans"; color:#bfd3c7; margin-top:7px; }}
.foot {{ position:absolute; left:64px; top:470px; width:832px; font:400 13px/18px "DM Sans"; color:{BODY}; }}
.foot b {{ color:{DARK}; font-weight:600; }}
</style></head>
<body><div class="slide">
  <div class="kicker">Impacto · Hoy vs. óptimo, sin disminuir el volumen de ventas</div>
  <div class="title">La política óptima cumple todas las metas</div>
  <div class="legend">
    <span><i class="dot" style="background:{GREY}"></i>Hoy</span>
    <span><i class="dot" style="background:{ORANGE}"></i>Óptimo</span>
    <span><i class="zone"></i>Zona que cumple la meta</span>
  </div>
  {"".join(card_html(i, c) for i, c in enumerate(cards))}
  <div class="band">
    <div class="stat"><div class="sv" style="color:{LIME}">+47,57M<small>BDT</small></div><div class="sl">de margen total ganado en 162 días, con el mismo volumen.</div></div>
    <div class="stat"><div class="sv" style="color:{CREAM}">24,64 % <span style="color:{ORANGE}">→</span> 26,76 %</div><div class="sl">ganancia final sobre ventas netas.</div></div>
    <div class="stat"><div class="sv" style="color:{ORANGE}">4,29 % <span style="color:#bfd3c7;font-weight:400">/</span> 8,12 %</div><div class="sl">caída de ventas / margen que se puede tolerar sin perder la mejora.</div></div>
  </div>
  <div class="foot">Mismos precios y carta: <b>rebaja exacta por producto</b>, cupones focalizados y <b>0 productos de bajo margen en promoción</b>.</div>
</div></body></html>'''

OUT.write_text(html, encoding="utf-8")
print("OK", OUT)
