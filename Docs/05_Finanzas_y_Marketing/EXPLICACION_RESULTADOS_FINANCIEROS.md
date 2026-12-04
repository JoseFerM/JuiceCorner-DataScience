# Explicación Detallada de Resultados Financieros (Panel vs. Excel `JUICE FIN NOV2026.xlsx`)

Este documento explica qué se elaboró en la fase financiera mostrada en el panel, cuáles fueron los resultados exactos obtenidos y cómo se comparan con el archivo Excel original (`JUICE FIN NOV2026.xlsx`).

---

## 1. ¿Qué se elaboró según las capturas del panel?

En las dos capturas del panel (**Analizar Contexto Financiero**) se documentan **dos grandes avances** que cierran la conciliación financiera del proyecto **Juice Corner**:

1. **Unificación de cupones al dato real de `orders.csv` (`26.467.393,50 BDT`)**:
   - Se corrigió el monto de cupones en los scripts Python (`calcular_estado_resultados.py`, `actualizar_excel_finanzas.py`), en los CSV de resultados (`estado_resultados_s0.csv`), en el Excel del proyecto y en los documentos Markdown.
   - Con esto, los descuentos totales cuadran al centavo con el Data Warehouse (DW) y con el modelo estadístico/MCO:
     - **Descuentos de línea:** `52.376.310,00 BDT`
     - **Cupones a nivel de orden:** `26.467.393,50 BDT`
     - **Descuentos totales:** `78.843.703,50 BDT` (`7,24 %` sobre subtotal neto; sobrecosto/erosión de `24.393.276,50 BDT` ≈ `24,39M BDT`).
2. **Recálculo y auditoría del Excel (`198 / 198` fórmulas cacheadas, `0` errores)**:
   - Se eliminaron errores (`#REF!`, `#NAME?`, `#VALUE!`, `#DIV/0!`).
   - Se unificó la base de comparación de los indicadores $S_0$ (situación actual) con las metas $S_1$ en **base post-cupón** (evitando mezclar `51,84 %` pre-cupón con la meta `>= 51,75 %` de ventas netas).
   - Se corrigieron fórmulas dinámicas en `Estado_Resultados` (vínculo a `26 %` de OPEX y `COUNTIF` compatible con configuración regional en español, arrojando `3` productos en el tramo crítico `< 45 %`).
3. **Clasificación de los 20 productos en 3 Tramos de Margen**:
   - **Tramo 1 (`< 45 %`):** 3 productos — *Eliminar o reformular*.
   - **Tramo 2 (`45 % – 60 %`):** 10 productos — *Limitar promociones*.
   - **Tramo 3 (`>= 60 %`):** 7 productos — *Mantener y focalizar promociones* (visible en la segunda captura).

---

## 2. Resultados Financieros Obtenidos (Estado de Resultados $S_0$)

Fuente: `resultados_modelizacion/estado_resultados_s0.csv`

| Concepto | Valor (BDT) | % Subtotal Neto | % Ventas Netas | Notas |
| :--- | ---: | ---: | ---: | :--- |
| **Ventas brutas a precio de lista** | `1.141.384.850,00` | `104,81 %` | `107,42 %` | Precio de lista × unidades vendidas |
| **(-) Descuentos de línea** | `-52.376.310,00` | `-4,81 %` | `-4,93 %` | Descuentos directos por producto |
| **Subtotal neto (base $S_0$)** | `1.089.008.540,00` | `100,00 %` | `102,49 %` | Ingreso antes de cupones |
| **(-) Cupones** | `-26.467.393,50` | `-2,43 %` | `-2,49 %` | Cupones aplicados a nivel orden (`orders.csv`) |
| **Ventas netas** | **`1.062.541.146,50`** | `97,57 %` | **`100,00 %`** | Subtotal neto − cupones |
| **(-) COGS real auditado** | `-524.455.543,10` | `-48,16 %` | `-49,36 %` | Ingredientes + `12 %` merma + empaque |
| **Margen bruto post-cupón** | **`538.085.603,40`** | `49,41 %` | **`50,64 %`** | Ventas netas − COGS |
| *Margen bruto pre-cupón (ref.)* | *`564.552.996,90`* | *`51,84 %`* | *`53,13 %`* | *Subtotal neto − COGS* |
| **(-) OPEX Opción A (`26 %`)** | `-276.260.698,09` | `-25,37 %` | `-26,00 %` | `16 %` sueldos + `2 %` pub. + `2 %` dep. + `6 %` alquiler/serv. |
| **EBIT (Ganancia operativa neta)** | **`261.824.905,31`** | `24,04 %` | **`24,64 %`** | Margen bruto post-cupón − OPEX |
| **Punto de equilibrio (BDT)** | **`545.523.531,99`** | `50,09 %` | `51,34 %` | OPEX `26 %` / margen de contribución post-cupón |
| **Punto de equilibrio (unidades)** | **`2.564.696,64`** | — | — | Punto de equilibrio BDT / precio neto promedio |

---

## 3. Comparación: Excel Original (`JUICE FIN NOV2026.xlsx`) vs. Modelo Auditado

| Dimensión | Excel Original (`JUICE FIN NOV2026.xlsx`) | Modelo Auditado (Panel / `estado_resultados_s0.csv`) | ¿Por qué cambió? |
| :--- | :--- | :--- | :--- |
| **Estructura del Excel** | Solo 2 hojas: `products` (20 productos + notas de fórmulas y escenarios) e `ingredients` (20 insumos). | Modelo completo con `Estado_Resultados`, `Supuestos`, `products` auditado y scripts Python reproducibles. | El Excel original era una plantilla base sin estado de resultados ni conciliación con `orders.csv`. |
| **Costo unitario (COGS)** | Ej. *Pure Mango Splash*: `costo = 104,00` (`65,91 %` en col. `%`); *Orange Citrus Detox*: `126,00` (`70 %`). | Ej. *Pure Mango Splash*: `COGS = 51,92 BDT` (margen lista `71,16 %`); *Orange Citrus Detox*: `79,56 BDT` (margen lista `60,22 %`). | Se auditaron las recetas reales de Bangladesh (`recetas_bangladesh_real.csv`) incluyendo **ingredientes + `12 %` merma + empaque**. |
| **OPEX (Gastos operativos)** | `20 %` (`16 %` sueldos + `2 %` publicidad + `2 %` depreciaciones). | **`26 %`** (`16 %` sueldos + `2 %` publicidad + `2 %` depreciaciones + **`6 %` alquiler/servicios**). | El Excel original omitía alquiler y servicios básicos; se incorporó la Opción A completa (`26 %`). |
| **Cupones y Descuentos** | No integraba cupones de orden ni volumen real vendido. | Descuentos de línea (`52,38M`) + Cupones reales (`26,47M`) = **`78,84M BDT`**. | Conciliación directa con `orders.csv` y el Data Warehouse. |
| **Base de Margen** | Mezclaba porcentajes de costo/precio sin distinguir pre- vs. post-cupón. | Todo unificado en **base post-cupón** (`50,64 %` margen bruto, `24,64 %` EBIT). | Para que $S_0$ sea comparable con la meta de optimización $S_1$ (`>= 51,75 %` s/ ventas netas; EBIT reportado). |

---

## 4. Detalle de los 3 Tramos de Margen (20 Productos)

Fuente: `resultados_modelizacion/productos_oficiales_s0.csv`

### Tramo 1: Margen a lista `< 45 %` — **3 productos** *(Eliminar o reformular)*
| ID | Producto | COGS (BDT) | Lista (BDT) | Efectivo (BDT) | Margen Lista | Margen Efectivo | Desc. Línea (BDT) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 11 | Strawberry Cream Shake | 145,84 | 240,00 | 240,00 | 39,23 % | 39,23 % | 0 |
| 18 | Club Sandwich Deluxe | 178,11 | 300,00 | 280,00 | 40,63 % | 36,39 % | 4.990.840 |
| 9 | Classic Chocolate Shake | 123,50 | 220,00 | 220,00 | 43,86 % | 43,86 % | 0 |

### Tramo 2: Margen a lista `45 % – 60 %` — **10 productos** *(Limitar promociones)*
Incluye: *Green Detox Smoothie* (`45,37 %`), *Caesar Salad with Chicken* (`49,27 %`), *Avocado Banana Energy* (`49,36 %`), *Berry Blast Smoothie* (`50,23 %`), *Vanilla Bean Milkshake* (`50,25 %`), *Oreo Crunch Shake* (`50,40 %`), *Green Apple Delight* (`50,63 %`), *Sunrise Citrus Fizz* (`55,23 %`), *Grilled Chicken Sandwich* (`55,92 %`) y *Tropical Mango Smoothie* (`59,25 %`).

### Tramo 3: Margen a lista `>= 60 %` — **7 productos** *(Mantener / focalizar promociones)*
| ID | Producto | COGS (BDT) | Lista (BDT) | Efectivo (BDT) | Margen Lista | Margen Efectivo | Desc. Línea (BDT) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 3 | Orange Citrus Detox | 79,56 | 200,00 | 180,00 | 60,22 % | 55,80 % | 4.980.260 |
| 19 | Exotic Fruit Bowl | 70,72 | 200,00 | 200,00 | 64,64 % | 64,64 % | 0 |
| 13 | Virgin Mojito | 53,80 | 160,00 | 160,00 | 66,38 % | 66,38 % | 0 |
| 16 | Pina Colada Mocktail | 71,54 | 220,00 | 220,00 | 67,48 % | 67,48 % | 0 |
| 14 | Blue Lagoon Mocktail | 56,31 | 180,00 | 160,00 | 68,72 % | 64,81 % | 4.996.080 |
| 2 | Watermelon Cooler | 44,28 | 150,00 | 150,00 | 70,48 % | 70,48 % | 0 |
| 1 | Pure Mango Splash | 51,92 | 180,00 | 160,00 | 71,16 % | 67,55 % | 4.987.060 |
