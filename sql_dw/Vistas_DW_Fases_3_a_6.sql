/* =============================================================================
   Vistas_DW_Fases_3_a_6.sql — Pasos 6 y 7 (compatibles con SQL Server 2012–2016)
   Los pasos 1 a 5 ya se ejecutaron bien: NO volver a correr el script anterior.
   Ejecutar este archivo completo con F5 en JuiceCorner_DW.
   ============================================================================= */
USE JuiceCorner_DW;
GO
SET NOCOUNT ON;
GO

/* ---------------------------------------------------------------------------
   PASO 6. VISTAS DE LECTURA (una por uso; los scripts leen de aquí, no de CSV)
   --------------------------------------------------------------------------- */

/* Fase 4 / 6: KPIs del período con OPEX fijo */
IF OBJECT_ID('dbo.v_kpi_s0', 'V') IS NOT NULL DROP VIEW dbo.v_kpi_s0;
GO
CREATE VIEW dbo.v_kpi_s0 AS
SELECT x.*,
       x.descuentos_total_bdt * 100.0 / x.subtotal_neto_bdt       AS costo_descuentos_pct_subtotal,
       x.descuentos_total_bdt * 100.0 / x.ventas_lista_bdt        AS costo_descuentos_pct_lista,
       x.margen_post_cupon_bdt * 100.0 / x.ventas_netas_bdt       AS margen_post_pct_vn,
       x.margen_post_cupon_bdt * 100.0 / x.subtotal_neto_bdt      AS margen_post_pct_subtotal,
       x.margen_post_cupon_bdt - x.opex_fijo_bdt - x.opex_variable_bdt AS ebit_bdt,
       (x.margen_post_cupon_bdt - x.opex_fijo_bdt - x.opex_variable_bdt) * 100.0 / x.ventas_netas_bdt AS ebit_pct_vn
FROM (
    SELECT COUNT(DISTINCT f.order_id)                       AS pedidos,
           SUM(CAST(f.quantity AS BIGINT))                  AS unidades,
           SUM(f.quantity * f.unit_price)                   AS ventas_lista_bdt,
           SUM(f.descuento_linea)                           AS descuento_linea_bdt,
           SUM(f.subtotal)                                  AS subtotal_neto_bdt,
           SUM(f.descuento_cupon_prorr)                     AS cupones_bdt,
           SUM(f.descuento_linea) + SUM(f.descuento_cupon_prorr) AS descuentos_total_bdt,
           SUM(f.subtotal) - SUM(f.descuento_cupon_prorr)   AS ventas_netas_bdt,
           SUM(f.costo_linea)                               AS cogs_bdt,
           SUM(f.subtotal) - SUM(f.costo_linea)             AS margen_pre_cupon_bdt,
           SUM(f.margen_bruto_linea)                        AS margen_post_cupon_bdt,
           (SELECT valor FROM dbo.PARAM_FINANCIEROS WHERE parametro = 'opex_fijo_s0_bdt') AS opex_fijo_bdt,
           (SUM(f.subtotal) - SUM(f.descuento_cupon_prorr))
             * (SELECT valor FROM dbo.PARAM_FINANCIEROS WHERE parametro = 'opex_publicidad_pct') / 100.0 AS opex_variable_bdt
    FROM dbo.FACT_VENTAS f
) x;
GO

/* Fases 3, 4 y 5: una fila por producto (reemplaza 04 y 06 de base_oficial) */
IF OBJECT_ID('dbo.v_producto_s0', 'V') IS NOT NULL DROP VIEW dbo.v_producto_s0;
GO
CREATE VIEW dbo.v_producto_s0 AS
SELECT p.product_id_nk AS product_id, p.name AS producto, p.categoria, p.category_name,
       p.is_seasonal, p.precio_lista, p.precio_efectivo,
       p.costo_ingred, p.costo_merma, p.costo_empaque, p.cogs_unitario,
       p.margen_lista_pct, p.tramo_margen, p.regla_politica_s1, p.d_min, p.d_max,
       SUM(f.quantity)                AS unidades,
       SUM(f.subtotal)                AS subtotal_neto_bdt,
       SUM(f.descuento_linea)         AS descuento_linea_bdt,
       SUM(f.descuento_linea) * 100.0 / NULLIF(SUM(f.quantity * f.unit_price), 0) AS descuento_linea_pct,
       SUM(f.descuento_cupon_prorr)   AS cupones_asignados_bdt,
       SUM(f.costo_linea)             AS cogs_total_bdt,
       SUM(f.subtotal) - SUM(f.costo_linea) AS margen_pre_cupon_bdt,
       SUM(f.margen_bruto_linea)      AS margen_post_cupon_bdt
FROM dbo.FACT_VENTAS f
JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key
GROUP BY p.product_id_nk, p.name, p.categoria, p.category_name, p.is_seasonal, p.precio_lista,
         p.precio_efectivo, p.costo_ingred, p.costo_merma, p.costo_empaque, p.cogs_unitario,
         p.margen_lista_pct, p.tramo_margen, p.regla_politica_s1, p.d_min, p.d_max;
GO

/* Fase 3: panel diario para ANOVA y MCO (excluye los dos días parciales) */
IF OBJECT_ID('dbo.v_panel_diario', 'V') IS NOT NULL DROP VIEW dbo.v_panel_diario;
GO
CREATE VIEW dbo.v_panel_diario AS
SELECT p.product_id_nk AS product_id, f.fecha_pedido AS fecha,
       s.branch_id_nk AS branch_id, f.tipo_pedido,
       SUM(f.quantity)                 AS Q,
       COUNT(DISTINCT f.order_id)      AS pedidos,
       AVG(f.unit_price)               AS P_lista,
       AVG(f.descuento_linea * 100.0 / NULLIF(f.unit_price * f.quantity, 0)) AS D_pct,
       AVG(f.descuento_cupon_prorr * 100.0 / NULLIF(f.subtotal, 0))          AS cupon_pct,
       SUM(f.subtotal)                 AS subtotal_neto,
       SUM(f.margen_bruto_linea)       AS margen_post_cupon
FROM dbo.FACT_VENTAS f
JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key
JOIN dbo.DIM_SUCURSAL s ON s.sucursal_key = f.sucursal_key
WHERE f.fecha_pedido BETWEEN '2026-01-12' AND '2026-06-20'
GROUP BY p.product_id_nk, f.fecha_pedido, s.branch_id_nk, f.tipo_pedido;
GO

/* Fases 3 y 4: pedidos con cupón y cumplimiento de reglas */
IF OBJECT_ID('dbo.v_pedido', 'V') IS NOT NULL DROP VIEW dbo.v_pedido;
GO
CREATE VIEW dbo.v_pedido AS
SELECT f.order_id, MIN(f.fecha_pedido) AS fecha, MIN(f.tipo_pedido) AS tipo_pedido,
       MIN(f.sucursal_key) AS sucursal_key, MIN(f.cliente_key) AS cliente_key,
       MIN(f.codigo_cupon) AS codigo_cupon,
       MAX(CASE WHEN f.codigo_cupon IS NOT NULL THEN 1 ELSE 0 END) AS tiene_cupon,
       MAX(CASE WHEN f.cupon_fuera_vigencia = 'S' THEN 1 ELSE 0 END) AS fuera_vigencia,
       MAX(CASE WHEN f.cupon_bajo_minimo   = 'S' THEN 1 ELSE 0 END) AS bajo_minimo,
       SUM(f.quantity) AS unidades, COUNT(*) AS lineas,
       SUM(f.quantity * f.unit_price) AS ventas_lista, SUM(f.subtotal) AS subtotal_neto,
       SUM(f.descuento_cupon_prorr) AS cupon, SUM(f.costo_linea) AS cogs,
       SUM(f.margen_bruto_linea) AS margen_post_cupon
FROM dbo.FACT_VENTAS f
GROUP BY f.order_id;
GO

IF OBJECT_ID('dbo.v_cupones_cumplimiento', 'V') IS NOT NULL DROP VIEW dbo.v_cupones_cumplimiento;
GO
CREATE VIEW dbo.v_cupones_cumplimiento AS
SELECT d.*, x.pedidos, x.fuera_vigencia, x.bajo_minimo, x.cupon_total_bdt,
       x.fuera_vigencia * 100.0 / x.pedidos AS fuera_vigencia_pct,
       x.bajo_minimo   * 100.0 / x.pedidos AS bajo_minimo_pct
FROM dbo.DIM_CUPON d
JOIN (SELECT codigo_cupon, COUNT(*) AS pedidos, SUM(fuera_vigencia) AS fuera_vigencia,
             SUM(bajo_minimo) AS bajo_minimo, SUM(cupon) AS cupon_total_bdt
      FROM dbo.v_pedido WHERE tiene_cupon = 1 GROUP BY codigo_cupon) x
  ON x.codigo_cupon = d.code;
GO

/* Fase 4 (Marketing): valor del cliente vs. dependencia del cupón (cortes en la mediana) */
IF OBJECT_ID('dbo.v_cliente_segmento', 'V') IS NOT NULL DROP VIEW dbo.v_cliente_segmento;
GO
CREATE VIEW dbo.v_cliente_segmento AS
WITH c AS (
    SELECT cliente_key, COUNT(*) AS pedidos, SUM(subtotal_neto) AS gasto,
           SUM(margen_post_cupon) AS margen, AVG(CAST(tiene_cupon AS DECIMAL(9,4))) AS pct_con_cupon,
           SUM(cupon) AS cupon_total
    FROM dbo.v_pedido WHERE cliente_key <> -1 GROUP BY cliente_key
), m AS (
    SELECT *, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY gasto)         OVER () AS med_gasto,
              PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY pct_con_cupon) OVER () AS med_cupon
    FROM c
)
SELECT cliente_key, pedidos, gasto, margen, pct_con_cupon, cupon_total,
       CASE WHEN gasto >= med_gasto AND pct_con_cupon <  med_cupon THEN 'Leales rentables'
            WHEN gasto >= med_gasto AND pct_con_cupon >= med_cupon THEN 'Grandes cazadores de cupón'
            WHEN gasto <  med_gasto AND pct_con_cupon >= med_cupon THEN 'Sensibles al precio'
            ELSE 'Ocasionales sin cupón' END AS segmento
FROM m;
GO

/* Fase 6: comparación de escenarios para Power BI */
IF OBJECT_ID('dbo.v_escenarios', 'V') IS NOT NULL DROP VIEW dbo.v_escenarios;
GO
CREATE VIEW dbo.v_escenarios AS
SELECT e.escenario, e.descripcion,
       SUM(e.unidades) AS unidades, SUM(e.ventas_lista_bdt) AS ventas_lista_bdt,
       SUM(e.descuento_linea_bdt) AS descuento_linea_bdt, SUM(e.cupones_bdt) AS cupones_bdt,
       SUM(e.ventas_lista_bdt) - SUM(e.descuento_linea_bdt) AS subtotal_neto_bdt,
       SUM(e.ventas_lista_bdt) - SUM(e.descuento_linea_bdt) - SUM(e.cupones_bdt) AS ventas_netas_bdt,
       SUM(e.cogs_bdt) AS cogs_bdt, SUM(e.margen_post_cupon_bdt) AS margen_post_cupon_bdt,
       (SUM(e.descuento_linea_bdt) + SUM(e.cupones_bdt)) * 100.0
         / NULLIF(SUM(e.ventas_lista_bdt) - SUM(e.descuento_linea_bdt), 0) AS costo_descuentos_pct_subtotal,
       SUM(e.margen_post_cupon_bdt) * 100.0
         / NULLIF(SUM(e.ventas_lista_bdt) - SUM(e.descuento_linea_bdt) - SUM(e.cupones_bdt), 0) AS margen_post_pct_vn
FROM dbo.FACT_ESCENARIO e
GROUP BY e.escenario, e.descripcion;
GO

/* ---------------------------------------------------------------------------
   PASO 7. VERIFICACIÓN FINAL (pegar estos resultados)
   Esperado v_kpi_s0: cupones 26.467.393,50 | ventas netas 1.062.541.146,50 |
   COGS 524.455.543,10 | margen post 538.085.603,40 | 7,24 % | 50,64 %
   EBIT con OPEX fijo: 538.085.603,40 - 255.009.875,16 - 21.250.822,93 = 261.824.905,31 (24,64 %)
   --------------------------------------------------------------------------- */
SELECT * FROM dbo.v_kpi_s0;
SELECT COUNT(*) AS productos, SUM(unidades) AS unidades, SUM(cogs_total_bdt) AS cogs FROM dbo.v_producto_s0;
SELECT COUNT(*) AS filas_panel, COUNT(DISTINCT fecha) AS dias FROM dbo.v_panel_diario;   -- esperado 19.200 y 160
SELECT code, pedidos, fuera_vigencia, bajo_minimo FROM dbo.v_cupones_cumplimiento ORDER BY code;
SELECT segmento, COUNT(*) AS clientes, SUM(gasto) AS gasto FROM dbo.v_cliente_segmento GROUP BY segmento;
SELECT * FROM dbo.v_escenarios;
SELECT * FROM dbo.PARAM_FINANCIEROS;
GO
