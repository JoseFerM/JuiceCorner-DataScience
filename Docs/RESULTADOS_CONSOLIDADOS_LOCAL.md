# Resultados Consolidados Locales — Juice Corner BD

Archivo maestro único que consolida los resultados verificados almacenados localmente para las cuatro áreas analíticas del proyecto (**Finanzas y Marketing**, **Estadística**, **Modelización MCO** y **Optimización LP**).

- **Período base $S_0$:** 2026-01-11 al 2026-06-21 (162 días)
- **Universo transaccional:** 1,000,000 órdenes · 4,995,377 unidades · 20 productos · 45 insumos
- **Moneda:** BDT

---

## 0. Repositorio de HTML, Markdown y Datos por Área

| Área | Markdown (.md) | Reporte HTML (.html) | Datos Locales (CSV/JSON) |
|---|---|---|---|
| **Finanzas y Marketing** | [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md), [`EXPLICACION_RESULTADOS_FINANCIEROS.md`](05_Finanzas_y_Marketing/EXPLICACION_RESULTADOS_FINANCIEROS.md), [`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md) | [`explicacion_resultados_financieros.html`](05_Finanzas_y_Marketing/explicacion_resultados_financieros.html) | [`05_Finanzas_y_Marketing/resultados/`](05_Finanzas_y_Marketing/resultados/) (9 archivos) |
| **Estadística e Inferencia** | [`BASES_Y_AVANCE_ESTADISTICA.md`](02_Estadistica/BASES_Y_AVANCE_ESTADISTICA.md), [`CENTRALIZACION_ESTADISTICA_PROYECTO.md`](02_Estadistica/CENTRALIZACION_ESTADISTICA_PROYECTO.md) | [`CENTRALIZACION_ESTADISTICA_PROYECTO.html`](02_Estadistica/CENTRALIZACION_ESTADISTICA_PROYECTO.html), [`Fase3_Analisis_Estadistico_JuiceCorner.html`](02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.html) | [`02_Estadistica/resultados/`](02_Estadistica/resultados/) (3 archivos) |
| **Modelización MCO** | [`BASES_Y_AVANCE_MODELIZACION.md`](03_Modelizacion_MCO/BASES_Y_AVANCE_MODELIZACION.md), [`Documento_B_Aplicacion_Proyecto_Integrador_MCO.md`](03_Modelizacion_MCO/Documento_B_Aplicacion_Proyecto_Integrador_MCO.md), [`Identificacion_DW_y_Estimacion_Matricial_MCO.md`](03_Modelizacion_MCO/Identificacion_DW_y_Estimacion_Matricial_MCO.md) | [`reporte_modelizacion_mco.html`](03_Modelizacion_MCO/resultados/reporte_modelizacion_mco.html), [`guia_estudio_matricial_mco.html`](03_Modelizacion_MCO/resultados/guia_estudio_matricial_mco.html) | [`03_Modelizacion_MCO/resultados/`](03_Modelizacion_MCO/resultados/) (10 archivos + 2 HTML) |
| **Optimización LP (E3)** | [`BASES_Y_AVANCE_OPTIMIZACION.md`](04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md) | [`propuesta_optimizacion_lp_e3.html`](04_Optimizacion/resultados/propuesta_optimizacion_lp_e3.html) | [`04_Optimizacion/resultados/`](04_Optimizacion/resultados/) (4 CSV + 1 HTML) |

---
## 1. Finanzas y Marketing (`Docs/05_Finanzas_y_Marketing/resultados/` & `base_oficial/`)

- **Ventas brutas a precio de lista ($S_0$):** `1,141,384,850.00 BDT`
- **Descuentos de línea ($S_0$):** `52,376,310.00 BDT`
- **Subtotal neto ($S_0$):** `1,089,008,540.00 BDT`
- **Cupones a nivel orden ($S_0$):** `26,467,393.50 BDT`
- **Descuento total ($S_0$):** `78,843,703.50 BDT` (**7.24 %** s/ subtotal neto)
- **Ventas netas ($S_0$):** `1,062,541,146.50 BDT`
- **COGS real auditado ($S_0$):** `524,455,543.10 BDT` (ingredientes + 12 % merma fresca + empaque 7/12 BDT)
- **Margen bruto pre-cupón ($S_0$):** `564,552,996.90 BDT`
- **Margen bruto post-cupón ($S_0$):** `538,085,603.40 BDT` (**49.41 %** s/ subtotal neto | **50.64 %** s/ ventas netas)
- **OPEX (26 % ventas netas):** `276,260,698.09 BDT`
- **EBIT ($S_0$):** `261,824,905.31 BDT` (**24.64 %** s/ ventas netas)
- **Punto de equilibrio ($S_0$):** `545,523,531.99 BDT` (2,564,696.64 unidades)
- **Auditoría de insumos:** 18 originales validados, 2 corregidos (`Strawberries` 350 BDT/kg, `Blueberries` 950 BDT/kg), 23 nuevos y 2 empaques (6/6 chequeos de calidad OC superados).

---

## 2. Estadística e Inferencia (`Docs/02_Estadistica/resultados/` & `Fase3_Analisis_Estadistico_JuiceCorner.Rmd`)

- **Homogeneidad de demanda entre los 20 productos ($H_{0,2}$ no rechazada):**
  - ANOVA de un factor: $F = 0{,}703$ ($p = 0{,}819 > 0{,}05$, $\eta^2 = 0{,}00418$)
  - Kruskal-Wallis: $H = 11{,}45$ ($p = 0{,}908 > 0{,}05$) · Participación uniforme ~5 % ($\text{CV} = 0{,}26\%$)
- **Independencia territorial y por canal:** $V$ de Cramér $\in [0{,}0025;\; 0{,}0077]$ (mezcla homogénea entre sucursales, canales, meses y uso de cupón).
- **Alineación Descuento–Margen:**
  - **En $S_0$:** Pearson $r = +0{,}0045$ ($p = 0{,}9851$), Spearman $\rho = +0{,}0742$ ($p = 0{,}7558$), IC 95 % bootstrap $[-0{,}4544;\; +0{,}4340]$ — sin alineación con rentabilidad (6 productos $<60\%$ absorben el $71{,}4\%$ del descuento de línea).
  - **En $E_3$ (validación KPI 3):** Pearson **$r = +0{,}8958$** ($p < 0{,}0001$) y Spearman **$\rho = +0{,}8619$** ($p = 0{,}000001$).
- **Auditoría de cupones ($S_0$):** $38{,}65\%$ de las órdenes (`386.527`) usan cupón (`68,47 BDT` promedio); contribución media `512,25 BDT` con cupón vs. `554,36 BDT` sin cupón (`-42,12 BDT`). `EID50` tuvo `94,4 %` de usos fuera de vigencia y `VIP100` `18,7 %` bajo monto mínimo.

---

## 3. Modelización Empresarial I — MCO (`Docs/03_Modelizacion_MCO/resultados/` & `resultados_modelizacion/`)

- **Especificación vigente (DW v3.0 — `modelizacion_mco.py`):** Panel log-lineal de `19.200` observaciones (20 productos $\times$ 160 días completos $\times$ 3 sucursales $\times$ 2 canales desde `dbo.v_panel_diario`), con **efectos fijos por producto** y errores estándar agrupados por producto (**CR1**, 20 clústeres).
- **Prueba de identificación (`mco_diagnosticos.json`):** Desviación máxima dentro de cada producto = `0,00 BDT` en precio (`precio_identificable: false`) y `0,00` en descuento (`descuento_identificable: false`); por ello **la elasticidad-precio no es identificable con estos datos** y no se estima caída esperada por elasticidad.
- **Bondad de ajuste y diagnósticos (`mco_diagnosticos.json`):** Modelo A ($\ln Q$) $R^2 = 0{,}5192$ ($R^2$ solo `delivery` $= 0{,}5180$); Modelo B ($\ln(\text{unidades/pedido})$) $R^2 = 0{,}0080$; Jarque-Bera $= 103{,}32$ ($p = 3{,}67 \times 10^{-23}$, asimetría $-0{,}172$, curtosis en exceso $0{,}105$, inferencia asintótica válida con $n = 19.200$).

### 3.1 Coeficientes Principales — Modelo A (`mco_coeficientes_modelo_A.csv`, sin los 19 efectos fijos de producto)

| Variable | Coeficiente | Error Est. (CR1) | t-valor | p-valor |
|---|---:|---:|---:|---:|
| `const` (prod. ref.) | 5.469618 | 0.006512 | 839.92 | < 0.0001 |
| `delivery` | 0.200340 | 0.001263 | 158.56 | < 0.0001 |
| `suc_2` | -0.002589 | 0.001409 | -1.84 | 0.0819 |
| `suc_3` | -0.002774 | 0.001267 | -2.19 | 0.0412 |
| `cupon_pct` | -0.009411 | 0.002519 | -3.74 | 0.0014 |
| `fin_de_semana` | 0.003052 | 0.001258 | 2.43 | 0.0254 |

- **Hallazgos clave MCO (DW v3.0):**
  - Canal `delivery`: $+0{,}2003$ en $\ln Q$ ($+22{,}2\%$ más volumen que `dine_in`; $\ln(\text{ratio pedidos}) = 0{,}1990$). En Modelo B (`mco_coeficientes_modelo_B.csv`), `cupon_pct = -0,00785` ($p = 0{,}0003$).
  - **Escenario E2 (`escenarios_e1_e2.csv`, regla 45 % / 60 % y 20 % cupones):** `2,60 %` costo de descuentos (`29,28M BDT`: `15,59M` línea + `13,69M` cupones), margen post-cupón `52,84 %` s/ ventas netas (`52,20 %` s/ subtotal; `587,65M BDT`, `+49,56M` vs E1), EBIT `27,91 %` (`310,40M BDT`), **umbrales de equilibrio (`umbrales_volumen_e1_e2_e3.csv`): `4,46 %` en ventas netas (más estricto) y `8,43 %` en margen total**.
  - *Referencia histórica pooled (`19.440` obs sin efectos fijos, `ejecucion_matricial_y_statsmodels.py` / `coeficientes_mco.csv`):* $\beta_{\ln P} = -0{,}0792$, $R^2 = 0{,}369$, E2 `2,02 %` desc. / `53,10 %` VN / umbral `9,40 %`.

---

## 4. Optimización LP — Escenario E3 (`Docs/04_Optimizacion/resultados/` & `optimizacion_lp_e3.py`)

- **Modelo:** Programación Lineal de **21 variables** ($d_1\dots d_{20}$ y cupones $K$) resuelta con `scipy.optimize.linprog(..., method="highs")` y restricción directa del piso oficial ($Z \ge 0{,}5175 \cdot \text{Ventas Netas}$, cumplida con `11,17M BDT` de holgura), con volumen base de $4.995.377$ uds, precios de lista y carta constantes.
- **Umbrales de equilibrio de E3 (`umbrales_volumen_e1_e2_e3.csv`):** **4,29 %** en ventas netas (criterio más estricto) y **8,12 %** en margen total, a validar mediante piloto con grupo de control.
- **KPIs alcanzados en E3 vs. Metas $S_1$:**
  - Descuento total s/ subtotal: **2.77 %** (Meta: $\le 5.00\%$)
  - Margen bruto post-cupón s/ subtotal: **51.96 %** (referencia; la meta oficial es s/ ventas netas)
  - Margen bruto post-cupón s/ ventas netas: **52.76 %** (Meta: $\ge 51.75\%$)
  - EBIT s/ ventas netas: **26.76 %** (indicador reportado, no meta)

### 4.1 Estado de Resultados Comparativo ($S_0$ vs. $E_3$)

| Concepto | $S_0$ Real Auditado (BDT) | $E_3$ LP Óptimo (BDT) | Variación (BDT) |
|---|---:|---:|---:|
| Ventas brutas a precio de lista | 1,141,384,850.00 | 1,141,384,850.00 | +0.00 |
| (-) Descuentos de linea | -52,376,310.00 | -14,150,517.80 | +38,225,792.20 |
| Subtotal neto | 1,089,008,540.00 | 1,127,234,332.20 | +38,225,792.20 |
| (-) Cupones a nivel orden | -26,467,393.50 | -17,120,772.75 | +9,346,620.75 |
| Ventas netas (post-cupon) | 1,062,541,146.50 | 1,110,113,559.45 | +47,572,412.95 |
| (-) COGS real auditado | -524,455,543.10 | -524,455,543.10 | +0.00 |
| Margen bruto pre-cupon | 564,552,996.90 | 602,778,789.10 | +38,225,792.20 |
| Margen bruto post-cupon | 538,085,603.40 | 585,658,016.35 | +47,572,412.95 |
| (-) OPEX (26% ventas netas) | -276,260,698.09 | -288,629,525.46 | -12,368,827.37 |
| EBIT (ganancia operativa neta) | 261,824,905.31 | 297,028,490.89 | +35,203,585.58 |

### 4.2 Política Óptima de Descuentos por Producto ($E_3$)

| ID | Producto | Regla $S_1$ | Estacional | $P_i$ | $C_i$ | Unidades $Q_i^0$ | Desc. $S_0$ | **Desc. $E_3$** | Margen $S_0$ (BDT) | **Margen $E_3$ (BDT)** |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Pure Mango Splash | PROMOVER | Sí | 180 | 51.92 | 249,353 | 11.11% | **4.00%** | 26,950,072 | **30,141,791** |
| 2 | Watermelon Cooler | PROMOVER | Sí | 150 | 44.28 | 250,602 | 0.00% | **4.00%** | 26,493,643 | **24,990,031** |
| 3 | Orange Citrus Detox | PROMOVER | No | 200 | 79.56 | 249,013 | 10.00% | **4.00%** | 25,010,866 | **27,999,022** |
| 4 | Green Apple Delight | LIMITAR_PROMO | No | 220 | 108.62 | 249,623 | 0.00% | **0.00%** | 27,803,010 | **27,803,010** |
| 5 | Avocado Banana Energy | LIMITAR_PROMO | No | 280 | 141.80 | 249,740 | 10.71% | **0.00%** | 27,021,868 | **34,514,068** |
| 6 | Berry Blast Smoothie | LIMITAR_PROMO | No | 300 | 149.32 | 249,858 | 10.00% | **0.00%** | 30,152,863 | **37,648,603** |
| 7 | Tropical Mango Smoothie | LIMITAR_PROMO | Sí | 250 | 101.88 | 250,621 | 0.00% | **2.00%** | 37,121,983 | **35,868,878** |
| 8 | Green Detox Smoothie | LIMITAR_PROMO | No | 260 | 142.04 | 249,841 | 0.00% | **0.00%** | 29,471,244 | **29,471,244** |
| 9 | Classic Chocolate Shake | EXCLUIR_PROMO | No | 220 | 123.50 | 249,667 | 0.00% | **0.00%** | 24,092,866 | **24,092,866** |
| 10 | Vanilla Bean Milkshake | LIMITAR_PROMO | No | 200 | 99.50 | 248,416 | 10.00% | **0.00%** | 19,997,488 | **24,965,808** |
| 11 | Strawberry Cream Shake | EXCLUIR_PROMO | No | 240 | 145.84 | 248,870 | 0.00% | **0.00%** | 23,433,599 | **23,433,599** |
| 12 | Oreo Crunch Shake | LIMITAR_PROMO | No | 250 | 124.00 | 249,393 | 8.00% | **0.00%** | 26,435,658 | **31,423,518** |
| 13 | Virgin Mojito | PROMOVER | No | 160 | 53.80 | 250,110 | 0.00% | **4.00%** | 26,561,682 | **24,960,978** |
| 14 | Blue Lagoon Mocktail | PROMOVER | No | 180 | 56.31 | 249,804 | 11.11% | **4.00%** | 25,902,177 | **29,099,668** |
| 15 | Sunrise Citrus Fizz | LIMITAR_PROMO | No | 190 | 85.07 | 249,903 | 0.00% | **0.00%** | 26,222,322 | **26,222,322** |
| 16 | Pina Colada Mocktail | PROMOVER | No | 220 | 71.54 | 250,788 | 0.00% | **4.00%** | 37,231,986 | **35,025,052** |
| 17 | Grilled Chicken Sandwich | LIMITAR_PROMO | No | 250 | 110.20 | 250,952 | 0.00% | **0.00%** | 35,083,090 | **35,083,090** |
| 18 | Club Sandwich Deluxe | EXCLUIR_PROMO | No | 300 | 178.11 | 249,542 | 6.67% | **0.00%** | 25,425,834 | **30,416,674** |
| 19 | Exotic Fruit Bowl | PROMOVER | Sí | 200 | 70.72 | 250,016 | 0.00% | **4.00%** | 32,322,068 | **30,321,940** |
| 20 | Caesar Salad with Chicken | LIMITAR_PROMO | No | 320 | 162.35 | 249,265 | 9.38% | **0.00%** | 31,818,677 | **39,296,627** |

### 4.3 Análisis de Sensibilidad en `PROMOVER` (`sensibilidad_promover_e3.csv`)

Con volumen constante, la rebaja de los 7 productos `PROMOVER` puede subir desde **4,00 %** (óptimo de máximo margen) hasta **11,18 %** (techo seguro donde el margen toca exactamente el piso de `51,75 %` s/ VN), cumpliendo simultáneamente las tres metas $S_1$:

| Descuento `PROMOVER` | Descuento Total (% s/ subt.) | Margen Post-Cupón (% s/ VN) | Ventas Netas (BDT) | Margen Post-Cupón (BDT) | Cumple Metas $S_1$ |
|---:|---:|---:|---:|---:|:---:|
| **4.00 %** *(E3 óptimo)* | 2.77 % | 52.76 % | 1,110,113,559.45 | 585,658,016.35 | Sí |
| 6.00 % | 3.37 % | 52.48 % | 1,103,664,853.05 | 579,209,309.95 | Sí |
| 8.00 % | 3.96 % | 52.20 % | 1,097,216,146.65 | 572,760,603.55 | Sí |
| 10.00 % | 4.57 % | 51.92 % | 1,090,767,440.25 | 566,311,897.15 | Sí |
| **11.18 %** *(techo seguro)* | 4.93 % | **51.75 %** | 1,086,954,642.59 | 562,499,099.49 | Sí |
| 12.00 % | 5.18 % | 51.63 % | 1,084,318,733.85 | 559,863,190.75 | **No** |
