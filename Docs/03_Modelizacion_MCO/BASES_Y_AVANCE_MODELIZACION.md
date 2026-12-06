# Modelización Empresarial I (Econometría MCO) — Bases y Avance (Fase 4 / OE4–OE5)

**Estado:** Completada y actualizada a DW v3.0 (100 %)  
**Objetivos vinculados:** **OE4** (estimar sensibilidad de demanda y umbrales de equilibrio) y **OE5** (simular escenarios de asignación promocional).

---

## 1. Fundamentos Teóricos (Bases)

1. **Formulación Matricial y Efectos Fijos de Producto (DW v3.0):**
   $$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \mathbf{u}, \qquad \hat{\boldsymbol{\beta}} = (\mathbf{X}^\top \mathbf{X})^{-1}\mathbf{X}^\top \mathbf{y}$$
   donde $\mathbf{y}_{(19\,200 \times 1)}$ es el vector de demanda logarítmica sobre los **160 días completos** de `dbo.v_panel_diario` (excluyendo los días parciales inicial y final) y $\mathbf{X}$ incluye 19 dummies de efectos fijos de producto más los regresores observables.
2. **Especificación Log-Lineal Descriptiva (`modelizacion_mco.py`):**
   - **Modelo A (unidades por celda):** $\ln(Q_{it}) = \alpha_i + \delta\,\text{Delivery}_{it} + \gamma_2\,\text{Sucursal}_{2,it} + \gamma_3\,\text{Sucursal}_{3,it} + \beta_3\,\text{Cupón}_{it} + \theta\,\text{FinDeSemana}_t + u_{it}$
   - **Modelo B (unidades por pedido):** misma especificación sobre $\ln(Q_{it} / \text{pedidos}_{it})$.
   - **Prueba de identificación de precio y descuento de línea:** Dentro de cada producto en $S_0$, la desviación máxima del precio es `0,00 BDT` (`precio_identificable: false`) y la del descuento de línea es `0,00` (`descuento_identificable: false`); ambos quedan absorbidos por $\alpha_i$, por lo que **la elasticidad-precio no es identificable con estos datos**.
3. **Inferencia Agrupada y Diagnósticos:**
   - **Dependencia intraclúster:** Errores estándar agrupados por producto (**CR1**, 20 clústeres, pruebas $t$ con 19 g.l.).
   - **Normalidad:** Test de Jarque-Bera y respaldo asintótico ($n = 19.200$).
   - **Criterio de riesgo de volumen:** Al no existir elasticidad causal estimable, se calculan los **umbrales de caída de volumen de equilibrio** para ventas netas y para margen total en E2 y E3 (`umbrales_volumen_e1_e2_e3.csv`), a contrastar en piloto con grupo de control.

---

## 2. Resultados Consolidados

- **Panel balanceado vigente (DW v3.0):** `19.200` observaciones (20 productos $\times$ 160 días completos $\times$ 3 sucursales $\times$ 2 canales) desde `JuiceCorner_DW` (`v_panel_diario` / `v_producto_s0`, o respaldo `--csv` desde [`../../resultados_modelizacion/dataset_regresion_mco.csv`](../../resultados_modelizacion/dataset_regresion_mco.csv)).
- **Ajuste global (`mco_diagnosticos.json`):** Modelo A $R^2 = 0{,}5192$ ($R^2$ solo `delivery` $= 0{,}5180$); Modelo B $R^2 = 0{,}0080$. Jarque-Bera $= 103{,}32$ ($p < 0{,}001$; asimetría $-0{,}172$, curtosis en exceso $0{,}105$).
- **Motor delivery ($\delta = +0{,}2003$, $t = 158{,}56$, $p < 0{,}001$):** $+22{,}2\%$ más volumen frente a salón (`dine_in`); en Modelo B no es significativo ($\delta = +0{,}0006, p = 0{,}212$), indicando que el diferencial proviene del mayor número de pedidos (`ln ratio pedidos = 0,1990`).
- **Efecto de cupones ($\beta_3 = -0{,}0094$, $p = 0{,}0014$ en Modelo A; $-0{,}0078$, $p = 0{,}0003$ en Modelo B):** Asociación negativa entre intensidad de cupón y volumen, coherente con erosión de margen sin demanda incremental.
- **Homogeneidad territorial y calendario:** `suc_2` ($\gamma_2 = -0{,}0026, p = 0{,}082$) y `suc_3` ($\gamma_3 = -0{,}0028, p = 0{,}041$) tienen efectos $< 0{,}3\%$; `fin_de_semana` aporta $+0{,}31\%$ ($\theta = +0{,}0031, p = 0{,}025$).
- **Simulación de Escenarios y Umbrales (`escenarios_e1_e2.csv`, `umbrales_volumen_e1_e2_e3.csv`):**
  - **E1 (Línea Base $S_0$):** 7,24 % costo descuentos (78,84M BDT), margen bruto post-cupón 50,64 % s/ ventas netas (538,09M BDT; 49,41 % s/ subtotal; 51,84 % pre-cupón s/ subtotal), EBIT 24,64 % (261,82M BDT).
  - **E2 (Reasignación Moderada — regla 45 % / 60 % y 20 % cupones):** **2,60 %** costo descuentos (29,28M BDT: 15,59M línea + 13,69M cupones), margen bruto post-cupón **52,84 %** s/ ventas netas (**52,20 %** s/ subtotal; 587,65M BDT), pre-cupón **53,41 %** s/ subtotal (601,34M BDT), ahorro **+49,56M BDT**, EBIT 27,91 % (310,40M BDT). **Umbrales de equilibrio:** **4,46 %** en ventas netas (más estricto) y **8,43 %** en margen total.
  - **E3 (LP Simplificado Resuelto — Fase 5):** **2,77 %** costo descuentos (31,27M BDT: 14,15M línea + 17,12M cupones), margen bruto post-cupón **52,76 %** s/ ventas netas (**51,96 %** s/ subtotal; 585,66M BDT, **+47,57M** vs E1) y EBIT **26,76 %** (297,03M BDT; **+35,20M**), con **umbrales de equilibrio de 4,29 % en ventas netas (más estricto) y 8,12 % en margen total**, y rango seguro en `PROMOVER` de **4,00 %–11,18 %** (`sensibilidad_promover_e3.csv`).
- *Referencia histórica pooled (`19.440` obs sin efectos fijos, [`../../ejecucion_matricial_y_statsmodels.py`](../../ejecucion_matricial_y_statsmodels.py)):* $\beta_1 = -0{,}0792$, $R^2 = 0{,}369$, Breusch-Pagan $p = 0{,}014$, VIF $= 2{,}73$, E2 `2,02 %` / `53,10 %` VN / umbral `9,40 %`.

---

## 3. Documentos y Artefactos en esta Carpeta

- [`Documento_A_Analisis_Ejemplo_Guia_MCO.md`](Documento_A_Analisis_Ejemplo_Guia_MCO.md)
- [`Documento_B_Aplicacion_Proyecto_Integrador_MCO.md`](Documento_B_Aplicacion_Proyecto_Integrador_MCO.md)
- [`Guia_Estudio_Enfoque_Matricial_MCO.md`](Guia_Estudio_Enfoque_Matricial_MCO.md) y [`Guia_Estudio_Matricial_MCO.docx`](Guia_Estudio_Matricial_MCO.docx)
- [`Identificacion_DW_y_Estimacion_Matricial_MCO.md`](Identificacion_DW_y_Estimacion_Matricial_MCO.md)
- Scripts y reportes en raíz: [`modelizacion_mco.py`](../../modelizacion_mco.py), [`ejecucion_matricial_y_statsmodels.py`](../../ejecucion_matricial_y_statsmodels.py), [`reporte_modelizacion_mco.html`](../../reporte_modelizacion_mco.html), [`guia_estudio_matricial_mco.html`](../../guia_estudio_matricial_mco.html).
- Integración con Optimización LP (Fase 5): [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py), [`propuesta_optimizacion_lp_e3.html`](../../propuesta_optimizacion_lp_e3.html) y [`../04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md`](../04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md).
