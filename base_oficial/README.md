# Base Oficial Auditada — Juice Corner BD (Etapa 1 / S0)

Esta carpeta contiene la **fuente única de verdad (Single Source of Truth)** con los datos **auditados, corregidos y consolidados** del proyecto **Juice Corner BD** (Dhaka, Bangladesh).

El dataset transaccional original de Kaggle (`../dataset/`) se conserva intacto como respaldo histórico de las 1.000.000 de órdenes (2.498.660 líneas, 162 días: `11/01/2026` al `21/06/2026`). Sobre ese universo se ejecutó la **Auditoría Etapa 1**, corrigiendo precios atípicos de insumos, completando ingredientes faltantes en recetas, incorporando merma fresca (12 %) y empaque mayorista B2B, y recalculando el COGS, los márgenes por producto y el Estado de Resultados $S_0$.

> **Regla de trabajo:** Todo análisis posterior (Optimización Lineal PuLP / Escenario E3, Marketing y Reglas de Cupones, Finanzas, Reportes BI o R) debe leer sus parámetros de costos, insumos, recetas y márgenes **exclusivamente desde `base_oficial/`**.

---

## Estructura de Archivos

| Archivo | Descripción | Clave Primaria | Filas |
|---|---|---|---|
| `01_insumos_catalogo.csv` | Catálogo maestro de insumos en BDT (Dhaka): 18 originales validados, 2 berries corregidos (`Strawberries` 350, `Blueberries` 950), 23 insumos nuevos (IDs 21–43) y 2 empaques (IDs 44–45) con fuente y nivel de evidencia (A/B/C). | `ingredient_id` | 45 |
| `02_recetas_productos.csv` | Recetario oficial desglosado para los 20 productos: cantidad por porción, costo por línea, merma fresca del 12 % (`ingredient_id = 0`) y empaque (7 BDT bebida / 12 BDT comida). | `(product_id, ingredient_id, tipo_linea)` | 112 |
| `03_costos_y_margenes_productos.csv` | Estructura unitaria de costos y márgenes por producto: costo original vs. COGS auditado, `food_cost_pct`, margen a precio de lista, margen efectivo y `tramo_margen`. | `product_id` | 20 |
| `04_productos_oficiales_s0.csv` | Desempeño real $S_0$ por producto: unidades vendidas, subtotal neto, descuentos de línea, COGS total, margen bruto en BDT y participación en unidades/margen. | `product_id` | 20 |
| `05_estado_resultados_s0.csv` | Estado de resultados consolidado $S_0$ (ventas brutas, descuentos de línea, cupones, ventas netas, COGS auditado, OPEX 26 %, EBIT y punto de equilibrio). | `concepto` | 12 |
| `06_parametros_optimizacion_lp.csv` | Tabla consolidada lista para Optimización Lineal (`PuLP` / Escenario E3): precios, COGS, márgenes, ventas $S_0$ y cotas operativas de descuento por tramo (`d_min_sugerido`, `d_max_sugerido`). | `product_id` | 20 |
| `base_financiera_auditada.json` | Parámetros globales, KPIs observados $S_0$ y metas $S_1$ en formato JSON estructurado para consumo programático. | — | — |
| `auditoria/auditoria_insumos_originales.csv` | Trazabilidad de la auditoría de los 20 insumos originales contra las órdenes de compra (OC). | `ingredient_id` | 20 |
| `auditoria/chequeos_calidad_oc.csv` | Resultado de los 6 chequeos de integridad sobre las órdenes de compra del dataset. | `chequeo` | 6 |
| `auditoria/impacto_correcciones_recetas.csv` | Impacto aislado del ajuste de precios de `Strawberries` y `Blueberries` sobre las recetas originales. | `(ingredient_id, product_id)` | 3 |

---

## Cifras Clave de Referencia ($S_0$ Auditado)

- **Período base $S_0$ (Situación actual):** 162 días (`11/01/2026` – `21/06/2026`), **1.000.000** órdenes, **4.995.377** unidades.
- **Ventas brutas a precio de lista:** `1.141.384.850,00 BDT`
- **Descuentos totales ($S_0$):** `78.843.703,50 BDT` (**7,24 %** del subtotal neto)
  - Rebajas en productos (descuentos de línea): `52.376.310,00 BDT` (4,81 % del subtotal neto)
  - Cupones a nivel orden: `26.467.393,50 BDT` (2,43 % del subtotal neto)
- **Subtotal neto (base $S_0$):** `1.089.008.540,00 BDT`
- **Ventas netas (post-cupón):** `1.062.541.146,50 BDT`
- **Costo de ingredientes (total) / COGS real auditado:** `524.455.543,10 BDT`
- **Margen bruto pre-cupón:** `564.552.996,90 BDT` (**51,84 %** s/ subtotal neto)
- **Margen bruto post-cupón:** `538.085.603,40 BDT` (**49,41 %** s/ subtotal neto | **50,64 %** s/ ventas netas)
- **Gastos fijos y operativos (OPEX 26 %):** `276.260.698,09 BDT`
- **Ganancia final del negocio (EBIT):** `261.824.905,31 BDT` (**24,64 %** s/ ventas netas)

## Equivalencia de Términos con el Análisis Financiero (`JUICE_FIN_NOV2026.xlsx`)

El libro financiero [`Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx`](../Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx) (hojas `products`, `ingredients`, `Estado_Resultados`, `Supuestos`) consume directamente esta base con la siguiente nomenclatura:

| Término en `JUICE_FIN_NOV2026.xlsx` | Campo / Concepto en `base_oficial/` |
|---|---|
| `Precio de carta` | `precio_lista_bdt` |
| `discounted_price (efectivo BDT)` | `precio_efectivo_bdt` |
| `Costo de ingredientes (unitario)` | `cogs_unitario_bdt` (ingredientes + 12 % merma + empaque) |
| `Costo de ingredientes (total)` | `cogs_total_bdt` / `(-) COGS real auditado` |
| `(-) Rebajas en productos` | `(-) Descuentos de linea` (`descuento_linea_bdt`) |
| `(-) Gastos fijos y operativos (26%)` | `(-) OPEX Opcion A (26%)` |
| `Ganancia final del negocio` | `EBIT (ganancia operativa neta)` |
| `Situación actual` | Período base $S_0$ (162 fechas; 160 días completos para análisis diarios) |
| `Meta` | Escenario objetivo $S_1$ ($\le 5,00\%$ descuentos, $\ge 51,75\%$ margen post-cupón s/ ventas netas, caída de volumen bajo el umbral; EBIT reportado) |

## Regeneración y Validación

Para reconstruir y validar la integridad completa de esta carpeta a partir de los scripts de Etapa 1:

```bash
python construir_base_oficial.py
```

Si también se desea recalcular desde cero los scripts fuente (`auditar_insumos_etapa1.py`, `generar_costos_bangladesh.py`, `calcular_estado_resultados.py`):

```bash
python construir_base_oficial.py --recalcular
```
