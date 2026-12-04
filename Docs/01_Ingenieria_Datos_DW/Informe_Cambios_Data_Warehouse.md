# INFORME TÉCNICO DE AUDITORÍA Y CORRECCIONES DEL DATA WAREHOUSE
## Proyecto: Juice Corner BD — Sistema Analítico TPS de Pedidos de Restaurante

---

> **Este informe tiene dos partes.** Las secciones 1 a 4 documentan la auditoría v2.0 (noviembre 2026). La **sección 5** documenta la versión 3.0 (diciembre 2026): integración de costos, cupones, grano diario, escenarios y el paquete SSIS definitivo.

## 1. Resumen Ejecutivo

A partir de la revisión del diagrama de base de datos implementado en SQL Server Management Studio (SSMS) para el Data Warehouse de **Juice Corner BD**, se llevó a cabo una auditoría técnica contra las especificaciones del Decálogo oficial y los requerimientos del proyecto empresarial. 

El modelo base demostró un alineamiento conceptual notable (adopción del grano atómico por línea de pedido, uso de dimensiones degeneradas y desnormalización de categorías); sin embargo, se identificaron **cuatro discrepancias críticas** que comprometían la pureza dimensional, la integridad referencial y la consistencia matemática de las métricas netas. 

Todas las observaciones fueron corregidas mediante la generación de un script de base de datos exclusivo ([`JuiceCorner_DW.sql`](../../JuiceCorner_DW.sql)) y la actualización formal del Decálogo técnico a su Versión 2.0 ([`Decalogo_Data_Warehouse_Restaurante_Corregido.md`](Decalogo_Data_Warehouse_Restaurante_Corregido.md)).

```mermaid
graph TD
    subgraph "Modelo Estrella Puro (Esquema dbo)"
        DT["DIM_TIEMPO<br/>(Mensual continuo AAAAMM)"] --> FV
        DC["DIM_CLIENTE<br/>(customer_id_nk + -1)"] --> FV
        DP["DIM_PRODUCTO<br/>(product_id_nk + Categoría desnormalizada)"] --> FV
        DS["DIM_SUCURSAL<br/>(branch_id_nk + Coordenadas)"] --> FV
        DZ["DIM_ZONA_ENTREGA<br/>(zone_id_nk + -1)"] --> FV
        DR["DIM_REPARTIDOR<br/>(delivery_person_id_nk + -1)"] --> FV
        DM["DIM_METODO_PAGO<br/>(codigo_metodo + -1)"] --> FV
        FV["FACT_VENTAS<br/>(Grano: order_items.id<br/>Medidas prorrateadas + FKs NOT NULL)"]
    end
    subgraph "Control y Auditoría ETL (Esquema audit)"
        AC["audit.AUDITORIA_CUADRE_PEDIDOS<br/>(Validación: total_amount_tps vs SUM(monto_neto))"]
    end
    FV -.->|"Validado en carga ETL"| AC
```

---

## 2. Diagnóstico Inicial y Observaciones del Diagrama

### Observación 1: Violación de la topología estrella pura por la tabla `AUDITORIA_CUADRE_PEDIDOS`
* **Situación:** En el diagrama físico original, la tabla `AUDITORIA_CUADRE_PEDIDOS` figuraba como una entidad huérfana (sin claves foráneas) compartiendo el mismo plano que las dimensiones y hechos.
* **Diagnóstico Kimball:** Las tablas de control del ETL no son dimensiones ni hechos analíticos. Presentarlas en el diagrama del modelo dimensional genera confusión en las herramientas de Business Intelligence (Power BI, Tableau) y rompe la arquitectura estrella pura.
* **Resolución:** Se segregó la tabla dentro de un esquema administrativo específico denominado `audit` (`audit.AUDITORIA_CUADRE_PEDIDOS`), retirándola del esquema analítico principal `dbo`.

### Observación 2: Defecto de doble descuento en la fórmula teórica de `monto_neto`
* **Situación:** El Decálogo original definía el cálculo del neto como:
  $$\text{monto\_neto} = \text{subtotal} - \text{descuentos} + \text{envío} + \text{impuesto}$$
* **Diagnóstico de Datos TPS:** Al auditar la estructura transaccional de Juice Corner (`order_items`), se comprobó que `order_items.subtotal` **ya viene neto de `order_items.discount`**. Asimismo, en la cabecera `orders.discount_amount` es exactamente la sumatoria de esos mismos descuentos de línea. Si el cálculo resta nuevamente `descuento_pedido_prorr`, el descuento se descuenta dos veces.
* **Resolución:** Se corrigió la fórmula oficial en el DDL y en el Decálogo:
  $$\text{monto\_neto} = \text{subtotal} - \text{descuento\_cupon\_prorr} + \text{costo\_envio\_prorr} + \text{impuesto\_prorr}$$
  Manteniendo `descuento_linea` y `descuento_pedido_prorr` como métricas aditivas de análisis e información, sin restarlas dos veces.

### Observación 3: Riesgo de nulos en Claves Foráneas de hechos
* **Situación:** En pedidos presenciales en salón (canal local), no existe zona de entrega ni repartidor; en pedidos sin registro no existe cliente identificado; y en pedidos cancelados puede no haber pago exitoso.
* **Diagnóstico Kimball:** Permitir valores `NULL` en las claves foráneas de una tabla de hechos degrada las consultas analíticas (*outer joins* forzados) y rompe las jerarquías de agregación en cubos OLAP.
* **Resolución:** Se definió la obligatoriedad **`NOT NULL`** en todas las FKs de `FACT_VENTAS` y se crearon formalmente los registros comodín con clave `-1` en las dimensiones correspondientes:
  * `DIM_CLIENTE`: `-1` $\rightarrow$ *"Cliente invitado"*.
  * `DIM_ZONA_ENTREGA`: `-1` $\rightarrow$ *"No aplica (Consumo en Local)"*.
  * `DIM_REPARTIDOR`: `-1` $\rightarrow$ *"No aplica (Consumo en Local)"*.
  * `DIM_METODO_PAGO`: `-1` $\rightarrow$ *"Sin pago exitoso"*.

### Observación 4: Granularidad temporal de `DIM_TIEMPO`
* **Situación:** `DIM_TIEMPO` fue definida con grano mensual (`AAAAMM`).
* **Diagnóstico Operativo:** Aunque para la contabilidad mensual y semestral es adecuada, para el análisis logístico de entrega (`minutos_entrega`) y demanda semanal se pierde la visión por día de la semana o feriados.
* **Resolución:** Se preservó el grano mensual en cumplimiento estricto del requerimiento del Decálogo, implementando una carga continua de todos los meses de 2025 y 2026 para garantizar que los meses sin ventas figuren en los reportes, y se documentó la recomendación de evolución a grano diario (`AAAAMMDD`) para fases operativas avanzadas.

### Observación 5: Alcance funcional respecto al Margen de Contribución (Fase 1)
* **Situación:** `FACT_VENTAS` contempla ventas netas y brutas, pero no incluye costos de ingredientes ni margen de contribución.
* **Diagnóstico de Negocio:** El objetivo SMART del proyecto general es *"elevar el margen de contribución global de 61,1 % a 64 %"*.
* **Resolución:** Se aclaró formalmente en el Decálogo que este modelo abarca el subsistema transaccional de ventas del TPS (pedidos/líneas). Para las Fases 4 y 5 se requerirá extender el hecho con el costo de insumos proveniente de las recetas (`product_ingredients` y `ingredients`).
* **Estado (v3.0):** resuelto con el costo auditado de la Etapa 1 en lugar de las recetas originales; ver la Observación 7.

### Observación 6: Definición y Unificación de Canales de Venta (Modelo Bipolar Local vs. Delivery)
* **Situación:** En los borradores iniciales se aludía genéricamente a tres modalidades de pedido: salón, para llevar (*takeaway*) y delivery.
* **Diagnóstico de Datos TPS:** La auditoría empírica del dataset transaccional `orders.csv` (1.000.000 de registros) demostró que el 100 % de las órdenes se dividen estrictamente en dos canales: `delivery` (55,03 %, 550.264 pedidos) y `dine_in` (44,97 %, 449.736 pedidos). No existe una sola orden registrada bajo la modalidad *takeaway* (0 pedidos).
* **Resolución:** Se formalizó la operación de Juice Corner BD sobre **2 canales de atención**:
  1. **Consumo en Local (`dine_in`)**: 44,97 % del volumen. Requiere mesa física (`dining_tables`), sin despacho ni repartidor (`zona_key = -1`, `repartidor_key = -1`).
  2. **Entrega a Domicilio (`delivery`)**: 55,03 % del volumen. Requiere dirección (`customer_addresses`), zona tarifada (`DIM_ZONA_ENTREGA`) y repartidor (`DIM_REPARTIDOR`).
  Se ajustaron las restricciones del TPS (`CHECK`), la definición del atributo degenerado `tipo_pedido` en `FACT_VENTAS` y las leyendas de los registros comodín `-1`.

---

## 3. Matriz Comparativa: Antes vs. Después

| Componente | Estado Anterior (Diagrama Inicial) | Estado Corregido (JuiceCorner_DW.sql) | Justificación Técnica |
| :--- | :--- | :--- | :--- |
| **Arquitectura de Esquemas** | Todo mezclado en `dbo`, tabla de auditoría desconectada en el plano dimensional. | Esquema `dbo` para la estrella pura y esquema `audit` para tablas de control. | Separación de preocupaciones (SoC) y cumplimiento del estándar estrella de Kimball. |
| **Claves Foráneas en `FACT_VENTAS`** | Susceptibles a valores `NULL` en pedidos en salón o clientes anónimos. | Todas las 7 FKs son estrictamente **`NOT NULL`**. | Evita *outer joins* y registros huérfanos en herramientas BI. |
| **Registros Comodín (-1)** | Solo mencionados conceptualmente en texto. | Insertados físicamente mediante DDL con `IDENTITY_INSERT ON`. | Garantiza integridad referencial inmediata desde el primer despliegue. |
| **Fórmula de `monto_neto`** | Restaba dos veces el descuento (línea + pedido), fallando el cuadre con el TPS. | $\text{subtotal} - \text{cupon} + \text{envio} + \text{impuesto}$. | Consistencia matemática exacta con `orders.total_amount`. |
| **Dominio de Pagos** | Dimensión sin poblar inicialmente. | Poblada automáticamente con el enumerado de pagos del TPS (`cash`, `card`, `bkash`, etc.). | Cumple la regla de carga única del Decálogo. |
| **Restricciones de Calidad** | CHECKs parciales. | CHECKs estrictos en banderas (`'S'/'N'`), rango de calificación (`1 a 5`) y `line_count = 1`. | Asegura calidad de datos (ISO/IEC 25012) a nivel de motor. |
| **Canales Comerciales** | Mención dispersa de 3 canales (salón, para llevar, delivery). | Formalizado en 2 canales reales: `dine_in` (45,0 %) y `delivery` (55,0 %). | Eliminación de ambigüedades: `orders.csv` tiene 0 órdenes *takeaway*. |
| **Índices de Rendimiento** | Índices básicos. | Índices no agrupados en cada FK e índice compuesto `(order_id, tiempo_key, sucursal_key)`. | Optimiza `COUNT(DISTINCT order_id)` y el cálculo de tickets promedio. |

---

## 4. Archivos Entregables (v2.0)

1. `JuiceCorner_DW.sql`: script DDL del Data Warehouse.
2. `Decalogo_Data_Warehouse_Restaurante_Corregido.md`: documento normativo.
3. `Informe_Cambios_Data_Warehouse.md`: este informe.

---

## 5. Versión 3.0 (diciembre 2026): Data Warehouse como fuente única del proyecto

### 5.1 Motivo de la revisión

Hasta la v2.0, el Data Warehouse cubría solo las ventas. Las fases de análisis (estadística en R, modelo MCO y optimización en Python, finanzas en Excel) leían archivos CSV, y cada una usaba un costo distinto: el de las recetas originales del dataset (margen de 61,1 %) o el costo auditado de la Etapa 1 (margen de 50,64 %). El Data Warehouse quedaba fuera del flujo de decisión. La v3.0 lo convierte en la **fuente única** de todas las fases y del tablero de la Fase 6.

### 5.2 Cambios y justificación

#### Observación 7: El margen, KPI central del proyecto, no se podía calcular desde el DW
* **Situación:** `FACT_VENTAS` no tenía costos. El margen se calculaba fuera del DW con costos distintos según la fase.
* **Diagnóstico:** un DW que no responde la pregunta central del negocio no cumple su propósito de soporte a la decisión, y tener dos bases de costo produce cifras contradictorias en el informe.
* **Resolución:** el costo auditado de la Etapa 1 (ingredientes a precios de Dhaka + 12 % de merma en frescos + empaque) se carga en `DIM_PRODUCTO` (`cogs_unitario` y su desglose), y el hecho incorpora `costo_unitario`, `costo_linea` y `margen_bruto_linea` (margen después de cupón, definición oficial del Capítulo I). Las tablas originales `ingredients` y `product_ingredients` no se cargan.

#### Observación 8: El precio vuelve a `DIM_PRODUCTO`
* **Situación:** la v2.0 excluyó `price` y `discounted_price` por ser medidas variables en el tiempo.
* **Diagnóstico:** en el período $S_0$ el precio de cada producto no cambia (verificado: la desviación del precio dentro de cada producto es 0), y el margen a precio de lista y los límites de descuento de la optimización necesitan el precio junto al costo.
* **Resolución:** se agregan `precio_lista` y `precio_efectivo` como atributos tipo 1. El precio realmente cobrado sigue en `FACT_VENTAS.unit_price`. Si los precios cambiaran dentro de un período de análisis, la dimensión debe pasar a tipo 2.

#### Observación 9: El grano mensual impedía el análisis diario
* **Situación:** `DIM_TIEMPO` es mensual; las pruebas por día y el panel del modelo MCO usaban los CSV.
* **Alternativas evaluadas:** (a) crear `DIM_FECHA` diaria y cambiar la clave del hecho; (b) guardar fecha y hora en el hecho.
* **Resolución:** se eligió (b), `fecha_pedido` y `hora_pedido`, porque no obliga a reconstruir el hecho ni las claves existentes y basta para todos los análisis del proyecto. Se documenta como limitación frente al modelo de Kimball; la evolución a `DIM_FECHA` queda recomendada.

#### Observación 10: Las reglas de los cupones no estaban en el DW
* **Situación:** el cupón era solo un código en el hecho. El monto mínimo, la vigencia y los límites, base del diagnóstico de cupones, se consultaban en el TPS.
* **Resolución:** se crea `DIM_CUPON` (copia completa de `coupons`, relacionada por código) y dos banderas por pedido en el hecho: `cupon_fuera_vigencia` y `cupon_bajo_minimo` (este último sobre la venta a precio de lista, igual que el análisis en R). Los pedidos sin cupón llevan `'N'`. Las banderas reproducen exactamente los porcentajes del Capítulo III (por ejemplo, EID50: 60.504 de 64.099 pedidos fuera de vigencia).

#### Observación 11: El prorrateo perdía centavos
* **Situación:** el reparto de cupón, envío e impuesto por peso de línea redondeaba cada parte por separado. La suma de cupones en el DW daba 26.467.393,30 BDT frente a 26.467.393,50 en el TPS.
* **Diagnóstico:** la diferencia es despreciable en valor, pero el tablero mostraría una cifra distinta a la oficial y el cuadre dependería de una tolerancia.
* **Resolución:** cada línea recibe su parte redondeada a dos decimales y la última línea de cada pedido recibe el resto. Resultado: cupones, envío, impuesto y `monto_neto` cuadran al centavo por pedido y en el total.

#### Observación 12: Vaciar las dimensiones en cada carga cambiaba las claves
* **Situación:** el paquete v2.0 vaciaba las siete dimensiones y las volvía a cargar, con lo que las claves sustitutas podían cambiar entre cargas.
* **Diagnóstico:** con la nueva tabla `FACT_ESCENARIO`, que guarda resultados por `producto_key`, un cambio de claves deja los escenarios apuntando a productos equivocados; además se perdían los comodines −1.
* **Resolución:** las dimensiones con clave natural se cargan con la transformación *Slowly Changing Dimension* tipo 1 (inserta lo nuevo y sobrescribe lo que cambió). Solo `FACT_VENTAS` se vacía y se recarga.

#### Observación 13: Supuestos financieros y escenarios fuera del DW
* **Situación:** los supuestos de OPEX y las metas estaban en un Excel y un JSON; los escenarios E1 y E2 se calculaban en Python y quedaban en CSV.
* **Resolución:** se crean `PARAM_FINANCIEROS` (con el OPEX separado en fijo y variable, para que el EBIT no suba el OPEX cuando bajan los descuentos) y `FACT_ESCENARIO` (escenario × producto). El ETL recalcula E1; Python escribe E2 y E3.

#### Observación 14: Cada fase leía los datos a su manera
* **Resolución:** siete vistas de lectura (`v_kpi_s0`, `v_producto_s0`, `v_panel_diario`, `v_pedido`, `v_cupones_cumplimiento`, `v_cliente_segmento`, `v_escenarios`). `v_panel_diario` excluye el primer y el último día, que son parciales (16 y 8 horas de venta). R, Python y Power BI leen de las vistas, con las mismas definiciones.

#### Observación 15: Área de preparación de costos en el OLTP
* **Situación:** los costos auditados vivían en CSV dentro del repositorio.
* **Resolución:** se cargaron al esquema `auditado` de `JuiceCorner_OLTP`, separado del esquema transaccional `dbo`. Actúa como área de preparación (*staging*) del ETL; no forma parte del modelo transaccional de 19 tablas.

#### Observación 16: Versión del paquete SSIS
* **Situación:** el servidor es SQL Server 2014, pero la versión de Visual Studio disponible solo ofrece SSIS 2017 o superior como destino.
* **Resolución:** el paquete `DW_JUICE_CORNER.dtsx` se desarrolló con destino SSIS 2017 y se ejecuta desde Visual Studio contra el servidor 2014; las consultas solo usan sintaxis compatible con 2014 (por ejemplo, `DROP` + `CREATE` en lugar de `CREATE OR ALTER`). El paquete no se despliega en el catálogo de SSIS del servidor.

### 5.3 Matriz comparativa v2.0 → v3.0

| Componente | v2.0 | v3.0 | Justificación |
| :--- | :--- | :--- | :--- |
| Costos y margen | Fuera del DW | COGS auditado en `DIM_PRODUCTO`; costo y margen por línea en el hecho | Obs. 7 |
| Precio en `DIM_PRODUCTO` | Excluido | Precio de lista y efectivo (tipo 1) | Obs. 8 |
| Grano temporal | Solo mes | Mes en `DIM_TIEMPO` + fecha y hora en el hecho | Obs. 9 |
| Cupones | Solo código | `DIM_CUPON` + banderas de cumplimiento | Obs. 10 |
| Prorrateo | Redondeo por línea (diferencia de centavos) | Resto en la última línea (cuadre exacto) | Obs. 11 |
| Carga de dimensiones | Vaciar y recargar | *Slowly Changing Dimension* tipo 1 | Obs. 12 |
| Supuestos y escenarios | Excel, JSON y CSV | `PARAM_FINANCIEROS` y `FACT_ESCENARIO` | Obs. 13 |
| Acceso de las fases | CSV | Vistas del DW | Obs. 14 |
| Control de carga | Tabla de auditoría | Auditoría + tarea de control que detiene el paquete | Obs. 11 y 12 |

### 5.4 Validación de la v3.0

La carga con el paquete SSIS se comparó con la carga anterior en 12 medidas (líneas, subtotal, cupones, envío, impuesto, monto neto, COGS, margen, líneas en promoción, líneas con calificación y banderas de cupón): **las 12 coinciden exactamente**. Además, `Controles_DW.sql` y `Validacion_Costos_DW.sql` confirman 0 pedidos descuadrados, 0 claves huérfanas, COGS de 524.455.543,10 BDT y margen después de cupón de 538.085.603,40 BDT (50,64 % de las ventas netas).

### 5.5 Archivos de la v3.0

| Archivo | Contenido |
| :--- | :--- |
| `SSIS/` | Proyecto de Visual Studio con `DW_JUICE_CORNER.dtsx` y `SSIS_JuiceCorner_DW_consultas.sql` (consulta de cada tarea) |
| `sql_dw/Completar_DW_Fases_3_a_6.sql` | Columnas de costo, `DIM_CUPON`, `PARAM_FINANCIEROS`, `FACT_ESCENARIO` |
| `sql_dw/Vistas_DW_Fases_3_a_6.sql` | Vistas de lectura (compatibles con SQL Server 2014) |
| `sql_dw/Controles_DW.sql`, `sql_dw/Validacion_Costos_DW.sql` | Controles de cuadre, integridad y costos |
| `Decalogo_Data_Warehouse_Restaurante_Corregido.md` | Norma del DW, versión 3.0 |
