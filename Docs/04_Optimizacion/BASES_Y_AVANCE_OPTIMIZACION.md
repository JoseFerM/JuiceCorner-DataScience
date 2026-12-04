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
     $$Z \ge 0{,}5175 \left[\sum_{i=1}^{20} P_i Q_i^0 (1 - d_i) - K\right] \quad \text{y} \quad Z \ge 0{,}505 \sum_{i=1}^{20} P_i Q_i^0 (1 - d_i) \text{ (referencia)}$$
     *(El piso oficial es 51,75 % de ventas netas; la cota de 50,50 % del subtotal se conserva como referencia de la formulación original. El EBIT resultante, 26,76 % con OPEX 26 %, se reporta; no se fija como meta independiente.)*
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

- **Validación de sensibilidad MCO ($\beta_1 = -0{,}0792$):** La reducción del descuento total de $7{,}24\%$ a $2{,}77\%$ implica un alza efectiva de precio de $\sim 4{,}82\%$, generando una caída estimada de volumen de apenas **$\sim 0{,}38\%$**, muy por debajo del umbral de equilibrio de E3 (**$\approx 8{,}12\%$**; $9{,}40\%$ en E2).

---

## 4. Avance y Entregables Generados

- [x] **Línea base (E1) y reasignación heurística moderada (E2)** simuladas en [`modelizacion_mco.py`](../../modelizacion_mco.py).
- [x] **Restricciones de elasticidad y sensibilidad** validadas ($\beta_1 = -0{,}0792$; umbral de quiebre $9{,}40\,\%$ en E2 y $\approx 8{,}12\,\%$ en E3).
- [x] **Implementación y ejecución del modelo LP** en [`optimizacion_lp_e3.py`](../../optimizacion_lp_e3.py) con exportación a [`politica_descuentos_e3.csv`](../../resultados_modelizacion/politica_descuentos_e3.csv) y [`estado_resultados_e3.csv`](../../resultados_modelizacion/estado_resultados_e3.csv).
- [x] **Reporte visual interactivo** en [`propuesta_optimizacion_lp_e3.html`](../../propuesta_optimizacion_lp_e3.html).
