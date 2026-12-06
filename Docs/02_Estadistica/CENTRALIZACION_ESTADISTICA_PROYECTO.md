# Centralización Estadística del Proyecto — Métodos y Programas Estadísticos IV
**Proyecto:** Diseño de una Política de Descuentos Alineada con la Rentabilidad por Producto en *Juice Corner BD* (Dhaka, Bangladesh)  
**Materia:** Métodos y Programas Estadísticos IV (4.º Semestre LCD)  
**Horizonte analizado:** Semestre base $S_0$ (162 días calendario: 11/01/2026 al 21/06/2026; 160 días completos para series diarias) — 1.000.000 de órdenes, 2.498.660 líneas, 4.995.377 unidades, 20 productos, 3 sucursales y 5.000 clientes.  
**Última actualización:** 2 de diciembre de 2026 (unificada al COGS auditado Etapa 1, Rmd, Finanzas, Marketing y MCO).

---

## 1. Objetivo de Estadística dentro del Proyecto Integrador

Dentro de la arquitectura del proyecto, **Métodos y Programas Estadísticos IV** ocupa el **2.º lugar en impacto directo** (detrás de *Optimización Empresarial I* y antes de *Modelización Empresarial I*) porque cumple **dos roles indispensables**:

1. **Base probatoria del problema (Fase 3 / OE3 — Completado en R):**
   Contrastar formalmente ($\alpha = 0,05$) las hipótesis estadísticas secundarias sobre el semestre base $S_0$:
   - **$H_{0,2}$ (Homogeneidad de demanda):** $\mu_1 = \mu_2 = \dots = \mu_{20}$. Probar que la demanda es plana entre los 20 productos y homogénea por sucursal, canal (`dine_in` / `delivery`), mes y uso de cupón. Esto descarta el argumento comercial de dar descuentos para "impulsar productos de baja rotación".
   - **$H_{0,1}$ (Desalineación descuento–margen):** $\rho = 0$. Demostrar que la política actual de descuentos no está alineada positivamente con la rentabilidad por producto (COGS auditado Etapa 1: $r = +0,0045$, $p = 0,9851$; Base 1 previa en R: $r = -0,1929$, $p = 0,4151$) y auditar las infracciones de reglas en cupones.
2. **Validación estadística de cierre (Fase 5 / OE5–OE6 — Verificada sobre E3):**
   Verificar el **KPI 3 del proyecto** (*Alineación descuento–margen*, verificación en Fases 3 y 5): sobre la política óptima resuelta en [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py) ([`politica_descuentos_e3.csv`](../../resultados_modelizacion/politica_descuentos_e3.csv)), la correlación pasa de $r = +0,0045$ ($p = 0,9851$) en $S_0$ a **$r = +0,8958$ ($p < 0,0001$)** y **Spearman $\rho = +0,8619$ ($p = 0,000001$)**, cumpliendo **$r > 0$**.

---

## 2. Inventario Real de lo Ya Avanzado (Base Auditada Etapa 1)

Con la actualización de [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd) sobre la base oficial de Etapa 1 (`productos_oficiales_s0.csv`), **toda la Fase 3 cuenta con respaldo reproducible** (`data.table`, `dplyr`, `tidyr`, `ggplot2`, `scales`, `knitr`) y cifras unificadas:

### 2.1 Auditoría contable y línea base verificada (COGS auditado Etapa 1)
- **Identidades contables:** 9 controles verificados al **100,00 %** (0 líneas huérfanas, 0 nulos fuera de `coupon_id`, cuadre exacto de precios de lista, subtotales y totales).
- **Totales del semestre base ($S_0$):**
  - Ventas a precio de lista: **1.141.384.850 BDT**
  - Ventas netas tras descuento de línea: **1.089.008.540 BDT**
  - Descuento de línea: **52.376.310 BDT** (fijo en 9 de 20 productos, tasas de 6,7 % a 11,1 %; no coincide con `product_promotions` en 9 productos)
  - Descuento por cupones: **26.467.394 BDT** (**38,65 %** de órdenes con cupón)
  - COGS real auditado (Etapa 1): **524.455.543 BDT** (ingredientes + 12 % de merma en frescos + empaque 7/12 BDT)
  - Costo total de descuentos: **7,24 %** sobre subtotal neto (**6,91 %** sobre ventas a lista)
  - Margen bruto global: **51,84 %** pre-cupón s/ subtotal neto | **50,64 %** post-cupón s/ ventas netas (`49,41 %` s/ subtotal neto)

### 2.2 Resumen completo de pruebas estadísticas ejecutadas en R

| Bloque | Pregunta / Contraste | Prueba aplicada en R | Estadístico / Estimación | Valor $p$ | Tamaño de efecto / Métrica práctica | Decisión ($\alpha = 0,05$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Demanda** | ¿Unidades totales uniformes entre los 20 productos? | $\chi^2$ bondad de ajuste | $\chi^2(19) = 31,75$ | $0,0333$ | $\text{CV} = 0,259\,\%$; rango máx-mín = $1,02\,\%$ | Diferencia mínima sin relevancia práctica |
| **Demanda** | ¿Los 20 productos venden lo mismo por día? (160 días) | ANOVA 1 factor + Kruskal-Wallis + Tukey HSD | $F = 0,7031$; $H = 11,4492$ | $0,8193$; $0,9078$ | $\eta^2 = 0,00418$; Tukey: 0/190 pares sig. | No se rechaza $H_{0,2}$: demanda plana |
| **Supuestos** | Normalidad de residuos y homocedasticidad ANOVA | Shapiro-Wilk + Fligner-Killeen | $W = 0,9992$; $\text{FK} = 15,6565$ | $0,1678$; $0,6801$ | Supuestos del ANOVA satisfechos | Válido usar ANOVA paramétrico |
| **Mezcla** | ¿Cambia la mezcla por sucursal? | $\chi^2$ independencia + $V$ de Cramér | $\chi^2(38) = 61,771$ | $0,0087$ | $V = 0,0025$ ($< 0,10$) | Asociación despreciable |
| **Mezcla** | ¿Cambia la mezcla por tipo de orden (`delivery`/`dine_in`)? | $\chi^2$ independencia + $V$ de Cramér | $\chi^2(19) = 36,336$ | $0,0096$ | $V = 0,0027$ ($< 0,10$) | Asociación despreciable |
| **Mezcla** | ¿Cambia la mezcla por mes o por uso de cupón? | $\chi^2$ independencia + $V$ de Cramér | $\chi^2 = 235,898$ (mes); $296,738$ (cupón) | $< 0,0001$ | $V = 0,0031$ (mes); $V = 0,0077$ (cupón) | Asociación despreciable ($V < 0,01$) |
| **Ticket** | ¿El ticket difiere por sucursal o canal? | ANOVA, Kruskal-Wallis, Welch, Wilcoxon | Media global $\approx 1.089$ BDT | $0,2668$; $0,2348$; $0,0688$; $0,0670$ | $\chi^2$ canal $\times$ sucursal $p = 0,8581$ | Población homogénea entre sedes/canales |
| **Serie diaria** | ¿Hay tendencia, estacionalidad o autocorrelación? | Regresión lineal, Kendall $\tau$, KW semanal, $\chi^2$ hora/día, Ljung-Box (lag 14) + STL | Pendiente $= -0,1291$/día; $\tau = -0,0375$ | $0,3066$; $0,4825$; $0,6410$; $0,5549$; $0,7850$; $0,2747$ | Desv. est. obs. $\approx 74$ vs Poisson $\approx 79$ | Serie estacionaria; sustenta demanda plana y volumen base constante |
| **Desalineación** | ¿La tasa de descuento sigue al margen a lista? ($n=20$, Etapa 1) | Pearson $r$, Spearman $\rho$, Kendall $\tau$ + Bootstrap 5.000 | $r = +0,0045$; $\rho = +0,0742$; $\tau = +0,0444$ | $0,9851$; $0,7558$; $0,8021$ | IC 95 % boot $r$: $[-0,4544 ; +0,4340]$ | No se rechaza $H_{0,1}$: sin alineación |
| **Desalineación** | ¿Difiere el margen a lista con vs. sin descuento? | Wilcoxon (9 con desc. vs. 11 sin desc.) | Medias: $54,47\,\%$ vs. $56,22\,\%$ | $0,7040$ | Desc. en margen $<60\,\%$: 37,41M BDT (`<70%`: 47,39M) | Sin respaldo estadístico de rentabilidad |
| **Cupones** | ¿El uso/elección de cupón depende de sede o canal? | $\chi^2$ de independencia | 4 pruebas cruzadas | $0,8087$; $0,5678$; $0,1190$; $0,9198$ | ~43 % incumple reglas (`EID50` 94,4 %; `VIP100` 18,7 %) | Uso aleatorio e independiente |
| **Cupones** | ¿Las órdenes con cupón gastan o aportan más? | $t$ de Welch + Wilcoxon + $d$ de Cohen | $+52,84$ BDT ticket; $-42,12$ BDT contribución neta (`512,25` vs `554,36`) | $< 0,0001$ | $d$ de Cohen $\approx 0,09$ (efecto muy pequeño) | Efecto selección por mínimo; erosiona margen |
| **Clientes** | ¿Existen segmentos que concentren cupones? ($n=5.000$) | Homogeneidad binomial $\chi^2$ + ANOVA de ticket | $\chi^2(4999) = 4.878$; $F = 0,995$ | $0,887$; $0,589$ | $\eta^2 = 0,0050$; $\sigma_{\text{obs}} = \sigma_{\text{azar}} = 0,034$ | No hay segmentos conductuales |
| **Modelos aux.** | Predictores del uso de cupón y de la contribución | GLM binomial (`logit`) + LM de contribución | OR subtotal $= 1,0829$; coef. unidad $= +112,69$ BDT; coef. cupón $= -68,00$ BDT | $< 0,0001$ (tamaño/cupón) | LM $R^2 = 0,961$; sede/canal NS en uso de cupón | Confirma erosión directa de cupón |

---

## 3. Hallazgo Crítico tras Revisar Todo el Avance: Las 3 Bases de Costos y Consistencia Documental

Al cruzar el R Markdown de Estadística con los archivos de [`Docs/05_Finanzas_y_Marketing/`](../05_Finanzas_y_Marketing/) y [`resultados_modelizacion/`](../../resultados_modelizacion/), documentamos la evolución entre las **tres tablas de costos/márgenes unitarios** del proyecto:

| Base de Costos en el Proyecto | Fuente en el Repositorio | Margen producto extremo (ej. *Strawberry Cream* / *Blue Lagoon*) | Pearson $r$ (Desc. vs Margen) | Valor $p$ ($r$) | Spearman $\rho$ (Desc. vs Margen) | Valor $p$ ($\rho$) | Media margen (Con desc. vs Sin desc.) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Base 1: Dataset Kaggle original** | `dataset/ingredients.csv` + `product_ingredients.csv` (referencia histórica pre-auditoría; el `.Rmd` e *Informe Consolidado* ya usan Etapa 1) | 14,4 % / 94,2 % | **$-0,1929$** | $0,4151$ | **$-0,2104$** | $0,3732$ | 60,01 % vs 69,12 % |
| **Base 2: Finanzas Excel (histórica, pre-auditoría)** | [`JUICE_FIN_NOV2026.xlsx`](../05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) (versión histórica pre-auditoría) | 60,71 % / 66,67 % *(mín. Club Sandwich 52,38 %)* | **$-0,1643$** | $0,4887$ | **$-0,0774$** | $0,7455$ | 61,81 % vs 64,66 % |
| **Base 3: Auditoría Dhaka Etapa 1 (vigente)** | [`productos_oficiales_s0.csv`](../../resultados_modelizacion/productos_oficiales_s0.csv) / [`costos_productos_bangladesh_real.csv`](../../resultados_modelizacion/costos_productos_bangladesh_real.csv) ([`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](../05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md)) | 39,23 % / 68,72 % | **$+0,0045$** | $0,9851$ | **$+0,0742$** | $0,7558$ | 54,47 % vs 56,22 % |

> **Conclusión estadística clave:** En **las tres bases de costos** la conclusión estadística es idéntica: **no existe alineación significativa entre descuento y margen ($p > 0,37$ en todas)**. Sin embargo, **los valores puntuales cambian** ($r$ pasa de $-0,1929$ a $+0,0045$). Con la tabla oficial de Etapa 1 ya cerrada (`productos_oficiales_s0.csv`), [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd) ya fue actualizado para leer esa base auditada (falta recompilar `Fase3_Analisis_Estadistico_JuiceCorner.html` en RStudio con `rmarkdown` + `pandoc`).

### 3.1 Brechas menores de sincronización entre archivos (a corregir antes de la entrega final)
1. **Sincronizar cifras entre `.Rmd` y textos oficiales:**
   - En [`Informe_Consolidado_Fases_1_a_4.md`](../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md#L394) se anuncia reportar $\eta^2$, pero la Tabla 15 omitió incluir $\eta^2 = 0,00418$ (que sí está en el `.Rmd`).
   - El estadístico de Kruskal-Wallis ya está unificado en `H = 11,45` ($p = 0,908$) en el `.Rmd`, Tabla 15 y [`BASES_Y_AVANCE_ESTADISTICA.md`](./BASES_Y_AVANCE_ESTADISTICA.md#L38); resta corregir `\chi^2 = 10,75` en [`Capitulo_I_Marco_Introductorio_Limpio.md`](../00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md#L177).
2. **Alinear la meta de margen y el alcance de mezcla (actualizado a Etapa 1):**
   - El Objetivo General vigente fija **margen bruto post-cupón $\ge 51,75\,\%$ de ventas netas**, con precios y carta constantes y una caída de volumen inferior al umbral de equilibrio; el **EBIT se reporta** (26,76 % en E3), no se fija como meta independiente. La referencia de **$\ge 50,50\,\%$ s/ subtotal** queda como cota de formulación, y las referencias anteriores de **$\ge 62,0\,\%$** (margen de contribución pre-cupón) y **$\ge 64\,\%$** como antecedentes metodológicos. El `.Rmd`, los documentos de Finanzas/Modelización y la presentación PPTX se alinean con esta meta.
3. **Formato de exportaciones (resuelto):**
   - La exportación antigua `costos_margenes_productos_base.csv` fue retirada; las tablas oficiales de Etapa 1 (`productos_oficiales_s0.csv`, `costos_productos_bangladesh_real.csv`) están limpias y sin filas de resumen al pie.
4. **Referencias bibliográficas APA 7 (completado en Informe Final):**
   - Las citas verificadas (incluidos DOIs de Pearson, Spearman, ANOVA, Kruskal-Wallis, Chi-cuadrado / $V$ de Cramér, Cohen, Welch y Ljung-Box) quedaron incorporadas en [`Informe_Final_Juice_Corner_BD.md`](../00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.md).

---

## 4. Qué Falta en Estadística (Hoja de Ruta de Cierre)

| Prioridad | Qué necesitamos hacer | Dependencia | Estado |
| :---: | :--- | :--- | :--- |
| **1** | Validar la batería de Fase 3 (Tabla 15 + enfoque $N = 1.000.000$ con tamaños de efecto + manejo de $n = 20$ productos). | Revisión final de cátedra | Pendiente |
| **2** | Unificar Kruskal-Wallis en `Capitulo_I_Marco_Introductorio_Limpio.md` L177 ($H = 11,45$). | Ninguna (edición interna) | **Completado** ($F = 0,703; H = 11,45$) |
| **3** | Conectar el `.Rmd` a la tabla oficial congelada de Etapa 1 (`productos_oficiales_s0.csv`). | Tabla oficial Etapa 1 | **Completado en `.Rmd`** (recompilar `.html` en RStudio con `rmarkdown`) |
| **4** | Completar las **6 citas APA 7** de métodos estadísticos en `Especificaciones_Informe.md` y en el *Informe Final*. | Bibliografía estadística verificada | **Completado** (integradas en `Informe_Final_Juice_Corner_BD.md`, con DOIs) |
| **5** | **Validación estadística de Fase 5 (post-optimización E3):** contrastar el escenario optimizado E3 (`optimizacion_lp_e3.py`) contra E1 ($r > 0$). | Resolución LP (Escenario E3) | **Completado** (`politica_descuentos_e3.csv`: $r = +0,8958$, $p < 0,0001$) |
