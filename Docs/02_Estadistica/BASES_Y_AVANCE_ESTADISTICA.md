# Estadística e Inferencia — Bases y Avance (Fase 3 / OE3)

**Estado:** Completada y recalibrada con COGS auditado Etapa 1 (100 %)  
**Objetivo vinculado:** **OE3** — Contrastar estadísticamente la homogeneidad de la demanda diaria y la correlación existente entre la tasa de descuento otorgada y el margen a precio de lista ($\alpha = 0,05$).  
**Archivos base en esta carpeta:**
- Script fuente en R Markdown: [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd)
- Reporte compilado interactivo HTML: [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html)
- Base financiera auditada Etapa 1: [`productos_oficiales_s0.csv`](../../resultados_modelizacion/productos_oficiales_s0.csv) y [`estado_resultados_s0.csv`](../../resultados_modelizacion/estado_resultados_s0.csv)

---

## 1. Fundamentos Teóricos (Bases)

1. **Pruebas de Homogeneidad de Demanda (Multi-grupo):**
   - **ANOVA de un factor ($F$):** Evalúa si las medias diarias de unidades vendidas (160 días completos) difieren significativamente entre los 20 productos del menú ($H_{0,2}: \mu_1 = \mu_2 = \dots = \mu_{20}$).
   - **Prueba no paramétrica de Kruskal-Wallis ($H$):** Validación robusta ante posibles desviaciones de normalidad en las distribuciones de venta por ítem.
   - **Coeficiente de Variación (CV):** Mide la dispersión relativa de la participación de cada producto en el mix total.
2. **Asociación Categórica e Independencia:**
   - **Coeficiente $V$ de Cramér:** Cuantifica el grado de asociación entre la composición del mix de productos y variables categóricas de segmentación (sucursal, canal `dine_in` / `delivery`, mes y uso de cupón).
3. **Correlación Descuento–Margen (COGS auditado Etapa 1):**
   - **Pearson ($r$), Spearman ($\rho$), Kendall ($\tau$) y Bootstrap (5.000 réplicas):** Evalúan si la política histórica de descuentos premia a los productos más rentables ($r > 0$) o carece de alineación ($r \le 0$ o no significativo), complementados con la prueba de Wilcoxon / Mann-Whitney entre productos con y sin descuento.
4. **Auditoría Estadística de Reglas Promocionales:**
   - Evaluación de tasas de incumplimiento en redención de cupones (vigencia temporal, montos mínimos de compra y cupos máximos) y su impacto real en ticket y contribución por orden.

---

## 2. Estructura del Script Base Rmd (`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`)

El análisis inferencial está programado en R mediante `data.table`, `dplyr`, `ggplot2` y `knitr`, y conectado a la base auditada de Etapa 1 (`productos_oficiales_s0.csv`):

1. **Propósito de la fase:** Mapeo de preguntas de negocio de la Fase 1 contra pruebas empíricas.
2. **Carga de datos:** Lectura optimizada con `fread` de órdenes, líneas de ítems, productos, categorías, sucursales, cupones y costos auditados Etapa 1.
3. **Validación e integridad de datos:** Verificación cruzada al 100 % entre cabeceras y detalles (subtotales, descuentos de línea vs. cabecera y precios unitarios).
4. **Definición de métricas de margen (Etapa 1):** COGS unitario oficial (ingredientes + 12 % de merma en frescos + empaque mayorista 7/12 BDT), márgenes unitarios a lista, pre-cupón y post-cupón.
5. **Estadística descriptiva global y estacionalidad:** Series temporales diarias de 160 días completos, estacionalidad por día/hora y ticket promedio.
6. **Contraste de homogeneidad de demanda entre productos:**
   - ANOVA: $F = 0,703$ ($p = 0,819$, $\eta^2 = 0,00418$). No se rechaza $H_{0,2}$.
   - Kruskal-Wallis: $H = 11,45$ ($p = 0,908$; reportado como $\chi^2 = 10,75$ en Cap. I L177). Confirmación no paramétrica de que cada producto participa en ~5,00 % ($\text{CV} = 0,26\,\%$).
7. **Homogeneidad por factores externos (Sucursal, Canal, Mes y Cupón):**
   - Pruebas $\chi^2$ de independencia y $V$ de Cramér ($V \in [0,0025; 0,0077]$), demostrando que la mezcla demandada es homogénea en todo Dhaka.
8. **Relación Tasa de Descuento vs. Margen a Precio de Lista (Etapa 1):**
   - Pearson $r = +0,0045$ ($p = 0,9851$), Spearman $\rho = +0,0742$ ($p = 0,7558$), Kendall $\tau = +0,0444$ ($p = 0,8021$), IC 95 % bootstrap $[-0,4544; +0,4340]$.
   - Detección de distorsiones: productos fuera del Tramo 3 ($< 60\,\%$) absorben el 71,4 % del descuento de línea.
9. **Auditoría profunda de cupones:**
   - Detección de infracciones operativas masivas en `EID50` (94,4 % fuera de fecha de vigencia) y `VIP100` (18,7 % bajo el consumo mínimo), además de exceder los límites de uso en los 5 cupones con tope.
10. **Concentración de clientes y redenciones:**
    - Homogeneidad binomial ($\chi^2(4999) = 4.878, p = 0,887$): los 5.000 clientes usan cupón en ~39 % de sus órdenes sin segmentos diferenciados.
11. **Simulación de escenarios con volumen constante (Etapa 1):**
    - Alinear los descuentos de línea al Tramo 3 ($\ge 60\,\%$) reduce el costo de descuentos a `3,76 %`, eleva el margen post-cupón a `52,28 %` (`+36,50M BDT`) y fija un umbral de caída de volumen de equilibrio de `6,4 %`.
12. **Conclusiones y especificaciones para Fase 4 (MCO) y Fase 5 (LP).**

---

## 3. Resultados Consolidados (Base Auditada Etapa 1)

- **Universo auditado:** 1.000.000 de órdenes transaccionales, 2.498.660 líneas de detalle y 4.995.377 unidades físicas vendidas (`1.089.008.540 BDT` subtotal neto; `524.455.543 BDT` COGS real auditado; margen bruto `51,84 %` pre-cupón s/ subtotal neto y `50,64 %` post-cupón s/ ventas netas / `49,41 %` s/ subtotal neto).
- **Homogeneidad de la Demanda ($H_{0,2}$ no rechazada):**
  - ANOVA: $F = 0,703$ ($p = 0,819 > 0,05$, $\eta^2 = 0,00418$).
  - Kruskal-Wallis: $H = 11,45$ ($p = 0,908 > 0,05$).
  - Participación uniforme: ~5 % de la mezcla por cada uno de los 20 productos ($\text{CV} = 0,26\,\%$).
  - Independencia estructural: $V$ de Cramér entre $0,0025$ y $0,0077$ (la mezcla de productos no depende de sucursal, canal, mes ni cupón).
- **Desalineación Descuento–Margen (COGS auditado Etapa 1):**
  - Correlación de Pearson: $r = +0,0045$ ($p = 0,9851$); Spearman $\rho = +0,0742$ ($p = 0,7558$); IC 95 % bootstrap $[-0,4544 ; +0,4340]$. No existe alineación positiva con la rentabilidad.
  - Diferencia de márgenes a lista: los 9 productos con descuento promedian `54,47 %` frente a `56,22 %` de los 11 sin descuento (Wilcoxon $U = 44,0, p = 0,7040$).
  - *Distorsiones clave:* *Blue Lagoon Mocktail* (`68,72 %` de margen a lista; `64,81 %` efectivo) recibe `11,1 %` de descuento, mientras *Strawberry Cream Shake* (`39,23 %`, menor margen) no recibe descuento y *Club Sandwich Deluxe* (`40,63 %`) recibe `6,7 %` de descuento.
  - Los 6 productos con descuento fuera del Tramo 3 ($< 60\,\%$ de margen a lista) absorben **37.412.910 BDT** (`71,4 %` del descuento de línea); bajo un umbral $< 70\,\%$, 8 productos suman **47.389.250 BDT** (`90,5 %` del descuento de línea).
- **Validación KPI 3 sobre Optimización E3 (`politica_descuentos_e3.csv`):**
  - Al aplicar la solución óptima del modelo LP (`optimizacion_lp_e3.py`), la correlación descuento–margen pasa de $r = +0,0045$ ($p = 0,9851$) en $S_0$ a **$r = +0,8958$ ($p < 0,0001$)** y **Spearman $\rho = +0,8619$ ($p = 0,000001$)**, certificando el cumplimiento de **$r > 0$**.
- **Infracción y Efecto de Cupones:**
  - `38,65 %` de las órdenes (`386.527`) usan cupón, con un descuento promedio de `68,47 BDT`.
  - Contribución media por orden (COGS Etapa 1): **512,25 BDT** con cupón frente a **554,36 BDT** sin cupón (`−42,12 BDT` netos pese a un ticket `+52,84 BDT` mayor por efecto selección de monto mínimo).
  - `EID50`: `94,4 %` de sus usos ocurrieron fuera de vigencia; `VIP100`: `18,7 %` se aplicaron por debajo del monto mínimo.

---

## 4. Entregables y Archivos Vinculados

- [x] **Script R Markdown (alineado a Etapa 1):** [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd)
- [ ] **Reporte HTML Standalone (pendiente recompilar en RStudio tras actualización a Etapa 1):** [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html) *(conserva el knit pre-auditoría; requiere `rmarkdown` + `pandoc` para regenerar desde `.Rmd`)*
- [x] **Centralización Estadística (.md y .html):** [`CENTRALIZACION_ESTADISTICA_PROYECTO.md`](./CENTRALIZACION_ESTADISTICA_PROYECTO.md) y [`CENTRALIZACION_ESTADISTICA_PROYECTO.html`](./CENTRALIZACION_ESTADISTICA_PROYECTO.html)
- [x] **Documento Consolidado:** Integrado en el Capítulo III de [`../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md`](../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md) (y `.docx` / `.html`).
- [x] **Gráficas de soporte generadas:**
  - [`../img/figura3_unidades.png`](../img/figura3_unidades.png) — Distribución y uniformidad de unidades vendidas por producto.
  - [`../img/figura4_margen.png`](../img/figura4_margen.png) — Dispersión de margen bruto por ítem del menú.
  - [`../img/figura5_dispersion.png`](../img/figura5_dispersion.png) — Correlación entre tasa de descuento y margen a precio de lista.
