# Optimización (Programación Lineal) — Bases y Avance (Fase 5 / OE5–OE6)

**Estado:** Completado (Formulación LP simplificada de 21 variables implementada y ejecutada sobre `base_oficial/`)  
**Objetivos vinculados:** **OE5** (simulación de escenario optimizado E3) y **OE6** (política definitiva de descuentos diferenciados).  
**Script ejecutable:** [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py) (`scipy.optimize.linprog` — HiGHS)  
**Visualización HTML:** [`propuesta_optimizacion_lp_e3.html`](../../propuesta_optimizacion_lp_e3.html)

---

## 1. Fundamentos Teóricos y Justificante de Simplicidad

La optimización de la política de descuentos (**Escenario E3**) se formula como un problema de **Programación Lineal (LP) pura** de **21 variables**, alineado con el **Objetivo General** del proyecto: reducir la proporción de descuentos del **7,24 %** a **$\le 5{,}00\%$** del subtotal neto y elevar el margen global, manteniendo los precios de lista ($P_i$) y la composición de la carta (20 productos). El volumen se fija como caso base ($Q_i^0$) y después se contrasta con el umbral de equilibrio.

- Al fijar $Q_i^0$ por producto como caso base, no existen términos bilineales ($d_i \cdot q_i$) ni se requieren restricciones adicionales de inventario, ya que el consumo de los 45 insumos de [`02_recetas_productos.csv`](../../base_oficial/02_recetas_productos.csv) permanece idéntico al de $S_0$.
- Los parámetros de entrada se leen exclusivamente de [`06_parametros_optimizacion_lp.csv`](../../base_oficial/06_parametros_optimizacion_lp.csv) y [`base_financiera_auditada.json`](../../base_oficial/base_financiera_auditada.json).

---

## 2. Formulación Matemática Exacta (LP)

- **Variables de decisión (21 variables):**
  - $d_i \ge 0$: tasa de descuento de línea asignada al producto $i \in \{1,\dots,20\}$.
  - $K \ge 0$: presupuesto total de cupones a nivel orden (en BDT).

- **Función Objetivo (Maximizar el Margen Bruto Post-Cupón):**
  $$\max Z = \sum_{i=1}^{20} \Big[ P_i \cdot (1 - d_i) - C_i \Big] \cdot Q_i^0 - K$$
  *(Equivalente lineal a minimizar el gasto promocional total: $\min \sum_{i=1}^{20} (P_i Q_i^0)\,d_i + K$.)*

- **Restricciones Lineales:**
  1. **Techo de descuento total ($\le 5{,}00\%$ del subtotal neto):**
     $$1{,}05 \sum_{i=1}^{20} (P_i Q_i^0)\,d_i + K \le 0{,}05 \sum_{i=1}^{20} P_i Q_i^0$$
  2. **Piso de margen bruto post-cupón ($S_1$):**
     $$Z \ge 0{,}5175 \left[\sum_{i=1}^{20} P_i Q_i^0 (1 - d_i) - K\right]$$
     *(Restricción oficial programada directamente en `optimizacion_lp_e3.py`, resuelta con `scipy.optimize.linprog(..., method="highs")` y cumplida con **11,17M BDT** de holgura; en la formulación original existía una cota de referencia de 50,50 % sobre subtotal. El EBIT resultante, 26,76 % con OPEX 26 %, se reporta; no se fija como meta independiente.)*
  3. **Cotas operativas por tramo de margen $S_1$ ($d_i^{\min} \le d_i \le d_i^{\max}$):**
     - `EXCLUIR_PROMO` ($<45\%$ margen, 3 productos): $d_i = 0{,}00$ (cero subsidio).
     - `LIMITAR_PROMO` ($45\%–60\%$ margen, 10 productos): $0{,}00 \le d_i \le 0{,}05$ ($0{,}02 \le d_i \le 0{,}05$ en estacionales).
     - `PROMOVER` ($\ge 60\%$ margen, 7 productos): $0{,}04 \le d_i \le 0{,}12$ (piso comercial del $4\%$ para sostener tracción).
  4. **Banda de cupones focalizados ($K$):**
     $$0{,}015\,R^0 \le K \le 0{,}025\,R^0 \quad \text{donde } R^0 = \sum_{i=1}^{20} P_i Q_i^0 = 1.141.384.850{,}00\text{ BDT}$$

---

## 3. Resultados Verificados ($S_0$ vs. Escenario E3)

| Indicador | $S_0$ Real Auditado | E3 LP Óptimo | Variación | Meta $S_1$ |
|---|---:|---:|---:|---|
| Ventas brutas a precio de lista | 1.141,38M BDT | 1.141,38M BDT | 0,00M | Constante |
| (-) Descuentos de línea | 52,38M BDT | 14,15M BDT | -38,23M | — |
| (-) Cupones a nivel orden ($K$) | 26,47M BDT | 17,12M BDT | -9,35M | — |
| **Descuento total (% s/ subtotal)** | **7,24 %** | **2,77 %** | **-4,47 pp** | **$\le 5{,}00\%$** |
| **Margen bruto post-cupón (s/ subtotal, referencia)** | **49,41 %** | **51,96 %** | **+2,55 pp** | **— (referencia)** |
| **Margen bruto post-cupón (s/ VN)** | **50,64 %** | **52,76 %** | **+2,12 pp** | **$\ge 51{,}75\%$** |
| **EBIT (ganancia final s/ VN, OPEX 26%)** | **24,64 %** (261,82M) | **26,76 %** (297,03M) | **+35,20M** | **— (se reporta)** |

- **Criterio de riesgo de volumen (umbrales de equilibrio):** Al no ser identificable la elasticidad-precio en el modelo MCO con efectos fijos (variación nula de precio y rebaja dentro de cada producto en $S_0$), el riesgo de caída de volumen se acota mediante los umbrales de equilibrio de E3: **4,29 %** en ventas netas (criterio más estricto) y **8,12 %** en margen total (en E2: `4,46 %` VN y `8,43 %` margen), cuya respuesta real debe medirse en el piloto con grupo de control.
- **Análisis de sensibilidad y rango seguro de decisión (`PROMOVER`, 4,00 %–11,18 %):** A volumen constante, cualquier descuento adicional reduce el margen, por lo que el LP ubica los 20 productos y los cupones en el mínimo permitido de su banda (dejando 25,09M BDT de holgura frente al tope del 5 %). Según [`sensibilidad_promover_e3.csv`](resultados/sensibilidad_promover_e3.csv), la rebaja de los 7 productos `PROMOVER` puede subir de **4,00 %** (óptimo de máximo margen) hasta **11,18 %** cumpliendo todas las metas $S_1$: en `11,18 %`, el descuento total queda en **4,93 %** del subtotal, el margen total toca exactamente **51,75 %** de ventas netas y las ventas netas alcanzan **1.086,95M BDT** (aún sobre $S_0$).

---

## 4. Avance y Entregables Generados

- [x] **Línea base (E1) y reasignación heurística moderada (E2)** simuladas en [`modelizacion_mco.py`](../../modelizacion_mco.py).
- [x] **Umbrales de equilibrio de volumen y rango seguro `4,00 %–11,18 %`** calculados en [`umbrales_volumen_e1_e2_e3.csv`](../../resultados_modelizacion/umbrales_volumen_e1_e2_e3.csv) y [`sensibilidad_promover_e3.csv`](resultados/sensibilidad_promover_e3.csv).
- [x] **Implementación y ejecución del modelo LP (HiGHS)** en [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py) con exportación a [`politica_descuentos_e3.csv`](resultados/politica_descuentos_e3.csv) y [`estado_resultados_e3.csv`](resultados/estado_resultados_e3.csv).
- [x] **Reporte visual interactivo** en [`propuesta_optimizacion_lp_e3.html`](resultados/propuesta_optimizacion_lp_e3.html) y [`../../propuesta_optimizacion_lp_e3.html`](../../propuesta_optimizacion_lp_e3.html).
