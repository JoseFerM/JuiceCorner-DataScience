# Diseño de una Política de Descuentos Alineada con la Rentabilidad por Producto, Mediante Análisis y Simulación de Escenarios, en Juice Corner BD de la Ciudad de Dhaka, Bangladesh
### Proyecto Integrador I — Ingeniería de Sistemas / Ciencia de Datos (4to Semestre)

[![Visualizador Web Interactivo](https://img.shields.io/badge/Visualizador_Web-SQL_&_BI_Analytics_Studio-10b981?style=flat&logo=githubpages&logoColor=white)](https://joseferm.github.io/JuiceCorner-DataScience/)
[![Modelización Econométrica MCO](https://img.shields.io/badge/Modelizaci%C3%B3n_MCO-Reporte_Econom%C3%A9trico_Interactivo-8b5cf6?style=flat&logo=python&logoColor=white)](https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html)
[![ETL PowerShell](https://img.shields.io/badge/ETL-PowerShell_.NET_SqlBulkCopy-5391FE?style=flat&logo=powershell&logoColor=white)](#paso-2-carga-masiva-de-datos-transaccionales)
[![Repositorio GitHub](https://img.shields.io/badge/Repositorio-JoseFerM%2FJuiceCorner--DataScience-181717?style=flat&logo=github&logoColor=white)](https://github.com/JoseFerM/JuiceCorner-DataScience)
[![Calidad y Gobernanza](https://img.shields.io/badge/Calidad-ISO_8000_|_DMBOK_|_ISO_25012-f59e0b?style=flat&logo=checkmarx&logoColor=white)](#11-normativas-de-gobernanza-y-calidad-aplicadas)

---

## Jerarquía Documental del Proyecto

Toda la arquitectura, ingeniería de datos, modelado analítico y código ejecutable del repositorio se subordinan formalmente a la siguiente jerarquía documental:

```text
  ┌────────────────────────────────────────────────────────────────────────┐
  │              NIVEL 1: CIMA Y BASE METODOLÓGICA RECTORA                 │
  │   Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md │
  │   - Título formal, árbol del problema y objetivos SMART (OE1 a OE6)    │
  │   - Sistema de hipótesis (Hi / H0) y marco metodológico cuantitativo   │
  └───────────────────────────────────┬────────────────────────────────────┘
                                      │
  ┌───────────────────────────────────┴────────────────────────────────────┐
  │          NIVEL 2: INFORME CONSOLIDADO VIGENTE (FASES 1 A 4)            │
  │   Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.docx     │
  │   - Documento consolidado (Caps. I–III): Fases 1, 2, 3 y 4 (MCO)       │
  │   - Evidencias numéricas, validación de hipótesis, R y modelo MCO      │
  └───────────────────────────────────┬────────────────────────────────────┘
                                      │
  ┌───────────────────────────────────┴────────────────────────────────────┐
  │       NIVEL 3: ESPECIFICACIONES TÉCNICAS Y DOCUMENTACIÓN POR MATERIA   │
  │   Docs/AVANCE_POR_MATERIAS.md (Índice maestro de bases y avance)       │
  │   Docs/01_Ingenieria_Datos_DW/ (OLTP 3FN, Decálogo Kimball DW, Auditoría)│
  │   Docs/02_Estadistica/ (Inferencia ANOVA, Kruskal-Wallis, Pearson r)   │
  │   Docs/03_Modelizacion_MCO/ (Enfoque Matricial MCO y Elasticidades)    │
  │   Docs/04_Optimizacion/ (Formulación LP simplificada E3 — scipy.linprog)│
  │   Docs/05_Finanzas_y_Marketing/ (Costos, Márgenes y Reglas Cupones)    │
  └───────────────────────────────────┬────────────────────────────────────┘
                                      │
  ┌───────────────────────────────────┴────────────────────────────────────┐
  │          NIVEL 4: ARTEFACTOS TECNOLÓGICOS Y CÓDIGO OPERATIVO           │
  │   DDL: JuiceCorner_OLTP.sql, JuiceCorner_DW.sql                        │
  │   ETL: Cargar_Datos_OLTP.ps1, Ejecutar_Carga.bat, Crear_Backup.bat     │
  │   Visualizador: index.html (GitHub Pages y uso local)                  │
  │   Econometría & LP: modelizacion_mco.py, reporte_modelizacion_mco.html,│
  │                     optimizacion_lp_e3.py, propuesta_optimizacion_lp_e3│
  │   Resultados: resultados_modelizacion/ (MCO, Etapa 1 y política E3 LP) │
  └────────────────────────────────────────────────────────────────────────┘
```

> [!IMPORTANT]
> **Documentos Oficiales Clave:**
> 1. **Cima y Marco Metodológico:** [`Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md`](Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md) (y [`Capitulo_I_Marco_Introductorio_Limpio.html`](Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.html)) define la formulación académica, el árbol del problema, las hipótesis y los objetivos específicos OE1 a OE6.
> 2. **Informe Consolidado Vigente (Fases 1 a 5):** [`Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.docx`](Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.docx) (y [`.md`](Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md) / [`.html`](Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.html)) es el documento consolidado vigente (Capítulos I a IV) que agrupa las evidencias y resultados de las Fases 1, 2, 3, 4 (MCO) y 5 (LP E3).
> 3. **Avance y Bases por Materia:** [`Docs/AVANCE_POR_MATERIAS.md`](Docs/AVANCE_POR_MATERIAS.md) centraliza el estado de avance y fundamentos teóricos por asignatura (Ingeniería de Datos, Estadística, Modelización MCO, Optimización y Finanzas/Marketing).
> 4. **Base Financiera Etapa 1 (Base Oficial Única):** [`base_oficial/`](base_oficial/README.md) centraliza los datos auditados y modificados (45 insumos, 20 recetas con merma/empaque, COGS oficial, $S_0$, parámetros LP y respaldos de auditoría), sincronizados mediante [`construir_base_oficial.py`](construir_base_oficial.py). Se complementa con [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](Docs/05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md) y [`JUICE_FIN_NOV2026.xlsx`](Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx).
> 5. **Horizonte de Análisis:** el período base $S_0$ va del **11/01/2026 08:00 al 21/06/2026 07:59** (161 períodos de 24 h que abarcan **162 fechas**; los análisis descriptivos diarios usan **160 días completos** y el panel MCO conserva las 162 fechas), y las metas se proyectan a un período **$S_1$ de la misma duración (162 días)**. Desde diciembre de 2026 (v3.0), el Data Warehouse incorpora los costos auditados, cupones, parámetros y escenarios como **fuente única** para R, Python y Power BI mediante sus vistas.

---

## 1. Visión General del Proyecto

**Juice Corner BD** es una cadena comercial gastronómica especializada en la elaboración y venta de jugos naturales, batidos y snacks, con tres sucursales operativas situadas en Dhaka, Bangladesh. La empresa comercializa un menú de 20 productos a través de dos canales principales: consumo en salón (`dine_in`) y servicio a domicilio (`delivery`), registrando sus operaciones en Taka bangladesí (BDT).

El universo analizado comprende **1.000.000 de órdenes transaccionales**, **2.498.660 líneas de detalle** y **4.995.377 unidades físicas comercializadas**, correspondientes al período base de **162 fechas** (11 de enero al 21 de junio de 2026, ~5,5 meses; 161 períodos de 24 h y 160 días completos para análisis diarios) sobre el dataset original sin modificar, para establecer con solidez las metas de rentabilidad del próximo semestre ($S_1$).

### Diagnóstico de la Situación Problemática
La rentabilidad operativa de Juice Corner BD se encuentra severamente erosionada debido a una política de descuentos empírica y desalineada del margen de contribución. Actualmente destina el **7,24 % de su subtotal neto a descuentos** (78.843.703,50 BDT: 52.376.310 en descuentos directos de línea y 26.467.393,50 en cupones promocionales):
- **Desalineación Crítica:** La correlación entre tasa de descuento y margen es negativa pero no significativa en la base original ($r = -0,19; p = 0,415$); con el COGS auditado se vuelve prácticamente nula ($r = +0,0045; p = 0,9851$). El problema no es estadístico sino de asignación: *Blue Lagoon Mocktail* (68,72 % de margen de lista) recibe el descuento más alto (11,1 %), mientras que *Strawberry Cream Shake* (39,23 %) no recibe beneficio alguno.
- **Cupones Ciegos y Fuga de Reglas:** El 38,65 % de las órdenes (386.527) utiliza cupón, deduciéndose sobre la canasta completa sin discriminar mix; el cupón medio es **68,47 BDT** y la pérdida neta de contribución es **−42,12 BDT por pedido con cupón**. Además, cupones como `EID50` se aplicaron fuera de vigencia en el 94,4 % de sus usos y `VIP100` bajo el monto mínimo en el 18,7 %.
- **Homogeneidad de Demanda:** Los 20 productos venden prácticamente el mismo volumen (~5 % de la mezcla cada uno, CV = 0,26 %, ANOVA $p = 0,819$). Ningún producto justifica descuentos diferenciados por rotación.
- **Consecuencia Financiera:** La empresa incurre en un sobrecosto semestral de al menos **24,39 millones de BDT** respecto a la meta corporativa del 5,00 % del subtotal neto.

> **Datos sintéticos.** El caso usa un dataset público generado (thesohanur, s. f.); patrones como cupones usados ~64.000 veces con límites de 100–500 usos son propios del dato. Las conclusiones se presentan como ejercicio metodológico.

---

## 2. Objetivos de la Investigación y Sistema de Hipótesis

### Objetivo General
Diseñar una política de descuentos alineada con la rentabilidad de cada uno de los 20 productos de Juice Corner BD, que reduzca el costo de los descuentos y eleve el margen bruto sin disminuir las ventas netas, manteniendo los precios de lista y la composición de la carta, durante un período de operación de 162 días.

*Metas que miden el objetivo (matriz SMART del Capítulo I):* costo total de descuentos del **7,24 % al 5,00 % o menos** del subtotal neto; margen total del **50,64 % al 51,75 % o más de las ventas netas**; ventas netas no inferiores a las de la situación actual (**1.062.541.146,50 BDT**).

### Objetivos Específicos (OE1 a OE6)
1. **OE1. Diagnosticar** la estructura histórica de descuentos (de línea y por cupones) y el margen de contribución individual de los 20 productos a partir de 1.000.000 de órdenes.
2. **OE2. Construir** un repositorio dimensional Data Warehouse (esquema estrella con 1 tabla de hechos `FACT_VENTAS` y 7 dimensiones) que garantice consolidación, gobernanza e integridad contable sin descuadres.
3. **OE3. Contrastar** estadísticamente la homogeneidad de la demanda diaria y la correlación existente entre la tasa de descuento otorgada y el margen a precio de lista ($\alpha = 0,05$).
4. **OE4. Estimar** la sensibilidad del margen total y de las ventas netas a la caída de volumen y determinar el umbral de caída de volumen de equilibrio, para el margen y para las ventas netas, en cada escenario de política.
5. **OE5. Simular** escenarios de asignación promocional (línea base actual, reasignación moderada y optimización lineal orientada a margen) con precios y carta constantes, usando el volumen base y validando la caída contra el umbral de equilibrio.
6. **OE6. Proponer** la política definitiva de descuentos diferenciados y la reglamentación estricta de cupones que satisfaga simultáneamente el costo total de descuentos $\le 5,00 \%$, un margen total $\ge 51,75 \%$ de las ventas netas y ventas netas no inferiores a las de la situación actual, e incluya un plan de piloto con grupo de control.

### Sistema de Hipótesis
- **Hipótesis de Investigación ($H_i$):** Una política de descuentos alineada con el margen de lista de cada producto permite reducir el costo total de descuentos al 5,00 % o menos del subtotal neto y elevar el margen total al 51,75 % o más de las ventas netas, sin disminuir las ventas netas respecto de la situación actual (1.062.541.146,50 BDT), manteniendo precios de carta y carta durante un período meta de 162 días, siempre que la caída de volumen sea menor que el umbral de equilibrio del escenario elegido.
- **Hipótesis Nula ($H_0$):** Ninguna política de descuentos estructurada a partir del margen alcanza simultáneamente las metas de costo total de descuentos y de margen total sin disminuir las ventas netas, porque la caída de volumen necesaria para anular la mejora es menor que la caída esperada.
- **Hipótesis de Demanda ($H_{0,2}$):** $\mu_1 = \mu_2 = \dots = \mu_{20}$ (ANOVA $F = 0,703, p = 0,819$; Kruskal-Wallis $H = 11,45, p = 0,908$, no se rechaza $H_0$; la demanda es uniforme).

---

## 3. Indicadores Clave de Rendimiento (KPIs)

| KPI | Fórmula de Cálculo | Línea Base Observada ($S_0$) | Meta Propuesta ($S_1$) | Verificación Metodológica |
| :--- | :--- | :--- | :--- | :--- |
| **Costo de Descuentos** | $\frac{\text{Descuentos de línea} + \text{Descuentos por cupón}}{\text{Subtotal neto}} \times 100$ | **7,24 %** (78,84M BDT) | **$\le$ 5,00 %** ($\le$ 54,45M BDT) | Fases 4 y 5 (OE5 / OE6) |
| **Margen Bruto Post-Cupón** | $\frac{\text{Ventas netas} - \text{COGS}}{\text{Ventas netas}} \times 100$ | **50,64 %** (s/ ventas netas; 49,41 % s/ subtotal neto equivalente)<br>**51,84 %** (pre-cupón s/ subtotal neto) | **$\ge$ 51,75 %** *(s/ ventas netas)* | Fases 4 y 5 (OE5 / OE6) |
| **Alineación Descuento-Margen** | Correlación de Pearson ($r$) entre descuento y margen a lista | **$r = -0,19$** (base original; $p = 0,415$)<br>**$r = +0,0045$** (base auditada; $p = 0,9851$) | **Positiva y significativa ($r > 0$, $p < 0,05$)** | Fases 3 y 5 (OE3 / OE6) |
| **Productos con margen < 45 % en promoción** | Productos con margen a lista < 45 % y descuento > 0 | **1** (Club Sandwich Deluxe) | **0** | Etapa 1 / Fase 5 (OE6) |
| **Umbral de caída de volumen** | Caída de unidades a partir de la cual el escenario deja de superar a $S_0$ | — | **Mayor que la caída esperada** (E2: 9,40 %; E3: ≈8,12 %) | Fase 4 / Fase 5 (OE4 / OE5) |
| **Ahorro Semestral Estimado** | Reducción del costo de descuentos de 7,24 % a 5,00 % | 0 BDT | **$\ge$ 24,39 Millones BDT** | Simulación de escenarios |

**Definiciones.** Subtotal neto = ventas a lista − descuentos de línea. Ventas netas = subtotal neto − cupones (sin envío ni impuesto). COGS = ingredientes + 12 % de merma en frescos + empaque.

**Se reportan, pero no son metas:** EBIT = margen post-cupón − OPEX, con OPEX de 26 % de ventas netas (16 % sueldos + 2 % publicidad + 2 % depreciación + 6 % alquiler/servicios); en $S_0$ es 261.824.905,31 BDT (24,64 %). El ahorro de referencia es ≈ 24,39 M BDT (de 7,24 % a 5,00 % del subtotal neto de $S_0$).

---

## 4. Estado de Avance por Fases

Numeración según el documento oficial del Proyecto Integrador.

| Fase / Etapa | Materia(s) | Estado |
| :--- | :--- | :--- |
| **Fase 1 — Identificación del problema** | Proyecto Integrador I | **Completada** (KPIs unificados, dic-2026) |
| **Fase 2 — Data Warehouse y ETL** | Data Warehousing | **Completada (DW v3.0)** (costos auditados, `DIM_CUPON`, `PARAM_FINANCIEROS`, `FACT_ESCENARIO`, 7 vistas, paquete SSIS `DW_JUICE_CORNER.dtsx` y controles con 0 descuadres) |
| **Fase 3 — Estadística e inferencia** | Métodos Estadísticos IV | **Migrada al DW** (`.Rmd` actualizado para leer de `JuiceCorner_DW`; re-render HTML pendiente) |
| **Fase 4 — Modelización MCO** | Modelización Empresarial I | **Actualizada al DW (v3.0)** (`modelizacion_mco.py` lee `v_panel_diario`/`v_producto_s0`, estima efectos fijos de producto y escribe E2 en `FACT_ESCENARIO`) |
| **Etapa 1 — Base financiera** | Dirección Financiera | **Completada** (COGS, estado de resultados y metas $S_1$) |
| **Fase 5 — Optimización y marketing** | Optimización Empresarial I · Dirección de Marketing | **Optimización completada** (LP E3 resuelto con HiGHS); Marketing pendiente de recalcular |
| **Fase 6 — Integración BI** | Todas | Pendiente (Power BI sobre las vistas del DW) |

### Fase 1: Identificación del Problema, Gobernanza y Modelo Relacional (OE1 - Completada)
- Delimitación espacial (3 sucursales en Dhaka), temporal (**162 fechas**: 11/01/2026 al 21/06/2026, 161 períodos de 24 h y 160 días completos para análisis diarios) y operativa.
- Diseño e implementación del modelo relacional transaccional (3FN) con 19 tablas en SQL Server (`JuiceCorner_OLTP.sql`), más el esquema **`auditado`** como área de preparación (*staging*) de los costos de la Etapa 1 (45 insumos, 112 líneas de receta y `parametros_optimizacion_lp`).
- Alineamiento con normas **ISO 8000** (claves naturales `_nk`), **ISO/IEC 25012** (calidad del producto de datos) y **DMBOK**.

### Fase 2: Construcción y Organización de Datos (Data Warehouse v3.0 & ETL SSIS) (OE2 - Completada)
- **Esquema Estrella con Costos y Cupones (v3.0):** Tabla de hechos central `FACT_VENTAS` (grano atómico por línea `order_items.id`, 2.498.660 filas, con `fecha_pedido`, `hora_pedido`, `costo_unitario`, `costo_linea`, `margen_bruto_linea` y banderas `cupon_fuera_vigencia` / `cupon_bajo_minimo`) y 8 dimensiones (`DIM_TIEMPO` mensual 2025–2026, `DIM_CLIENTE`, `DIM_PRODUCTO` con precio y COGS auditado, `DIM_SUCURSAL`, `DIM_ZONA_ENTREGA`, `DIM_REPARTIDOR`, `DIM_METODO_PAGO` y `DIM_CUPON` relacionada por código), más `PARAM_FINANCIEROS` y `FACT_ESCENARIO`.
- **Eliminación de Nulos y Carga SCD Tipo 1:** Claves sustitutas comodín `sk = -1` en dimensiones aplicables; carga con *Slowly Changing Dimension* tipo 1 por `*_nk` para preservar claves sustitutas y comodines (solo `FACT_VENTAS` se vacía y recarga completa).
- **Fórmula de Monto Neto Auditada y Prorrateo con Ajuste de Resto:**
  $$\text{monto\_neto} = \text{subtotal} - \text{descuento\_cupon\_prorr} + \text{costo\_envio\_prorr} + \text{impuesto\_prorr}$$
  Cada importe de cabecera se redondea a 2 decimales por peso de línea y la última línea de cada pedido recibe el resto, logrando cuadre al centavo (cupones `26.467.393,50 BDT`, `total_amount = 1.147.618.023,60 BDT`, 0 descuadres).
- **Pipeline ETL Masivo (OLTP) y Paquete SSIS (DW):** Carga inicial al OLTP vía PowerShell (`Cargar_Datos_OLTP.ps1` y `Ejecutar_Carga.bat`) basada en .NET `SqlBulkCopy`; carga del DW mediante el proyecto SSIS [`SSIS/DW_JUICE_CORNER/`](SSIS/) (`DW_JUICE_CORNER.dtsx`, 14 tareas T0–T14 documentadas en [`SSIS_JuiceCorner_DW_consultas.sql`](SSIS/SSIS_JuiceCorner_DW_consultas.sql)) y scripts SQL v3.0 en [`sql_dw/`](sql_dw/README.md) (`Completar_DW_Fases_3_a_6.sql`, `Vistas_DW_Fases_3_a_6.sql`, `Controles_DW.sql`, `Validacion_Costos_DW.sql`).
- **Vistas de Lectura por Fase (7):** `v_kpi_s0`, `v_producto_s0`, `v_panel_diario` (19.200 filas, 160 días completos), `v_pedido`, `v_cupones_cumplimiento`, `v_cliente_segmento` y `v_escenarios`.
- **Validación (03/12/2026):** 0 pedidos descuadrados, 0 claves huérfanas, COGS `524.455.543,10 BDT`, margen bruto post-cupón `538.085.603,40 BDT` (`50,64 %` de ventas netas).

### Fase 3: Análisis Estadístico e Inferencia en R (OE3 - Migrada al DW)
- **Homogeneidad de Demanda:** ANOVA ($F = 0,70, p = 0,819$) y Kruskal-Wallis ($p = 0,908$) descartan diferencias de venta entre productos. Coeficiente $V$ de Cramér entre 0,0025 y 0,0077 demuestra que la mezcla es independiente de sucursal, canal o fecha.
- **Concentración del Desgaste Promocional:** Con el COGS real auditado de Etapa 1, el **71,4 % del descuento de línea** (37,41 millones de BDT) se concentra en los 6 productos con descuento fuera del Tramo 3 (margen a lista `< 60 %`), erosionando la rentabilidad sin justificación de demanda.
- **Infracción de Cupones:** 94,4 % de órdenes de `EID50` fuera de vigencia; 18,7 % de `VIP100` bajo el monto mínimo; y pérdida neta de **−42,12 BDT por orden con cupón** (cupón medio 68,48 BDT).
- **Entregables en R:** [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](Docs/02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.Rmd) (ya conectado a `JuiceCorner_DW` vía ODBC) y reporte compilado [`Fase3_Analisis_Estadistico_JuiceCorner.html`](Docs/02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.html).

### Fase 4: Modelización Econométrica MCO (Actualizada a DW v3.0)
- **Versión DW v3.0 ([`modelizacion_mco.py`](modelizacion_mco.py)):** Lee `v_panel_diario`, `v_producto_s0`, `DIM_PRODUCTO` y `PARAM_FINANCIEROS` desde `JuiceCorner_DW` (con respaldo `--csv`), verifica identificación de precio/descuento dentro de cada producto, estima modelos descriptivos con efectos fijos de producto y errores agrupados (19.200 observaciones, 160 días completos), recalcula E1 y E2 con la regla oficial por tramo (`EXCLUIR_PROMO`: 0 %, `LIMITAR_PROMO`: 25 %, `PROMOVER`: 50 %; cupones al 20 % → descuento `2,60 %`, margen `52,84 %`, umbral `8,43 %`) y escribe E2 en `dbo.FACT_ESCENARIO`.
- **Referencia histórica (panel 19.440 obs sin efectos fijos):** Documentada en [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html), [`ejecucion_matricial_y_statsmodels.py`](ejecucion_matricial_y_statsmodels.py) e [`index.html`](index.html) ($\beta_1 = -0,0792$, $\delta_1 = +0,2009$, E2 `+55,80M BDT`, umbral `9,40 %`).

### Etapa 1: Base Financiera al Detalle (OE1 / OE6 - Completada)
- **Auditoría de insumos:** 20/20 insumos originales coinciden con las OC; 18 validados y 2 berries corregidos (Strawberries 350 BDT/kg; Blueberries 950 BDT/kg como pulpa B2B). Catálogo de 45 insumos con fuente y nivel de evidencia A/B/C.
- **COGS oficial:** 20 recetas cerradas con 12 % de merma fresca y empaque 7/12 BDT; COGS real **524.455.543 BDT**; margen bruto pre-cupón **51,84 %** y post-cupón **49,41 %** del subtotal neto (**50,64 %** de ventas netas).
- **Estado de resultados $S_0$:** ventas netas **1.062.541.147 BDT**; OPEX 26 % (16 + 2 + 2 + 6); EBIT **261.824.905 BDT** (24,64 % de ventas netas); punto de equilibrio **545.523.532 BDT / 2.564.697 unidades**.
- **Meta $S_1$:** descuentos ≤5,00 %; margen bruto post-cupón ≥51,75 % s/ ventas netas; caída de volumen < umbral de equilibrio; 0 productos <45 % en promoción. El EBIT se reporta (26,76 % en E3), no se fija como meta independiente.
- **Scripts y Entregables:** [`auditar_insumos_etapa1.py`](auditar_insumos_etapa1.py), [`generar_costos_bangladesh.py`](generar_costos_bangladesh.py), [`calcular_estado_resultados.py`](calcular_estado_resultados.py), [`actualizar_excel_finanzas.py`](actualizar_excel_finanzas.py), [`JUICE_FIN_NOV2026.xlsx`](Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) (hojas `products`, `ingredients`, `Estado_Resultados`, `Supuestos`), [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](Docs/05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md), [`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](Docs/05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md) y tablas en [`resultados_modelizacion/`](resultados_modelizacion/).

---

## 5. Cierre Estratégico: Optimización Lineal y Gobernanza (Fase 5 — OE5 y OE6 — Completada)

### A. Dimensión de Marketing y Blindaje de Canasta (OE6)
- **Blindaje y Gobernanza de Cupones:** Bloqueo automático de redenciones fuera de vigencia y aplicación estricta de cupos por cliente.
- **Condicionamiento Selectivo de Canasta:** Restricción de cupones para excluir productos de margen vulnerable (< 45 %) y focalizarlos en líneas altamente rentables (≥ 60 %).
- **Umbrales Mínimos Dinámicos:** Configuración de montos mínimos de compra que garanticen rentabilidad incremental real.
- **Transición a Descuentos Estacionales:** Supresión de descuentos de línea estáticos en productos de bajo margen.

### B. Dimensión Financiera y Programación Lineal (Fase 5 — OE5 / OE6 — Resuelta)
- **Modelo de Optimización Lineal LP (21 variables — HiGHS):** Formulado a volumen constante como caso base y resuelto sobre `base_oficial/` en [`optimizacion_lp_e3.py`](optimizacion_lp_e3.py) manteniendo precios de lista y carta comercial; la caída de volumen se valida contra el umbral de equilibrio (**Escenario E3**).
- **Resultados E3 verificados:** reduce el costo total de descuentos de **7,24 % a 2,77 %** (`31,27M BDT`), eleva el margen bruto post-cupón a **52,76 %** s/ ventas netas (**51,96 %** s/ subtotal como referencia; `585,66M BDT`, **`+47,57M`** vs $S_0$), reporta un EBIT de **26,76 %** (`297,03M BDT`, **`+35,20M`**) y lleva la alineación descuento–margen a **$r = +0,8958$** ($p < 0,0001$).
- **Documentación y Reporte:** [`BASES_Y_AVANCE_OPTIMIZACION.md`](Docs/04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md), [`propuesta_optimizacion_lp_e3.html`](propuesta_optimizacion_lp_e3.html), [`politica_descuentos_e3.csv`](resultados_modelizacion/politica_descuentos_e3.csv) y [`estado_resultados_e3.csv`](resultados_modelizacion/estado_resultados_e3.csv).

---

## 6. Visualizador Web Interactivo y SQL Studio (v3)

El proyecto incluye un entorno de exploración analítica disponible en la nube y de forma local:

![Juice Corner BD — Visualizador y Ejecutor SQL Studio](Docs/visualizador_studio_preview.png)

```text
┌───────────────────────┬────────────────────────────────────────────────────────┐
│  JUICE CORNER STUDIO  │  PANEL INTERACTIVO CENTRAL (HTML5 + Tailwind + Chart)  │
│  (Navegación Vertical)│                                                        │
│                       │                                                        │
│  🏛️ Capítulo I        │  - Cima metodológica, objetivos SMART y KPIs base      │
│  📈 Modelización MCO  │  - Regresión OLS, elasticidades, simulador y gráficos  │
│  🚀 Cómo Ejecutar     │  - Guía paso a paso LocalDB, SSMS y backup .BAK        │
│  📐 Diagramas ERD     │  - Esquema Relacional 3FN (19T) y Kimball DW (9T)      │
│  📖 Diccionario (28)  │  - Metadatos campo a campo (ISO 8000 / DMBOK)          │
│  🧪 Laboratorio SQL   │  - Playground interactivo con consultas y gráficos     │
│  🔌 Cadenas Conexión  │  - Snippets listos para Python, Power BI y Excel       │
└───────────────────────┴────────────────────────────────────────────────────────┘
```

### Funcionalidades de la Plataforma:
- **Modelización Econométrica MCO & Optimización LP (Fase 4 & 5):** Módulo interactivo con estimación de demanda log-lineal, elasticidad-precio (β₁ = -0.0792), simulación de 3 escenarios (E1 `538.09M BDT`, E2 `593.88M BDT` con `+55.80M BDT` y E3 LP resuelto `585.66M BDT` / EBIT `297.03M` con `2.77%` desc.), análisis de sensibilidad (umbrales E2 **9.40%** y E3 **≈8.12%**) y reportes autónomos en [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html), [`propuesta_optimizacion_lp_e3.html`](propuesta_optimizacion_lp_e3.html) e [`index.html`](index.html).
- **Diccionario de Tablas Completo (28 Tablas):** Especificación campo a campo de las 19 tablas del OLTP y las 9 tablas del Data Warehouse.
- **Laboratorio y Gráficos SQL:** Consultas analíticas predefinidas para validar ventas por mes, ranking de productos y cuadres contables.
- **Cadenas de Conexión:** Snippets listos para conectar Excel, Power BI, Python (pyodbc, SQLAlchemy) y Node.js.
- **Acceso Local:** Ejecutable haciendo doble clic en [`index.html`](index.html), o mediante la opción `[7]` del menú [`ejecutar_sql.bat`](ejecutar_sql.bat).
- **Despliegue en la Nube (GitHub Pages):**
  * **Visualizador Web Principal (Menú Lateral Vertical):** [https://joseferm.github.io/JuiceCorner-DataScience/](https://joseferm.github.io/JuiceCorner-DataScience/)
  * **Reporte Autónomo de Modelización MCO:** [https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html](https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html)
  * **Propuesta y Resultados Optimización LP (E3):** [https://joseferm.github.io/JuiceCorner-DataScience/propuesta_optimizacion_lp_e3.html](https://joseferm.github.io/JuiceCorner-DataScience/propuesta_optimizacion_lp_e3.html)
  * **Explicación y Comparativa Financiera (S0 Auditado):** [https://joseferm.github.io/JuiceCorner-DataScience/Docs/05_Finanzas_y_Marketing/explicacion_resultados_financieros.html](https://joseferm.github.io/JuiceCorner-DataScience/Docs/05_Finanzas_y_Marketing/explicacion_resultados_financieros.html)

---

## 7. Arquitectura Global del Sistema

```mermaid
flowchart TD
    subgraph S1["1. Fuentes de Datos (Raw / Kaggle)"]
        CSV["Archivos CSV Transaccionales<br/>(37 entidades, >1.2 GB)"]
        PY["download_kaggle_dataset.py<br/>(kagglehub API)"]
    end

    subgraph S2["2. Motor Transaccional (JuiceCorner_OLTP)"]
        direction TB
        OLTP_CORE["19 Tablas Relacionales (3FN)<br/>• orders, order_items, payments<br/>• deliveries, delivery_tracking<br/>• products, categories, stock<br/>• customers, dining_tables"]
    end

    subgraph S3["3. Pipeline ETL Automatizado"]
        BULK["Cargar_Datos_OLTP.ps1<br/>(.NET SqlBulkCopy Streaming)"]
        BAT["Ejecutar_Carga.bat / Crear_Backup.bat"]
    end

    subgraph S4["4. Data Warehouse Dimensional (JuiceCorner_DW)"]
        direction TB
        DIM_T["DIM_TIEMPO"] --> FACT["FACT_VENTAS<br/>(Grano Atómico: order_items.id)"]
        DIM_C["DIM_CLIENTE"] --> FACT
        DIM_P["DIM_PRODUCTO"] --> FACT
        DIM_S["DIM_SUCURSAL"] --> FACT
        DIM_Z["DIM_ZONA_ENTREGA"] --> FACT
        DIM_R["DIM_REPARTIDOR"] --> FACT
        DIM_M["DIM_METODO_PAGO"] --> FACT
        DIM_CU["DIM_CUPON"] --> FACT
        PARAM["PARAM_FINANCIEROS"]
        ESC["FACT_ESCENARIO (E1, E2, E3)"]
        VIEWS["Vistas por fase<br/>v_kpi_s0 · v_producto_s0 · v_panel_diario<br/>v_pedido · v_cupones_cumplimiento · v_escenarios"]
        FACT --> VIEWS
        PARAM --> VIEWS
        ESC --> VIEWS
        
        AUD["audit.AUDITORIA_CUADRE_PEDIDOS<br/>(Esquema Administrativo)"] -.-> FACT
    end

    subgraph S5["5. Fase Econométrica (Modelización Empresarial I)"]
        direction TB
        MCO_PY["modelizacion_mco.py<br/>(Efectos fijos + E1/E2 DW v3.0)"]
        PANEL["v_panel_diario / dataset_regresion_mco.csv"]
        REP["reporte_modelizacion_mco.html<br/>(Visualización Autónoma)"]
        MCO_PY --> PANEL
        PANEL --> REP
    end

    subgraph S6["6. Visualización Integral y Consumo"]
        WEB["Visualizador Web Interactivo (v3)<br/>(index.html / GitHub Pages / SQL & BI)"]
        VSC["VS Code + Extensión mssql<br/>(.vscode/settings.json)"]
        SSMS["SQL Server Management Studio / Power BI"]
    end

    CSV --> PY
    CSV --> BULK
    BULK --> OLTP_CORE
    AUDIT_SCH["Esquema auditado<br/>(costos Etapa 1)"] --> SSIS["Paquete SSIS (DW_JUICE_CORNER.dtsx)"]
    OLTP_CORE --> SSIS
    SSIS --> S4
    VIEWS --> MCO_PY
    MCO_PY -.->|"E2 / E3"| ESC
    S4 --> WEB
    REP --> WEB
    S4 --> VSC
    S4 --> SSMS
```

---

## 8. Fase Econométrica: Modelización MCO, Elasticidades y Simulación de Escenarios

Como parte de **Modelización Empresarial I (4to Semestre LCD)**, se construyó un modelo econométrico log-lineal estimado por **Mínimos Cuadrados Ordinarios (MCO)** con corrección de heterocedasticidad mediante errores estándar robustos **White (HC1)**. El modelo cuantifica la elasticidad-precio de la demanda y evalúa el impacto marginal de los descuentos y canales comerciales.

### Ecuación Econométrica Log-Lineal
$$\ln(Q_{it}) = \beta_0 + \beta_1 \ln(P_{it}) + \beta_2 D_{it} + \beta_3 Desc_{it} + \delta_1 Delivery_{it} + \sum_{k=2}^3 \gamma_k Sucursal_{kt} + u_{it}$$

Donde:
- $\ln(Q_{it})$: Logaritmo natural de las unidades físicas demandadas del producto $i$ en el día $t$.
- $\ln(P_{it})$: Logaritmo natural del precio unitario de lista. $\beta_1$ representa la **elasticidad-precio de la demanda**.
- $D_{it}$: Tasa de descuento de línea otorgada a nivel de ítem (0% a 15%).
- $Desc_{it}$: Intensidad porcentual de cupones promocionales de orden prorrateados.
- $Delivery_{it}$: Variable dummy (1 = Delivery a domicilio, 0 = Salón presencial `dine_in`).
- $Sucursal_{kt}$: Dummies territoriales para Banani y Gulshan (referencia: Dhanmondi).

### Resultados de la Estimación MCO (statsmodels OLS)
- **Observaciones del Panel Balanceado:** 19.440 (20 productos × 162 fechas de operación × 3 sucursales × 2 canales).
- **Bondad de Ajuste:** $R^2 = 0.369$ ($R^2_{adj} = 0.369$), Estadístico $F = 1,896$ ($p < 0.001$).
- **Elasticidad-Precio ($\beta_1 = -0.0792$, $p < 0.001$):** Demanda **altamente inelástica** ($|\beta_1| = 0.0792 \ll 1$). Un aumento del 1 % en el precio reduce el volumen en apenas 0.08 %. La empresa puede recortar descuentos con una caída esperada de volumen (0,38 % en E3) muy inferior al umbral de equilibrio (≈8,12 %).
- **Ineficacia del Descuento de Línea ($\beta_2 = +0.0006$, $p = 0.006$ HC1):** Subir 1 punto porcentual de descuento solo genera un insignificante +0.06% en volumen. Los descuentos de línea subsidian compras sin respuesta volumétrica.
- **Efecto Negativo de Cupones ($\beta_3 = -0.0113$, $p < 0.001$):** Cada punto de cupón tiene un impacto neto negativo (-1.13%), canibalizando 68 BDT de margen por pedido sin expandir el mercado.
- **Motor Comercial Delivery ($\delta_1 = +0.2009$, $p < 0.001$):** El canal delivery genera un **+22.3% más volumen** que el salón presencial ($e^{0.2009} - 1$). Si se mantienen incentivos, deben focalizarse aquí.
- **Homogeneidad Territorial ($\gamma_1 = -0.0028, p = 0.227; \gamma_2 = -0.0023, p = 0.323$):** Las 3 sucursales se comportan de manera idéntica; no se justifica discriminación de precios por local.

### Diagnósticos de Supuestos Clásicos
1. **Normalidad (Jarque-Bera, $p = 0.000$):** Por el Teorema del Límite Central (TLC) con $N = 19.440$, los estimadores son asintóticamente normales e insesgados.
2. **Homocedasticidad (Breusch-Pagan, $p = 0.014$):** Se detectó heterocedasticidad leve, corregida exhaustivamente con matriz de covarianzas robusta **White HC1**.
3. **Multicolinealidad (VIF Máximo = 2.73):** Todos los factores VIF están muy por debajo de 5, confirmando ortogonalidad entre regresores.

### Simulación de Escenarios y Análisis de Sensibilidad (Recalibrada con COGS Auditado Etapa 1)
> **Nota de integración:** [`modelizacion_mco.py`](modelizacion_mco.py) y [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html) consumen directamente el COGS unitario oficial de Etapa 1 ([`productos_oficiales_s0.csv`](resultados_modelizacion/productos_oficiales_s0.csv): ingredientes + 12 % de merma en frescos + empaque). Las elasticidades OLS permanecen invariantes porque dependen únicamente de precios y cantidades.

| Escenario | Costo Descuentos | Margen Contribución Post-Cupón (%) | Total Descuentos (BDT) | Margen Semestral (BDT) | Ahorro vs E1 (BDT) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **E1 — Línea Base Actual (S₀)** | **7.24%** *(s/ subtotal neto)* | **49.41%** *(50.64% s/ ventas netas; 51.84% pre-cupón)* | 78.843.704 | 538.085.603 | 0 BDT (Ref.) |
| **E2 — Reasignación Moderada** | **2.02%** *(s/ lista; 2.04% s/ subtotal E2)* | **53.10%** *(s/ ventas netas; 52.46% s/ subtotal; 53.67% pre-cupón)* | 23.046.530 | 593.882.777 | **+55.797.174 BDT** |
| **E3 — Óptimo LP Resuelto (Fase 5)** | **2.77%** *(31.27M: 14.15M línea + 17.12M cupón)* | **52.76%** *(s/ VN; 51.96% s/ subtotal; EBIT 26.76% = 297.03M)* | 31.271.290 | 585.658.011 | **+47.572.408 BDT** *(+35.20M EBIT)* |

> [!TIP]
> **Umbral de Quiebre de Equilibrio (9.40%):** En el análisis de sensibilidad recalibrado con el COGS auditado de Etapa 1, la demanda total tendría que contraerse más de un **9.40%** (pérdida de 469.332 unidades) para que el Escenario E2 deje de ser superior a la línea base E1; el umbral propio de E3 es **≈8.12%**. Dado que la elasticidad-precio estimada es $\beta_1 = -0.0792$, la caída real esperada es menor a **0.5%**, asegurando la viabilidad comercial y financiera de la reasignación.

### Artefactos de la Fase de Modelización
- Script ejecutable en Python: [`modelizacion_mco.py`](modelizacion_mco.py)
- Reporte ejecutivo interactivo HTML: [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html) (disponible en línea en [GitHub Pages](https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html))
- Datos panel y matrices de regresión: [`resultados_modelizacion/`](resultados_modelizacion/)

---

## 9. Estructura del Repositorio

```text
JuiceCorner-DataScience/
├── .vscode/
│   └── settings.json                                 # Perfil de conexión LocalDB para extensión mssql
├── dataset/                                          # Documentación del origen de datos
│   └── README.md                                     # Guía del dataset y política de exclusión
├── base_oficial/                                     # Fuente única de verdad auditada (Etapa 1 / S₀ + parámetros LP)
│   ├── README.md                                     # Diccionario de datos y cifras oficiales de referencia
│   ├── base_financiera_auditada.json                 # KPIs S₀ y metas S₁ en JSON estructurado
│   ├── 01..06_*.csv                                  # Insumos, recetas, costos, desempeño S₀, ER y tabla LP
│   └── auditoria/                                    # Trazabilidad y chequeos de órdenes de compra (OC)
├── Docs/                                             # Documentación organizada por materias principales
│   ├── AVANCE_POR_MATERIAS.md                        # Índice maestro: bases teóricas y avance por asignatura
│   ├── 00_Proyecto_Integrador/                       # Capítulo I, Informe Consolidado (Fases 1–5) y presentaciones
│   ├── 01_Ingenieria_Datos_DW/                       # Justificación OLTP 3FN, Decálogo DW v3.0 e Informe de cambios
│   ├── 02_Estadistica/                               # Inferencia en R (Rmd conectado al DW), ANOVA, Kruskal-Wallis, Pearson r
│   ├── 03_Modelizacion_MCO/                          # Guía matricial MCO, Documentos A/B, bases y avance
│   ├── 04_Optimizacion/                              # Bases y modelo LP simplificado resuelto (E3 — HiGHS)
│   ├── 05_Finanzas_y_Marketing/                      # Modelo financiero Excel (Etapa 1), auditoría de insumos, costos y cupones
│   ├── DW/                                           # Paquete de carga real OLTP (ZIP) y respaldos .bak (ignorados en Git)
│   ├── meth/                                         # Guías metodológicas y scripts de compilación HTML/DOCX
│   ├── RESULTADOS_CONSOLIDADOS_LOCAL.md              # Consolidado de resultados por área (también .html)
│   ├── img/                                          # Figuras técnicas de soporte (figuras 1 a 6)
│   └── visualizador_studio_preview.png               # Captura de pantalla de la plataforma SQL & BI Studio
├── SSIS/                                             # Proyecto Visual Studio SSIS (DW_JUICE_CORNER.dtsx + consultas T0–T14)
├── sql_dw/                                           # Scripts v3.0 del DW: costos, vistas por fase y controles de cuadre
├── .gitignore                                        # Exclusión de CSVs masivos, Docs/DW/, SSIS bin/obj, node_modules y temporales
├── Cargar_Datos_OLTP.ps1                             # Pipeline ETL automatizado (.NET SqlBulkCopy streaming)
├── download_kaggle_dataset.py                        # Descarga oficial del dataset vía API kagglehub
├── Ejecutar_Carga.bat                                # Lanzador batch para la carga masiva ETL
├── Crear_Backup.bat                                  # Generador y validador de copia de seguridad .BAK
├── ejecutar_sql.bat                                  # Menú interactivo CLI para inicialización y pruebas
├── index.html                                        # Visualizador interactivo web (GitHub Pages y uso local)
├── auditar_insumos_etapa1.py                         # Etapa 1 Paso 1: auditoría de insumos vs OC y mercado Dhaka
├── generar_costos_bangladesh.py                      # Etapa 1 Paso 2: costeo oficial (merma 12 % + empaque)
├── calcular_estado_resultados.py                     # Etapa 1 Paso 3: estado de resultados S0 y metas S1
├── construir_base_oficial.py                         # Constructor, validador y tabla LP para base_oficial/
├── actualizar_excel_finanzas.py                      # Etapa 1: actualización automatizada de JUICE_FIN_NOV2026.xlsx
├── modelizacion_mco.py                               # MCO descriptivo (efectos fijos, errores agrupados) + E1/E2 desde el DW
├── ejecucion_matricial_y_statsmodels.py              # Verificación matricial MCO y contraste con statsmodels
├── guia_estudio_matricial_mco.html                   # Guía interactiva del enfoque matricial MCO
├── reporte_modelizacion_mco.html                     # Reporte ejecutivo y analítico de la modelización MCO
├── optimizacion_lp_e3.py                             # Solver LP simplificado (21 variables — HiGHS) para Escenario E3
├── propuesta_optimizacion_lp_e3.html                 # Reporte interactivo de política óptima E3 y comparativa P&L
├── resultados_modelizacion/                          # Salidas MCO, Etapa 1 y política E3 LP
├── JuiceCorner_DW.sql                                # DDL del Data Warehouse dimensional (Modelo Estrella)
├── JuiceCorner_OLTP.sql                              # DDL de la base de datos transaccional (19 tablas 3FN)
└── README.md                                         # Portal de documentación centralizada del proyecto
```

---

## 10. Guía de Puesta en Marcha (Local)

### Requisitos Previos
- Microsoft SQL Server 2014 o superior (LocalDB `(localdb)\MSSQLLocalDB`, SQLEXPRESS o instancia completa). En SQL Server 2014 no existe `CREATE OR ALTER`: las vistas se crean con `DROP` + `CREATE`.
- Utilidad de línea de comandos `sqlcmd`.
- PowerShell 5.1 o superior.

### Paso 1: Inicialización con el Menú Interactivo
Ejecuta el archivo [`ejecutar_sql.bat`](ejecutar_sql.bat):
```cmd
.\ejecutar_sql.bat
```
El menú automatiza:
- Arranque del servicio LocalDB.
- Creación de la base de datos transaccional `JuiceCorner_OLTP`.
- Creación del Data Warehouse dimensional `JuiceCorner_DW`.
- Comprobación del estado de las 28 tablas.
- Apertura del Visualizador Web Interactivo (Opción 7).

### Paso 2: Carga Masiva de Datos Transaccionales
Para cargar el dataset a SQL Server:
```cmd
.\Ejecutar_Carga.bat
```

### Paso 3: Carga y Validación del Data Warehouse (v3.0)
1. Ejecutar el paquete SSIS [`SSIS/DW_JUICE_CORNER/`](SSIS/) (o, en su defecto, [`sql_dw/Completar_DW_Fases_3_a_6.sql`](sql_dw/Completar_DW_Fases_3_a_6.sql) y [`sql_dw/Vistas_DW_Fases_3_a_6.sql`](sql_dw/Vistas_DW_Fases_3_a_6.sql) sobre `JuiceCorner_DW`; también están disponibles los respaldos `.bak` en `Docs/DW/`).
2. Validar con [`sql_dw/Controles_DW.sql`](sql_dw/Controles_DW.sql) y [`sql_dw/Validacion_Costos_DW.sql`](sql_dw/Validacion_Costos_DW.sql): debe dar 0 pedidos descuadrados, cupones `26.467.393,50 BDT` y COGS `524.455.543,10 BDT`.

### Paso 4: Generación de Copia de Seguridad (.BAK)
Para crear un respaldo completo y validado de la base transaccional:
```cmd
.\Crear_Backup.bat
```

---

## 11. Normativas de Gobernanza y Calidad Aplicadas

- **ISO/IEC 25012:** Garantía de exactitud sintáctica, completitud, consistencia matemática de importes netos y trazabilidad temporal.
- **ISO 8000:** Calidad de datos maestros en clientes, productos y sucursales con identificadores naturales (`nk`) y sustitutos (`sk`).
- **DMBOK (Data Management Body of Knowledge):** Separación explícita de modelos operacionales (3FN) y analíticos (Kimball), gestión de metadatos mediante diccionario vivo y reglas de prorrateo documentadas.

---

## 12. Equipo y Créditos

- **Proyecto:** Proyecto Integrador I — 4to Semestre
- **Institución:** Licenciatura en Ciencia de Datos / Ingeniería de Sistemas — Universidad Privada del Valle
- **Caso Empresarial:** Juice Corner BD — Dhaka, Bangladesh
