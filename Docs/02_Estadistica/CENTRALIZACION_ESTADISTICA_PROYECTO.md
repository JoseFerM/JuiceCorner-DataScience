# Centralización Estadística del Proyecto — Métodos y Programas Estadísticos IV
**Proyecto:** Diseño de una Política de Descuentos Alineada con la Rentabilidad por Producto en *Juice Corner BD* (Dhaka, Bangladesh)  
**Materia:** Métodos y Programas Estadísticos IV (4.º Semestre LCD)  
**Horizonte analizado:** Semestre base $S_0$ (162 días calendario: 11/01/2026 al 21/06/2026; 160 días completos para series diarias) — 1.000.000 de órdenes, 2.498.660 líneas, 4.995.377 unidades, 20 productos, 3 sucursales y 5.000 clientes.  
**Última actualización:** 30 de noviembre de 2026 (tras revisión integral de Rmd, Finanzas, Auditoría de Insumos Etapa 1, Marketing y MCO).

---

## 1. Objetivo de Estadística dentro del Proyecto Integrador

Dentro de la arquitectura del proyecto, **Métodos y Programas Estadísticos IV** ocupa el **2.º lugar en impacto directo** (detrás de *Optimización Empresarial I* y antes de *Modelización Empresarial I*) porque cumple **dos roles indispensables**:

1. **Base probatoria del problema (Fase 3 / OE3 — Completado en R):**
   Contrastar formalmente ($\alpha = 0,05$) las hipótesis estadísticas secundarias sobre el semestre base $S_0$:
   - **$H_{0,2}$ (Homogeneidad de demanda):** $\mu_1 = \mu_2 = \dots = \mu_{20}$. Probar que la demanda es plana entre los 20 productos y homogénea por sucursal, canal (`dine_in` / `delivery`), mes y uso de cupón. Esto descarta el argumento comercial de dar descuentos para "impulsar productos de baja rotación".
   - **$H_{0,1}$ (Desalineación descuento–margen):** $\rho = 0$. Demostrar que la política actual de descuentos no está alineada positivamente con la rentabilidad por producto ($r = -0,1929$; $p = 0,4151$) y auditar las infracciones de reglas en cupones.
2. **Validación estadística de cierre (Fase 5 / OE5–OE6 — Pendiente tras Optimización):**
   Verificar el **KPI 3 del proyecto** (*Alineación descuento–margen*, verificación en Fases 3 y 5): demostrar que la política optimizada por Programación Lineal (**Escenario E3** en `PuLP`) logra revertir la correlación de negativa ($r = -0,19$) a **positiva ($r > 0$)**, además de validar estadísticamente la mejora de margen/descuentos frente a la línea base (**E1**).

---

## 2. Inventario Real de lo Ya Avanzado (Revisión de Archivos Subidos)

Con la incorporación de [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](./Fase3_Analisis_Estadistico_JuiceCorner.Rmd) (910 líneas) y su reporte compilado [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html), **toda la Fase 3 ya cuenta con respaldo reproducible en R** (`data.table`, `dplyr`, `tidyr`, `ggplot2`, `scales`, `knitr`).

### 2.1 Auditoría contable y línea base verificada en R (`validacion` y `kpis`)
- **Identidades contables:** 9 controles verificados al **100,00 %** (0 líneas huérfanas, 0 nulos fuera de `coupon_id`, cuadre exacto de precios de lista, subtotales y totales).
- **Totales del semestre base ($S_0$):**
  - Ventas a precio de lista: **1.141.384.850 BDT**
  - Ventas netas tras descuento de línea: **1.089.008.540 BDT**
  - Descuento de línea: **52.376.310 BDT** (fijo en 9 de 20 productos, tasas de 6,7 % a 11,1 %; no coincide con `product_promotions` en 9 productos)
  - Descuento por cupones: **26.467.394 BDT** (**38,65 %** de órdenes con cupón)
  - Costo de ingredientes (dataset original): **423.972.706 BDT**
  - Costo total de descuentos: **7,24 %** sobre subtotal neto (**6,91 %** sobre ventas a lista)
  - Margen de contribución global: **61,07 %** antes de cupón | **60,10 %** después de cupón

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
| **Serie diaria** | ¿Hay tendencia, estacionalidad o autocorrelación? | Regresión lineal, Kendall $\tau$, KW semanal, $\chi^2$ hora/día, Ljung-Box (lag 14) + STL | Pendiente $= -0,1291$/día; $\tau = -0,0375$ | $0,3066$; $0,4825$; $0,6410$; $0,5549$; $0,7850$; $0,2747$ | Desv. est. obs. $\approx 74$ vs Poisson $\approx 79$ | Serie estacionaria; sustenta volumen constante |
| **Desalineación** | ¿La tasa de descuento sigue al margen a lista? ($n=20$) | Pearson $r$, Spearman $\rho$, Kendall $\tau$ + Bootstrap 5.000 | $r = -0,1929$; $\rho = -0,2104$; $\tau = -0,1652$ | $0,4151$; $0,3732$; $0,3518$ | IC 95 % boot $r$: $[-0,711 ; 0,238]$ | No se rechaza $H_{0,1}$: sin alineación |
| **Desalineación** | ¿Difiere el margen a lista con vs. sin descuento? | Wilcoxon (9 con desc. vs. 11 sin desc.) | Medias: $60,0\,\%$ vs. $69,1\,\%$ | $0,160$ | Desc. en margen $<70\,\%$: 42,39M BDT | Sin respaldo estadístico de rentabilidad |
| **Cupones** | ¿El uso/elección de cupón depende de sede o canal? | $\chi^2$ de independencia | 4 pruebas cruzadas | $0,8087$; $0,5678$; $0,1190$; $0,9198$ | ~43 % incumple reglas (`EID50` 94,4 %; `VIP100` 18,7 %) | Uso aleatorio e independiente |
| **Cupones** | ¿Las órdenes con cupón gastan o aportan más? | $t$ de Welch + Wilcoxon + $d$ de Cohen | $+52$ BDT en ticket; $-68,39$ BDT en contribución | $< 0,0001$ | $d$ de Cohen $\approx 0,09$ (efecto muy pequeño) | Efecto selección por mínimo; destruye margen |
| **Clientes** | ¿Existen segmentos que concentren cupones? ($n=5.000$) | Homogeneidad binomial $\chi^2$ + ANOVA de ticket | $\chi^2(4999) = 4.878$; $F = 0,995$ | $0,887$; $0,589$ | $\eta^2 = 0,0050$; $\sigma_{\text{obs}} = \sigma_{\text{azar}} = 0,034$ | No hay segmentos conductuales |
| **Modelos aux.** | Predictores del uso de cupón y de la contribución | GLM binomial (`logit`) + LM de contribución | OR subtotal $= 1,0829$; coef. cupón $= -68,39$ BDT | $< 0,0001$ (tamaño/cupón) | LM $R^2 \approx 0,85$; sede/canal NS en uso de cupón | Confirma erosión directa de cupón |

---

## 3. Hallazgo Crítico tras Revisar Todo el Avance: Las 3 Bases de Costos y Consistencia Documental

Al cruzar el R Markdown de Estadística con los archivos recién subidos en [`Docs/05_Finanzas_y_Marketing/`](../05_Finanzas_y_Marketing/) y [`resultados_modelizacion/`](../../resultados_modelizacion/), detectamos que hoy conviven **tres tablas distintas de costos/márgenes unitarios**:

| Base de Costos en el Proyecto | Fuente en el Repositorio | Margen producto extremo (ej. *Strawberry Cream* / *Blue Lagoon*) | Pearson $r$ (Desc. vs Margen) | Valor $p$ ($r$) | Spearman $\rho$ (Desc. vs Margen) | Valor $p$ ($\rho$) | Media margen (Con desc. vs Sin desc.) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Base 1: Dataset Kaggle original** | `dataset/ingredients.csv` + `product_ingredients.csv` (usada en `.Rmd` e *Informe Consolidado*) | 14,4 % / 94,2 % | **$-0,1929$** | $0,4151$ | **$-0,2104$** | $0,3732$ | 60,01 % vs 69,12 % |
| **Base 2: Finanzas Excel (histórica, pre-auditoría)** | [`JUICE_FIN_NOV2026.xlsx`](../05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) (exportación antigua retirada) | 60,71 % / 66,67 % *(mín. Club Sandwich 52,38 %)* | **$-0,1643$** | $0,4887$ | **$-0,0774$** | $0,7455$ | 61,81 % vs 64,66 % |
| **Base 3: Auditoría Dhaka Etapa 1** | [`costos_productos_bangladesh_real.csv`](../../resultados_modelizacion/costos_productos_bangladesh_real.csv) ([`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](../05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md)) | 39,23 % / 68,72 % | **$+0,0045$** | $0,9848$ | **$+0,0742$** | $0,7558$ | 54,47 % vs 56,22 % |

> **Conclusión estadística clave:** En **las tres bases de costos** la conclusión estadística es idéntica: **no existe alineación significativa entre descuento y margen ($p > 0,37$ en todas)**. Sin embargo, **los valores puntuales cambian** ($r$ pasa de $-0,19$ a $0,005$). La tabla oficial de Etapa 1 ya está congelada (`productos_oficiales_s0.csv`, `costos_productos_bangladesh_real.csv`); Estadística **debe re-ejecutar el bloque de márgenes del `.Rmd` con esa base** para alinear el informe consolidado.

### 3.1 Brechas menores de sincronización entre archivos (a corregir antes de la entrega final)
1. **Sincronizar cifras entre `.Rmd` y textos oficiales:**
   - En [`Informe_Consolidado_Fases_1_a_4.md`](../00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md#L394) se anuncia reportar $\eta^2$, pero la Tabla 15 omitió incluir $\eta^2 = 0,00418$ (que sí está en el `.Rmd`).
   - El estadístico de Kruskal-Wallis aparece como `H = 11,4492` (`11,45`) en el `.Rmd` y Tabla 15, `11,46` en [`BASES_Y_AVANCE_ESTADISTICA.md`](./BASES_Y_AVANCE_ESTADISTICA.md#L37), y `\chi^2 = 10,75` en [`Capitulo_I_Marco_Introductorio_Limpio.md`](../00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md#L177). Unificar todo a `H = 11,45` ($p = 0,908$).
2. **Alinear la meta de margen y el alcance de mezcla (actualizado a Etapa 1):**
   - El Objetivo General vigente fija **margen bruto post-cupón $\ge 50,50\,\%$ del subtotal neto y EBIT $\ge 25,00\,\%$ de ventas netas**, con mezcla/carta y volumen constantes. La referencia anterior de **$\ge 62,0\,\%$** (margen de contribución pre-cupón) y la cota exploratoria de **$\ge 64\,\%$** quedan como antecedentes metodológicos; el `.Rmd` y el PPTX deben citar la meta nueva.
3. **Formato de exportaciones (resuelto):**
   - La exportación antigua `costos_margenes_productos_base.csv` fue retirada; las tablas oficiales de Etapa 1 (`productos_oficiales_s0.csv`, `costos_productos_bangladesh_real.csv`) están limpias y sin filas de resumen al pie.
4. **Completar referencias bibliográficas APA 7 en [`Especificaciones_Informe.md`](../meth/Especificaciones_Informe.md#L46-L53):**
   - Siguen pendientes las citas verificadas para: **Correlación de Pearson**, **Correlación de Spearman**, **ANOVA**, **Kruskal-Wallis**, **Chi-cuadrado y $V$ de Cramér** y **Tamaño del efecto ($d$ de Cohen)**.

---

## 4. Qué Falta en Estadística (Hoja de Ruta de Cierre)

| Prioridad | Qué necesitamos hacer | Dependencia | Estado |
| :---: | :--- | :--- | :--- |
| **1** | Validar con el Ing. de Estadística la batería de Fase 3 (Tabla 15 + enfoque $N=1.000.000$ con tamaños de efecto + manejo de $n=20$ productos). | Sesión de asesoría con el Ing. | Pendiente |
| **2** | Unificar cifras entre `.Rmd`, `BASES_Y_AVANCE_ESTADISTICA.md`, `Capitulo_I` e `Informe_Consolidado` ($\eta^2 = 0,00418$, $H = 11,45$, IC bootstrap $[-0,711; 0,238]$). | Ninguna (edición interna) | Pendiente |
| **3** | Añadir bloque parametrizado en `.Rmd` para calcular márgenes y correlación tanto sobre la base original como sobre la tabla auditada definitiva de Finanzas (Paso 2/3 Etapa 1). | Cierre de costos reales por Finanzas | En espera |
| **4** | Completar las **6 citas APA 7** de métodos estadísticos en `Especificaciones_Informe.md` y en el Informe Consolidado. | Bibliografía sugerida por el Ing. / Bernal / libros de estadística | Pendiente |
| **5** | **Validación estadística de Fase 5 (post-optimización E3):** Contrastar el escenario optimizado E3 (`PuLP`) contra E1 (correlación $r > 0$, prueba de comparación de márgenes por producto/orden e intervalos de confianza). | Resolución LP (Escenario E3) en Optimización | Pendiente |

---

## 5. Guía Práctica y Guion para Pedir Ayuda al Ing.

### 5.1 Qué llevarle al Ing. en la tutoría
1. El reporte ya compilado [`Fase3_Analisis_Estadistico_JuiceCorner.html`](./Fase3_Analisis_Estadistico_JuiceCorner.html) (demuestra dominio técnico y reproducibilidad en R).
2. Este resumen centralizado (para ir directo a las decisiones donde necesitan su criterio).

### 5.2 Las 4 preguntas exactas para hacerle al Ing.

> **Pregunta 1 — Validación de pruebas con $N = 1.000.000$ y tamaños de efecto:**  
> *"Ing., ya ejecutamos nuestra Fase 3 en R Markdown (`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`) sobre 1.000.000 de órdenes. Como con un millón de filas casi todo da $p < 0,05$, evaluamos la demanda por producto sobre medias diarias de 160 días completos (ANOVA $F = 0,7031, p = 0,8193, \eta^2 = 0,00418$; Kruskal-Wallis $H = 11,45, p = 0,9078$) y acompañamos $\chi^2$ y Welch con $V$ de Cramér ($< 0,01$) y $d$ de Cohen ($0,09$). ¿Aprueba esta estrategia metodológica o nos pide incorporar alguna otra prueba del contenido de su materia?"*

> **Pregunta 2 — Baja potencia en la correlación ($n = 20$ productos) y actualización de costos:**  
> *"Para medir si los descuentos siguen al margen solo tenemos 20 productos ($r = -0,193, p = 0,415$; $\rho = -0,210, p = 0,373$), por eso agregamos un intervalo de confianza bootstrap de 5.000 réplicas ($[-0,711 ; 0,238]$) y Wilcoxon entre productos con y sin descuento ($p = 0,160$). Además, Finanzas está auditando costos reales en Dhaka (donde $r$ cambia a $0,005, p = 0,985$, manteniendo la misma conclusión de no alineación). ¿Qué sugiere para presentar de forma más sólida este contraste y cómo manejamos en el informe la actualización de costos sin perder coherencia con el diagnóstico base?"*

> **Pregunta 3 — Prueba estadística de cierre tras Optimización (Fase 5 / Escenario E3):**  
> *"En la siguiente etapa, Optimización nos entregará las tasas óptimas de descuento por producto/canal mediante programación lineal (Escenario E3). Para demostrar estadísticamente que la solución E3 mejora frente a la línea base E1 y cumple nuestra meta de alineación ($r > 0$), ¿qué contraste estadístico pre/post nos recomienda aplicar (por ejemplo, prueba pareada de Wilcoxon/t sobre los 20 productos o sobre las órdenes simuladas, o comparación de correlaciones)?"*

> **Pregunta 4 — Entregables de código y referencias APA 7:**  
> *"¿Nuestro script `.Rmd` y su reporte HTML cumplen con los requisitos de software de su asignatura, o requiere algún formato adicional? Y para cerrar las citas en APA 7 que nos pidieron en el informe, ¿qué texto guía o autor base de su materia nos recomienda citar para ANOVA, Kruskal-Wallis, Chi-cuadrado, Pearson y Spearman?"*
