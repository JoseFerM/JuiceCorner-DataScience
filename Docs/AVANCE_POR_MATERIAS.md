# Bases y Avance por Materias — Proyecto Integrador I (Juice Corner BD)

Este documento consolida la estructura documental de [`Docs/`](./) organizada por **materias principales**, detallando sus **fundamentos teóricos/técnicos (bases)**, los **entregables asociados** y el **estado real de avance** dentro del proyecto **Juice Corner BD** (Dhaka, Bangladesh — 1.000.000 de órdenes, 2.498.660 líneas, período original de **162 días: 11/01/2026 al 21/06/2026**, ~5,5 meses).

---

## Mapa General de Avance por Materia

| # | Materia / Área | Carpeta | Fase / OE | Estado |
| :--- | :--- | :--- | :--- | :--- |
| 0 | **Proyecto Integrador (Marco Metodológico)** | [`00_Proyecto_Integrador/`](00_Proyecto_Integrador/) | Transversal (OE1–OE6) | **Completada (Cap. I e Informe Final Fases 1–6)** |
| 1 | **Ingeniería de Datos y Base de Datos (OLTP + DW)** | [`01_Ingenieria_Datos_DW/`](01_Ingenieria_Datos_DW/) | Fases 1 y 2 (OE1, OE2) | **Completada (100 % — DW v3.0 + SSIS)** |
| 2 | **Estadística e Inferencia** | [`02_Estadistica/`](02_Estadistica/) | Fase 3 (OE3) | **Migrada al DW (100 % .Rmd)** |
| 3 | **Modelización Empresarial I (Econometría MCO)** | [`03_Modelizacion_MCO/`](03_Modelizacion_MCO/) | Fase 4 (OE4, OE5) | **Completada (100 %)** |
| 4 | **Optimización (Programación Lineal)** | [`04_Optimizacion/`](04_Optimizacion/) | Fase 5 (OE5, OE6) | **Completada (100 % — Modelo LP E3 resuelto)** |
| 5 | **Finanzas y Marketing** | [`05_Finanzas_y_Marketing/`](05_Finanzas_y_Marketing/) | Fase 5 (OE1, OE6) | **En Curso (Etapa 1 cerrada / Reglas y LP en curso)** |

---

## Detalle por Materia

### 0. Proyecto Integrador — Marco Metodológico Rector
- **Carpeta:** [`Docs/00_Proyecto_Integrador/`](00_Proyecto_Integrador/)
- **Bases:** Planteamiento del problema, árbol del problema, objetivos SMART (Objetivo General y OE1–OE6), sistema de hipótesis ($H_i, H_0, H_{0,2}$) y delimitación temporal sobre el dataset original de **162 fechas** (11/01/2026 al 21/06/2026; 161 períodos de 24 h y 160 días completos para análisis diarios; semestre base $S_0$) para calibrar las metas del próximo semestre ($S_1$: costo de descuentos $\le 5,00\%$ del subtotal neto, margen bruto post-cupón $\ge 51,75\%$ de ventas netas, caída de volumen bajo el umbral de equilibrio y EBIT reportado).
- **Documentos clave:**
  - [`Capitulo_I_Marco_Introductorio_Limpio.md`](00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md) (y `.html`)
  - [`Informe_Final_Juice_Corner_BD.md`](00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.md) (`.html`, `.docx`) — *Informe final consolidado vigente (Capítulos I–VI / Fases 1–6)*
  - [`Informe_Consolidado_Fases_1_a_4.md`](00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md) (`.html`, `.docx`) — *Antecedente consolidado de Fases 1–4*
  - [`presentacion_primordial.html`](00_Proyecto_Integrador/presentacion_primordial.html) y [`generar_presentacion_pptx.py`](00_Proyecto_Integrador/generar_presentacion_pptx.py) — *Material de presentación ejecutiva*

### 1. Ingeniería de Datos y Base de Datos (OLTP + Data Warehouse)
- **Carpeta:** [`Docs/01_Ingenieria_Datos_DW/`](01_Ingenieria_Datos_DW/), [`SSIS/`](../SSIS/) y [`sql_dw/`](../sql_dw/)
- **Bases:** Modelado relacional en Tercera Forma Normal (3FN, 19 tablas + esquema `auditado` de costos en `JuiceCorner_OLTP`), arquitectura dimensional Kimball en esquema estrella (`FACT_VENTAS` + 8 dimensiones incluyendo `DIM_CUPON`, `PARAM_FINANCIEROS`, `FACT_ESCENARIO` y 7 vistas de lectura por fase), gobernanza **ISO 8000**, **ISO/IEC 25012** y **DMBOK**, claves sustitutas comodín (`sk = -1`), prorrateo con ajuste de resto, carga OLTP vía `.NET SqlBulkCopy` ([`Cargar_Datos_OLTP.ps1`](../Cargar_Datos_OLTP.ps1)) y paquete SSIS [`DW_JUICE_CORNER.dtsx`](../SSIS/).
- **Documentos clave:**
  - [`informe_justificacion_oltp.md`](01_Ingenieria_Datos_DW/informe_justificacion_oltp.md)
  - [`Decalogo_Data_Warehouse_Restaurante_Corregido.md`](01_Ingenieria_Datos_DW/Decalogo_Data_Warehouse_Restaurante_Corregido.md) *(v3.0)*
  - [`Informe_Cambios_Data_Warehouse.md`](01_Ingenieria_Datos_DW/Informe_Cambios_Data_Warehouse.md) *(v3.0, obs. 1–16)*
  - [`SSIS_JuiceCorner_DW_consultas.sql`](../SSIS/SSIS_JuiceCorner_DW_consultas.sql) y scripts [`sql_dw/`](../sql_dw/README.md) (`Completar_DW_Fases_3_a_6.sql`, `Vistas_DW_Fases_3_a_6.sql`, `Controles_DW.sql`, `Validacion_Costos_DW.sql`)

### 2. Estadística e Inferencia
- **Carpeta:** [`Docs/02_Estadistica/`](02_Estadistica/)
- **Bases:** Contraste de hipótesis ($\alpha = 0,05$), pruebas paramétricas y no paramétricas de homogeneidad de demanda (ANOVA, Kruskal-Wallis), asociación categórica ($V$ de Cramér) y correlación lineal (Pearson $r$) entre tasa de descuento y margen a precio de lista.
- **Documentos y Scripts clave:**
  - [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.Rmd) — *Script completo de inferencia y pruebas de hipótesis en R conectado a `JuiceCorner_DW`*
  - [`Fase3_Analisis_Estadistico_JuiceCorner.html`](02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.html) — *Reporte interactivo compilado con visualizaciones y tablas*
  - [`BASES_Y_AVANCE_ESTADISTICA.md`](02_Estadistica/BASES_Y_AVANCE_ESTADISTICA.md) — *Documento metodológico y síntesis de la materia*

### 3. Modelización Empresarial I (Econometría MCO)
- **Carpeta:** [`Docs/03_Modelizacion_MCO/`](03_Modelizacion_MCO/)
- **Bases:** Regresión lineal múltiple con **efectos fijos por producto** y errores agrupados por producto (**CR1**, 20 clústeres) sobre panel balanceado de **19.200 observaciones** (160 días completos desde `v_panel_diario` en `JuiceCorner_DW`), prueba de identificación ($\beta_1$ y descuento de línea no identificables con los datos históricos), diagnósticos (Jarque-Bera, aporte de efectos fijos), simulación de escenarios (E1, E2 `2,60 %` desc., `52,84 %` margen s/ VN) y cálculo de umbrales de caída de volumen (**4,46 %** VN / **8,43 %** margen en E2; **4,29 %** VN / **8,12 %** margen en E3). *(La estimación pooled histórica de `19.440` obs y umbral `9,40 %` se conserva como referencia en `ejecucion_matricial_y_statsmodels.py`.)*
- **Documentos clave:**
  - [`BASES_Y_AVANCE_MODELIZACION.md`](03_Modelizacion_MCO/BASES_Y_AVANCE_MODELIZACION.md)
  - [`Documento_A_Analisis_Ejemplo_Guia_MCO.md`](03_Modelizacion_MCO/Documento_A_Analisis_Ejemplo_Guia_MCO.md)
  - [`Documento_B_Aplicacion_Proyecto_Integrador_MCO.md`](03_Modelizacion_MCO/Documento_B_Aplicacion_Proyecto_Integrador_MCO.md)
  - [`Guia_Estudio_Enfoque_Matricial_MCO.md`](03_Modelizacion_MCO/Guia_Estudio_Enfoque_Matricial_MCO.md) (y `.docx`)
  - [`Identificacion_DW_y_Estimacion_Matricial_MCO.md`](03_Modelizacion_MCO/Identificacion_DW_y_Estimacion_Matricial_MCO.md)
  - Código y salidas: [`modelizacion_mco.py`](../modelizacion_mco.py), [`ejecucion_matricial_y_statsmodels.py`](../ejecucion_matricial_y_statsmodels.py), [`reporte_modelizacion_mco.html`](../reporte_modelizacion_mco.html)

### 4. Optimización (Programación Lineal)
- **Carpeta:** [`Docs/04_Optimizacion/`](04_Optimizacion/)
- **Bases:** Investigación de Operaciones / Programación Lineal (LP simplificado de 21 variables con `scipy.optimize.linprog(..., method="highs")`): maximización del margen de contribución global (**Escenario E3**, **2,77 %** desc., **52,76 %** s/ ventas netas con restricción directa $\ge 51,75\%$ VN, **51,96 %** s/ subtotal como referencia, **EBIT 26,76 % = 297,03M BDT** reportado, `+47,57M` margen / `+35,20M` EBIT), con volumen base, precios de lista y carta constantes, umbrales de equilibrio (**4,29 %** VN / **8,12 %** margen) y rango seguro de decisión para piloto en `PROMOVER` (**4,00 %–11,18 %**).
- **Entregables resueltos:** [`BASES_Y_AVANCE_OPTIMIZACION.md`](04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md), [`optimizacion_lp_e3.py`](../optimizacion_lp_e3.py), [`propuesta_optimizacion_lp_e3.html`](../propuesta_optimizacion_lp_e3.html), [`politica_descuentos_e3.csv`](../resultados_modelizacion/politica_descuentos_e3.csv), [`estado_resultados_e3.csv`](../resultados_modelizacion/estado_resultados_e3.csv) y [`sensibilidad_promover_e3.csv`](../resultados_modelizacion/sensibilidad_promover_e3.csv).

### 5. Finanzas y Marketing
- **Carpeta:** [`Docs/05_Finanzas_y_Marketing/`](05_Finanzas_y_Marketing/)
- **Bases:** Estructura de costos (COGS / ingredientes, empaque, logística y comisiones de delivery), margen de contribución pre-cupón y post-cupón, diagnóstico de erosión comercial (78,84M BDT en descuentos; cupón medio 68,47 BDT y −42,12 BDT netos por orden con cupón), gobernanza y blindaje de cupones (`EID50`, `VIP100`), y focalización en el canal `delivery` (+22,3 % volumen).
- **Documentos y Modelos clave:**
  - [`base_oficial/`](../base_oficial/README.md) — *Base Oficial Auditada (fuente única de verdad: 45 insumos, 20 recetas, COGS, $S_0$, parámetros LP y JSON resumen)*
  - [`JUICE_FIN_NOV2026.xlsx`](05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) — *Modelo financiero base en Excel (costos, precios, descuentos y márgenes)*
  - [`productos_oficiales_s0.csv`](../resultados_modelizacion/productos_oficiales_s0.csv) — *Tabla oficial por producto: ventas, COGS, margen y participación $S_0$*
  - [`costos_productos_bangladesh_real.csv`](../resultados_modelizacion/costos_productos_bangladesh_real.csv) — *COGS y márgenes por producto con insumos auditados*
  - [`catalogo_insumos_dhaka_etapa1.csv`](../resultados_modelizacion/catalogo_insumos_dhaka_etapa1.csv) — *Catálogo maestro de 45 insumos con precio, fuente y evidencia*
  - [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md) — *Documento de bases teóricas, fórmulas y gobernanza comercial*
  - [`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md) — *Auditoría rigurosa de insumos contra órdenes de compra y mercado de Dhaka*
