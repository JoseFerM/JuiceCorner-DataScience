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

#### Tabla 1. Evidencia cuantitativa del período base (S0)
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

La estructura de los objetivos específicos aplica el marco SMART propuesto por Doran (1981), asegurando criterios verificables antes de la simulación (Tabla 2).

#### Tabla 2. Matriz de operacionalización SMART de los objetivos

| Objetivo | S (Específico) | M (Medible) | A (Alcanzable) | R (Relevante) | T (Temporal) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **General** | Política de descuentos alineada al margen por producto. | Descuentos $\le 5,00\,\%$ del subtotal neto; margen post-cupón $\ge 51,75\,\%$ de ventas netas; correlación $r > 0$. | Demanda plana comprobada; se requiere +1,11 pp de margen. | Corrige la principal fuga de rentabilidad. | Período $S_1$ equivalente (162 días). |
| **OE1** | Diagnóstico de línea base y rentabilidad. | 1.000.000 órdenes; 7,24 % de descuentos; 50,64 % de margen post-cupón. | Datos completos y validados en el DW. | Base de comparación indispensable. | Período base $S_0$. |
| **OE2** | Data Warehouse en esquema estrella con costos. | 2.498.660 hechos; subtotal 1.089.008.540 BDT; COGS 524.455.543,10 BDT; 0 descuadres. | SQL Server y SSIS disponibles. | Fuente única de datos para todas las fases. | Período base $S_0$. |
| **OE3** | Contraste inferencial de demanda y política actual. | Pruebas al 95 % de confianza con tamaño de efecto. | Scripts en R sobre vistas del DW. | Demuestra la falta de criterio de la política actual. | Período base $S_0$. |
| **OE4** | Umbral de caída de volumen de equilibrio. | Umbral en % de unidades por escenario. | Aritética de márgenes y modelo de demanda. | Mide el riesgo comercial de retirar descuentos. | Parámetros de $S_0$ aplicados a $S_1$. |
| **OE5** | Simulación de escenarios. | BDT, % de descuentos y margen en 3 escenarios. | Programación lineal sobre datos del DW. | Permite elegir el mejor escenario. | Período $S_1$. |
| **OE6** | Política definitiva de descuentos y cupones. | Metas de descuento y margen demostradas en simulación. | Ahorro de referencia ≈ 24,39 M BDT. | Solución gerencial al problema central. | Período $S_1$. |

*Fuente: elaboración propia.*

### 3.4 Indicadores Clave de Rendimiento (KPIs)
Las definiciones de la Tabla 3 son únicas para todo el proyecto (informe, scripts, Data Warehouse y tablero).

#### Tabla 3. Indicadores clave: definición, línea base y meta

| KPI | Fórmula | Línea base $S_0$ | Meta $S_1$ | Fuente en el DW |
| :--- | :--- | :--- | :--- | :--- |
| **Costo de descuentos** | (Descuento de línea + cupones) ÷ subtotal neto × 100 | 7,24 % | ≤ 5,00 % | `v_kpi_s0.costo_descuentos_pct_subtotal` |
| **Margen bruto post-cupón** | (Ventas netas − COGS) ÷ ventas netas × 100 | 50,64 % | ≥ 51,75 % | `v_kpi_s0.margen_post_pct_vn` |
| **Alineación descuento–margen** | Correlación de Pearson entre tasa de descuento y margen a lista (20 productos) | $r = +0,0045$ | $r > 0$ y significativa | `v_producto_s0` |
| **Productos con margen < 45 % en promoción** | Conteo de productos con margen a lista < 45 % y descuento > 0 | 1 (*Club Sandwich Deluxe*) | 0 | `v_producto_s0` |
| **Umbral de caída de volumen** | Caída de unidades a partir de la cual el escenario deja de superar a $S_0$ | — | Mayor que la caída esperada | Fase 3 |

*Fuente: elaboración propia con datos validados en `JuiceCorner_DW`.*

**Definiciones.** Subtotal neto = ventas a precio de lista − descuentos de línea. Ventas netas = subtotal neto − cupones (no incluyen cargo de envío ni impuesto). COGS = ingredientes + 12 % de merma en frutas y verduras frescas + empaque.

**Indicadores que se reportan, pero que no son metas:**
- **EBIT.** Margen bruto post-cupón − OPEX. El OPEX se divide en fijo (sueldos, alquiler y depreciación: 255.009.875,16 BDT por período) y variable (publicidad: 2 % de las ventas netas). En $S_0$ el EBIT es de 261.824.905,31 BDT (24,64 % de las ventas netas).
- **Ahorro de referencia.** ≈ 24,39 M BDT, la diferencia entre 7,24 % y 5,00 % del subtotal neto de $S_0$. El monto exacto depende del subtotal neto de cada escenario, porque al reducir los descuentos de línea el subtotal neto aumenta.

### 3.5 Requerimientos de Información

La Tabla 4 resume la información necesaria y su origen; la Tabla 5, los datos que no están disponibles y el supuesto con que se cubren.

#### Tabla 4. Información requerida y origen

| Información requerida | Origen | Uso |
| :--- | :--- | :--- |
| Ventas por línea, producto, día, sucursal y canal | `orders`, `order_items` → `FACT_VENTAS` | Línea base, pruebas estadísticas y panel diario |
| Descuento de línea por producto | `products`, `order_items` | Tasa de descuento y alineación con el margen |
| Cupones y sus reglas (valor, mínimo, vigencia y límites) | `coupons`, `orders` → `DIM_CUPON` | Costo y cumplimiento de reglas |
| Costo unitario por producto (ingredientes, merma y empaque) | Esquema `auditado` (Etapa 1) → `DIM_PRODUCTO` | Margen por producto |
| Clientes y frecuencia de uso de cupón | `customers`, `orders` | Segmentación de Marketing |
| Supuestos financieros (OPEX fijo y variable, metas) | Excel de finanzas → `PARAM_FINANCIEROS` | Estado de resultados y EBIT |

*Fuente: elaboración propia con base en el esquema transaccional de thesohanur (s. f.).*

#### Tabla 5. Información faltante y supuestos declarados

| Dato faltante | Supuesto |
| :--- | :--- |
| Respuesta de la demanda al cambiar un descuento | No se fija un valor: se calcula el umbral de caída de volumen de equilibrio y se propone un piloto con grupo de control |
| Costo de reparto y comisiones de medios de pago | Fuera del COGS; se evalúa como costo variable en la Fase 4 |
| Estacionalidad de precios de insumos en $S_1$ | Se usan los precios auditados de $S_0$ y se analiza la sensibilidad en la Fase 4 |

*Fuente: elaboración propia.*

### 3.6 Horizonte Temporal y Metas

El período $S_1$ se define como un período de operación de la misma duración que $S_0$ (162 días), para que volúmenes y montos sean comparables uno a uno.

Las metas de $S_1$ son las de la Tabla 3: costo de descuentos de 5,00 % o menos del subtotal neto (reducción de al menos 2,24 pp) y margen bruto post-cupón de 51,75 % o más de las ventas netas (aumento de al menos 1,11 pp), con una caída de unidades menor que el umbral de equilibrio del escenario elegido.

---

## 4. JUSTIFICACIÓN Y DELIMITACIÓN DE LA INVESTIGACIÓN

### 4.1 Justificación Teórica y Metodológica
El descuento comercial no debe concebirse como un recurso promocional indiscriminado, sino como una herramienta subordinada al margen de contribución. Metodológicamente, el proyecto integra un Data Warehouse con costos auditados, la contrastación estadística inferencial, la modelización de la demanda y la optimización lineal en una solución de inteligencia de negocios (Bernal, 2016; Hernández-Sampieri et al., 2014; Kimball & Ross, 2013).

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

# CAPÍTULO II: CONSTRUCCIÓN Y ORGANIZACIÓN DE LOS DATOS

Este capítulo desarrolla el segundo objetivo específico (OE2) y corresponde a la Fase 2 del proyecto: la construcción del repositorio analítico bajo modelado dimensional en estrella (Kimball & Ross, 2013) que sustenta el diagnóstico, el contraste estadístico, el análisis financiero y la simulación de escenarios, alineado con la guía metodológica institucional (Universidad Privada del Valle, 2026). El Data Warehouse es la fuente única de datos de las fases siguientes: los scripts de R y Python y el tablero de Power BI leen de sus vistas, no de archivos CSV.

## 2.1 Identificación de Fuentes de Datos

Hay dos fuentes. La primera es el sistema transaccional (TPS) de pedidos, implementado en Microsoft SQL Server 2014 en la base `JuiceCorner_OLTP`, con 19 tablas (thesohanur, s. f.). La segunda es el esquema `auditado` de la misma base, que actúa como área de preparación (*staging*) de los costos auditados en la Etapa 1 del análisis financiero: catálogo de 45 insumos, 112 líneas de receta y parámetros por producto. El Data Warehouse usa 16 tablas del TPS y la tabla `auditado.parametros_optimizacion_lp` (Tabla 6). Las tablas originales `ingredients`, `product_ingredients` e `inventory` no se cargan, porque los costos se toman de la versión auditada.

#### Tabla 6. Tablas utilizadas como fuente

| Tabla de origen | Tipo | Registros | Destino en el Data Warehouse |
| :--- | :--- | :--- | :--- |
| `orders` | Cabecera del pedido | 1.000.000 | Claves, atributos degenerados, importes prorrateados y fecha |
| `order_items` | Detalle del pedido | 2.498.660 | `FACT_VENTAS` (grano de la tabla de hechos) |
| `payments` | Detalle del pedido | 1.000.000 | Método de pago principal |
| `deliveries` | Detalle del pedido | 550.245 | Repartidor y minutos de entrega |
| `reviews` | Transacción relacionada | 748.743 | Calificación de la línea |
| `customers` | Maestro | 5.000 | `DIM_CLIENTE` |
| `customer_addresses` | Maestro relacionado | 6.627 | Puente hacia `DIM_ZONA_ENTREGA` |
| `delivery_zones` | Maestro | 5 | `DIM_ZONA_ENTREGA` |
| `delivery_personnel` | Maestro | 6 | `DIM_REPARTIDOR` |
| `products` | Maestro | 20 | `DIM_PRODUCTO` (atributos y precio de lista) |
| `categories` | Catálogo | 5 | `DIM_PRODUCTO` (desnormalizado) |
| `branches` | Maestro | 3 | `DIM_SUCURSAL` |
| `dining_tables` | Maestro | 30 | Número de mesa (atributo degenerado) |
| `coupons` | Maestro | 6 | `DIM_CUPON` y banderas de cumplimiento en el hecho |
| `promotions` y `product_promotions` | Maestro y relación | 5 y 13 | Indicador `en_promocion` |
| `auditado.parametros_optimizacion_lp` | Staging de costos (Etapa 1) | 20 | Costo, margen, tramo y parámetros de `DIM_PRODUCTO` |

*Fuente: Elaboración propia con base en el decálogo del Data Warehouse, los archivos de origen de thesohanur (s. f.) y la base financiera auditada de la Etapa 1.*

## 2.2 Integración y Limpieza de Datos

Las reglas de integración y limpieza siguen el decálogo técnico del Data Warehouse y se resumen en la Tabla 7.

#### Tabla 7. Reglas de integración y limpieza aplicadas

| Regla | Tratamiento |
| :--- | :--- |
| **Claves** | Cada dimensión tiene una clave sustituta y conserva la clave natural del TPS en una columna única (sufijo `_nk`), que el ETL usa para buscar y actualizar registros. |
| **Miembros comodín** | La clave −1 representa al cliente invitado, a la zona "No aplica" (salón), al repartidor "No aplica" y al método "Sin pago". Así todas las claves foráneas del hecho son obligatorias. |
| **Datos excluidos** | No se cargan `password_hash`, `loyalty_balance` ni `referral_code` (cliente), ni `license_number`, `availability` o la ubicación en tiempo real (repartidor). |
| **Desnormalización** | La tabla `categories` se integra en `DIM_PRODUCTO` para evitar un esquema copo de nieve, y el número de mesa se guarda en el hecho. |
| **Tipos de datos** | Los valores BIT del TPS se convierten a S/N y el método de pago se carga desde el enumerado de 6 valores con un nombre descriptivo. |
| **Prorrateo** | El cupón, el envío, el impuesto y el descuento de cabecera se reparten entre las líneas con el peso de línea (subtotal de la línea ÷ suma de subtotales del pedido), redondeado a dos decimales. La última línea de cada pedido recibe el resto, de modo que cada pedido y el total cuadran al centavo. |
| **Monto neto** | `monto_neto` = subtotal − cupón + envío + impuesto. El subtotal de la línea ya está neto del descuento de línea, por lo que no se resta de nuevo. |
| **Costo y margen** | `costo_linea` = cantidad × COGS unitario auditado; `margen_bruto_linea` = subtotal − cupón − `costo_linea` (margen después de cupones, base del KPI oficial). |
| **Cumplimiento de cupones** | `cupon_fuera_vigencia` = 'S' si la fecha del pedido está fuera del período del cupón; `cupon_bajo_minimo` = 'S' si la venta a precio de lista del pedido es menor que su monto mínimo. Los pedidos sin cupón llevan 'N'. |
| **Pago principal** | Si un pedido tiene varios pagos, se usa el de estado exitoso con mayor monto. |
| **Zona de entrega** | Se obtiene con la ruta `address_id` → `zone_id` solo para pedidos de delivery; los pedidos en salón llevan la zona −1. |
| **Auditoría** | El ETL compara la suma de `monto_neto` de cada pedido con `orders.total_amount` y registra las diferencias en `audit.AUDITORIA_CUADRE_PEDIDOS`. |

*Fuente: Elaboración propia con base en el decálogo del Data Warehouse y el paquete `DW_JUICE_CORNER.dtsx`.*

La fórmula del monto neto coincide con la verificación estadística del Capítulo III: en el 100 % de las órdenes, el total es igual al subtotal menos el cupón, más el envío y el impuesto. Esto confirma que no se debe restar otra vez el descuento del pedido, porque ya equivale a la suma de los descuentos de línea.

El análisis de la fuente también mostró los siguientes casos que el ETL debe manejar. Hay 19 pedidos de delivery sin registro de entrega y 12 entregas todavía en camino, por lo que sus minutos de entrega quedan nulos. Hay 50 pedidos sin pago exitoso (40 pendientes y 10 reembolsados), que van al método "Sin pago". Las 748.743 reseñas están aprobadas y no se repiten por pedido y producto, así que unirlas no multiplica las filas; solo esas líneas tienen calificación y las demás quedan nulas.

## 2.3 Proceso ETL

El proceso se construyó como un paquete de SQL Server Integration Services (`DW_JUICE_CORNER.dtsx`), desarrollado en Visual Studio con destino SSIS 2017 y ejecutado contra SQL Server 2014. Usa dos conexiones OLE DB: `CM_OLTP` (origen) y `CM_DW` (destino). Como muestra la Figura 1, el flujo de control encadena 14 tareas.

1. **Limpieza (T1).** Vacía solo `FACT_VENTAS` y la tabla de auditoría. Las dimensiones no se vacían, para que sus claves sustitutas no cambien entre cargas y la tabla de escenarios siga apuntando a los productos correctos.
2. **Calendario y catálogo (T2 y T3).** Completan el calendario mensual y el catálogo de métodos de pago, agregando solo lo que falte.
3. **Dimensiones (T4 a T8).** Cliente, sucursal, zona de entrega, repartidor y producto se cargan con flujos de datos que usan la transformación *Slowly Changing Dimension* de tipo 1: insertan los registros nuevos y sobrescriben los atributos que cambiaron, usando la clave natural. La dimensión producto une `products`, `categories` y los costos auditados.
4. **Cupones y parámetros (T9 y T10).** Copian las reglas de los cupones a `DIM_CUPON` y los supuestos financieros a `PARAM_FINANCIEROS`.
5. **Hecho (T11).** Un flujo de datos carga `FACT_VENTAS` con una consulta que une cada línea con la cabecera del pedido, busca las claves sustitutas, prorratea los importes de cabecera con ajuste de resto, calcula costo y margen, y marca el cumplimiento de los cupones.
6. **Cierre (T12 a T14).** Registran los pedidos descuadrados, recalculan la línea base E1 en `FACT_ESCENARIO` y ejecutan un control final que detiene el paquete con error si las líneas, los cupones o el cuadre no coinciden con el TPS, o si algún producto no tiene costo.

La ejecución mostrada se completó con todas las tareas en verde. La advertencia de T8 indica un posible truncamiento de `tramo_margen` que no ocurre, porque el valor más largo tiene 26 caracteres. Las consultas de cada tarea se documentan en el archivo `SSIS_JuiceCorner_DW_consultas.sql`.

#### Figura 1. Flujo de control del paquete ETL en SQL Server Integration Services

![Flujo de control del paquete ETL](../img/figura1_flujo_etl.png)

*Fuente: Elaboración propia. Captura del paquete `DW_JUICE_CORNER.dtsx` después de una ejecución exitosa, recortada y convertida a escala de grises.*

## 2.4 Diseño del Modelo de Datos

El modelo es un esquema estrella con una tabla de hechos, `FACT_VENTAS`, y ocho dimensiones (Figura 2). Siete se relacionan con el hecho mediante claves foráneas; `DIM_CUPON` se relaciona por el código del cupón. El grano del hecho es una fila por línea de pedido, por lo que los pedidos se cuentan con `COUNT(DISTINCT order_id)` y nunca sumando filas. Dos tablas de apoyo completan el modelo: `PARAM_FINANCIEROS`, con los supuestos de OPEX, merma, empaque y metas, y `FACT_ESCENARIO`, donde se guardan los resultados de los escenarios E1, E2 y E3 por producto. La Tabla 8 describe las dimensiones y la Tabla 9 los campos del hecho.

#### Figura 2. Modelo dimensional en estrella de JuiceCorner_DW

![Modelo dimensional en estrella](../img/figura2_modelo_estrella.png)

*Fuente: Elaboración propia con base en la estructura de `JuiceCorner_DW`.*

#### Tabla 8. Dimensiones del Data Warehouse

| Dimensión | Origen | Atributos principales | Filas |
| :--- | :--- | :--- | :--- |
| `DIM_TIEMPO` | Calendario generado | Clave AAAAMM, mes, nombre del mes, semestre y año | 24 meses (2025–2026); 6 con ventas |
| `DIM_CLIENTE` | `customers` | Nombre, teléfono, correo, verificaciones, es_referido y fecha de registro | 5.001 |
| `DIM_PRODUCTO` | `products`, `categories` y `auditado` | Nombre, categoría, temporada, precio de lista y efectivo, COGS y su desglose (ingredientes, merma y empaque), margen a lista, tramo, regla S1 y límites de descuento | 20 |
| `DIM_SUCURSAL` | `branches` | Nombre, dirección, teléfono, coordenadas y estado | 3 |
| `DIM_ZONA_ENTREGA` | `delivery_zones` | Nombre, tarifa base, pedido mínimo, minutos estimados y estado | 6 |
| `DIM_REPARTIDOR` | `delivery_personnel` | Nombre, teléfono, tipo y número de vehículo | 7 |
| `DIM_METODO_PAGO` | `payments.method` | Código y nombre del método | 7 |
| `DIM_CUPON` | `coupons` | Código, tipo y valor del descuento, monto mínimo, vigencia y límites de uso | 6 |

*Fuente: Elaboración propia. Las filas incluyen el miembro comodín −1 cuando corresponde.*

#### Tabla 9. Campos de FACT_VENTAS por grupo

| Grupo | Campos | Descripción |
| :--- | :--- | :--- |
| Identificadores del TPS | `order_item_id`, `order_id`, `order_number` | Línea y pedido de origen |
| Claves foráneas | `tiempo_key`, `cliente_key`, `producto_key`, `sucursal_key`, `zona_key`, `repartidor_key`, `metodo_pago_key` | Una por dimensión, todas obligatorias |
| Atributos degenerados | `tipo_pedido`, `estado_pedido`, `codigo_cupon`, `numero_mesa`, `en_promocion` | Contexto del pedido; `codigo_cupon` enlaza con `DIM_CUPON` |
| Fecha y hora | `fecha_pedido`, `hora_pedido` | Grano diario y horario para el análisis de la Fase 3 |
| Medidas de línea | `quantity`, `unit_price`, `descuento_linea`, `subtotal` | Tomadas del detalle del pedido |
| Medidas prorrateadas | `descuento_pedido_prorr`, `descuento_cupon_prorr`, `costo_envio_prorr`, `impuesto_prorr` | Importes de la cabecera repartidos por peso de línea, con ajuste de resto |
| Medida neta | `monto_neto` | Subtotal − cupón + envío + impuesto |
| Costo y margen | `costo_unitario`, `costo_linea`, `margen_bruto_linea` | COGS auditado y margen después de cupones |
| Cumplimiento de cupones | `cupon_fuera_vigencia`, `cupon_bajo_minimo` | S/N por pedido |
| Logística y satisfacción | `calificacion`, `minutos_entrega`, `line_count` | Nulos si no hay dato; `line_count` es siempre 1 |

*Fuente: Elaboración propia con base en la estructura de `JuiceCorner_DW`.*

## 2.5 Construcción del Data Warehouse y Controles de Validación

El Data Warehouse se construyó en SQL Server 2014. El script `JuiceCorner_DW.sql` crea la base, el esquema `audit`, las dimensiones y la tabla de hechos con clave primaria, restricción única sobre `order_item_id`, restricciones de dominio, siete claves foráneas e índices analíticos. Los scripts `Completar_DW_Fases_3_a_6.sql` y `Vistas_DW_Fases_3_a_6.sql` agregan las columnas de costo, `DIM_CUPON`, `PARAM_FINANCIEROS`, `FACT_ESCENARIO` y siete vistas de lectura, una por uso: `v_kpi_s0`, `v_producto_s0`, `v_panel_diario`, `v_pedido`, `v_cupones_cumplimiento`, `v_cliente_segmento` y `v_escenarios`.

La Tabla 10 compara cada control con el valor de la fuente. Las consultas se entregan en `Controles_DW.sql` y `Validacion_Costos_DW.sql`; además, la tarea T14 del paquete repite los controles críticos en cada carga. Los resultados de la carga con SSIS fueron idénticos a los de la carga anterior en las 12 medidas comparadas.

#### Tabla 10. Controles de validación de la carga

| Control | Valor esperado en la fuente | Resultado en el DW |
| :--- | :--- | :--- |
| Filas de `FACT_VENTAS` | 2.498.660 | Coincide con `order_items` |
| Pedidos distintos (`COUNT DISTINCT order_id`) | 1.000.000 | Coincide con `orders` |
| Unidades | 4.995.377 | Coincide |
| Suma de subtotal (BDT) | 1.089.008.540 | Coincide con `orders.subtotal` |
| Descuento de línea (BDT) | 52.376.310 | Coincide |
| Cupones prorrateados (BDT) | 26.467.393,50 | Coincide al centavo |
| Envío e impuesto prorrateados (BDT) | 31.949.820,00 y 53.127.057,10 | Coinciden al centavo |
| Suma de `monto_neto` (BDT) | 1.147.618.023,60 | Coincide con `orders.total_amount` |
| Filas en `AUDITORIA_CUADRE_PEDIDOS` | 0 | Sin pedidos descuadrados |
| COGS total (BDT) | 524.455.543,10 | Coincide con la base financiera auditada |
| Margen bruto post-cupón (BDT) | 538.085.603,40 (50,64 % de ventas netas) | Coincide |
| Pedidos de delivery / sin repartidor | 550.264 / 19 | Coinciden; clave −1 asignada |
| Pedidos con método "Sin pago" | 50 | Coincide |
| Líneas con calificación | 748.743 | Coincide con `reviews` aprobadas |
| Pedidos con cupón | 386.527 | Coincide |
| Panel diario (`v_panel_diario`) | 19.200 filas, 160 días completos | Coincide |

*Fuente: Elaboración propia con los resultados de `Controles_DW.sql` y `Validacion_Costos_DW.sql` (03/12/2026).*

## 2.6 Limitaciones y Decisiones Pendientes

Las limitaciones de la versión anterior (falta de costos, grano solo mensual y reglas de cupones fuera del Data Warehouse) quedaron resueltas. Persisten las siguientes:

- **Fecha diaria como atributo degenerado.** `DIM_TIEMPO` mantiene grano mensual y la fecha y hora diarias se guardan en el hecho. Una dimensión de fecha diaria (con día de la semana y feriados) sería más fiel al modelo de Kimball.
- **Cupón sin clave foránea física.** `DIM_CUPON` se relaciona con el hecho por código y se recrea en cada carga, porque copia todas las columnas de `coupons`.
- **Costos estáticos.** `DIM_PRODUCTO` guarda un único COGS por producto (tipo 1), sin historia ni estacionalidad de precios de insumos; los escenarios de $S_1$ usan los costos auditados de $S_0$.
- **Costos variables fuera del modelo.** El costo de reparto y las comisiones de los medios de pago no están en el Data Warehouse; se evalúan en la Fase 4.
- **Versión del paquete.** El paquete tiene destino SSIS 2017 porque la herramienta disponible no ofrece 2014; se ejecuta desde Visual Studio y no se despliega en el catálogo del servidor 2014.

---

# CAPÍTULO III: ANÁLISIS ESTADÍSTICO Y MODELIZACIÓN

Este capítulo desarrolla el tercer objetivo específico (OE3) y corresponde a la Fase 3 del proyecto. Presenta el análisis exploratorio y las pruebas inferenciales que verifican la línea base del Capítulo I y cuantifican la desalineación entre descuentos y margen.

## 3.1 Datos y Método

El análisis se realizó en R sobre las 1.000.000 de órdenes y 2.498.660 líneas de pedido del dataset original de 162 fechas (del 11 de enero al 21 de junio de 2026; thesohanur, s. f.). Antes de analizar se comprobó que los datos cuadran: las identidades contables de cada orden (subtotal, descuentos y total) se cumplen en el 100 % de los registros y no hay líneas sin orden. Las pruebas paramétricas y no paramétricas usan un nivel de significancia α = 0,05 (Montgomery & Runger, 2020; Siegel & Castellan, 1988). Como con un millón de órdenes casi cualquier diferencia resulta significativa, cada prueba se acompaña de un tamaño de efecto —*V* de Cramér para asociación categórica (Agresti, 2018; Cramér, 1946), η² para varianza explicada y *d* de Cohen para diferencias estandarizadas de medias (Cohen, 1988)— priorizando la relevancia práctica. Los análisis diarios se realizan sobre la serie completa de 160 días completos, excluyendo el primer y el último día por estar incompletos.

La Tabla 11 define los indicadores clave que se recalculan al cierre de cada fase, armonizados con la auditoría de costos Etapa 1 (COGS real con merma y empaque; margen bruto global medido después de cupones sobre ventas netas: 50,64 %, equivalente a 49,41 % sobre subtotal neto).

#### Tabla 11. Indicadores clave del proyecto

| KPI | Fórmula | Línea base | Meta | Verificación |
| :--- | :--- | :--- | :--- | :--- |
| Costo de descuentos | (Descuentos de línea + descuentos por cupón) ÷ subtotal neto × 100 | 7,24 % | 5 % o menos | Fases 4 y 5 |
| Margen bruto global (post-cupón) | (Ventas netas − COGS real auditado) ÷ ventas netas × 100 | 50,64 % *(49,41 % s/ subtotal)* | 51,75 % o más s/ ventas netas | Fases 4 y 5 |
| Alineación descuento–margen | Correlación de Pearson entre la tasa de descuento y el margen a precio de lista de los 20 productos | −0,19 *(base R)* / +0,0045 *(auditado)* | Positiva (mayor que 0) | Fases 3 y 5 |

*Fuente: Elaboración propia. Subtotal neto: ventas después del descuento de línea.*

## 3.2 Análisis Exploratorio

La Tabla 12 recalcula las cifras de la línea base y confirma los valores del Capítulo I. Los descuentos suman 78,8 millones de BDT: 52,4 millones de descuento de línea y 26,5 millones de cupones.

#### Tabla 12. Línea base verificada con los datos

| Indicador | Valor |
| :--- | :--- |
| Órdenes | 1.000.000 |
| Unidades vendidas | 4.995.377 |
| Ventas netas del descuento de línea (BDT) | 1.089.008.540 |
| Descuento de línea (BDT) | 52.376.310 |
| Descuento por cupón (BDT) | 26.467.394 |
| Costo de descuentos sobre el subtotal neto | 7,24 % |
| Margen bruto global (antes de cupón s/ subtotal neto) | 51,84 % |
| Margen bruto global (después de cupón s/ ventas netas) | 50,64 % |
| Órdenes con cupón | 38,65 % |

*Fuente: Elaboración propia con datos de thesohanur (s. f.). Sobre las ventas a precio de lista (1.141.384.850 BDT), el costo de descuentos es 6,91 %.*

Los 20 productos venden prácticamente lo mismo: entre 248.416 y 250.952 unidades, con un coeficiente de variación de 0,26 % (Figura 3). En cambio, sus márgenes a precio de lista auditados varían ampliamente entre 39,23 % (*Strawberry Cream Shake*) y 71,16 % (*Pure Mango Splash*, superando el 60 % en los 7 productos del Tramo 3), y el descuento de línea reduce el margen efectivo de los 9 productos que lo reciben (Figura 4). El ticket medio por orden es 1.089 BDT (mediana de 1.040), con entre 1 y 4 líneas por orden en proporciones iguales (≈ 25 % cada una).

#### Figura 3. Unidades vendidas por producto

![Unidades vendidas por producto](../img/figura3_unidades.png)

*Fuente: Elaboración propia en R con datos de thesohanur (s. f.). Los productos se ordenan por margen a precio de lista; el eje parte de cero.*

#### Figura 4. Margen de contribución por producto, a precio de lista y con descuento de línea

![Margen de contribución por producto](../img/figura4_margen.png)

*Fuente: Elaboración propia en R con los costos de ingredientes del dataset original de thesohanur (s. f.), previos a la auditoría de merma y empaque de Etapa 1.*

## 3.3 Relaciones y Patrones

**Descuentos y margen.** El descuento de línea es un precio rebajado fijo: afecta al 100 % de las líneas de 9 productos durante todo el periodo y equivale a la diferencia entre el precio y el precio con descuento de la tabla de productos. No es una promoción puntual y tampoco coincide con las promociones registradas: 3 productos tienen descuento sin promoción y 6 tienen promoción registrada sin descuento aplicado. La Tabla 13 muestra el descuento por producto sobre la base auditada oficial de Etapa 1.

#### Tabla 13. Descuento de línea por producto (COGS auditado Etapa 1)

| Producto | Margen a lista | Tasa de descuento | Descuento total (BDT) | Descuento ÷ margen unitario |
| :--- | :--- | :--- | :--- | :--- |
| Pure Mango Splash | 71,16 % | 11,1 % | 4.987.060 | 15,6 % |
| Blue Lagoon Mocktail | 68,72 % | 11,1 % | 4.996.080 | 16,2 % |
| Orange Citrus Detox | 60,22 % | 10,0 % | 4.980.260 | 16,6 % |
| Oreo Crunch Shake | 50,40 % | 8,0 % | 4.987.860 | 15,9 % |
| Vanilla Bean Milkshake | 50,25 % | 10,0 % | 4.968.320 | 19,9 % |
| Berry Blast Smoothie | 50,23 % | 10,0 % | 7.495.740 | 19,9 % |
| Avocado Banana Energy | 49,36 % | 10,7 % | 7.492.200 | 21,7 % |
| Caesar Salad with Chicken | 49,27 % | 9,4 % | 7.477.950 | 19,0 % |
| Club Sandwich Deluxe | 40,63 % | 6,7 % | 4.990.840 | 16,4 % |

*Fuente: Elaboración propia con datos de thesohanur (s. f.) y COGS auditado de Etapa 1 (`productos_oficiales_s0.csv`). El descuento por unidad se compara con el margen unitario a precio de lista.*

La correlación entre la tasa de descuento y el margen a precio de lista de los 20 productos no muestra alineación positiva ni significancia estadística: sobre el costo original del dataset en R (Figura 5) es negativa no significativa (Pearson *r* = −0,19, *p* = 0,415; Spearman ρ = −0,21, *p* = 0,373; Montgomery & Runger, 2020; Siegel & Castellan, 1988), y con el COGS auditado de Etapa 1 es prácticamente nula (*r* = +0,0045, *p* = 0,9851; ρ = +0,0742, *p* = 0,7558). Con solo 20 productos la prueba tiene poca potencia, por lo que la conclusión robusta bajo ambas bases es que no existe alineación entre descuento y margen. En la base auditada, los productos con descuento tienen un margen medio a lista de 54,47 %, frente a 56,22 % de los que no tienen, y el descuento absorbe entre 19,0 % y 21,7 % del margen unitario en *Avocado Banana Energy*, *Berry Blast Smoothie*, *Vanilla Bean Milkshake* y *Caesar Salad with Chicken*.

#### Figura 5. Tasa de descuento y margen a precio de lista por producto

![Tasa de descuento y margen a precio de lista](../img/figura5_dispersion.png)

*Fuente: Elaboración propia en R con los costos de ingredientes del dataset original (base R; en la base auditada Etapa 1 *r* = +0,0045, *p* = 0,9851). Cada punto es un producto; su tamaño refleja las unidades vendidas.*

Con el COGS auditado de Etapa 1, los descuentos de línea aplicados a los 6 productos fuera del Tramo 3 (margen a lista menor a 60 %) suman **37.412.910 BDT** (el 71,4 % del descuento de línea y el 47,5 % del costo total promocional); si se evalúa bajo el umbral del 70 %, 8 productos suman **47.389.250 BDT** (90,5 % del descuento de línea). *(Nota: en la estimación previa de R sin merma ni empaque, 7 productos bajo 70 % sumaban 42,4 millones de BDT.)* Es una cota superior del ahorro posible, porque supone que el volumen no cambia al retirar el descuento.

**Cupones.** Los seis cupones se usan casi igual (unas 64.000 órdenes cada uno) y su uso es independiente de la sucursal (*p* = 0,809) y del tipo de orden (*p* = 0,568). Además, los cupones no cumplen sus propias reglas (Tabla 14): los cinco que tienen límite de usos lo superan por mucho y todos superan su límite por cliente. `EID50`, marcado como inactivo, se usa fuera de vigencia en el 94,4 % de sus órdenes, y `VIP100` se aplica a canastas por debajo de su monto mínimo en el 18,7 %.

#### Tabla 14. Cumplimiento de las reglas de cada cupón

| Cupón | Usos reales | Límite de usos | Fuera de vigencia | Bajo el monto mínimo |
| :--- | :--- | :--- | :--- | :--- |
| WELCOME10 | 64.536 | Sin límite | 0,0 % | 0,0 % |
| JUICE20 | 64.547 | 500 | 13,0 % | 3,9 % |
| EID50 | 64.099 | 200 | 94,4 % | 1,7 % |
| SMOOTHIE15 | 64.781 | 300 | 68,0 % | 0,0 % |
| FREEDEL | 64.460 | 400 | 49,3 % | 6,1 % |
| VIP100 | 64.104 | 100 | 0,0 % | 18,7 % |

*Fuente: Elaboración propia con datos de thesohanur (s. f.). Las órdenes con cupón se comparan con el monto mínimo y la vigencia definidos en la tabla de cupones; el monto mínimo se evalúa sobre el subtotal antes del descuento de línea.*

Las órdenes con cupón tienen un ticket medio de 1.121 BDT frente a 1.069 BDT sin cupón (*d* de Cohen ≈ 0,09; Cohen, 1988). La diferencia es pequeña y se explica en parte porque los cupones exigen un monto mínimo, no porque el cupón haga gastar más. Con el COGS auditado de Etapa 1, la contribución neta media por orden es de **512,25 BDT** con cupón frente a **554,36 BDT** sin cupón (**−42,12 BDT** netos), y en la regresión lineal múltiple con unidades constantes (`R² = 0,961`) cada unidad aporta **+112,69 BDT** antes de cupón mientras que aplicar cupón resta **−68,00 BDT** por orden *(en la corrida previa de R sin merma ni empaque correspondía a 615 vs. 653 BDT y ≈ −68 BDT parcial)*. Tampoco hay evidencia de que el cupón cambie la mezcla de productos (*V* de Cramér = 0,0077; Agresti, 2018; Cramér, 1946). Por último, los 5.000 clientes usan cupón en cerca del 39 % de sus aproximadamente 200 órdenes, con una dispersión igual a la que produciría el azar (0,034 observada y 0,035 esperada), por lo que no hay segmentos de clientes que concentren el uso de cupones.

**Demanda y tiempo.** La mezcla de productos no cambia de forma relevante por sucursal, tipo de orden, mes ni uso de cupón (*V* de Cramér entre 0,0025 y 0,0077), y las órdenes diarias no muestran tendencia, efecto del día de la semana ni autocorrelación (*p* > 0,05 en todos los casos).

## 3.4 Métodos Estadísticos Aplicados

La Tabla 15 resume las pruebas realizadas, su resultado y la decisión que se toma con cada una.

#### Tabla 15. Resumen de las pruebas estadísticas

| Pregunta | Prueba | Resultado | Decisión |
| :--- | :--- | :--- | :--- |
| ¿Los productos venden lo mismo por día? | ANOVA y Kruskal-Wallis | *F* = 0,703, *p* = 0,819, η² = 0,00418; *H* = 11,45, *p* = 0,908 | No hay diferencias |
| ¿Las unidades totales son uniformes? | χ² de bondad de ajuste | χ²(19) = 31,75, *p* = 0,033; CV = 0,26 % | Diferencia mínima |
| ¿La mezcla cambia por sucursal, tipo de orden, mes o cupón? | χ² de independencia y *V* de Cramér | *V* entre 0,0025 y 0,0077 | Asociación despreciable |
| ¿El ticket difiere entre sucursales o tipos de orden? | ANOVA, Kruskal-Wallis y Welch | *p* = 0,267; *p* = 0,235; *p* = 0,069 | No hay diferencias |
| ¿Hay tendencia o estacionalidad diaria? | Regresión, Kruskal-Wallis y Ljung-Box | *p* = 0,307; *p* = 0,641; *p* = 0,275 | No hay patrón |
| ¿El descuento sigue al margen? | Correlación de Pearson y Spearman | Base R: *r* = −0,19, *p* = 0,415; ρ = −0,21, *p* = 0,373<br>COGS auditado: *r* = +0,0045, *p* = 0,985; ρ = +0,074, *p* = 0,756 | No hay alineación |
| ¿El uso de cupón depende de la sucursal o del tipo de orden? | χ² de independencia | *p* = 0,809; *p* = 0,568 | Es independiente |
| ¿Con cupón se gasta más? | Welch y *d* de Cohen | Diferencia de 52 BDT; *d* ≈ 0,09 | Efecto pequeño |

*Fuente: Elaboración propia en R. Los supuestos del ANOVA se cumplen (Shapiro-Wilk *p* = 0,168; Fligner-Killeen *p* = 0,680).*

## 3.5 Interpretación de Resultados

Los resultados respaldan el problema planteado y precisan dónde actuar. Primero, la demanda es plana y homogénea: no hay un producto, una sucursal ni un tipo de orden que justifique descuentos distintos, así que una sola regla de descuentos sirve para las tres sucursales. Segundo, el descuento no sigue al margen (*r* = −0,19 en base R; *r* = +0,0045 con COGS auditado) y el **71,4 % del descuento de línea** (37,41 millones de BDT) se concentra en productos fuera del Tramo 3 (margen a lista menor a 60 %). Tercero, los cupones se reparten al azar, no cumplen sus propias reglas y no muestran un beneficio en ventas ni en mezcla, por lo que hacer cumplir las reglas ya definidas es la palanca más inmediata.

Con esto quedan verificadas las líneas base del Capítulo I (costo de descuentos de 7,24 % y margen bruto post-cupón de 50,64 %) y se fija la del tercer KPI: la correlación descuento–margen parte sin alineación positiva, con meta *r* > 0. Conviene mantener una sola definición de los indicadores: el margen bruto es de 50,64 % en base post-cupón sobre ventas netas (49,41 % sobre subtotal neto y 51,84 % pre-cupón sobre subtotal neto), y el costo de descuentos es de 6,91 % si se mide sobre las ventas a precio de lista.

Las conclusiones del análisis exploratorio tienen límites. Los datos son sintéticos y cubren una ventana continua de 162 fechas (enero a junio de 2026, ~5,5 meses), lo que no sustituye un historial anual completo ni de varios años, y la correlación simple usa solo 20 productos y tiene poca potencia. Además, las pruebas descriptivas por sí solas no miden la respuesta causal de la demanda ante cambios en el descuento; por ello, el **apartado 3.6** estima formalmente la elasticidad-precio y de descuentos mediante un modelo econométrico MCO sobre 19.440 observaciones de panel y calcula el umbral de caída de volumen de equilibrio (**9,40 % en E2; ≈8,12 % en E3**), mientras que el **Capítulo IV (Fase 5)** resuelve el programa lineal de optimización (escenario E3) y certifica el cumplimiento del KPI 3 (*r* = +0,8958).

## 3.6 Modelización Empresarial

> **Nota metodológica de base de costos:** La estimación econométrica de elasticidades (Tablas 16 y 17) utiliza precios, descuentos y cantidades vendidas, por lo que es invariante al costo de insumos. La simulación financiera de escenarios (Tablas 18 y 19) utiliza el COGS real auditado de Etapa 1 (51,84 % pre-cupón s/ subtotal neto, 49,41 % post-cupón s/ subtotal neto y 50,64 % post-cupón s/ ventas netas).

La modelización convierte los patrones del análisis exploratorio en parámetros y usa esos parámetros para simular políticas de descuento. Se estimó un modelo log-lineal de demanda por mínimos cuadrados ordinarios (MCO), con errores estándar robustos a la heterocedasticidad, y con él se construyeron tres escenarios: la mezcla actual (E1), una reasignación moderada (E2) y la política optimizada por programación lineal en el Capítulo IV (E3).

### 3.6.1 Especificación del modelo y datos

<p style="text-align:center; font-style:italic; margin:12pt 0;">ln(Q<sub>it</sub>) = β<sub>0</sub> + β<sub>1</sub>·ln(P<sub>it</sub>) + β<sub>2</sub>·D<sub>it</sub> + β<sub>3</sub>·Desc<sub>it</sub> + δ<sub>1</sub>·Delivery<sub>it</sub> + γ<sub>2</sub>·Gulshan<sub>it</sub> + γ<sub>3</sub>·Banani<sub>it</sub> + u<sub>it</sub></p>

Cada variable se define así:

- Q<sub>it</sub>: unidades vendidas del producto *i* en el día *t*, en la sucursal y el canal correspondientes.
- P<sub>it</sub>: precio efectivo medio por unidad, es decir, el precio de lista menos el descuento de línea aplicado.
- D<sub>it</sub>: tasa media de descuento de línea, en puntos porcentuales.
- Desc<sub>it</sub>: intensidad del cupón de la orden, medida como porcentaje del subtotal.
- Delivery<sub>it</sub>: variable dicótoma (1 = domicilio, 0 = salón).
- Gulshan<sub>it</sub> y Banani<sub>it</sub>: dicótomas de sucursal, con Dhanmondi como referencia.
- u<sub>it</sub>: término de error.

La forma logarítmica en precio y cantidad hace que β<sub>1</sub> se lea directamente como elasticidad; las variables en niveles se interpretan como cambios porcentuales aproximados en la cantidad ante un punto porcentual adicional. La estimación sigue el tratamiento clásico del modelo lineal general (Gujarati & Porter, 2010) con matriz de covarianzas robusta a la heterocedasticidad HC1 (White, 1980).

El panel tiene 19.440 observaciones y combina 20 productos, 3 sucursales y 2 canales en las 162 fechas que registra la base transaccional, del 11 de enero al 21 de junio de 2026; el panel conserva las 162 fechas para mantener el equilibrio, mientras que los análisis descriptivos diarios usan 160 días completos. Cada celda agrega las unidades del día, el precio efectivo medio, la tasa media de descuento y la intensidad media del cupón. Los escenarios se evalúan sobre el volumen del semestre base (S0) del Capítulo I, porque la elasticidad es adimensional y se aplica a esa base sin necesidad de reestimar el modelo.

### 3.6.2 Estimación y bondad de ajuste

La Tabla 16 presenta los coeficientes con errores estándar robustos HC1, necesarios porque la prueba de Breusch-Pagan rechaza la homocedasticidad (apartado 3.6.3).

#### Tabla 16. Modelo MCO de demanda (variable dependiente: logaritmo de las unidades)

| Variable | Coeficiente | Error estándar (HC1) | z | p | Significancia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Constante (β<sub>0</sub>) | 5,9523 | 0,057 | 104,70 | < 0,001 | *** |
| ln(P) — elasticidad precio (β<sub>1</sub>) | −0,0792 | 0,009 | −8,63 | < 0,001 | *** |
| Descuento de línea (β<sub>2</sub>) | 0,0006 | 0,0002 | 2,74 | 0,006 | ** |
| Intensidad del cupón (β<sub>3</sub>) | −0,0113 | 0,001 | −10,18 | < 0,001 | *** |
| Delivery (δ<sub>1</sub>) | 0,2009 | 0,002 | 105,70 | < 0,001 | *** |
| Gulshan (γ<sub>2</sub>) | −0,0023 | 0,002 | −0,99 | 0,323 | n.s. |
| Banani (γ<sub>3</sub>) | −0,0028 | 0,002 | −1,21 | 0,227 | n.s. |

*Fuente: Elaboración propia en Python con statsmodels. MCO con errores robustos HC1; n = 19.440; R² = 0,369; F = 1.896 (p < 0,001). *** p < 0,001; ** p < 0,01; n.s. no significativo.*

El modelo es globalmente significativo y explica el 36,9 % de la variación del logaritmo de las unidades. El ajuste es moderado, como corresponde a un panel agregado sin efectos fijos por producto: el interés no está en predecir cada celda, sino en estimar la dirección y la magnitud de los efectos, y en ese plano los cuatro regresores centrales son significativos.

### 3.6.3 Validación de los supuestos

#### Tabla 17. Diagnóstico de los supuestos clásicos del MCO

| Supuesto | Prueba | Estadístico | p | Decisión |
| :--- | :--- | :--- | :--- | :--- |
| Normalidad de los residuos | Jarque-Bera | 710.187,8 | < 0,001 | Se rechaza; la inferencia se sostiene por el teorema central del límite (n = 19.440) |
| Homocedasticidad | Breusch-Pagan | — | 0,014 | Hay heterocedasticidad; se usan errores robustos HC1 |
| Autocorrelación | Durbin-Watson | 1,174 | — | Autocorrelación positiva, propia del panel; cubierta por HC1 |
| Multicolinealidad | Factor de inflación de varianza | Máximo 2,73 | — | Sin problema: todos los VIF son menores que 5 |

*Fuente: Elaboración propia en Python con statsmodels.*

La normalidad se rechaza, como era previsible con 19.440 observaciones y una distribución de ventas con cola a la derecha (asimetría −3,66; curtosis 31,69); el tamaño de la muestra permite apoyarse en la normalidad asintótica. La heterocedasticidad se corrige con HC1 y los coeficientes conservan su significancia: el descuento de línea pasa de p = 0,004 a p = 0,006 y el resto no cambia de decisión. La autocorrelación positiva es esperable en un panel con persistencia diaria y también queda cubierta por la matriz robusta. La multicolinealidad no representa un problema, porque el VIF máximo es 2,73.

### 3.6.4 Interpretación económica

**Precio.** El coeficiente β<sub>1</sub> = −0,0792 (p < 0,001) indica que un aumento de 1 % en el precio reduce la cantidad en 0,08 %. La demanda es inelástica (|β<sub>1</sub>| muy inferior a 1): el cliente de Juice Corner no ajusta su compra al precio, de modo que retirar descuentos no destruye volumen de forma apreciable.

**Descuento de línea.** El coeficiente β<sub>2</sub> = +0,0006 (p = 0,006) indica que un punto porcentual adicional de descuento eleva la cantidad en 0,06 %. El efecto es significativo desde el punto de vista estadístico, pero nulo desde el económico: el descuento de línea subsidia compras que habrían ocurrido igual.

**Cupones.** El coeficiente β<sub>3</sub> = −0,0113 (p < 0,001) indica que un punto más de intensidad del cupón reduce la cantidad en 1,1 %. El signo negativo confirma que los cupones no generan demanda nueva: capturan órdenes que ya iban a comprarse, en línea con los 68 BDT de margen que resta cada orden con cupón.

**Canal.** El coeficiente δ<sub>1</sub> = +0,2009 (p < 0,001) indica que el domicilio vende 22,3 % más unidades que el salón (e<sup>0,2009</sup> − 1). Si se conserva algún incentivo, debe concentrarse en ese canal.

**Sucursales.** Los coeficientes γ<sub>2</sub> = −0,0023 (p = 0,323) y γ<sub>3</sub> = −0,0028 (p = 0,227) no son significativos. Las tres sucursales se comportan igual, lo que confirma el resultado descriptivo y descarta promociones diferenciadas por local.

### 3.6.5 Escenarios de política

El escenario E2 aplica una regla simple sobre el margen unitario a precio de lista: retira el descuento de los productos con margen menor a 50 %, lo reduce a la cuarta parte entre 50 % y 70 %, y a la mitad por encima de 70 %. Además, baja la penetración de cupones de 38,65 % a 20 % de las órdenes, que es el nivel que el propio diseño de los cupones sugiere. La Tabla 18 compara los tres escenarios.

#### Tabla 18. Comparación de escenarios de política de descuentos

| Indicador | E1 — mezcla actual | E2 — reasignación moderada | E3 — optimización LP (Fase 5) |
| :--- | :--- | :--- | :--- |
| Volumen (unidades) | 4.995.377 | 4.995.377 | 4.995.377 |
| Descuento de línea (BDT) | 52.376.310 | 9.350.595 | 14.150.518 |
| Descuento por cupón (BDT) | 26.467.394 | 13.695.935 | 17.120.773 |
| Descuento total (BDT) | 78.843.704 | 23.046.530 | 31.271.291 |
| Costo de descuentos (% sobre subtotal) | 7,24 % | 2,02 % *(s/ lista; 2,04 % s/ subt.)* | **2,77 %** |
| Margen antes de cupón (BDT) | 564.552.997 | 607.578.712 | 602.778.789 |
| Margen antes de cupón (% s/ subtotal) | 51,84 % | 53,67 % | **53,47 %** |
| Margen después de cupón (BDT) | 538.085.603 | 593.882.777 | **585.658.016** |
| Margen después de cupón (% s/ ventas netas) | 50,64 % *(49,41 % s/ subt.)* | 53,10 % *(52,46 % s/ subt.)* | **52,76 %** *(51,96 % s/ subt.)* |
| Ganancia de margen frente a E1 (BDT) | — | +55.797.174 | **+47.572.413** *(+35,20M EBIT)* |

*Fuente: Elaboración propia sobre la base financiera auditada (`base_oficial/`) y el modelo LP (`optimizacion_lp_e3.py`).*

Con esa regla, el costo de descuentos cae de 7,24 % a 2,02 % y el margen bruto después de cupón sobre ventas netas sube de 50,64 % a 53,10 % (52,46 % sobre subtotal neto). El ahorro es 55,80 millones de BDT, muy superior al mínimo de 24,39 millones que exige la meta de 5 % (78,84 − 54,45 millones), porque E2 retira descuentos completos en productos de bajo margen (< 50 %) y recorta los del Tramo 3.

### 3.6.6 Análisis de sensibilidad

La ventaja de E2 no depende de que el volumen se mantenga exacto. La Tabla 19 y la Figura 6 muestran que E2 sigue por encima de E1 mientras la caída del volumen no supere **9,40 %**, equivalente a **469.332 unidades**. El umbral propio de E3 es **≈8,12 %**; por eso la caída esperada de 0,38 % queda muy por debajo en ambos escenarios.

#### Tabla 19. Sensibilidad del margen de E2 a la caída del volumen

| Caída del volumen | Volumen (unidades) | Margen E2 (BDT) | Margen E1 (BDT) | Diferencia (BDT) | Mejor escenario |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0 % | 4.995.377 | 593.882.777 | 538.085.603 | +55.797.174 | E2 |
| 1 % | 4.945.423 | 587.943.950 | 538.085.603 | +49.858.346 | E2 |
| 3 % | 4.845.516 | 576.066.294 | 538.085.603 | +37.980.691 | E2 |
| 5 % | 4.745.608 | 564.188.638 | 538.085.603 | +26.103.035 | E2 |
| 7 % | 4.645.701 | 552.310.983 | 538.085.603 | +14.225.380 | E2 |
| 9,40 % | 4.526.045 | 538.085.603 | 538.085.603 | 0 | Equilibrio |
| 10 % | 4.495.839 | 534.494.500 | 538.085.603 | −3.591.104 | E1 |

*Fuente: Elaboración propia. El margen de E2 se reduce en la misma proporción que el volumen; E1 se mantiene como referencia.*

#### Figura 6. Umbral de equilibrio del escenario E2

![Umbral de equilibrio del escenario E2](../img/figura6_sensibilidad.png)

*Fuente: Elaboración propia con los parámetros del modelo MCO y los totales de la Tabla 18.*

Con la elasticidad estimada, retirar los descuentos eleva el precio efectivo medio 3,72 %, lo que reduce la cantidad en 0,3 % (0,0792 × 3,72 %). El umbral de 9,40 % es más de treinta veces esa caída, de modo que el riesgo de que E2 deje de ser superior a E1 es muy bajo; en E3 el umbral de 8,12 % sigue siendo más de veinte veces la caída esperada.

### 3.6.7 Contraste con las orientaciones de la asignatura

Las cinco orientaciones de Modelización Empresarial I se contrastaron con los resultados. La Tabla 20 resume el resultado de cada una.

#### Tabla 20. Contraste de las orientaciones de la asignatura con los resultados

| Orientación | Resultado del modelo | Estado |
| :--- | :--- | :--- |
| Si la elasticidad es baja en productos de alto margen, se pueden recortar descuentos sin perder volumen | β<sub>1</sub> = −0,0792 (p < 0,001). Blue Lagoon (68,72 % de margen auditado; 94,2 % en base original) recibe el mayor descuento (11,1 %); retirarlo reduciría sus ventas cerca de 1 %. | Confirmado |
| Si delivery es significativo, diseñar promociones solo para ese canal | δ<sub>1</sub> = +0,2009 (p < 0,001): el domicilio vende 22,3 % más unidades que el salón. | Confirmado |
| Si alguna sucursal es significativa, diferenciar promociones por local | γ<sub>2</sub> y γ<sub>3</sub> no significativas (p = 0,323 y p = 0,227). | No aplica |
| Usar los parámetros estimados para simular escenarios con precios y carta constantes y evaluar la caída de volumen contra el umbral | E1, E2 y E3 resueltos sobre la base auditada; E2 libera 55,80M BDT y E3 LP optimiza +47,57M BDT en margen (+35,20M en EBIT). | Completado |
| Reasignar la mezcla para elevar el margen bruto post-cupón de 50,64 % a ≥ 51,75 % | En la base auditada, E2 alcanza 53,10 % s/ VN (52,46 % s/ subtotal) y E3 LP alcanza 52,76 % s/ VN (51,96 % s/ subtotal; EBIT 26,76 %) solo mediante política de descuentos. | Completado |

*Fuente: Elaboración propia con base en las orientaciones de Modelización Empresarial I y los resultados del modelo.*

### 3.6.8 Límites y cierre de la fase

La modelización deja tres resultados firmes: la demanda es inelástica, la caída esperada de volumen es baja (0,38 % en E3, bajo el umbral de 8,12 %) y las sucursales son homogéneas. También deja límites. El panel cubre 162 fechas de una base sintética (160 días completos para los análisis diarios), el modelo no incluye efectos fijos por producto ni elasticidades cruzadas, y la estimación agregada supone que el precio de un producto no afecta la demanda de otro. Esas restricciones no cambian la dirección de los coeficientes, pero acotan su precisión. El **Capítulo IV** resuelve formalmente el programa lineal (Escenario E3) y certifica el cierre cuantitativo de la Fase 5.

---

# CAPÍTULO IV: OPTIMIZACIÓN LINEAL Y VALIDACIÓN ESTADÍSTICA DE CIERRE (FASE 5)

Este capítulo desarrolla los objetivos específicos **OE5** y **OE6** en su componente cuantitativo y de modelado matemático (Fase 5). Partiendo de la base financiera auditada de Etapa 1 (`base_oficial/`) y de las elasticidades estimadas en el Capítulo III, se formula y resuelve el programa lineal determinista para el **Escenario E3** (Hillier & Lieberman, 2021; Taha, 2017) y se ejecuta la validación estadística final del KPI 3. La definición operativa de campañas y el despliegue comercial de Marketing quedan fuera del alcance de esta sección.

## 4.1 Base Oficial Auditada y Reglas Cuantitativas por Tramo

Para alimentar el optimizador sin discrepancias entre materias, los costos unitarios de los 20 productos se consolidaron en una base única auditada (`base_oficial/`, generada y validada mediante `construir_base_oficial.py`). Dicha base integra 45 insumos auditados contra órdenes de compra, 112 líneas de receta con 12 % de merma en frutas y verduras frescas y empaque mayorista (7 BDT por bebida y 12 BDT por comida), conciliando al centavo con el estado de resultados base (S<sub>0</sub>): subtotal neto de **1.089.008.540 BDT**, COGS real auditado de **524.455.543 BDT**, margen bruto post-cupón de **538.085.603 BDT** (`49,41 %` del subtotal neto; `50,64 %` de ventas netas), OPEX base de **26 %** sobre ventas netas (**276.260.698 BDT**) y EBIT de **261.824.905 BDT** (`24,64 %`).

Con base en el margen unitario a precio de lista auditado, los 20 productos se clasifican en tres bandas cuantitativas (`06_parametros_optimizacion_lp.csv`):

- **`EXCLUIR_PROMO` (margen a lista < 45 %, 3 productos):** *Strawberry Cream Shake* (39,23 %), *Club Sandwich Deluxe* (40,63 %) y *Classic Chocolate Shake* (43,86 %). Cota fija *d*<sub>i</sub> = 0 %.
- **`LIMITAR_PROMO` (margen a lista entre 45 % y 60 %, 10 productos):** banda `[0 %, 5 %]`, excepto los productos marcados como estacionales (*Tropical Mango Smoothie*, 59,25 %), donde se fija piso de `[2 %, 5 %]`.
- **`PROMOVER` (margen a lista ≥ 60 %, 7 productos):** banda `[4 %, 12 %]`, garantizando un incentivo comercial mínimo del 4 % en los ítems de mayor contribución unitaria (*Pure Mango Splash* 71,16 %, *Watermelon Cooler* 70,48 %, *Blue Lagoon Mocktail* 68,72 %, *Pina Colada Mocktail* 67,48 %, *Virgin Mojito* 66,38 %, *Exotic Fruit Bowl* 64,64 % y *Orange Citrus Detox* 60,22 %).

## 4.2 Formulación Matemática del Modelo de Programación Lineal (Escenario E3)

El modelo se resuelve a volumen constante como caso base: manteniendo el volumen de unidades por producto (Q<sub>i</sub><sup>0</sup>, total 4.995.377 unidades), los precios de lista (P<sub>i</sub>) y la composición de la carta comercial, el consumo de los 45 insumos y el COGS total (C<sup>0</sup> = 524.455.543,10 BDT) permanecen invariantes; la caída esperada de volumen se valida después contra el umbral de equilibrio. Esto permite formular el problema como un modelo de **Programación Lineal (LP) puro de 21 variables** sin términos bilineales ni restricciones redundantes de inventario (Hillier & Lieberman, 2021; Taha, 2017):

- **Variables de decisión (21):** *d*<sub>i</sub> ≥ 0 (tasa de descuento de línea del producto *i* ∈ {1, …, 20}) y *K* ≥ 0 (presupuesto semestral asignado a cupones en BDT).
- **Función objetivo (maximizar margen bruto post-cupón):**

<p style="text-align:center; font-style:italic; margin:10pt 0;">Max Z = Σ<sub>i=1..20</sub> [ P<sub>i</sub> · (1 − d<sub>i</sub>) − C<sub>i</sub> ] · Q<sub>i</sub><sup>0</sup> − K &nbsp;⇔&nbsp; Min Σ<sub>i=1..20</sub> (P<sub>i</sub> · Q<sub>i</sub><sup>0</sup>) · d<sub>i</sub> + K</p>

- **Restricciones lineales:**
  1. *Techo presupuestario promocional (≤ 5,00 % del subtotal neto):* 1,05 · Σ<sub>i=1..20</sub> (P<sub>i</sub> · Q<sub>i</sub><sup>0</sup>) · *d*<sub>i</sub> + *K* ≤ 0,05 · R<sup>0</sup>, donde R<sup>0</sup> = Σ P<sub>i</sub> · Q<sub>i</sub><sup>0</sup> = 1.141.384.850 BDT.
  2. *Piso de rentabilidad (S1):* *Z* ≥ 0,5175 · Ventas Netas; se conserva *Z* ≥ 0,505 · Subtotal como cota de referencia de la formulación original. El EBIT resultante (26,76 %) se reporta, no se fija como meta independiente.
  3. *Cotas operativas por tramo (d<sub>i</sub><sup>mín</sup> ≤ d<sub>i</sub> ≤ d<sub>i</sub><sup>máx</sup>):* reglas por tramo de margen indicadas en el apartado 4.1.
  4. *Banda de cupones focalizados (K):* 0,015 · R<sup>0</sup> ≤ *K* ≤ 0,025 · R<sup>0</sup> (equivalente a entre 17,12M y 28,53M BDT).

El programa lineal se resolvió de manera exacta con el método símplex dual de alta precisión (`scipy.optimize.linprog` con solver HiGHS) en el script reproducible `optimizacion_lp_e3.py`.

## 4.3 Solución Óptima del Escenario E3 y Política por Producto

La Tabla 21 compara el estado de resultados auditado (S0) frente a la solución óptima del modelo LP (E3). El gasto total en descuentos baja de **78.843.704 BDT** (**7,24 %** s/ subtotal) a **31.271.291 BDT** (**2,77 %** s/ subtotal), liberando **+47.572.413 BDT** en margen bruto post-cupón y elevando la utilidad operativa neta (EBIT) de **261.824.905 BDT (24,64 %)** a **297.028.491 BDT (26,76 %)**.

#### Tabla 21. Estado de resultados comparativo: Línea base (S0) vs. Modelo LP óptimo (E3)

| Concepto (Estado de Resultados) | S0 Real Auditado (BDT) | E3 LP Óptimo (BDT) | Variación (BDT) | Indicador % en E3 |
| :--- | ---: | ---: | ---: | :--- |
| Ventas brutas a precio de lista | 1.141.384.850 | 1.141.384.850 | 0 | 100,00 % lista |
| (−) Descuentos de línea | −52.376.310 | −14.150.518 | +38.225.792 | −1,26 % s/ subtotal |
| **Subtotal neto** | **1.089.008.540** | **1.127.234.332** | **+38.225.792** | **100,00 % base subt.** |
| (−) Cupones a nivel orden (*K*) | −26.467.394 | −17.120.773 | +9.346.621 | −1,52 % s/ subtotal |
| **Ventas netas (post-cupón)** | **1.062.541.147** | **1.110.113.559** | **+47.572.413** | **100,00 % base VN** |
| (−) COGS real auditado | −524.455.543 | −524.455.543 | 0 | −47,24 % s/ VN |
| Margen bruto pre-cupón | 564.552.997 | 602.778.789 | +38.225.792 | **53,47 %** s/ subtotal |
| **Margen bruto post-cupón** | **538.085.603** | **585.658.016** | **+47.572.413** | **51,96 % s/ subt. · 52,76 % s/ VN** |
| (−) OPEX base (26 % s/ VN) | −276.260.698 | −288.629.525 | −12.368.827 | −26,00 % s/ VN |
| **EBIT (ganancia operativa neta)** | **261.824.905** | **297.028.491** | **+35.203.586** | **26,76 % s/ VN** *(indicador reportado)* |

*Fuente: Elaboración propia a partir de `estado_resultados_e3.csv` (`optimizacion_lp_e3.py`) y `base_oficial/`.*

A nivel de producto (Tabla 22), el optimizador elimina completamente el descuento en los 3 artículos de `EXCLUIR_PROMO` (incluyendo *Club Sandwich Deluxe*, que pasa de 6,67 % a 0 %) y en 9 de los 10 artículos de `LIMITAR_PROMO` (suprimiendo los subsidios históricos de 8 % a 10,71 % en *Avocado Banana Energy*, *Berry Blast Smoothie*, *Caesar Salad with Chicken*, *Vanilla Bean Milkshake* y *Oreo Crunch Shake*), manteniendo únicamente 2,00 % en el ítem estacional *Tropical Mango Smoothie* y concentrando el descuento óptimo de 4,00 % exclusivamente en los 7 productos más rentables del Tramo 3 (`PROMOVER`).

#### Tabla 22. Política óptima de descuentos por producto en E3 (20 productos)

| ID | Producto | Regla S1 | Estacional | Margen lista | Desc. S0 | Desc. E3 | Descuento E3 (BDT) | Margen bruto E3 (BDT) |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | Pure Mango Splash | PROMOVER | Sí | 71,16 % | 11,11 % | **4,00 %** | 1.795.342 | 30.141.791 |
| 2 | Watermelon Cooler | PROMOVER | Sí | 70,48 % | 0,00 % | **4,00 %** | 1.503.612 | 24.990.031 |
| 3 | Orange Citrus Detox | PROMOVER | No | 60,22 % | 10,00 % | **4,00 %** | 1.992.104 | 27.999.022 |
| 4 | Green Apple Delight | LIMITAR_PROMO | No | 50,63 % | 0,00 % | **0,00 %** | 0 | 27.803.010 |
| 5 | Avocado Banana Energy | LIMITAR_PROMO | No | 49,36 % | 10,71 % | **0,00 %** | 0 | 34.514.068 |
| 6 | Berry Blast Smoothie | LIMITAR_PROMO | No | 50,23 % | 10,00 % | **0,00 %** | 0 | 37.648.603 |
| 7 | Tropical Mango Smoothie | LIMITAR_PROMO | Sí | 59,25 % | 0,00 % | **2,00 %** | 1.253.105 | 35.868.878 |
| 8 | Green Detox Smoothie | LIMITAR_PROMO | No | 45,37 % | 0,00 % | **0,00 %** | 0 | 29.471.244 |
| 9 | Classic Chocolate Shake | EXCLUIR_PROMO | No | 43,86 % | 0,00 % | **0,00 %** | 0 | 24.092.866 |
| 10 | Vanilla Bean Milkshake | LIMITAR_PROMO | No | 50,25 % | 10,00 % | **0,00 %** | 0 | 24.965.808 |
| 11 | Strawberry Cream Shake | EXCLUIR_PROMO | No | 39,23 % | 0,00 % | **0,00 %** | 0 | 23.433.599 |
| 12 | Oreo Crunch Shake | LIMITAR_PROMO | No | 50,40 % | 8,00 % | **0,00 %** | 0 | 31.423.518 |
| 13 | Virgin Mojito | PROMOVER | No | 66,38 % | 0,00 % | **4,00 %** | 1.600.704 | 24.960.978 |
| 14 | Blue Lagoon Mocktail | PROMOVER | No | 68,72 % | 11,11 % | **4,00 %** | 1.798.589 | 29.099.668 |
| 15 | Sunrise Citrus Fizz | LIMITAR_PROMO | No | 55,23 % | 0,00 % | **0,00 %** | 0 | 26.222.322 |
| 16 | Pina Colada Mocktail | PROMOVER | No | 67,48 % | 0,00 % | **4,00 %** | 2.206.934 | 35.025.052 |
| 17 | Grilled Chicken Sandwich | LIMITAR_PROMO | No | 55,92 % | 0,00 % | **0,00 %** | 0 | 35.083.090 |
| 18 | Club Sandwich Deluxe | EXCLUIR_PROMO | No | 40,63 % | 6,67 % | **0,00 %** | 0 | 30.416.674 |
| 19 | Exotic Fruit Bowl | PROMOVER | Sí | 64,64 % | 0,00 % | **4,00 %** | 2.000.128 | 30.321.940 |
| 20 | Caesar Salad with Chicken | LIMITAR_PROMO | No | 49,27 % | 9,38 % | **0,00 %** | 0 | 39.296.627 |

*Fuente: Elaboración propia con `politica_descuentos_e3.csv` (`optimizacion_lp_e3.py`). La suma de descuentos de línea de E3 totaliza 14.150.518 BDT (−72,98 % respecto a los 52.376.310 BDT de S0).*

## 4.4 Contraste de Sensibilidad MCO y Validación Estadística Final (KPI 3)

La consistencia del escenario óptimo E3 se valida desde dos ángulos complementarios:

1. **Riesgo volumétrico bajo la elasticidad-precio MCO:** En E3 el descuento total s/ subtotal neto baja de `7,24 %` a `2,77 %`, lo que equivale a un incremento del precio efectivo medio de la canasta de aproximadamente `+4,82 %`. Aplicando la elasticidad estimada en el apartado 3.6 (β<sub>1</sub> = −0,0792; *p* < 0,001), la contracción potencial de demanda sería de apenas **0,38 %** (4,82 % × 0,0792), más de veinte veces inferior al umbral crítico de equilibrio de E3 (`≈8,12 %`; `9,40 %` en E2), confirmando que la caída esperada no anula la mejora.
2. **Validación estadística de alineación (KPI 3):** Al contrastar las tasas óptimas `d_opt_e3_pct` contra el margen a precio de lista de los 20 productos (`politica_descuentos_e3.csv`), la correlación lineal de **Pearson** pasa de *r* = +0,0045 (*p* = 0,9851) en S0 a ***r* = +0,8958 (*p* < 0,0001)**, y la correlación de rangos de **Spearman** pasa de ρ = +0,0742 (*p* = 0,7558) a **ρ = +0,8619 (*p* = 0,000001)**. Esto demuestra con significancia estadística estricta (α = 0,05) que E3 revierte la desalineación histórica y cumple la meta *r* > 0.

#### Tabla 23. Verificación final de metas e hipótesis del proyecto (S0 vs. E3)

| Indicador / Criterio | Línea Base S0 | Resultado Óptimo E3 | Meta S1 | Veredicto |
| :--- | ---: | ---: | :--- | :--- |
| Costo total de descuentos (% s/ subtotal) | 7,24 % | **2,77 %** | ≤ 5,00 % | **Cumplida (−4,47 pp)** |
| Margen bruto post-cupón (% s/ subtotal, referencia) | 49,41 % | **51,96 %** | — *(referencia)* | **Referencia (+2,55 pp)** |
| Margen bruto post-cupón (% s/ ventas netas) | 50,64 % | **52,76 %** | ≥ 51,75 % | **Cumplida (+2,12 pp)** |
| EBIT (% s/ ventas netas, OPEX 26 %) | 24,64 % | **26,76 %** | — *(se reporta)* | **Reportado (+35,20M BDT)** |
| Alineación descuento–margen (KPI 3) | *r* = +0,0045 (*p* = 0,9851) | ***r* = +0,8958** (*p* < 0,0001) | *r* > 0 | **Cumplida (ρ = +0,8619)** |

*Fuente: Elaboración propia integrando `estado_resultados_e3.csv`, `politica_descuentos_e3.csv` y pruebas inferenciales sobre `base_oficial/`.*

En síntesis, la evidencia empírica y la solución exacta del Escenario E3 permiten rechazar la hipótesis nula (*H*<sub>0</sub>) en favor de la hipótesis de investigación (*H*<sub>i</sub>): manteniendo precios de lista y carta, con una caída esperada de volumen de 0,38 % muy por debajo del umbral de equilibrio de E3 (≈8,12 %), la política optimizada satisface las restricciones de costo promocional (≤ 5,00 %) y rentabilidad bruta (≥ 51,75 % s/ ventas netas), y reporta un EBIT de 26,76 %. Quedan fuera de esta entrega las definiciones operativas de ejecución comercial y calendario promocional correspondientes al módulo de Marketing.

---

# REFERENCIAS BIBLIOGRÁFICAS

- Agresti, A. (2018). *An introduction to categorical data analysis* (3rd ed.). Wiley.
- Bernal, C. A. (2016). *Metodología de la investigación: Administración, economía, humanidades y ciencias sociales* (4.ª ed.). Pearson Educación de Colombia.
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Cramér, H. (1946). *Mathematical methods of statistics*. Princeton University Press.
- Doran, G. T. (1981). There’s a S.M.A.R.T. way to write management’s goals and objectives. *Management Review*, *70*(11), 35–36.
- Gujarati, D. N., & Porter, D. C. (2010). *Econometría* (5.ª ed.). McGraw-Hill.
- Hernández-Sampieri, R., Fernández-Collado, C., & Baptista-Lucio, P. (2014). *Metodología de la investigación* (6.ª ed.). McGraw-Hill Education.
- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to operations research* (11th ed.). McGraw-Hill.
- Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling* (3rd ed.). John Wiley & Sons.
- Montgomery, D. C., & Runger, G. C. (2020). *Applied statistics and probability for engineers* (7th ed.). John Wiley & Sons.
- Siegel, S., & Castellan, N. J., Jr. (1988). *Nonparametric statistics for the behavioral sciences* (2nd ed.). McGraw-Hill.
- Taha, H. A. (2017). *Operations research: An introduction* (10th ed.). Pearson.
- thesohanur. (s. f.). *Restaurant & Food Delivery Relational Database* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/thesohanur/restaurant-and-food-delivery-relational-database
- Universidad Privada del Valle. (2026). *Guía de aprendizaje. Capítulo I – Marco introductorio*. Departamento de Ingeniería de Sistemas e Informática.
- White, H. (1980). A heteroskedasticity-consistent covariance matrix estimator and a direct test for heteroskedasticity. *Econometrica*, *48*(4), 817–838.
