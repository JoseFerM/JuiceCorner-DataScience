# Estadística e Inferencia — Bases y Avance (Fase 3 / OE3)

**Estado:** Completada (100 %)  
**Objetivo vinculado:** **OE3** — Contrastar estadísticamente la homogeneidad de la demanda diaria y la correlación existente entre la tasa de descuento otorgada y el margen a precio de lista ($\alpha = 0,05$).  
**Archivos base en esta carpeta:**
- Script fuente en R Markdown: [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd)
- Reporte compilado interactivo HTML: [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html)

---

## 1. Fundamentos Teóricos (Bases)

1. **Pruebas de Homogeneidad de Demanda (Multi-grupo):**
   - **ANOVA de un factor ($F$):** Evalúa si las medias diarias/totales de unidades vendidas difieren significativamente entre los 20 productos del menú ($H_{0,2}: \mu_1 = \mu_2 = \dots = \mu_{20}$).
   - **Prueba no paramétrica de Kruskal-Wallis:** Validación robusta ante posibles desviaciones de normalidad en las distribuciones de venta por ítem.
   - **Coeficiente de Variación (CV):** Mide la dispersión relativa de la participación de cada producto en el mix total.
2. **Asociación Categórica e Independencia:**
   - **Coeficiente $V$ de Cramér:** Cuantifica el grado de asociación entre la composición del mix de productos y variables categóricas de segmentación (sucursal, canal `dine_in` / `delivery` y fecha).
3. **Correlación Descuento–Margen:**
   - **Coeficiente de Correlación de Pearson ($r$):** Evalúa si la política histórica de descuentos premia a los productos más rentables ($r > 0$) o está desalineada ($r \le 0$).
4. **Auditoría Estadística de Reglas Promocionales:**
   - Evaluación de tasas de incumplimiento en redención de cupones (vigencia temporal y montos mínimos de compra).

---

## 2. Estructura del Script Base Rmd (`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`)

El análisis inferencial está completamente programado en R mediante `data.table`, `dplyr`, `ggplot2` y `knitr`. Se desglosa en las siguientes secciones analíticas:

1. **Propósito de la fase:** Mapeo de preguntas de negocio de la Fase 1 contra pruebas empíricas.
2. **Carga de datos:** Lectura optimizada con `fread` de órdenes, líneas de ítems, productos, categorías, sucursales, cupones e insumos.
3. **Validación e integridad de datos:** Verificación cruzada entre cabeceras y detalles (sumas de subtotales, descuentos de línea vs cabecera, precios de lista unitarios).
4. **Definición de métricas de margen:** Cálculo de costos agregados por receta ($COGS$), márgenes unitarios pre-cupón y post-cupón.
5. **Estadística descriptiva global y estacionalidad:** Series temporales diarias de ventas, estacionalidad por día de la semana y ticket promedio.
6. **Contraste de homogeneidad de demanda entre productos:**
   - ANOVA: $F = 0,695$ ($p = 0,819$). No se rechaza $H_{0,2}$.
   - Kruskal-Wallis: $\chi^2 = 11,46$ ($p = 0,908$). Confirmación no paramétrica de que cada producto participa en ~5,00 % ($\text{CV} = 0,26\,\%$).
7. **Homogeneidad por factores externos (Sucursal y Canal):**
   - Prueba de independencia chi-cuadrado y $V$ de Cramér ($V \in [0,0025; 0,0077]$), demostrando que la mezcla demandada es homogénea en todo Dhaka.
8. **Relación Tasa de Descuento vs. Margen a Precio de Lista:**
   - Correlación de Pearson $r = -0,19$ ($p = 0,415$).
   - Detección de distorsiones: productos de alto margen con descuento injustificado y productos de bajo margen subsidiados.
9. **Auditoría profunda de cupones:**
   - Detección de infracciones operativas masivas en `EID50` (94,4 % fuera de fecha de vigencia) y `VIP100` (18,7 % bajo el consumo mínimo).
10. **Concentración de clientes y redenciones:**
    - Curva de concentración y distribución del beneficio promocional entre clientes recurrentes vs esporádicos.
11. **Simulación preliminar de escenarios:**
    - Impacto proyectado en margen bruto y neto al corregir los descuentos de línea y blindar los cupones.
12. **Conclusiones y especificaciones para Fase 4 (MCO) y Fase 5 (LP).**

---

## 3. Resultados Consolidados (Evidencia Empírica)

- **Universo auditado:** 1.000.000 de órdenes transaccionales, 2.498.660 líneas de detalle y 4.995.377 unidades físicas vendidas.
- **Homogeneidad de la Demanda ($H_{0,2}$ no rechazada):**
  - ANOVA: $F = 0,695$ ($p = 0,819 > 0,05$).
  - Kruskal-Wallis: $p = 0,908 > 0,05$.
  - Participación uniforme: ~5 % de la mezcla por cada uno de los 20 productos ($\text{CV} = 0,26\,\%$).
  - Independencia estructural: $V$ de Cramér entre $0,0025$ y $0,0077$ (la mezcla de productos no depende de sucursal, canal ni fecha).
- **Desalineación Descuento–Margen:**
  - Correlación de Pearson: $r = -0,19$ ($p = 0,415$), evidenciando una relación negativa y estadísticamente no alineada con la rentabilidad.
  - *Caso extremo:* *Blue Lagoon Mocktail* (94,2 % de margen) recibe 11,1 % de descuento, mientras *Strawberry Cream Shake* (14,4 % de margen) no recibe beneficio alguno.
  - 7 productos con margen $< 70\,\%$ absorben **42,4 millones de BDT** (81 % del descuento de línea y 54 % del costo promocional total).
- **Infracción en Cupones:**
  - 38,65 % de las órdenes usan cupón.
  - `EID50`: 94,4 % de sus usos ocurrieron fuera de vigencia.
  - `VIP100`: 18,7 % de sus usos se aplicaron por debajo del monto mínimo.

---

## 4. Entregables y Archivos Vinculados

- [x] **Script R Markdown:** [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd)
- [x] **Reporte HTML Standalone:** [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html)
- [x] **Documento Consolidado:** Integrado en el Capítulo III de [`../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md`](../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md) (y `.docx` / `.html`).
- [x] **Gráficas de soporte generadas:**
  - [`../img/figura3_unidades.png`](../img/figura3_unidades.png) — Distribución y uniformidad de unidades vendidas por producto.
  - [`../img/figura4_margen.png`](../img/figura4_margen.png) — Dispersión de margen bruto por ítem del menú.
  - [`../img/figura5_dispersion.png`](../img/figura5_dispersion.png) — Correlación entre tasa de descuento y margen a precio de lista.
