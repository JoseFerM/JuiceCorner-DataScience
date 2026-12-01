# Etapa 1 — Paso 1: Auditoría de insumos y precios base (Dhaka, BDT)

**Proyecto:** Juice Corner BD — Política de descuentos y rentabilidad por producto  
**Fase:** 5 — Finanzas y Marketing (OE1 / OE6)  
**Alcance de este paso:** auditar los 20 insumos originales contra las órdenes de compra, conservar los precios válidos, corregir solo los atípicos y documentar la fuente de los insumos nuevos (IDs 21–43) y del empaque (44–45).  
**Moneda:** BDT (Taka bangladesí).  
**Fecha de referencia:** 30 de noviembre de 2026.

---

## 1. Objetivo

Dejar una base de costos unitarios defendible para Dhaka, de modo que los pasos siguientes (recetas/porciones, temporadas mensuales, OPEX y margen bruto/neto) partan de precios auditados y no de supuestos duplicados.

Criterio de decisión:

1. Si el precio del dataset coincide con la orden de compra (OC) y cae dentro del rango de mercado B2B de Dhaka → **se conserva intacto**.
2. Si coincide con la OC pero el precio es minorista/fuera de temporada → **se corrige** y se documenta la fuente.
3. Si el insumo no existe en el dataset → **se incorpora** con precio, rango y fuente (nivel de evidencia A/B/C).

---

## 2. Metodología

- **Cruce interno:** `ingredients.csv` vs `purchase_order_items.csv` (precio unitario, cantidad, subtotal) y `purchase_orders.csv` (total por OC, proveedor, fecha).
- **Chequeos de integridad:** subtotal = cantidad × precio; total OC = suma de líneas; cobertura de los 20 insumos; líneas con insumo inexistente; precios únicos por insumo; duplicados insumo–OC.
- **Validación de mercado:** contraste con referencias de Dhaka (Chaldal, Shwapno, Karwan Bazar, Chawkbazar, TCB, prensa local) para detectar precios minoristas o fuera de temporada.
- **Niveles de evidencia:**
  - **A:** OC del dataset + rango de mercado coherente.
  - **B:** precio de mercado verificable en fuente pública (supermercado, TCB, prensa).
  - **C:** supuesto documentado de mercado (insumo importado, producción interna o empaque mayorista sin cotización pública estable).

---

## 3. Hallazgos de la auditoría

### 3.1. Integridad de las órdenes de compra

| Chequeo | Resultado | Detalle |
|---|---|---|
| Subtotal = cantidad × precio_unitario | OK | 0 de 47 líneas con diferencia > 0.02 BDT |
| Total OC = suma de sus líneas | OK | 0 de 15 órdenes con diferencia > 0.02 BDT |
| Cobertura OC de los 20 insumos | OK | 20 de 20 insumos aparecen en al menos una OC |
| Líneas OC con insumo fuera del catálogo | OK | Ninguna |
| Un solo precio por insumo en todas las OC | OK | 20 de 20 insumos con precio único |
| Duplicados insumo–OC | Revisar | 1 combinación repetida (PO-2026-0015, Multi-grain Bread); no invalida el precio, solo duplica la línea |

### 3.2. Consistencia dataset vs OC

**Los 20 insumos originales coinciden exactamente con el precio unitario de sus OC (desviación 0,00 %).** Es decir, el dataset es internamente consistente: los precios no son inventados respecto de las compras registradas.

### 3.3. Coherencia de mercado

| Clasificación | Cantidad | Insumos |
|---|---|---|
| **Validados sin cambio** | **18/20** | Mango, Watermelon, Orange, Green Apple, Avocado, Banana, Whole Milk, Vanilla Ice Cream, Chocolate Ice Cream, Greek Yogurt, Mint Leaves, Sugar, Honey, Ice Cubes, Chicken Breast, Multi-grain Bread, Cheese Slices, Lettuce |
| **Corregidos por precio atípico** | **2/20** | Strawberries (900 → 350 BDT/kg), Blueberries (1.500 → 950 BDT/kg) |
| **Sin respaldo de OC** | **0/20** | — |

> **Hallazgo clave:** la corrección de los berries no se debe a una inconsistencia interna del dataset, sino a que el precio registrado (900 y 1.500 BDT/kg) corresponde a **retail fuera de temporada / producto fresco importado**, no a una compra mayorista B2B ni a pulpa congelada. La OC repite ese precio minorista, por lo que el dato es consistente pero no realista para el costo de un juice bar.

---

## 4. Auditoría de los 20 insumos originales

| ID | Insumo | Unidad | Precio dataset | Precio OC (prom.) | Rango mercado Dhaka | Estado |
|---:|---|---:|---:|---:|---|---|
| 1 | Mango | kg | 120,00 | 120,00 | 100–150 | Validado |
| 2 | Watermelon | kg | 60,00 | 60,00 | 50–70 | Validado |
| 3 | Orange | kg | 180,00 | 180,00 | 160–220 | Validado |
| 4 | Green Apple | kg | 250,00 | 250,00 | 220–300 | Validado |
| 5 | Avocado | kg | 800,00 | 800,00 | 700–900 | Validado |
| 6 | Banana | piece | 10,00 | 10,00 | 8–12 | Validado |
| 7 | **Strawberries** | kg | **900,00** | **900,00** | **250–500 (mayorista)** | **Corregido → 350,00** |
| 8 | **Blueberries** | kg | **1.500,00** | **1.500,00** | **900–1.200 (B2B congelado)** | **Corregido → 950,00** |
| 9 | Whole Milk | liter | 90,00 | 90,00 | 85–100 | Validado |
| 10 | Vanilla Ice Cream | liter | 350,00 | 350,00 | 300–400 | Validado |
| 11 | Chocolate Ice Cream | liter | 380,00 | 380,00 | 350–420 | Validado |
| 12 | Greek Yogurt | kg | 450,00 | 450,00 | 400–500 | Validado |
| 13 | Mint Leaves | gram | 1,50 | 1,50 | 1,0–2,0 | Validado |
| 14 | Sugar | kg | 130,00 | 130,00 | 120–140 | Validado |
| 15 | Honey | liter | 800,00 | 800,00 | 700–900 | Validado |
| 16 | Ice Cubes | kg | 20,00 | 20,00 | 15–25 | Validado |
| 17 | Chicken Breast | kg | 380,00 | 380,00 | 350–420 | Validado |
| 18 | Multi-grain Bread | piece | 15,00 | 15,00 | 12–18 | Validado |
| 19 | Cheese Slices | piece | 25,00 | 25,00 | 20–30 | Validado |
| 20 | Lettuce | kg | 200,00 | 200,00 | 150–250 | Validado |

**Nota sobre Mint Leaves:** el precio es 1,50 BDT **por gramo** (equivalente a 1.500 BDT/kg), lo que parece alto en términos de kg, pero es coherente con la unidad del dataset y la OC, y su uso real es de 5–10 g por porción. Se conserva por instrucción y por respaldo de la OC.

---

## 5. Correcciones aplicadas y su impacto

### 5.1. Strawberries (ID 7)

- **Precio dataset/OC:** 900,00 BDT/kg.
- **Precio final:** **350,00 BDT/kg** (−61,1 %).
- **Motivo:** 900 BDT/kg refleja precio minorista/fuera de temporada. La fresa de temporada en Dhaka (enero–abril) se consigue a nivel mayorista entre 250 y 500 BDT/kg; la calidad alta supera los 400 BDT/kg.
- **Fuentes:**
  - *The Daily Star* (24-feb-2026): precios callejeros 550–1.200 BDT/kg; mayoristas 250–500 BDT/kg.
  - *The Business Standard* (04-abr-2026): 250–350 BDT/kg en mercados de Dhaka (Badda, Karwan Bazar); calidad superior >400 BDT/kg.

### 5.2. Blueberries (ID 8)

- **Precio dataset/OC:** 1.500,00 BDT/kg.
- **Precio final:** **950,00 BDT/kg** (−36,7 %).
- **Motivo:** 1.500 BDT/kg es retail de arándano fresco importado. Para un juice bar se usa pulpa/IQF congelado B2B, cuyo rango es 900–1.200 BDT/kg. El retail de arándano congelado en Supershop está en 3.735–3.945 BDT/kg (1 kg), lo que confirma que 1.500 no es precio B2B.
- **Uso en el modelo:** el precio de **950 BDT/kg corresponde a pulpa/puré B2B**, no a arándano fresco retail.
- **Fuentes:** distribuidores B2B de fruta congelada en Dhaka; catálogo Supershop (frozen blueberries).

### 5.3. Impacto en las recetas originales

Con las cantidades del dataset original (antes de recalibrar porciones):

| Producto | Insumo | Cantidad | Ahorro por lote |
|---|---|---:|---:|
| Berry Blast Smoothie | Strawberries | 0,10 kg | 55,00 BDT |
| Berry Blast Smoothie | Blueberries | 0,05 kg | 27,50 BDT |
| Strawberry Cream Shake | Strawberries | 0,15 kg | 82,50 BDT |
| **Total** | | | **165,00 BDT** |

> El impacto anterior usa las cantidades del dataset original. El borrador `generar_costos_bangladesh.py` recalibra porciones (60 g de fresa, 40 g de arándano, etc.); esa recalibración se valida en el Paso 2, no en este paso.

---

## 6. Insumos nuevos documentados (IDs 21–43)

| ID | Insumo | Unidad | Precio final | Rango | Nivel | Fuente / supuesto |
|---:|---|---:|---:|---|---|---|
| 21 | Celery (Apio) | kg | 300,00 | 250–400 | B | Chaldal/Shwapno: apio importado/hidropónico; el apio local es más barato pero irregular. Se usa 300 por abastecimiento B2B estable. |
| 22 | Ginger (Jengibre / Ada) | kg | 130,00 | 100–150 | B | TCB Dhaka (29-nov-2026): jengibre local 100–150 BDT/kg; importado 150–180. |
| 23 | Raspberries (Frozen/Puree) | kg | 850,00 | 800–1.000 | C | Distribuidores B2B de fruta congelada/pulpa en Dhaka; sin cotización pública estable. |
| 24 | Coconut Milk (Canned) | liter | 600,00 | 475–848 | B | Chaldal: lata 400 ml 190–339 BDT → 475–848 BDT/L. Se usa 600 para leche de coco 19 % grasa. |
| 25 | Chia Seeds | kg | 800,00 | 600–1.200 | B/C | Mercado local/granel e importadores Dhaka. |
| 26 | Spinach (Palong Shak) | kg | 100,00 | 80–120 | B | Chaldal / Karwan Bazar: 25–45 BDT/atado (~100 BDT/kg). |
| 27 | Kiwi | kg | 600,00 | 600–700 | B | EasyShop Dhaka: 675 BDT/kg; retail importado 600–2.100 BDT/kg. Se usa 600 por compra B2B. |
| 28 | Almond Milk | liter | 400,00 | 400–500 | B | AgroFoodShop: So Good 1L = 400 BDT; marcas premium 1.150–1.350 BDT/L. |
| 29 | Chocolate Chips (Baking bulk) | kg | 900,00 | 800–1.200 | C | Distribuidores de repostería/mayoristas Dhaka. |
| 30 | Dairy Cream (Whipping/Cooking) | liter | 650,00 | 550–950 | B/C | Supermercados/distribuidores Dhaka: crema líquida. |
| 31 | Oreo Cookies (Multipack) | kg | 700,00 | 650–750 | B | Shwapno/Chaldal: multipack Oreo. |
| 32 | Lemon / Lime (Kagozi Lebu) | kg | 180,00 | 150–200 | B | Chaldal: 4 unidades 30–60 BDT (~180 BDT/kg). |
| 33 | Soda Water (Sparkling 2L) | liter | 55,00 | 55–65 | B | Supermercados Dhaka: botella 1,5–2 L 95–130 BDT. |
| 34 | Blue Curacao Syrup | liter | 1.050,00 | 900–1.200 | C | Distribuidores de jarabes/coctelería Dhaka: 700 ml 600–1.500 BDT. |
| 35 | Sprite Soda (2L) | liter | 60,00 | 55–65 | B | Supermercados Dhaka: botella 1,5–2 L 95–130 BDT. |
| 36 | Grenadine Syrup | liter | 950,00 | 800–1.100 | C | Distribuidores de jarabes Dhaka: 700 ml 550–1.400 BDT. |
| 37 | Pineapple (Anarosh) | kg | 85,00 | 70–100 | B | Bazar Dhaka: piña mediana/grande 50–150 BDT/unidad (~85 BDT/kg). |
| 38 | Coconut Cream (Canned 400ml) | liter | 850,00 | 750–1.125 | B/C | Chaldal/Shwapno: crema de coco 400 ml 300–450 BDT. |
| 39 | Egg (Farm/Layer) | piece | 12,50 | 11,7–13,3 | B | Bazar Dhaka: 140–160 BDT/docena. |
| 40 | Tomato | kg | 140,00 | 130–160 | B | Chaldal / bazar Dhaka; varía por temporada. |
| 41 | Croutons (House/Bulk) | kg | 250,00 | 200–300 | C | Producción interna a partir de pan tostado; costo equivalente. |
| 42 | Caesar Dressing | liter | 550,00 | 500–600 | C | Aderezo comercial/cocina Dhaka. |
| 43 | Parmesan Cheese (Commercial) | kg | 2.200,00 | 2.000–2.500 | C | Queso parmesano rallado importado/mayorista Dhaka. |

---

## 7. Empaque documentado (IDs 44–45)

| ID | Insumo | Unidad | Precio final | Rango | Nivel | Fuente / supuesto |
|---:|---|---:|---:|---|---|---|
| 44 | Packaging Beverage (Vaso+Tapa+Sorbete) | piece | 7,00 | 6–8 | C | Chawkbazar Dhaka mayorista: vaso 3,5 + tapa 2,0 + sorbete 1,0 + servilleta 0,5. |
| 45 | Packaging Food (Caja/Bowl+Cubierto) | piece | 12,00 | 10–14 | C | Chawkbazar Dhaka mayorista: caja/bowl + servilleta + cubierto. |

---

## 8. Archivos generados

| Archivo | Contenido |
|---|---|
| `resultados_modelizacion/chequeos_calidad_oc.csv` | Resultado de los 6 chequeos de integridad de las OC. |
| `resultados_modelizacion/auditoria_insumos_originales.csv` | Los 20 insumos con precio dataset, precio OC, proveedores, OCs, rango de mercado, estado y fuente. |
| `resultados_modelizacion/catalogo_insumos_dhaka_etapa1.csv` | Catálogo consolidado 1–45 con precio final, estado, fuente, nivel de evidencia y supuesto de uso. |
| `resultados_modelizacion/impacto_correcciones_recetas.csv` | Ahorro por lote en las recetas originales por la corrección de berries. |
| `auditar_insumos_etapa1.py` | Script reproducible de la auditoría. |

---

## 9. Limitaciones y observaciones

1. **Asignación de proveedores sintética:** algunas OC asignan berries a *Agro Poultry & Meat Supply* (proveedor cárnico) o lácteos a *Dhaka Fresh Fruits*. No afecta el precio unitario, pero refuerza que la OC no debe tomarse como prueba de mercado para los berries; por eso se contrastó con prensa local.
2. **Precios históricos:** las OC van de enero a mayo de 2026; los precios de mercado citados son de 2026. Para el modelado mensual (Etapa 1, Paso 3) se deben introducir índices estacionales, especialmente en fresa, mango, sandía y piña.
3. **Nivel C:** los insumos marcados C (jarabes, pulpas, crutones, aderezo, parmesano, empaque) son supuestos documentados de mercado, no cotizaciones cerradas. Deben declararse como tales en el informe.
4. **Mint Leaves:** se conserva el precio del dataset (1,50 BDT/g) por instrucción y respaldo de OC; su equivalencia por kg es alta, pero el uso por porción es pequeño.

---

## 10. Fuentes consultadas

- **The Daily Star** — “Dhaka’s evolving love affair with strawberries” (24-feb-2026): https://www.thedailystar.net/my-dhaka/news/dhakas-evolving-love-affair-strawberries-4113521
- **The Business Standard** — “Early rains, hailstorms push strawberry farmers into losses” (04-abr-2026): https://www.tbsnews.net/agriculture/early-rains-hailstorms-push-strawberry-farmers-losses-1402076
- **Chaldal** — leche de coco 400 ml (Coco, Aroi Thai, Suree, Wichy): https://chaldal.com/coco-coconut-milk-400-ml
- **Chaldal** — verduras frescas (espinaca, tomate, limón, apio): https://chaldal.com/fresh-vegetable
- **Supershop BD** — frutas congeladas (arándano 1 kg): https://www.supershop.com.bd/
- **AgroFoodShop** — So Good Almond Milk 1L: https://agrofoodshop.com/en/product/so-good-almond-milk-1l-price-in-bangladesh/11084
- **EasyShop BD** — Kiwi por kg: https://easyshop.com.bd/product/kiwi-fruits-per-kg/
- **bdrate.fyi / TCB** — precios de mercado Dhaka (jengibre, 29-nov-2026): https://bdrate.fyi/en/market-price-today
- **Selina Wamucii** — precios de apio en Bangladesh (nov-2026): https://www.selinawamucii.com/insights/prices/bangladesh/celery/
- **Dataset interno:** `ingredients.csv`, `purchase_order_items.csv`, `purchase_orders.csv`, `suppliers.csv`, `product_ingredients.csv`.

---

## 11. Siguiente paso (fuera de este entregable)

Con el catálogo auditado, el Paso 2 debe:

1. Validar las recetas y porciones comerciales (reemplazos, adiciones y merma) contra las descripciones de producto.
2. Regenerar `costos_productos_bangladesh_real.csv` usando **este** catálogo como única fuente de precios.
3. Recién después avanzar a temporadas mensuales y OPEX para el margen bruto/neto.
