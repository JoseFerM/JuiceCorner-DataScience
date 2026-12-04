# CAPÍTULO I: MARCO INTRODUCTORIO

## TÍTULO DEL PROYECTO
**Diseño de una Política de Descuentos Alineada con la Rentabilidad por Producto, Mediante Análisis y Simulación de Escenarios, en Juice Corner BD de la Ciudad de Dhaka, Bangladesh**

---

## 1. PLANTEAMIENTO DEL PROBLEMA

### 1.1 Contextualización Empresarial
Juice Corner BD es una cadena comercial del sector gastronómico especializada en la elaboración y venta de jugos naturales, batidos y snacks, con tres sucursales operativas situadas en Dhaka, Bangladesh. La empresa comercializa un menú de 20 productos a través de dos canales: consumo en salón (*dine_in*) y servicio a domicilio (*delivery*), y registra sus transacciones en moneda local, el Taka bangladesí (BDT).

El universo analizado comprende **1.000.000 de órdenes de compra**, **2.498.660 líneas de detalle** y **4.995.377 unidades vendidas**. El período base ($S_0$) va del **11 de enero de 2026 a las 08:00 al 21 de junio de 2026 a las 07:59**: son 161 períodos completos de 24 horas que abarcan **162 fechas de calendario**. En adelante se lo denomina "período base de 162 días". El primer y el último día de calendario son parciales (16 y 8 horas de venta), por lo que los análisis diarios usan los 160 días completos.

> **Nota sobre los datos.** El caso se construye sobre un conjunto de datos sintético de acceso público (thesohanur, s. f.). Algunos patrones son propios de datos generados (pedidos uniformes durante las 24 horas, cupones usados unas 64.000 veces con límites de 100 a 500 usos). Las conclusiones se presentan como ejercicio metodológico de inteligencia de negocios aplicado a un caso realista.

### 1.2 Diagnóstico de la Situación Problemática
La política de descuentos de Juice Corner BD no sigue un criterio económico de margen. Durante el período base, la empresa destinó el **7,24 % de su subtotal neto a descuentos**: 78.843.703,50 BDT, de los cuales 52.376.310 BDT corresponden a descuentos de línea y 26.467.393,50 BDT a cupones.

El análisis de los registros pone de manifiesto cuatro distorsiones:

1. **Descuentos sin relación con el margen del producto.**
   El descuento de línea funciona como una rebaja de precio permanente en 9 de los 20 productos, sin relación con su margen. Productos de alto margen como *Blue Lagoon Mocktail* (margen a precio de lista de 68,72 %; 64,81 % después del descuento) reciben una de las tasas más altas (11,1 %, equivalente a 4.996.080 BDT). Productos de menor margen como *Strawberry Cream Shake* (39,23 %) no reciben descuento, mientras que *Club Sandwich Deluxe* (40,63 %) sí lo recibe (6,7 %).

   Con el costo de ventas (COGS) auditado, la correlación de Pearson entre la tasa de descuento y el margen a precio de lista es prácticamente nula ($r = +0,0045$; $p = 0,985$). Con el costo original del dataset era $r = -0,19$ ($p = 0,415$). En ambos casos no existe una relación positiva entre descuento y rentabilidad.

2. **Cupones aplicados a toda la canasta.**
   El 38,65 % de las órdenes (386.527) usa un cupón. El cupón se descuenta del total de la canasta sin considerar la rentabilidad de los productos que la componen. Cada orden con cupón cede en promedio **68,48 BDT** de margen (26.467.393,50 ÷ 386.527), sin evidencia de que el cupón cambie la mezcla de productos.

3. **Reglas de cupones que no se aplican.**
   El cupón `EID50` se redimió fuera de su período de vigencia en el 94,4 % de sus usos; el cupón `VIP100` se concedió por debajo del monto mínimo en el 18,7 % de las transacciones; y los cinco cupones con límite de usos lo superaron ampliamente.

4. **Demanda homogénea entre productos.**
   El volumen se distribuye de manera plana entre los 20 productos: cada uno concentra cerca del 5 % de las unidades (entre 248.416 y 250.952), con un coeficiente de variación de 0,26 %. Las pruebas de hipótesis (ANOVA, $p = 0,819$; Kruskal-Wallis, $p = 0,908$) no muestran diferencias significativas en la demanda diaria de los productos durante el período. Por lo tanto, la diferencia de descuentos entre productos no responde a una diferencia de rotación.

#### Tabla 1. Evidencia cuantitativa del período base ($S_0$)
| Indicador | Valor observado ($S_0$) | Interpretación |
| :--- | :--- | :--- |
| **Costo de descuentos s/ subtotal neto** | **7,24 %** (78.843.703,50 BDT) | Meta: 5,00 % o menos |
| **Margen bruto post-cupón s/ ventas netas** | **50,64 %** (538.085.603,40 BDT) | Indicador oficial de margen; meta: 51,75 % o más |
| **Margen bruto pre-cupón s/ subtotal neto** | 51,84 % (564.552.996,90 BDT) | Referencia antes de cupones |
| **Productos con descuento de línea** | 9 de 20 (tasas de 6,7 % a 11,1 %) | Rebaja fija todo el período |
| **Descuento en producto de alto margen** | 11,1 % (*Blue Lagoon Mocktail*, margen a lista 68,72 %) | Ejemplo de asignación sin criterio de margen |
| **Descuento en producto de bajo margen** | 6,7 % (*Club Sandwich Deluxe*, 40,63 %) | Descuento en un producto con margen < 45 % |
| **Órdenes con cupón** | **38,65 %** (386.527 órdenes) | Cupón sobre toda la canasta |
| **Margen cedido por orden con cupón** | **68,48 BDT** | Valor medio del cupón |
| **Correlación descuento–margen (*r*)** | $+0,0045$ ($p = 0,985$) | Sin relación positiva |
| **Homogeneidad de la demanda** | ANOVA $p = 0,819$; Kruskal-Wallis $p = 0,908$ | Ningún producto justifica trato preferente por rotación |

*Fuente: elaboración propia con datos de thesohanur (s. f.), validados en `JuiceCorner_DW` (vista `v_kpi_s0`), y COGS auditado de la Etapa 1 (ingredientes + 12 % de merma en frescos + empaque).*

### 1.3 Consecuencias de la Inacción
De mantenerse la política actual:
- **Concentración del gasto en productos de margen bajo o medio.** El 71,4 % del descuento de línea (37,41 millones de BDT) se concentra en 6 productos con margen a lista menor a 60 %.
- **Gasto promocional por encima de la meta.** La empresa seguirá gastando en descuentos unos 24,39 millones de BDT por período por encima de la meta institucional del 5,00 % del subtotal neto.
- **Margen estancado.** El margen bruto post-cupón permanecerá en torno al 50,64 % de las ventas netas, por debajo de la meta del 51,75 %.

### 1.4 Árbol del Problema

```
                                      EFECTOS / CONSECUENCIAS
 ┌────────────────────────────────────────────────────────────────────────────────────────┐
 │ • Margen bruto post-cupón de 50,64 % de ventas netas, por debajo de la meta (≥51,75 %) │
 │ • Gasto en descuentos ~24,39 M BDT por período por encima de la meta del 5 %           │
 │ • 68,48 BDT de margen cedidos en cada orden con cupón                                  │
 └───────────────────────────────────────────┬────────────────────────────────────────────┘
                                             │
                                     PROBLEMA CENTRAL
 ┌───────────────────────────────────────────┴────────────────────────────────────────────┐
 │  POLÍTICA DE DESCUENTOS Y PROMOCIONES DESALINEADA DE LA RENTABILIDAD POR PRODUCTO      │
 │                     EN LAS SUCURSALES DE JUICE CORNER BD                               │
 └───────────────────────────────────────────┬────────────────────────────────────────────┘
                                             │
                                      CAUSAS RAÍCES
 ┌───────────────────────────────────────────┴────────────────────────────────────────────┐
 │ 1. Asignación de descuentos de línea sin considerar el margen unitario.                │
 │ 2. Cupones genéricos aplicados a toda la canasta sin discriminar la mezcla.            │
 │ 3. Falta de controles en cupones (vigencia, montos mínimos y límites de uso).          │
 │ 4. Ausencia de un modelo analítico de simulación y optimización de escenarios.         │
 └────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. FORMULACIÓN DEL PROBLEMA

### 2.1 Pregunta General de Investigación
> **¿Cómo puede un modelo de análisis y simulación de escenarios reducir la pérdida de margen ocasionada por descuentos desalineados con la rentabilidad de los 20 productos de Juice Corner BD, manteniendo los precios de lista y la composición de la carta, durante un período de operación equivalente al período base ($S_1$, 162 días), a partir del análisis del período base observado ($S_0$)?**

---

## 3. OBJETIVOS DE LA INVESTIGACIÓN

### 3.1 Objetivo General
**Diseñar, mediante un modelo de análisis y simulación de escenarios, una política de descuentos para los 20 productos de Juice Corner BD, basada en el análisis del período base de 162 días (1.000.000 de órdenes, $S_0$), que permita, en un período de operación equivalente ($S_1$), reducir el costo de descuentos del 7,24 % al 5,00 % o menos del subtotal neto y elevar el margen bruto post-cupón del 50,64 % al 51,75 % o más de las ventas netas, manteniendo los precios de lista y la composición de la carta, y con una caída de volumen inferior al umbral de equilibrio estimado.**

### 3.2 Objetivos Específicos
1. **OE1. Diagnosticar** la estructura histórica de descuentos (de línea y por cupones) y el margen de contribución de los 20 productos a partir de las 1.000.000 de órdenes del período base.
   - *Entregable:* tabla consolidada de línea base con ventas, descuentos y márgenes por producto.
2. **OE2. Construir** un Data Warehouse dimensional (esquema estrella con la tabla de hechos `FACT_VENTAS`, sus dimensiones y los costos auditados) que garantice la consolidación, gobernanza e integridad contable de las transacciones.
   - *Entregable:* base analítica validada con 0 descuadres contra el sistema transaccional.
3. **OE3. Contrastar** estadísticamente la homogeneidad de la demanda diaria por producto y la correlación entre la tasa de descuento y el margen a precio de lista.
   - *Entregable:* informe de pruebas inferenciales (ANOVA, Kruskal-Wallis, chi-cuadrado, Pearson y Spearman) con $\alpha = 0,05$ y tamaños de efecto.
4. **OE4. Estimar** la sensibilidad del margen a la caída de volumen y determinar el umbral de caída de volumen de equilibrio para cada escenario de política.
   - *Entregable:* modelo de demanda y matriz de umbrales de tolerancia de volumen.
5. **OE5. Simular** escenarios de asignación promocional (línea base, reasignación moderada y optimización lineal orientada a margen) con precios y carta constantes.
   - *Entregable:* matriz comparativa de desempeño financiero y KPIs por escenario.
6. **OE6. Proponer** la política definitiva de descuentos diferenciados y la reglamentación de cupones que cumpla las metas (descuentos $\le 5,00\,\%$ del subtotal neto y margen bruto post-cupón $\ge 51,75\,\%$ de las ventas netas).
   - *Entregable:* manual de políticas comerciales, reglas de validación de cupones y plan de piloto con grupo de control.

### 3.3 Matriz de Operacionalización SMART

| Objetivo | S (Específico) | M (Medible) | A (Alcanzable) | R (Relevante) | T (Temporal) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **General** | Política de descuentos alineada al margen por producto. | Descuentos $\le 5,00\,\%$ del subtotal neto; margen post-cupón $\ge 51,75\,\%$ de ventas netas; correlación $r > 0$. | Demanda plana comprobada; se requiere +1,11 pp de margen. | Corrige la principal fuga de rentabilidad. | Período $S_1$ equivalente (162 días). |
| **OE1** | Diagnóstico de línea base y rentabilidad. | 1.000.000 órdenes; 7,24 % de descuentos; 50,64 % de margen post-cupón. | Datos completos y validados en el DW. | Base de comparación indispensable. | Período base $S_0$. |
| **OE2** | Data Warehouse en esquema estrella con costos. | 2.498.660 hechos; subtotal 1.089.008.540 BDT; COGS 524.455.543,10 BDT; 0 descuadres. | SQL Server y SSIS disponibles. | Fuente única de datos para todas las fases. | Período base $S_0$. |
| **OE3** | Contraste inferencial de demanda y política actual. | Pruebas al 95 % de confianza con tamaño de efecto. | Scripts en R sobre vistas del DW. | Demuestra la falta de criterio de la política actual. | Período base $S_0$. |
| **OE4** | Umbral de caída de volumen de equilibrio. | Umbral en % de unidades por escenario. | Aritmética de márgenes y modelo de demanda. | Mide el riesgo comercial de retirar descuentos. | Parámetros de $S_0$ aplicados a $S_1$. |
| **OE5** | Simulación de escenarios. | BDT, % de descuentos y margen en 3 escenarios. | Programación lineal sobre datos del DW. | Permite elegir el mejor escenario. | Período $S_1$. |
| **OE6** | Política definitiva de descuentos y cupones. | Metas de descuento y margen demostradas en simulación. | Ahorro de referencia ≈ 24,39 M BDT. | Solución gerencial al problema central. | Período $S_1$. |

### 3.4 Indicadores Clave de Rendimiento (KPIs)
Las definiciones siguientes son únicas para todo el proyecto (informe, scripts, DW y tablero).

| KPI | Fórmula | Línea base $S_0$ | Meta $S_1$ | Fuente en el DW |
| :--- | :--- | :--- | :--- | :--- |
| **Costo de descuentos** | (Descuento de línea + cupones) ÷ subtotal neto × 100 | 7,24 % | ≤ 5,00 % | `v_kpi_s0.costo_descuentos_pct_subtotal` |
| **Margen bruto post-cupón** | (Ventas netas − COGS) ÷ ventas netas × 100 | 50,64 % | ≥ 51,75 % | `v_kpi_s0.margen_post_pct_vn` |
| **Alineación descuento–margen** | Correlación de Pearson entre tasa de descuento y margen a lista (20 productos) | $r = +0,0045$ | $r > 0$ y significativa | `v_producto_s0` |
| **Productos con margen < 45 % en promoción** | Conteo de productos con margen a lista < 45 % y descuento > 0 | 1 (*Club Sandwich Deluxe*) | 0 | `v_producto_s0` |
| **Umbral de caída de volumen** | Caída de unidades a partir de la cual el escenario deja de superar a $S_0$ | — | Mayor que la caída esperada | Fase 3 |

**Definiciones.** Subtotal neto = ventas a precio de lista − descuentos de línea. Ventas netas = subtotal neto − cupones (no incluyen cargo de envío ni impuesto). COGS = ingredientes + 12 % de merma en frutas y verduras frescas + empaque.

**Indicadores que se reportan, pero que no son metas:**
- **EBIT.** Margen bruto post-cupón − OPEX. El OPEX se divide en fijo (sueldos, alquiler y depreciación: 255.009.875,16 BDT por período) y variable (publicidad: 2 % de las ventas netas). En $S_0$ el EBIT es de 261.824.905,31 BDT (24,64 % de las ventas netas).
- **Ahorro de referencia.** ≈ 24,39 M BDT, la diferencia entre 7,24 % y 5,00 % del subtotal neto de $S_0$. El monto exacto depende del subtotal neto de cada escenario, porque al reducir los descuentos de línea el subtotal neto aumenta.

### 3.5 Requerimientos de Información

| Información requerida | Origen | Uso |
| :--- | :--- | :--- |
| Ventas por línea, producto, día, sucursal y canal | `orders`, `order_items` → `FACT_VENTAS` | Línea base, pruebas estadísticas y panel diario |
| Descuento de línea por producto | `products`, `order_items` | Tasa de descuento y alineación con el margen |
| Cupones y sus reglas (valor, mínimo, vigencia y límites) | `coupons`, `orders` → `DIM_CUPON` | Costo y cumplimiento de reglas |
| Costo unitario por producto (ingredientes, merma y empaque) | Esquema `auditado` (Etapa 1) → `DIM_PRODUCTO` | Margen por producto |
| Clientes y frecuencia de uso de cupón | `customers`, `orders` | Segmentación de Marketing |
| Supuestos financieros (OPEX fijo y variable, metas) | Excel de finanzas → `PARAM_FINANCIEROS` | Estado de resultados y EBIT |

**Información no disponible y supuestos declarados:**

| Dato faltante | Supuesto |
| :--- | :--- |
| Respuesta de la demanda al cambiar un descuento | No se fija un valor: se calcula el umbral de caída de volumen de equilibrio y se propone un piloto con grupo de control |
| Costo de reparto y comisiones de medios de pago | Fuera del COGS; se evalúa como costo variable en la Fase 4 |
| Estacionalidad de precios de insumos en $S_1$ | Se usan los precios auditados de $S_0$ y se analiza la sensibilidad en la Fase 4 |

### 3.6 Horizonte Temporal y Metas

El período $S_1$ se define como un período de operación de la misma duración que $S_0$ (162 días), para que volúmenes y montos sean comparables uno a uno.

#### Tabla 2. Metas: período base ($S_0$) vs. período de aplicación ($S_1$)
| Indicador | $S_0$ (política actual) | $S_1$ (meta) | Criterio |
| :--- | :--- | :--- | :--- |
| **Unidades vendidas** | 4.995.377 | Caída menor al umbral de equilibrio | Riesgo de volumen controlado |
| **Costo de descuentos (% subtotal neto)** | **7,24 %** | **≤ 5,00 %** | Reducción ≥ 2,24 pp |
| **Monto de descuentos** | 78.843.703,50 BDT | ≈ 54,45 M BDT o menos | Ahorro de referencia ≈ 24,39 M BDT |
| **Margen bruto post-cupón (% ventas netas)** | **50,64 %** | **≥ 51,75 %** | Aumento ≥ 1,11 pp |
| **Alineación descuento–margen** | $r = +0,0045$ | $r > 0$ | Descuento concentrado en productos rentables |

---

## 4. JUSTIFICACIÓN Y DELIMITACIÓN DE LA INVESTIGACIÓN

### 4.1 Justificación Teórica y Metodológica
El descuento comercial no debe concebirse como un recurso promocional indiscriminado, sino como una herramienta subordinada al margen de contribución. Metodológicamente, el proyecto integra un Data Warehouse con costos auditados, la contrastación estadística inferencial, la modelización de la demanda y la optimización lineal en una solución de inteligencia de negocios.

### 4.2 Justificación Práctica y Económica
Alcanzar la meta del 5 % libera, como referencia, unos 24,39 millones de BDT por período, sin aumentar precios de venta ni requerir inversión en infraestructura.

### 4.3 Delimitación de la Investigación
- **Espacial:** las tres sucursales de Juice Corner BD en Dhaka, Bangladesh.
- **Temporal:** período base de 162 días (11/01/2026 08:00 a 21/06/2026 07:59), proyectado a un período equivalente $S_1$.
- **Operativa:** reglas de asignación de descuentos por producto y gobernanza de cupones. Quedan fuera de alcance los cambios en precios de lista, recetas y carta.

---

## 5. MARCO METODOLÓGICO

### 5.1 Enfoque: Cuantitativo
El enfoque es cuantitativo y deductivo: parte de la maximización del margen y la contrasta con el registro de 1.000.000 de órdenes del período base, con pruebas inferenciales a un nivel de significancia $\alpha = 0,05$.

### 5.2 Diseño: No Experimental y Transversal Analítico
- **No experimental:** las variables (precios, costos, frecuencias y descuentos) se analizan tal como ocurrieron en $S_0$; los efectos de la nueva política se evalúan con modelos de simulación.
- **Transversal analítico:** la serie de 162 días se analiza de forma consolidada por producto, canal y sucursal. Se verificó la ausencia de tendencia y de efecto por día de la semana.

### 5.3 Tipo y Alcance: Correlacional y Explicativo
- **Correlacional:** mide la asociación entre la tasa de descuento de cada producto y su margen (Pearson y Spearman).
- **Explicativo:** identifica las causas de la pérdida de margen y cuantifica el efecto de la nueva política sobre la rentabilidad.

### 5.4 Sistema de Hipótesis

#### Hipótesis de Investigación ($H_i$)
> **$H_i$:** Una política de descuentos alineada con el margen bruto por producto permite reducir el costo de descuentos al 5,00 % o menos del subtotal neto y elevar el margen bruto post-cupón al 51,75 % o más de las ventas netas en el período $S_1$, manteniendo precios de lista y carta, siempre que la caída de volumen sea menor que el umbral de equilibrio del escenario elegido.

#### Hipótesis Nula ($H_0$)
> **$H_0$:** Ninguna política de descuentos estructurada a partir del margen alcanza simultáneamente ambas metas sin que la caída de volumen necesaria para anular la mejora sea menor que la caída esperada.

*Nota metodológica:* con volumen constante, cualquier recorte de descuento eleva el margen en la misma cuantía; por ello, la parte contrastable de la hipótesis es el riesgo de volumen. Se evalúa comparando el umbral de equilibrio de cada escenario con la caída esperada, y se propone validarla con un piloto con grupo de control.

#### Hipótesis Estadísticas Secundarias
1. **Correlación descuento–margen:**
   - $H_{0,1}: \rho = 0$.
   - *Resultado:* $r = +0,0045$ ($p = 0,985$) con COGS auditado. No se rechaza $H_{0,1}$: la política actual no premia la rentabilidad.
2. **Homogeneidad de la demanda entre productos:**
   - $H_{0,2}: \mu_1 = \mu_2 = \dots = \mu_{20}$ (unidades diarias por producto).
   - *Resultado:* ANOVA $F = 0,70$, $p = 0,819$, $\eta^2 = 0,004$; Kruskal-Wallis $H = 11,45$, $p = 0,908$. No se rechaza $H_{0,2}$: la demanda es uniforme.

### 5.5 Métodos, Técnicas e Instrumentos
- **Métodos teóricos:** hipotético-deductivo y analítico-sintético.
- **Técnicas y herramientas:**
  - *ETL:* PowerShell (.NET `SqlBulkCopy`) para la carga del sistema transaccional y un paquete SSIS para la carga del Data Warehouse.
  - *Almacenamiento:* Microsoft SQL Server 2014 con Data Warehouse dimensional (esquema estrella) y vistas de lectura por fase.
  - *Análisis estadístico:* R sobre las vistas del Data Warehouse.
  - *Modelización y optimización:* Python (regresión y programación lineal) con resultados escritos de vuelta en el Data Warehouse.
  - *Visualización:* Power BI.

### 5.6 Población y Fuentes de Información
- **Población:** totalidad del registro del período base: 1.000.000 de órdenes, 2.498.660 líneas, 20 productos, 3 sucursales y 6 cupones.
- **Criterio muestral:** censo (100 % de los registros).
- **Fuentes:** base transaccional `JuiceCorner_OLTP` (incluido el esquema `auditado` con los costos de la Etapa 1) y Data Warehouse `JuiceCorner_DW`.

---

## 6. REFERENCIAS BIBLIOGRÁFICAS

- Bernal, C. A. (2016). *Metodología de la investigación: Administración, economía, humanidades y ciencias sociales* (4.ª ed.). Pearson Educación de Colombia.
- Hernández-Sampieri, R., Fernández-Collado, C., & Baptista-Lucio, P. (2014). *Metodología de la investigación* (6.ª ed.). McGraw-Hill Education.
- Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling* (3rd ed.). John Wiley & Sons.
- thesohanur. (s. f.). *Restaurant & Food Delivery Relational Database* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/thesohanur/restaurant-and-food-delivery-relational-database
- Universidad Privada del Valle. (2026). *Guía de aprendizaje. Capítulo I – Marco introductorio*. Departamento de Ingeniería de Sistemas e Informática.
