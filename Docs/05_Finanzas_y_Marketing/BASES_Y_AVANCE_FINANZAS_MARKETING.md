# Finanzas y Marketing — Bases y Avance (Fase 5 / OE1–OE6)

**Estado:** Etapa 1 cerrada (base financiera auditada, COGS oficial, estado de resultados $S_0$ y meta $S_1$ definida).  
**Objetivos vinculados:** **OE1** (diagnóstico de descuentos y márgenes) y **OE6** (política definitiva de descuentos y reglamentación de cupones).  
**Moneda:** Taka bangladesí (BDT). **Período base $S_0$:** 11/01/2026 – 21/06/2026 (162 fechas; 161 períodos de 24 h y 160 días completos para análisis diarios; 4.995.377 unidades).

**Archivos base de esta etapa:**
- Modelo financiero en Excel: [`JUICE_FIN_NOV2026.xlsx`](./JUICE_FIN_NOV2026.xlsx) — hojas `products`, `ingredients`, `Estado_Resultados`, `Supuestos`.
- Presentación ejecutiva de Marketing y Descuentos: [`Juice_Corner_Marketing_y_Descuentos.pptx`](./Juice_Corner_Marketing_y_Descuentos.pptx).
- Auditoría de insumos Etapa 1: [`ETAPA1_PASO1_AUDITORIA_INSUMOS.md`](./ETAPA1_PASO1_AUDITORIA_INSUMOS.md).
- Catálogo maestro de 45 insumos: [`../../resultados_modelizacion/catalogo_insumos_dhaka_etapa1.csv`](../../resultados_modelizacion/catalogo_insumos_dhaka_etapa1.csv).
- Tabla oficial de COGS y márgenes: [`../../resultados_modelizacion/costos_productos_bangladesh_real.csv`](../../resultados_modelizacion/costos_productos_bangladesh_real.csv).
- Tabla oficial por producto con ventas $S_0$: [`../../resultados_modelizacion/productos_oficiales_s0.csv`](../../resultados_modelizacion/productos_oficiales_s0.csv).
- Estado de resultados $S_0$: [`../../resultados_modelizacion/estado_resultados_s0.csv`](../../resultados_modelizacion/estado_resultados_s0.csv).

---

## 1. Fundamentos Teóricos y Métricas Financieras

### A. Dimensión financiera y estructura de costos

1. **Margen de contribución unitario y porcentual**
   $$\text{Margen unitario (BDT)} = \text{Precio de venta} - \text{COGS unitario}$$
   $$\text{Margen (\%)} = \frac{\text{Precio de venta} - \text{COGS unitario}}{\text{Precio de venta}} \times 100$$
   - **Margen bruto pre-cupón $S_0$:** **51,84 %** del subtotal neto (564.552.996,90 BDT).
   - **Margen bruto post-cupón $S_0$:** **49,41 %** del subtotal neto / **50,64 %** de ventas netas (538.085.603,40 BDT).
   - **Meta $S_1$:** margen bruto post-cupón **≥ 51,75 % de ventas netas**, manteniendo precios y carta y con una caída de volumen inferior al umbral de equilibrio. El EBIT se reporta (26,76 % en E3), no se fija como meta independiente.

2. **Costo promocional y sobrecosto operativo**
   - Gasto real en descuentos $S_0$: **78.843.703,50 BDT** (**7,24 %** del subtotal neto).
     - Descuentos directos de línea: **52.376.310,00 BDT** (66,4 %).
     - Cupones: **26.467.393,50 BDT** (33,6 %; suma exacta de `orders.csv`).
   - Meta presupuestaria: **≤ 5,00 %** del subtotal neto (≤ 54.450.427 BDT).
   - **Sobrecosto actual:** **24.393.276,50 BDT** (~24,39M BDT) de margen cedido sin trazabilidad de volumen.

3. **Carga operativa indirecta (OPEX, Opción A)**
   - **Sueldos y costo de producción:** 16 %.
   - **Publicidad y marketing:** 2 %.
   - **Depreciaciones de equipo:** 2 %.
   - **Alquiler / servicios / operación (consolidado):** 6 %.
   - **OPEX total base:** **26 % de ventas netas** (276.260.698,09 BDT en $S_0$).
   - Se mantienen **20 %** (Excel original) y **28 %** (sensibilidad alta) como escenarios de contraste. El 20 % no cubre alquiler ni servicios; por eso la base recomendada es 26 %.

4. **Punto de equilibrio operativo**
   $$\text{Punto de equilibrio (BDT)} = \frac{\text{OPEX}}{\text{Margen de contribución post-cupón (\%)}}$$
   - Con OPEX 26 %: **545.523.532 BDT** / **2.564.697 unidades**.
   - Con OPEX 20 %: **419.633.486 BDT** / **1.972.844 unidades**.
   - Con OPEX 28 %: **587.486.881 BDT** / **2.761.981 unidades**.

---

## 2. Catálogo Oficial de Productos: COGS y Márgenes

COGS = ingredientes + 12 % de merma en frutas/verduras frescas + empaque mayorista Dhaka (7 BDT bebidas / 12 BDT comida). Fuente de precios: catálogo auditado de 45 insumos.

### 2.1 Costo y margen unitario

| ID | Producto | COGS (BDT) | Lista (BDT) | Efectivo (BDT) | Margen lista | Margen efectivo | Tramo |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Pure Mango Splash | 51,92 | 180,00 | 160,00 | 71,16 % | 67,55 % | ≥60 % |
| 2 | Watermelon Cooler | 44,28 | 150,00 | 150,00 | 70,48 % | 70,48 % | ≥60 % |
| 3 | Orange Citrus Detox | 79,56 | 200,00 | 180,00 | 60,22 % | 55,80 % | ≥60 % |
| 4 | Green Apple Delight | 108,62 | 220,00 | 220,00 | 50,63 % | 50,63 % | 45–60 % |
| 5 | Avocado Banana Energy | 141,80 | 280,00 | 250,00 | 49,36 % | 43,28 % | 45–60 % |
| 6 | Berry Blast Smoothie | 149,32 | 300,00 | 270,00 | 50,23 % | 44,70 % | 45–60 % |
| 7 | Tropical Mango Smoothie | 101,88 | 250,00 | 250,00 | 59,25 % | 59,25 % | 45–60 % |
| 8 | Green Detox Smoothie | 142,04 | 260,00 | 260,00 | 45,37 % | 45,37 % | 45–60 % |
| 9 | Classic Chocolate Shake | 123,50 | 220,00 | 220,00 | 43,86 % | 43,86 % | <45 % |
| 10 | Vanilla Bean Milkshake | 99,50 | 200,00 | 180,00 | 50,25 % | 44,72 % | 45–60 % |
| 11 | Strawberry Cream Shake | 145,84 | 240,00 | 240,00 | 39,23 % | 39,23 % | <45 % |
| 12 | Oreo Crunch Shake | 124,00 | 250,00 | 230,00 | 50,40 % | 46,09 % | 45–60 % |
| 13 | Virgin Mojito | 53,80 | 160,00 | 160,00 | 66,38 % | 66,38 % | ≥60 % |
| 14 | Blue Lagoon Mocktail | 56,31 | 180,00 | 160,00 | 68,72 % | 64,81 % | ≥60 % |
| 15 | Sunrise Citrus Fizz | 85,07 | 190,00 | 190,00 | 55,23 % | 55,23 % | 45–60 % |
| 16 | Pina Colada Mocktail | 71,54 | 220,00 | 220,00 | 67,48 % | 67,48 % | ≥60 % |
| 17 | Grilled Chicken Sandwich | 110,20 | 250,00 | 250,00 | 55,92 % | 55,92 % | 45–60 % |
| 18 | Club Sandwich Deluxe | 178,11 | 300,00 | 280,00 | 40,63 % | 36,39 % | <45 % |
| 19 | Exotic Fruit Bowl | 70,72 | 200,00 | 200,00 | 64,64 % | 64,64 % | ≥60 % |
| 20 | Caesar Salad with Chicken | 162,35 | 320,00 | 290,00 | 49,27 % | 44,02 % | 45–60 % |

**Distribución por tramo (margen a precio de lista):**
- **<45 % (eliminar o reformular):** 3 productos — ID 9 Classic Chocolate Shake (43,86 %), ID 11 Strawberry Cream Shake (39,23 %), ID 18 Club Sandwich Deluxe (40,63 %).
- **45–60 % (limitar promociones):** 10 productos — IDs 4, 5, 6, 7, 8, 10, 12, 15, 17, 20.
- **≥60 % (mantener / promover):** 7 productos — IDs 1, 2, 3, 13, 14, 16, 19.

> **Aclaración de insumo:** Blueberries a **950 BDT/kg** corresponde a **pulpa/puré B2B** (o fruta congelada IQF), no a arándano fresco retail. Strawberries a **350 BDT/kg** corresponde a fresa de temporada en Karwan Bazar. Ambas correcciones están documentadas en la auditoría de insumos.

### 2.2 Contribución real de las ventas $S_0$

| ID | Producto | Unidades | Subtotal neto (BDT) | COGS total (BDT) | Margen bruto (BDT) | % margen | Part. margen |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Pure Mango Splash | 249.353 | 39.896.480 | 12.946.408 | 26.950.072 | 67,55 % | 4,77 % |
| 2 | Watermelon Cooler | 250.602 | 37.590.300 | 11.096.657 | 26.493.643 | 70,48 % | 4,69 % |
| 3 | Orange Citrus Detox | 249.013 | 44.822.340 | 19.811.474 | 25.010.866 | 55,80 % | 4,43 % |
| 4 | Green Apple Delight | 249.623 | 54.917.060 | 27.114.050 | 27.803.010 | 50,63 % | 4,92 % |
| 5 | Avocado Banana Energy | 249.740 | 62.435.000 | 35.413.132 | 27.021.868 | 43,28 % | 4,79 % |
| 6 | Berry Blast Smoothie | 249.858 | 67.461.660 | 37.308.797 | 30.152.863 | 44,70 % | 5,34 % |
| 7 | Tropical Mango Smoothie | 250.621 | 62.655.250 | 25.533.267 | 37.121.983 | 59,25 % | 6,58 % |
| 8 | Green Detox Smoothie | 249.841 | 64.958.660 | 35.487.416 | 29.471.244 | 45,37 % | 5,22 % |
| 9 | Classic Chocolate Shake | 249.667 | 54.926.740 | 30.833.874 | 24.092.866 | 43,86 % | 4,27 % |
| 10 | Vanilla Bean Milkshake | 248.416 | 44.714.880 | 24.717.392 | 19.997.488 | 44,72 % | 3,54 % |
| 11 | Strawberry Cream Shake | 248.870 | 59.728.800 | 36.295.201 | 23.433.599 | 39,23 % | 4,15 % |
| 12 | Oreo Crunch Shake | 249.393 | 57.360.390 | 30.924.732 | 26.435.658 | 46,09 % | 4,68 % |
| 13 | Virgin Mojito | 250.110 | 40.017.600 | 13.455.918 | 26.561.682 | 66,38 % | 4,70 % |
| 14 | Blue Lagoon Mocktail | 249.804 | 39.968.640 | 14.066.463 | 25.902.177 | 64,81 % | 4,59 % |
| 15 | Sunrise Citrus Fizz | 249.903 | 47.481.570 | 21.259.248 | 26.222.322 | 55,23 % | 4,64 % |
| 16 | Pina Colada Mocktail | 250.788 | 55.173.360 | 17.941.374 | 37.231.986 | 67,48 % | 6,59 % |
| 17 | Grilled Chicken Sandwich | 250.952 | 62.738.000 | 27.654.910 | 35.083.090 | 55,92 % | 6,21 % |
| 18 | Club Sandwich Deluxe | 249.542 | 69.871.760 | 44.445.926 | 25.425.834 | 36,39 % | 4,50 % |
| 19 | Exotic Fruit Bowl | 250.016 | 50.003.200 | 17.681.132 | 32.322.068 | 64,64 % | 5,73 % |
| 20 | Caesar Salad with Chicken | 249.265 | 72.286.850 | 40.468.173 | 31.818.677 | 44,02 % | 5,64 % |

---

## 3. Catálogo de Insumos Auditado (45 ítems)

La auditoría cruzó los 20 insumos originales contra las órdenes de compra del dataset: **20/20 coinciden exactamente** (desviación 0,00 %). Se validaron 18 y se corrigieron 2 precios de berries importados. Se agregaron 23 insumos faltantes (IDs 21–43) y 2 empaques (IDs 44–45).

### 3.1 Los 20 insumos originales

| ID | Insumo | Unidad | Precio final (BDT) | Estado | Fuente / nota |
|---:|---|---|---:|---|---|
| 1 | Mango | kg | 120,00 | Validado | OC del dataset + mercado Dhaka |
| 2 | Watermelon | kg | 60,00 | Validado | OC del dataset + mercado Dhaka |
| 3 | Orange | kg | 180,00 | Validado | OC del dataset + mercado Dhaka |
| 4 | Green Apple | kg | 250,00 | Validado | OC del dataset + mercado Dhaka |
| 5 | Avocado | kg | 800,00 | Validado | OC del dataset + mercado Dhaka |
| 6 | Banana | piece | 10,00 | Validado | OC del dataset + mercado Dhaka |
| 7 | Strawberries | kg | **350,00** | Corregido | Temporada Karwan Bazar (250–500 BDT/kg) |
| 8 | Blueberries | kg | **950,00** | Corregido | Pulpa/puré B2B (900–1.200 BDT/kg) |
| 9 | Whole Milk | liter | 90,00 | Validado | OC del dataset + mercado Dhaka |
| 10 | Vanilla Ice Cream | liter | 350,00 | Validado | OC del dataset + mercado Dhaka |
| 11 | Chocolate Ice Cream | liter | 380,00 | Validado | OC del dataset + mercado Dhaka |
| 12 | Greek Yogurt | kg | 450,00 | Validado | OC del dataset + mercado Dhaka |
| 13 | Mint Leaves | gram | 1,50 | Validado | OC del dataset + mercado Dhaka |
| 14 | Sugar | kg | 130,00 | Validado | OC del dataset + mercado Dhaka |
| 15 | Honey | liter | 800,00 | Validado | OC del dataset + mercado Dhaka |
| 16 | Ice Cubes | kg | 20,00 | Validado | OC del dataset + mercado Dhaka |
| 17 | Chicken Breast | kg | 380,00 | Validado | OC del dataset + mercado Dhaka |
| 18 | Multi-grain Bread | piece | 15,00 | Validado | OC del dataset + mercado Dhaka |
| 19 | Cheese Slices | piece | 25,00 | Validado | OC del dataset + mercado Dhaka |
| 20 | Lettuce | kg | 200,00 | Validado | OC del dataset + mercado Dhaka |

### 3.2 Insumos nuevos y empaques (IDs 21–45)

- **Frutas:** Raspberries (850), Kiwi (600), Lemon/Lime (180), Pineapple (85).
- **Verduras:** Celery (300), Ginger (130), Spinach (100), Tomato (140).
- **Lácteos y bebidas vegetales:** Coconut Milk (600), Almond Milk (400), Dairy Cream (650), Coconut Cream (850).
- **Repostería y dulces:** Chia Seeds (800), Chocolate Chips (900), Oreo Cookies (700).
- **Bebidas y jarabes:** Soda Water (55), Blue Curacao (1.050), Sprite (60), Grenadine (950).
- **Proteínas y otros:** Egg (12,50), Croutons (250), Caesar Dressing (550), Parmesan Cheese (2.200).
- **Empaques:** Vaso + tapa + sorbete (7,00); caja/bowl + cubierto (12,00).

El detalle completo con unidad, grupo, origen, nivel de evidencia (A/B/C), rango de mercado y fuente está en el catálogo CSV y en la hoja `ingredients` del Excel.

> **Corrección de stock:** el Excel anterior tenía un error de importación ×1000 (por ejemplo, 120.500 kg en lugar de 120,5 kg). La hoja `ingredients` ya usa las unidades base correctas (120,5 kg; 150 kg; etc.). Los insumos nuevos 21–45 tienen stock inicial 0 porque no venían en el dataset original.

---

## 4. Dimensión de Marketing y Política de Descuentos

La presentación estratégica ejecutiva (24 diapositivas) y la hoja `products` del Excel consolidan los siguientes lineamientos. Los umbrales de margen se alinearon con la diapositiva 18 del PPTX: **<45 % / 45–60 % / ≥60 %**.

1. **Diagnóstico de demanda y segmentación**
   - Demanda plana y estable (~6.200 órdenes diarias; ~250.000 unidades por ítem en $S_0$).
   - Los cupones no generan fidelidad diferencial: el cupón medio es **68,47 BDT** y la pérdida neta de contribución es **−42,12 BDT por pedido con cupón**.

2. **La receta pesa más que el descuento**
   - La estructura de costos se interviene en dos niveles: optimización de mermas/gramajes en recetas críticas y desmonte selectivo de descuentos de línea en productos de bajo margen.

3. **Reglas de decisión sobre descuentos de línea**
   - **Eliminar descuento / reformular** en productos con margen a precio de lista **<45 %**: Classic Chocolate Shake (43,86 %), Strawberry Cream Shake (39,23 %) y Club Sandwich Deluxe (40,63 %).
   - **Limitar promociones** en productos con margen **45–60 %**: IDs 4, 5, 6, 7, 8, 10, 12, 15, 17 y 20. Solo descuentos tácticos, con tope y medición.
   - **Mantener / promover** en productos con margen **≥60 %**: IDs 1, 2, 3, 13, 14, 16 y 19. Aquí se concentra la inversión promocional.
   - **Priorizar delivery** (+22,3 % de tracción demostrada) y evitar descuentos generalizados en salón.

4. **Gobernanza y blindaje de cupones en caja**
   - **Tope máximo absoluto:** 50 BDT por cupón.
   - **Vigencia estricta:** bloqueo automatizado en backend/POS para redenciones fuera de ventana (`EID50`).
   - **Ticket mínimo:** validación obligatoria en el carrito antes del pago (`VIP100`).
   - **Presupuesto:** el costo total de descuentos no puede superar el **5,00 %** del subtotal neto.

---

## 5. Estado de Resultados $S_0$ y Meta $S_1$

### 5.1 P&L $S_0$ (base auditada)

| Concepto | BDT | % subtotal neto | % ventas netas |
|---|---:|---:|---:|
| Ventas brutas a precio de lista | 1.141.384.850 | 104,81 % | — |
| (−) Descuentos de línea | −52.376.310 | −4,81 % | — |
| **Subtotal neto (base $S_0$)** | **1.089.008.540** | **100,00 %** | — |
| (−) Cupones | −26.467.394 | −2,43 % | −2,49 % |
| **Ventas netas** | **1.062.541.147** | **97,57 %** | **100,00 %** |
| (−) COGS real auditado | −524.455.543 | −48,16 % | −49,36 % |
| **Margen bruto post-cupón** | **538.085.603** | **49,41 %** | **50,64 %** |
| (−) OPEX Opción A (26 %) | −276.260.698 | −25,37 % | −26,00 % |
| **EBIT (ganancia operativa neta)** | **261.824.905** | **24,04 %** | **24,64 %** |
| Punto de equilibrio | 545.523.532 | 50,09 % | 51,34 % |
| Punto de equilibrio (unidades) | 2.564.697 | — | — |

### 5.2 Sensibilidad del OPEX

| Escenario | OPEX (BDT) | EBIT (BDT) | EBIT % ventas | Punto de equilibrio (BDT) | Equilibrio (unidades) |
|---|---:|---:|---:|---:|---:|
| 20 % (Excel original) | 212.508.229 | 325.577.374 | 30,64 % | 419.633.486 | 1.972.844 |
| **26 % (base recomendada)** | **276.260.698** | **261.824.905** | **24,64 %** | **545.523.532** | **2.564.697** |
| 28 % (sensibilidad alta) | 297.511.521 | 240.574.082 | 22,64 % | 587.486.881 | 2.761.981 |

### 5.3 Meta $S_1$

| KPI | $S_0$ observado | Meta $S_1$ | Regla |
|---|---:|---:|---|
| Costo total de descuentos / subtotal neto | 7,24 % | **≤ 5,00 %** | Tope duro de política |
| Margen bruto post-cupón / ventas netas | 50,64 % | **≥ 51,75 %** | Meta oficial |
| Margen bruto post-cupón / subtotal neto (referencia) | 49,41 % | **51,96 % en E3** | Referencia de formulación |
| EBIT / ventas netas | 24,64 % | **26,76 % en E3** | Indicador reportado, no meta |
| Caída de volumen / umbral E3 | 0,00 % | **< 4,29 % VN · < 8,12 % margen** | Validación de sensibilidad (el más estricto rige) |
| Productos con margen de lista <45 % | 3 | **0 en promoción** | Eliminar o reformular |

**Lectura:** E3 reduce el costo de descuentos de 7,24 % a 2,77 %, eleva el margen post-cupón a **52,76 % de ventas netas** (51,96 % del subtotal, como referencia) y reporta un EBIT de **26,76 %** con OPEX 26 %. Al no ser identificable la elasticidad-precio con los datos históricos (`modelizacion_mco.py`), la mejora tolera caídas de volumen de hasta **4,29 %** en ventas netas (**8,12 %** en margen total), y admite probar descuentos en `PROMOVER` dentro del rango seguro **4,00 %–11,18 %** (`sensibilidad_promover_e3.csv`).

---

## 6. Avance y Próximos Pasos

- [x] **Etapa 1 — Paso 1:** auditoría de los 20 insumos originales contra OC; 20/20 coinciden; 2 berries corregidos; catálogo de 45 insumos con fuente y nivel de evidencia.
- [x] **Etapa 1 — Paso 2:** las 20 recetas cerradas con el catálogo auditado; COGS unitario oficial con 12 % de merma y empaque 7/12 BDT; tramos <45 / 45–60 / ≥60 %.
- [x] **Etapa 1 — Paso 3:** estado de resultados $S_0$ con ventas reales; OPEX Opción A (26 %); EBIT; punto de equilibrio; meta $S_1$; Excel actualizado (`products`, `ingredients`, `Estado_Resultados`, `Supuestos`).
- [x] **Fase 5 — Optimización LP:** ejecutada sobre `base_oficial/` en [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py) y [`propuesta_optimizacion_lp_e3.html`](../../propuesta_optimizacion_lp_e3.html) (`2,77 %` desc. ≤ 5,00 %, `52,76 %` post-cupón s/ VN, `51,96 %` s/ subtotal como referencia y `EBIT 26,76 % = 297,03M BDT` reportado).
- [ ] **Simulación estacional de compras:** Karwan Bazar / temporada de mango Rajshahi.
- [x] **README actualizado:** línea base 51,84 % pre-cupón / 49,41 % post-cupón s/ subtotal (50,64 % s/ ventas netas); meta 51,75 % de ventas netas, caída de volumen bajo el umbral y EBIT reportado; KPI, hipótesis y nota de escenarios.
- [x] **Capítulos y presentaciones:** [`Juice_Corner_Marketing_y_Descuentos.pptx`](./Juice_Corner_Marketing_y_Descuentos.pptx) (24 láminas + gráficos XML embebidos) y el *Informe Consolidado* actualizados al COGS auditado Etapa 1 (51,84 % pre-cupón / 49,41 % s/ subtotal neto y 50,64 % s/ ventas netas post-cupón; meta S1 ≤ 5,00 % descuentos y ≥ 51,75 % post-cupón s/ ventas netas, con EBIT reportado).

> **Nota metodológica:** el COGS incluye ingredientes, merma y empaque; no incluye OPEX. El punto de equilibrio se calcula con el OPEX como bloque fijo de $S_0$ y el margen de contribución post-cupón. La meta $S_1$ mantiene precios de lista y composición de la carta, usando el volumen base y acotando el riesgo de caída contra los umbrales de equilibrio (**4,29 % VN / 8,12 % margen** en E3; **4,46 % VN / 8,43 % margen** en E2).
