# Diseño de una Política de Descuentos Alineada con la Rentabilidad por Producto, Mediante Análisis y Simulación de Escenarios, en Juice Corner BD de la Ciudad de Dhaka, Bangladesh
### Proyecto Integrador I — Ingeniería de Sistemas / Ciencia de Datos (4to Semestre)

[![Visualizador Web Interactivo](https://img.shields.io/badge/Visualizador_Web-SQL_&_BI_Analytics_Studio-10b981?style=flat&logo=githubpages&logoColor=white)](https://joseferm.github.io/JuiceCorner-DataScience/)
[![Menú Digital Interactivo](https://img.shields.io/badge/Men%C3%BA_Digital-Ilustraci%C3%B3n_Interactiva-f97316?style=flat&logo=html5&logoColor=white)](https://joseferm.github.io/JuiceCorner-DataScience/menu_digital_juice_corner/)
[![1er Lugar Feria LCD 2026](https://img.shields.io/badge/🏆_Ganadores-1.%C2%BA_Lugar_Feria_LCD_Gesti%C3%B3n_2026_(4.%C2%BA_Semestre)-eab308?style=for-the-badge)](#logro-academico-ganadores-feria-gestion-2026-lcd)
[![Presentación Final v11](https://img.shields.io/badge/Presentaci%C3%B3n_Final-17_L%C3%A1minas_(PDF)-ef4444?style=flat&logo=adobeacrobatreader&logoColor=white)](Docs/00_Proyecto_Integrador/Juice_Corner_BD_Presentacion_Final_v11.pdf)
[![Modelización Econométrica MCO](https://img.shields.io/badge/Modelizaci%C3%B3n_MCO-Reporte_Econom%C3%A9trico_Interactivo-8b5cf6?style=flat&logo=python&logoColor=white)](https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html)
[![ETL SSIS](https://img.shields.io/badge/ETL-SSIS_+_SQL_v3.0-4479A1?style=flat&logo=visualstudio&logoColor=white)](#10-guía-de-puesta-en-marcha-local)
[![Repositorio GitHub](https://img.shields.io/badge/Repositorio-JoseFerM%2FJuiceCorner--DataScience-181717?style=flat&logo=github&logoColor=white)](https://github.com/JoseFerM/JuiceCorner-DataScience)
[![Calidad y Gobernanza](https://img.shields.io/badge/Calidad-ISO_8000_|_DMBOK_|_ISO_25012-f59e0b?style=flat&logo=checkmarx&logoColor=white)](#11-normativas-de-gobernanza-y-calidad-aplicadas)

---

<a id="logro-academico-ganadores-feria-gestion-2026-lcd"></a>
## 🏆 Logro Académico — Ganadores 1.º Lugar | Feria Gestión 2026 (LCD · 4.º Semestre)

> [!TIP]
> **Proyecto Ganador del 1.º Lugar en la Feria Académica Gestión 2026 — Licenciatura en Ciencia de Datos (LCD, 4.º Semestre).**
> El jurado evaluó la integración completa de ingeniería de datos (Data Warehouse Kimball v3.0 sobre 1.000.000 de órdenes), inferencia estadística, modelización econométrica (MCO), programación lineal (HiGHS), tablero ejecutivo de KPIs y la experiencia comercial interactiva del menú digital.

<p align="center">
  <img src="Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.png" alt="Banner Oficial de la Feria Gestión 2026 — Juice Corner BD (1.º Lugar LCD 4.º Semestre)" width="760"/>
</p>

| Entregable Destacado de la Defensa | Acceso Directo |
| :--- | :--- |
| **Informe Final (Versión Jurado)** | [Leer en PDF](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.pdf) · [Descargar DOCX](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.docx) |
| **Presentación Final de Defensa (v11 — 17 láminas)** | [Ver / Descargar PDF](Docs/00_Proyecto_Integrador/Juice_Corner_BD_Presentacion_Final_v11.pdf) |
| **Menú Digital Interactivo (Carta 20 Productos)** | [Abrir en línea (GitHub Pages)](https://joseferm.github.io/JuiceCorner-DataScience/menu_digital_juice_corner/) · [Descargar `.zip`](menu_digital_juice_corner.zip) |
| **Visualizador Web SQL & BI Analytics Studio** | [Abrir en línea (GitHub Pages)](https://joseferm.github.io/JuiceCorner-DataScience/) |
| **Banner Oficial de la Feria (120×80 cm)** | [Imagen `.png`](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.png) · [Arte de impresión `.pdf`](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.pdf) |
| **Guía Power BI — Tablero de KPI (Fase 6)** | [Descargar `.docx`](Docs/00_Proyecto_Integrador/Guia_Power_BI_Tablero_KPI_Fase6.docx) |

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
  │          NIVEL 2: INFORME FINAL CONSOLIDADO VIGENTE (FASES 1 A 6)      │
  │   Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.docx       │
  │   - Documento consolidado (Caps. I–VI): Fases 1 a 6 (DW, R, MCO, LP)   │
  │   - Evidencias numéricas, validación de hipótesis, MCO, LP E3 y BI     │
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
│   ETL: SSIS/DW_JUICE_CORNER/ y sql_dw/ (scripts v3.0)                  │
│   Visualizador: index.html (GitHub Pages y uso local)                  │
│   Econometría & LP: Docs/03_Modelizacion_MCO/modelizacion_mco.py,      │
│                     Docs/04_Optimizacion/optimizacion_lp_e3.py         │
  │   Resultados: resultados_modelizacion/ (MCO, Etapa 1 y política E3 LP) │
  └────────────────────────────────────────────────────────────────────────┘
```

> [!IMPORTANT]
> **Documentos Oficiales Clave:**
> 1. **Cima y Marco Metodológico:** [`Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md`](Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.md) (y [`Capitulo_I_Marco_Introductorio_Limpio.html`](Docs/00_Proyecto_Integrador/Capitulo_I_Marco_Introductorio_Limpio.html)) define la formulación académica, el árbol del problema, las hipótesis y los objetivos específicos OE1 a OE6.
> 2. **Informe Final Consolidado Vigente (Fases 1 a 6):** [`Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.pdf`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.pdf) (versión jurado en [`.pdf`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.pdf) y [`.docx`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD_Jurado.docx)) junto con las fuentes [`Informe_Final_Juice_Corner_BD.md`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.md) ([`.docx`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.docx) / [`.html`](Docs/00_Proyecto_Integrador/Informe_Final_Juice_Corner_BD.html)), que agrupan las evidencias y resultados de las Fases 1 a 6; [`Informe_Consolidado_Fases_1_a_4.md`](Docs/00_Proyecto_Integrador/Informe_Consolidado_Fases_1_a_4.md) se conserva como antecedente de Fases 1–4.
> 3. **Avance y Bases por Materia:** [`Docs/AVANCE_POR_MATERIAS.md`](Docs/AVANCE_POR_MATERIAS.md) centraliza el estado de avance y fundamentos teóricos por asignatura (Ingeniería de Datos, Estadística, Modelización MCO, Optimización y Finanzas/Marketing).
> 4. **Base Financiera Etapa 1 (Base Oficial Única):** [`base_oficial/`](base_oficial/README.md) centraliza los datos auditados y modificados (45 insumos, 20 recetas con merma/empaque, COGS oficial, $S_0$, parámetros LP y respaldos de auditoría), sincronizados mediante [`construir_base_oficial.py`](Docs/DW/construir_base_oficial.py). Se complementa con [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](Docs/05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md) y [`JUICE_FIN_NOV2026.xlsx`](Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx).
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
2. **OE2. Construir** un repositorio dimensional Data Warehouse (esquema estrella con 1 tabla de hechos `FACT_VENTAS` y 8 dimensiones) que garantice consolidación, gobernanza e integridad contable sin descuadres.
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
| **Umbral de caída de volumen** | Caída de unidades a partir de la cual el escenario incumple ventas netas ($\ge S_0$) o margen ($\ge S_0$) | — | **Mayor que la caída real (piloto)**<br>E2: **4,46 %** VN / **8,43 %** margen<br>E3: **4,29 %** VN / **8,12 %** margen | Fase 4 / Fase 5 (OE4 / OE5) |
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
| **Fase 4 — Modelización MCO** | Modelización Empresarial I | **Actualizada al DW (v3.0)** (`modelizacion_mco.py` lee `v_panel_diario`/`v_producto_s0`, 19.200 obs con efectos fijos de producto, declara no identificable $\beta_1$, calcula umbrales E2/E3 y escribe E2 en `FACT_ESCENARIO`) |
| **Etapa 1 — Base financiera** | Dirección Financiera | **Completada** (COGS, estado de resultados y metas $S_1$) |
| **Fase 5 — Optimización y marketing** | Optimización Empresarial I · Dirección de Marketing | **Optimización completada** (LP E3 con restricción directa $\ge 51{,}75\%$ VN, HiGHS, rango seguro `4,00 %–11,18 %`); Marketing pendiente de cierre operativo |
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
- **Pipeline ETL (SSIS + SQL v3.0):** La carga del DW se realiza mediante el proyecto SSIS [`SSIS/DW_JUICE_CORNER/`](SSIS/) (`DW_JUICE_CORNER.dtsx`, 14 tareas T0–T14 documentadas en [`SSIS_JuiceCorner_DW_consultas.sql`](SSIS/SSIS_JuiceCorner_DW_consultas.sql)) sobre `JuiceCorner_OLTP` y `JuiceCorner_DW` restaurados en la misma instancia, y scripts SQL v3.0 en [`sql_dw/`](sql_dw/README.md) (`Completar_DW_Fases_3_a_6.sql`, `Vistas_DW_Fases_3_a_6.sql`, `Controles_DW.sql`, `Validacion_Costos_DW.sql`).
- **Vistas de Lectura por Fase (7):** `v_kpi_s0`, `v_producto_s0`, `v_panel_diario` (19.200 filas, 160 días completos), `v_pedido`, `v_cupones_cumplimiento`, `v_cliente_segmento` y `v_escenarios`.
- **Validación (03/12/2026):** 0 pedidos descuadrados, 0 claves huérfanas, COGS `524.455.543,10 BDT`, margen bruto post-cupón `538.085.603,40 BDT` (`50,64 %` de ventas netas).

### Fase 3: Análisis Estadístico e Inferencia en R (OE3 - Migrada al DW)
- **Homogeneidad de Demanda:** ANOVA ($F = 0,70, p = 0,819$) y Kruskal-Wallis ($p = 0,908$) descartan diferencias de venta entre productos. Coeficiente $V$ de Cramér entre 0,0025 y 0,0077 demuestra que la mezcla es independiente de sucursal, canal o fecha.
- **Concentración del Desgaste Promocional:** Con el COGS real auditado de Etapa 1, el **71,4 % del descuento de línea** (37,41 millones de BDT) se concentra en los 6 productos con descuento fuera del Tramo 3 (margen a lista `< 60 %`), erosionando la rentabilidad sin justificación de demanda.
- **Infracción de Cupones:** 94,4 % de órdenes de `EID50` fuera de vigencia; 18,7 % de `VIP100` bajo el monto mínimo; y pérdida neta de **−42,12 BDT por orden con cupón** (cupón medio 68,48 BDT).
- **Entregables en R:** [`Fase3_Analisis_Estadistico_JuiceCorner.Rmd`](Docs/02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.Rmd) (ya conectado a `JuiceCorner_DW` vía ODBC) y reporte compilado [`Fase3_Analisis_Estadistico_JuiceCorner.html`](Docs/02_Estadistica/Fase3_Analisis_Estadistico_JuiceCorner.html).

### Fase 4: Modelización Econométrica MCO (Actualizada a DW v3.0)
- **Versión DW v3.0 ([`modelizacion_mco.py`](Docs/03_Modelizacion_MCO/modelizacion_mco.py)):** Lee `v_panel_diario`, `v_producto_s0`, `DIM_PRODUCTO` y `PARAM_FINANCIEROS` desde `JuiceCorner_DW` (con respaldo `--csv`), verifica identificación de precio/descuento dentro de cada producto (variación nula: la elasticidad-precio no es identificable con estos datos), estima modelos descriptivos con efectos fijos de producto y errores agrupados CR1 en 20 clústeres (`19.200` observaciones, `160` días completos; Modelo A $R^2 = 0,519$, Modelo B $R^2 = 0,008$), simula E1 y E2 con la regla oficial por tramo (`EXCLUIR_PROMO`: 0 %, `LIMITAR_PROMO`: 25 %, `PROMOVER`: 50 %; cupones al 20 % → descuento `2,60 %`, margen `52,84 %` s/ VN, umbrales `4,46 %` VN / `8,43 %` margen) y escribe E2 en `dbo.FACT_ESCENARIO`.
- **Referencia histórica (panel `19.440` obs sin efectos fijos):** Documentada en [`ejecucion_matricial_y_statsmodels.py`](Docs/03_Modelizacion_MCO/ejecucion_matricial_y_statsmodels.py), [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html) e [`index.html`](index.html) ($\beta_1 = -0,0792$, $\delta_1 = +0,2009$, E2 `2,02 %` / `+55,80M BDT` / `9,40 %`).

### Etapa 1: Base Financiera al Detalle (OE1 / OE6 - Completada)
- **Auditoría de insumos:** 20/20 insumos originales coinciden con las OC; 18 validados y 2 berries corregidos (Strawberries 350 BDT/kg; Blueberries 950 BDT/kg como pulpa B2B). Catálogo de 45 insumos con fuente y nivel de evidencia A/B/C.
- **COGS oficial:** 20 recetas cerradas con 12 % de merma fresca y empaque 7/12 BDT; COGS real **524.455.543 BDT**; margen bruto pre-cupón **51,84 %** y post-cupón **49,41 %** del subtotal neto (**50,64 %** de ventas netas).
- **Estado de resultados $S_0$:** ventas netas **1.062.541.147 BDT**; OPEX 26 % (16 + 2 + 2 + 6); EBIT **261.824.905 BDT** (24,64 % de ventas netas); punto de equilibrio **545.523.532 BDT / 2.564.697 unidades**.
- **Meta $S_1$:** descuentos ≤5,00 %; margen bruto post-cupón ≥51,75 % s/ ventas netas; caída de volumen < umbral de equilibrio; 0 productos <45 % en promoción. El EBIT se reporta (26,76 % en E3), no se fija como meta independiente.
- **Scripts y Entregables:** [`auditar_insumos_etapa1.py`](Docs/05_Finanzas_y_Marketing/auditar_insumos_etapa1.py), [`generar_costos_bangladesh.py`](Docs/DW/generar_costos_bangladesh.py), [`calcular_estado_resultados.py`](Docs/05_Finanzas_y_Marketing/calcular_estado_resultados.py), [`actualizar_excel_finanzas.py`](Docs/05_Finanzas_y_Marketing/actualizar_excel_finanzas.py), [`JUICE_FIN_NOV2026.xlsx`](Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) (hojas `products`, `ingredients`, `Estado_Resultados`, `Supuestos`), [`BASES_Y_AVANCE_FINANZAS_MARKETING.md`](Docs/05_Finanzas_y_Marketing/BASES_Y_AVANCE_FINANZAS_MARKETING.md), [`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](Docs/05_Finanzas_y_Marketing/ETAPA1_PASO1_AUDITORIA_INSUMOS.md) y tablas en [`resultados_modelizacion/`](resultados_modelizacion/).

---

## 5. Cierre Estratégico: Optimización Lineal y Gobernanza (Fase 5 — OE5 y OE6 — Completada)

### A. Dimensión de Marketing y Blindaje de Canasta (OE6)
- **Blindaje y Gobernanza de Cupones:** Bloqueo automático de redenciones fuera de vigencia y aplicación estricta de cupos por cliente.
- **Condicionamiento Selectivo de Canasta:** Restricción de cupones para excluir productos de margen vulnerable (< 45 %) y focalizarlos en líneas altamente rentables (≥ 60 %).
- **Umbrales Mínimos Dinámicos:** Configuración de montos mínimos de compra que garanticen rentabilidad incremental real.
- **Transición a Descuentos Estacionales:** Supresión de descuentos de línea estáticos en productos de bajo margen.

### B. Dimensión Financiera y Programación Lineal (Fase 5 — OE5 / OE6 — Resuelta)
- **Modelo de Optimización Lineal LP (21 variables — HiGHS):** Formulado a volumen constante como caso base y resuelto sobre `base_oficial/` en [`optimizacion_lp_e3.py`](Docs/04_Optimizacion/optimizacion_lp_e3.py) (`scipy.optimize.linprog(..., method="highs")`) con restricción directa del piso oficial ($Z \ge 0{,}5175 \cdot \text{Ventas Netas}$, cumplida con 11,17M BDT de holgura) manteniendo precios de lista y carta comercial; el riesgo de caída de volumen se acota contra los umbrales de equilibrio de E3 (**4,29 %** en ventas netas y **8,12 %** en margen total, medibles en piloto con grupo de control).
- **Resultados E3 verificados:** reduce el costo total de descuentos de **7,24 % a 2,77 %** (`31,27M BDT`), eleva el margen bruto post-cupón a **52,76 %** s/ ventas netas (**51,96 %** s/ subtotal como referencia; `585,66M BDT`, **`+47,57M`** vs $S_0$), reporta un EBIT de **26,76 %** (`297,03M BDT`, **`+35,20M`**) y lleva la alineación descuento–margen a **$r = +0,8958$** ($p < 0,0001$).
- **Análisis de sensibilidad (`PROMOVER`, rango seguro 4,00 %–11,18 %):** en [`sensibilidad_promover_e3.csv`](resultados_modelizacion/sensibilidad_promover_e3.csv), la rebaja de los 7 productos `PROMOVER` puede subir de **4,00 %** (máximo margen) hasta **11,18 %** cumpliendo todas las metas (en `11,18 %`, el descuento total queda en `4,93 %`, el margen alcanza exactamente `51,75 %` s/ VN y las ventas netas suben a `1.086,96M BDT`).
- **Documentación y Reporte:** [`BASES_Y_AVANCE_OPTIMIZACION.md`](Docs/04_Optimizacion/BASES_Y_AVANCE_OPTIMIZACION.md), [`propuesta_optimizacion_lp_e3.html`](propuesta_optimizacion_lp_e3.html), [`politica_descuentos_e3.csv`](resultados_modelizacion/politica_descuentos_e3.csv), [`estado_resultados_e3.csv`](resultados_modelizacion/estado_resultados_e3.csv) y [`sensibilidad_promover_e3.csv`](resultados_modelizacion/sensibilidad_promover_e3.csv).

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
- **Modelización Econométrica MCO & Optimización LP (Fase 4 & 5):** Reportes interactivos y tableros para análisis de demanda y simulación de escenarios: E1 (`538,09M BDT`), E2 vigente desde el DW (`587,65M BDT`, `+49,56M BDT`, `2,60 %` desc., `52,84 %` VN, umbrales `4,46 %` VN / `8,43 %` margen) y E3 LP resuelto con HiGHS (`585,66M BDT`, `+47,57M`, EBIT `297,03M`, `2,77 %` desc., umbrales `4,29 %` VN / `8,12 %` margen, rango seguro `4,00 %–11,18 %` en `PROMOVER`). Disponibles en [`propuesta_optimizacion_lp_e3.html`](propuesta_optimizacion_lp_e3.html), [`reporte_modelizacion_mco.html`](reporte_modelizacion_mco.html) e [`index.html`](index.html) *(nota: los dos últimos conservan la referencia histórica sin efectos fijos hasta su próxima sincronización)*.
- **Diccionario de Tablas Completo (28 Tablas):** Especificación campo a campo de las 19 tablas del OLTP y las 9 tablas del Data Warehouse.
- **Laboratorio y Gráficos SQL:** Consultas analíticas predefinidas para validar ventas por mes, ranking de productos y cuadres contables.
- **Cadenas de Conexión:** Snippets listos para conectar Excel, Power BI, Python (pyodbc, SQLAlchemy) y Node.js.
- **Acceso Local:** Abrir directamente [`index.html`](index.html) en el navegador (sin servidor adicional) o publicarlo en GitHub Pages.
- **Despliegue en la Nube (GitHub Pages):**
  * **Visualizador Web Principal (Menú Lateral Vertical):** [https://joseferm.github.io/JuiceCorner-DataScience/](https://joseferm.github.io/JuiceCorner-DataScience/)
  * **Reporte Autónomo de Modelización MCO:** [https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html](https://joseferm.github.io/JuiceCorner-DataScience/reporte_modelizacion_mco.html)
  * **Propuesta y Resultados Optimización LP (E3):** [https://joseferm.github.io/JuiceCorner-DataScience/propuesta_optimizacion_lp_e3.html](https://joseferm.github.io/JuiceCorner-DataScience/propuesta_optimizacion_lp_e3.html)
  * **Explicación y Comparativa Financiera (S0 Auditado):** [https://joseferm.github.io/JuiceCorner-DataScience/Docs/05_Finanzas_y_Marketing/explicacion_resultados_financieros.html](https://joseferm.github.io/JuiceCorner-DataScience/Docs/05_Finanzas_y_Marketing/explicacion_resultados_financieros.html)
  * **Menú Digital Interactivo (Ilustración de Carta — 1.º Lugar Feria LCD 4.º Semestre):** [Ver en línea (GitHub Pages)](https://joseferm.github.io/JuiceCorner-DataScience/menu_digital_juice_corner/) · [Versión local (`menu_digital_juice_corner/index.html`)](menu_digital_juice_corner/index.html) · [Descargar paquete portable (`menu_digital_juice_corner.zip`)](menu_digital_juice_corner.zip)
  * **Presentación Final de Defensa (v11 — 17 láminas):** [`Docs/00_Proyecto_Integrador/Juice_Corner_BD_Presentacion_Final_v11.pdf`](Docs/00_Proyecto_Integrador/Juice_Corner_BD_Presentacion_Final_v11.pdf)
  * **Banner de la Feria (120×80 cm):** [Ver imagen (`.png`)](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.png) · [Descargar arte de impresión (`.pdf`)](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.pdf)
  * **Guía Power BI — Tablero de KPI (Fase 6):** [`Docs/00_Proyecto_Integrador/Guia_Power_BI_Tablero_KPI_Fase6.docx`](Docs/00_Proyecto_Integrador/Guia_Power_BI_Tablero_KPI_Fase6.docx)

> [!TIP]
> **Reconocimiento en Feria Académica:** El **Menú Digital Interactivo** ([ver online](https://joseferm.github.io/JuiceCorner-DataScience/menu_digital_juice_corner/) | [descargar `.zip`](menu_digital_juice_corner.zip)) y el **Banner de la Feria 120×80 cm** ([`.png`](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.png) | [`.pdf`](Docs/00_Proyecto_Integrador/Banner_Juice_Corner_120x80cm.pdf)) ilustraron la propuesta comercial de Juice Corner BD durante la defensa con la que el proyecto obtuvo el **1.º lugar en la Feria de Ciencia de Datos (LCD — 4.º Semestre)**.

---

## 7. Arquitectura Global del Sistema

```mermaid
flowchart TD
    subgraph S1["1. Fuentes de Datos (Raw / Kaggle)"]
        CSV["Archivos CSV Transaccionales<br/>(37 entidades, >1.2 GB)"]
        PY["Docs/DW/download_kaggle_dataset.py<br/>(kagglehub API)"]
    end

    subgraph S2["2. Motor Transaccional (JuiceCorner_OLTP)"]
        direction TB
        OLTP_CORE["19 Tablas Relacionales (3FN)<br/>• orders, order_items, payments<br/>• deliveries, delivery_tracking<br/>• products, categories, stock<br/>• customers, dining_tables"]
    end

    subgraph S3["3. Carga Transaccional y Respaldos"]
        BAK["Respaldos .bak / Docs/DW/<br/>(OLTP y DW)"]
        DDL["JuiceCorner_OLTP.sql / JuiceCorner_DW.sql"]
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
    BAK --> OLTP_CORE
    DDL --> OLTP_CORE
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

## 8. Fase Econométrica: Modelización MCO, Identificación y Simulación de Escenarios

Como parte de **Modelización Empresarial I (4to Semestre LCD)**, se construyó en [`modelizacion_mco.py`](Docs/03_Modelizacion_MCO/modelizacion_mco.py) un modelo econométrico log-lineal estimado por **Mínimos Cuadrados Ordinarios (MCO)** directamente desde las vistas de `JuiceCorner_DW` (`v_panel_diario`, `v_producto_s0`), con **efectos fijos por producto** y errores estándar agrupados por producto (**CR1**, 20 clústeres).

### Ecuación Econométrica Log-Lineal (DW v3.0 — Efectos Fijos de Producto)
$$\ln(Q_{it}) = \alpha_i + \delta \text{Delivery}_{it} + \gamma_2 \text{Gulshan}_{it} + \gamma_3 \text{Banani}_{it} + \beta_3 \text{Cupón}_{it} + \theta \text{FinDeSemana}_t + u_{it}$$

Donde:
- $\ln(Q_{it})$: Logaritmo natural de las unidades físicas demandadas del producto $i$ en la celda de día $t$, sucursal y canal (Modelo A; el Modelo B usa $\ln(\text{unidades por pedido})$).
- $\alpha_i$: Efecto fijo del producto $i$ (20 productos; uno de referencia).
- $\text{Delivery}_{it}$: Variable dummy (1 = Delivery a domicilio, 0 = Salón presencial `dine_in`).
- $\text{Gulshan}_{it}, \text{Banani}_{it}$: Dummies territoriales (referencia: Dhanmondi).
- $\text{Cupón}_{it}$: Intensidad porcentual media de cupones en la celda.
- $\text{FinDeSemana}_t$: Dummy de viernes o sábado.

> **Prueba de identificación ($\beta_1$ y descuento de línea):** Dentro de cada producto en $S_0$, la desviación máxima del precio es **0,00 BDT** (`precio_identificable: false`) y la de la tasa de descuento de línea es **0,00** (`descuento_identificable: false`, absorbidas por $\alpha_i$). En consecuencia, **la elasticidad-precio no es identificable con estos datos** y el modelo cumple un rol descriptivo; la respuesta real de volumen se acota mediante umbrales de equilibrio y debe medirse en el piloto con grupo de control.

### Resultados de la Estimación MCO desde el DW (`modelizacion_mco.py`)
- **Observaciones del Panel Balanceado:** **19.200** (20 productos × **160 días completos** × 3 sucursales × 2 canales; excluye los días parciales inicial y final).
- **Bondad de Ajuste (`mco_diagnosticos.json`):** Modelo A $R^2 = 0,519$ ($R^2$ solo delivery $= 0,518$); Modelo B $R^2 = 0,008$.
- **Motor Comercial Delivery ($\delta = +0,2003$, $p < 0,001$):** El canal `delivery` genera un **+22,2 % más volumen** que el salón presencial ($e^{0,2003} - 1$).
- **Efecto Negativo de Cupones ($\beta_3 = -0,0094$, $p = 0,0014$ en Modelo A; $-0,0078$, $p = 0,0003$ en Modelo B):** Mayor intensidad de cupón se asocia a menor volumen por celda y por pedido, consistente con canibalización sin expansión de demanda.
- **Homogeneidad Territorial ($\gamma_{\text{suc2}} = -0,0026, p = 0,082$; $\gamma_{\text{suc3}} = -0,0028, p = 0,041$):** Efectos económicamente despreciables ($< 0,3\%$), sin justificación para discriminar precios por sucursal.
- **Fin de semana ($\theta = +0,0031$, $p = 0,025$):** Efecto marginal muy pequeño ($+0,3\%$).
- **Diagnósticos (`mco_diagnosticos.json`):** Jarque-Bera $= 103,32$ ($p < 0,001$; asimetría leve $-0,172$, curtosis en exceso $0,105$, inferencia asintótica válida con $n = 19.200$); dependencia intraclúster tratada con errores agrupados **CR1**. *(La formulación pooled histórica de `19.440` observaciones sin efectos fijos —$\beta_1 = -0,0792$, $R^2 = 0,369$, Breusch-Pagan $p = 0,014$, VIF $= 2,73$— se conserva solo como referencia en [`ejecucion_matricial_y_statsmodels.py`](Docs/03_Modelizacion_MCO/ejecucion_matricial_y_statsmodels.py)).*

### Simulación de Escenarios y Umbrales de Tolerancia (COGS Auditado Etapa 1)
> **Nota de integración:** [`modelizacion_mco.py`](Docs/03_Modelizacion_MCO/modelizacion_mco.py) y [`optimizacion_lp_e3.py`](Docs/04_Optimizacion/optimizacion_lp_e3.py) consumen el COGS unitario oficial de Etapa 1 ([`productos_oficiales_s0.csv`](resultados_modelizacion/productos_oficiales_s0.csv): ingredientes + 12 % de merma en frescos + empaque).

| Escenario | Costo Descuentos (s/ subtotal) | Margen Post-Cupón (% s/ VN) | Total Descuentos (BDT) | Margen Semestral (BDT) | Ahorro vs E1 (BDT) | Umbral VN / Margen |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **E1 — Línea Base Actual (S₀)** | **7,24 %** | **50,64 %** *(49,41 % s/ subt.; 51,84 % pre-cupón)* | 78.843.704 | 538.085.603 | 0 BDT (Ref.) | — |
| **E2 — Reasignación Moderada** | **2,60 %** | **52,84 %** *(52,20 % s/ subt.; 53,41 % pre-cupón)* | 29.282.195 | 587.647.112 | **+49.561.508 BDT** | **4,46 %** VN / **8,43 %** margen |
| **E3 — Óptimo LP Resuelto (Fase 5)** | **2,77 %** *(14,15M línea + 17,12M cupón)* | **52,76 %** *(51,96 % s/ subt.; EBIT 26,76 % = 297,03M)* | 31.271.291 | 585.658.016 | **+47.572.413 BDT** *(+35,20M EBIT)* | **4,29 %** VN / **8,12 %** margen |

> [!TIP]
> **Umbrales de Equilibrio y Rango Seguro de Piloto (4,00 %–11,18 %):** Al no ser identificable la elasticidad-precio con los datos históricos, la viabilidad de cada escenario frente a caídas de volumen se evalúa mediante sus umbrales exactos ([`umbrales_volumen_e1_e2_e3.csv`](resultados_modelizacion/umbrales_volumen_e1_e2_e3.csv)): en **E2**, el criterio más estricto es **4,46 %** para ventas netas (**8,43 %** para margen); en **E3**, **4,29 %** para ventas netas (**8,12 %** para margen). Además, [`sensibilidad_promover_e3.csv`](resultados_modelizacion/sensibilidad_promover_e3.csv) demuestra que el descuento de los 7 productos `PROMOVER` puede variar dentro del rango seguro **4,00 % a 11,18 %** cumpliendo todas las metas $S_1$.

### Artefactos de la Fase de Modelización
- Script ejecutable en Python: [`modelizacion_mco.py`](Docs/03_Modelizacion_MCO/modelizacion_mco.py)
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
│   ├── 00_Proyecto_Integrador/                       # Capítulo I, Informe Final Jurado (.pdf/.docx), Presentación Final v11, Banner 120×80 y Guía Power BI
│   ├── 01_Ingenieria_Datos_DW/                       # Justificación OLTP 3FN, Decálogo DW v3.0 e Informe de cambios
│   ├── 02_Estadistica/                               # Inferencia en R (Rmd conectado al DW), ANOVA, Kruskal-Wallis, Pearson r
│   ├── 03_Modelizacion_MCO/                          # modelizacion_mco.py, ejecucion_matricial_y_statsmodels.py, guía matricial y Documentos A/B
│   ├── 04_Optimizacion/                              # optimizacion_lp_e3.py, bases y modelo LP simplificado (E3 — HiGHS)
│   ├── 05_Finanzas_y_Marketing/                      # Etapa 1: auditoría, costos, estado de resultados, Excel y scripts
│   ├── DW/                                           # construir_base_oficial.py, download_kaggle_dataset.py, generar_costos_bangladesh.py y respaldos .bak (ignorados en Git)
│   ├── meth/                                         # Guías metodológicas y scripts de compilación HTML/DOCX
│   ├── RESULTADOS_CONSOLIDADOS_LOCAL.md              # Consolidado de resultados por área (también .html)
│   ├── img/                                          # Figuras técnicas de soporte (figuras 1 a 7)
│   └── visualizador_studio_preview.png               # Captura de pantalla de la plataforma SQL & BI Studio
├── menu_digital_juice_corner/                        # Menú digital interactivo de la carta (1.º lugar Feria LCD 4.º Semestre)
├── menu_digital_juice_corner.zip                     # Paquete portable descargable del menú digital interactivo
├── SSIS/                                             # Proyecto Visual Studio SSIS (DW_JUICE_CORNER.dtsx + consultas T0–T14)
├── sql_dw/                                           # Scripts v3.0 del DW: costos, vistas por fase y controles de cuadre
├── .gitignore                                        # Exclusión de CSVs masivos, Docs/DW/, SSIS bin/obj, node_modules y temporales
├── index.html                                        # Visualizador interactivo web (GitHub Pages y uso local)
├── guia_estudio_matricial_mco.html                   # Guía interactiva del enfoque matricial MCO
├── reporte_modelizacion_mco.html                     # Reporte ejecutivo y analítico de la modelización MCO
├── propuesta_optimizacion_lp_e3.html                 # Reporte interactivo de política óptima E3 y comparativa P&L
├── resultados_modelizacion/                          # Salidas MCO (DW v3.0), Etapa 1, umbrales E1–E3 y política/sensibilidad E3 LP
├── JuiceCorner_DW.sql                                # DDL del Data Warehouse dimensional (Modelo Estrella)
├── JuiceCorner_OLTP.sql                              # DDL de la base de datos transaccional (19 tablas 3FN)
└── README.md                                         # Portal de documentación centralizada del proyecto
```

---

## 10. Guía de Puesta en Marcha (Local)

### Requisitos Previos
- Microsoft SQL Server 2014 o superior (LocalDB `(localdb)\MSSQLLocalDB`, SQLEXPRESS o instancia completa). En SQL Server 2014 no existe `CREATE OR ALTER`: las vistas se crean con `DROP` + `CREATE`.
- Utilidad de línea de comandos `sqlcmd` (o SQL Server Management Studio).
- Visual Studio con la extensión *SQL Server Integration Services Projects* para ejecutar el paquete SSIS.

### Paso 1: Inicialización de las Bases de Datos
Crear el OLTP y el DW a partir de los DDL (o restaurar los respaldos `.bak` de `Docs/DW/`):
```cmd
sqlcmd -S "(localdb)\MSSQLLocalDB" -E -i JuiceCorner_OLTP.sql
sqlcmd -S "(localdb)\MSSQLLocalDB" -E -i JuiceCorner_DW.sql
```

### Paso 2: Carga y Validación del Data Warehouse (v3.0)
1. Restaurar `JuiceCorner_OLTP` y `JuiceCorner_DW` en la misma instancia (respaldos `.bak` en `Docs/DW/`, ignorados en Git).
2. Ejecutar el paquete SSIS [`SSIS/DW_JUICE_CORNER/`](SSIS/README.md) (`DW_JUICE_CORNER.dtsx`, tareas T0–T14). Alternativamente, aplicar [`sql_dw/Completar_DW_Fases_3_a_6.sql`](sql_dw/Completar_DW_Fases_3_a_6.sql) y [`sql_dw/Vistas_DW_Fases_3_a_6.sql`](sql_dw/Vistas_DW_Fases_3_a_6.sql) sobre `JuiceCorner_DW`.
3. Validar con [`sql_dw/Controles_DW.sql`](sql_dw/Controles_DW.sql) y [`sql_dw/Validacion_Costos_DW.sql`](sql_dw/Validacion_Costos_DW.sql): debe dar 0 pedidos descuadrados, cupones `26.467.393,50 BDT` y COGS `524.455.543,10 BDT`.

### Paso 3: Copia de Seguridad (.BAK)
Generar el respaldo desde SQL Server Management Studio o con `BACKUP DATABASE ... WITH CHECKSUM`; los respaldos de referencia se conservan en `Docs/DW/`.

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
