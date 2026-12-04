/* =============================================================================
   Completar_DW_Fases_3_a_6.sql — Juice Corner BD
   Deja JuiceCorner_DW listo para que las fases 3 a 6 lean solo del DW.

   ORIGEN DE CADA COSA
   - Paso 1  DIM_PRODUCTO (desglose de costo, regla S1, d_min, d_max)
             <- JuiceCorner_OLTP.auditado.parametros_optimizacion_lp
                (= base_oficial/06_parametros_optimizacion_lp.csv)
   - Paso 2  DIM_CUPON
             <- JuiceCorner_OLTP.dbo.coupons (se copian TODAS sus columnas:
                valor, tipo y, si existen, mínimo, tope, vigencia y límites)
   - Paso 3  PARAM_FINANCIEROS (metas del Capítulo I: descuentos <= 5 % del subtotal neto, margen >= 51,75 % de ventas netas)
             <- base_oficial/base_financiera_auditada.json + Excel JUICE_FIN_NOV2026
                (valores escritos aquí; son los mismos de auditado.base_financiera_json)
   - Paso 4  Ajuste de redondeo del prorrateo
             <- JuiceCorner_OLTP.dbo.orders (cupón, envío e impuesto de cada pedido)
   - Paso 5  FACT_ESCENARIO (vacía + E1 calculado desde el propio DW)
   - Paso 6  Vistas de lectura por fase
   - Paso 7  Verificación

   ANTES DE EJECUTAR: hacer un backup de JuiceCorner_DW.
   Ejecutar completo con F5. Cada paso se puede volver a ejecutar sin duplicar datos.
   ============================================================================= */
USE JuiceCorner_DW;
GO
SET NOCOUNT ON;
GO

/* ---------------------------------------------------------------------------
   PASO 0. Comprobación de origen (si alguna consulta falla, detenerse y avisar)
   --------------------------------------------------------------------------- */
SELECT COUNT(*) AS productos_param_lp FROM JuiceCorner_OLTP.auditado.parametros_optimizacion_lp; -- esperado 20
SELECT COUNT(*) AS cupones_oltp       FROM JuiceCorner_OLTP.dbo.coupons;                        -- esperado 6
SELECT name AS columnas_de_coupons FROM JuiceCorner_OLTP.sys.columns
WHERE object_id = OBJECT_ID('JuiceCorner_OLTP.dbo.coupons') ORDER BY column_id;
GO

/* ---------------------------------------------------------------------------
   PASO 1. DIM_PRODUCTO: desglose del COGS y parámetros de optimización
   --------------------------------------------------------------------------- */
IF COL_LENGTH('dbo.DIM_PRODUCTO','costo_ingred')      IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD costo_ingred      DECIMAL(12,2) NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','costo_merma')       IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD costo_merma       DECIMAL(12,2) NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','costo_empaque')     IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD costo_empaque     DECIMAL(12,2) NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','precio_efectivo')   IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD precio_efectivo   DECIMAL(12,2) NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','categoria')         IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD categoria         VARCHAR(100)  NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','regla_politica_s1') IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD regla_politica_s1 VARCHAR(30)   NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','d_min')             IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD d_min             DECIMAL(6,4)  NULL;
IF COL_LENGTH('dbo.DIM_PRODUCTO','d_max')             IS NULL ALTER TABLE dbo.DIM_PRODUCTO ADD d_max             DECIMAL(6,4)  NULL;
GO

UPDATE p SET
    p.costo_ingred      = TRY_CAST(a.costo_ingred_bdt        AS DECIMAL(12,2)),
    p.costo_merma       = TRY_CAST(a.costo_merma_12pct_bdt   AS DECIMAL(12,2)),
    p.costo_empaque     = TRY_CAST(a.costo_empaque_bdt       AS DECIMAL(12,2)),
    p.precio_efectivo   = TRY_CAST(a.precio_efectivo_bdt     AS DECIMAL(12,2)),
    p.categoria         = a.categoria,
    p.regla_politica_s1 = a.regla_politica_s1,
    p.d_min             = TRY_CAST(a.d_min_sugerido          AS DECIMAL(6,4)),  -- en el CSV es 0; el LP usa 0,04 en PROMOVER: decidir y dejarlo aquí
    p.d_max             = TRY_CAST(a.d_max_sugerido          AS DECIMAL(6,4))
FROM dbo.DIM_PRODUCTO p
JOIN JuiceCorner_OLTP.auditado.parametros_optimizacion_lp a
  ON TRY_CAST(a.product_id AS INT) = p.product_id_nk;
GO

/* El desglose debe sumar el COGS ya cargado (resultado esperado: 0 filas) */
SELECT product_id_nk, name, costo_ingred, costo_merma, costo_empaque, cogs_unitario
FROM dbo.DIM_PRODUCTO
WHERE costo_ingred IS NULL
   OR ABS(costo_ingred + costo_merma + costo_empaque - cogs_unitario) > 0.02;
GO

/* ---------------------------------------------------------------------------
   PASO 2. DIM_CUPON (se relaciona con FACT_VENTAS por codigo_cupon = code)
   --------------------------------------------------------------------------- */
IF OBJECT_ID('dbo.DIM_CUPON') IS NOT NULL DROP TABLE dbo.DIM_CUPON;
SELECT c.* INTO dbo.DIM_CUPON FROM JuiceCorner_OLTP.dbo.coupons c;
ALTER TABLE dbo.DIM_CUPON ALTER COLUMN code VARCHAR(50) NOT NULL;
ALTER TABLE dbo.DIM_CUPON ADD CONSTRAINT PK_DIM_CUPON PRIMARY KEY (code);
GO

/* Todos los códigos del hecho existen en DIM_CUPON (esperado: 0) */
SELECT COUNT_BIG(*) AS lineas_con_cupon_sin_dimension
FROM dbo.FACT_VENTAS f
WHERE f.codigo_cupon IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM dbo.DIM_CUPON d WHERE d.code = f.codigo_cupon);
GO

/* ---------------------------------------------------------------------------
   PASO 3. PARAM_FINANCIEROS (supuestos de la Etapa 1, en un solo lugar)
   tipo_costo: FIJO = monto en BDT del período S0 que no cambia con las ventas
               VARIABLE = porcentaje sobre ventas netas
   --------------------------------------------------------------------------- */
IF OBJECT_ID('dbo.PARAM_FINANCIEROS') IS NULL
CREATE TABLE dbo.PARAM_FINANCIEROS (
    parametro     VARCHAR(60)   NOT NULL PRIMARY KEY,
    valor         DECIMAL(18,4) NOT NULL,
    unidad        VARCHAR(30)   NOT NULL,
    tipo_costo    VARCHAR(10)   NULL,
    fuente        VARCHAR(200)  NOT NULL
);
GO
DELETE FROM dbo.PARAM_FINANCIEROS;
DECLARE @vn_s0 DECIMAL(18,2) = 1062541146.50;  -- ventas netas S0
INSERT INTO dbo.PARAM_FINANCIEROS (parametro, valor, unidad, tipo_costo, fuente) VALUES
 ('opex_sueldos_pct',            16.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_publicidad_pct',          2.00, '% ventas netas',    'VARIABLE', 'Excel Supuestos, Opción A'),
 ('opex_depreciacion_pct',        2.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_alquiler_servicios_pct',  6.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_fijo_s0_bdt',  ROUND(@vn_s0 * 0.24, 2), 'BDT período', 'FIJO', '16 + 2 + 6 % de ventas netas S0'),
 ('ventas_netas_s0_bdt',         @vn_s0, 'BDT período', NULL, 'base_financiera_auditada.json'),
 ('cupones_s0_bdt',        26467393.50, 'BDT período', NULL, 'Suma de orders.coupon_discount'),
 ('merma_fresca_pct',            12.00, '% costo fruta y verdura fresca', NULL, 'Auditoría Etapa 1'),
 ('empaque_bebida_bdt',           7.00, 'BDT por unidad', NULL, 'Catálogo insumo 44'),
 ('empaque_comida_bdt',          12.00, 'BDT por unidad', NULL, 'Catálogo insumo 45'),
 ('dias_periodo_s0',            162.00, 'fechas (161 x 24 h)', NULL, '11/01 08:00 a 21/06 07:59'),
 ('meta_descuentos_max_pct',      5.00, '% subtotal neto', NULL, 'Metas S1'),
 ('meta_margen_post_min_pct_vn',  51.75, '% ventas netas', NULL, 'Metas S1 (Capítulo I)');
GO

/* ---------------------------------------------------------------------------
   PASO 4. Ajuste de redondeo del prorrateo (cupón, envío e impuesto)
   Cada línea recibe su parte redondeada a 2 decimales y la última línea del
   pedido recibe el resto, para que cada pedido y el total cuadren al centavo.
   Después se recalculan monto_neto y margen_bruto_linea (post-cupón).
   --------------------------------------------------------------------------- */
BEGIN TRANSACTION;

WITH base AS (
    SELECT f.venta_key, f.order_id, f.subtotal, f.costo_linea,
           o.coupon_discount, o.delivery_fee, o.tax,
           CAST(f.subtotal AS DECIMAL(18,6)) / NULLIF(SUM(f.subtotal) OVER (PARTITION BY f.order_id), 0) AS peso,
           ROW_NUMBER() OVER (PARTITION BY f.order_id ORDER BY f.order_item_id DESC) AS rn
    FROM dbo.FACT_VENTAS f
    JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = f.order_id
), partes AS (
    SELECT *,
           CAST(ROUND(coupon_discount * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS cup_r,
           CAST(ROUND(delivery_fee    * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS env_r,
           CAST(ROUND(tax             * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS imp_r
    FROM base
), final AS (
    SELECT venta_key, subtotal, costo_linea,
           CASE WHEN rn = 1 THEN coupon_discount - (SUM(cup_r) OVER (PARTITION BY order_id) - cup_r) ELSE cup_r END AS cup,
           CASE WHEN rn = 1 THEN delivery_fee    - (SUM(env_r) OVER (PARTITION BY order_id) - env_r) ELSE env_r END AS env,
           CASE WHEN rn = 1 THEN tax             - (SUM(imp_r) OVER (PARTITION BY order_id) - imp_r) ELSE imp_r END AS imp
    FROM partes
)
UPDATE f SET
    f.descuento_cupon_prorr = x.cup,
    f.costo_envio_prorr     = x.env,
    f.impuesto_prorr        = x.imp,
    f.monto_neto            = x.subtotal - x.cup + x.env + x.imp,
    f.margen_bruto_linea    = x.subtotal - x.cup - x.costo_linea
FROM dbo.FACT_VENTAS f
JOIN final x ON x.venta_key = f.venta_key;

/* Control dentro de la transacción: si no cuadra, se deshace todo */
DECLARE @cup DECIMAL(18,2), @tot DECIMAL(18,2), @desc INT;
SELECT @cup = SUM(descuento_cupon_prorr), @tot = SUM(monto_neto) FROM dbo.FACT_VENTAS;
SELECT @desc = COUNT(*)
FROM (SELECT order_id, SUM(monto_neto) AS neto FROM dbo.FACT_VENTAS GROUP BY order_id) z
JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = z.order_id
WHERE z.neto <> o.total_amount;

IF @cup = 26467393.50 AND @tot = 1147618023.60 AND @desc = 0
BEGIN
    COMMIT TRANSACTION;
    PRINT 'Paso 4 OK: cupones 26.467.393,50 | total 1.147.618.023,60 | 0 pedidos descuadrados';
END
ELSE
BEGIN
    ROLLBACK TRANSACTION;
    PRINT CONCAT('Paso 4 DESHECHO. cupones=', @cup, ' total=', @tot, ' pedidos_descuadrados=', @desc);
END
GO

/* ---------------------------------------------------------------------------
   PASO 5. FACT_ESCENARIO: resultados de las fases 3 a 5 (grano: escenario x producto)
   E1 se calcula aquí desde el DW. E2 y E3 los escribe Python (to_sql, append).
   --------------------------------------------------------------------------- */
IF OBJECT_ID('dbo.FACT_ESCENARIO') IS NULL
CREATE TABLE dbo.FACT_ESCENARIO (
    escenario             VARCHAR(10)   NOT NULL,   -- E1, E2, E3...
    producto_key          INT           NOT NULL REFERENCES dbo.DIM_PRODUCTO (producto_key),
    descripcion           VARCHAR(200)  NULL,
    unidades              BIGINT        NOT NULL,
    ventas_lista_bdt      DECIMAL(18,2) NOT NULL,
    descuento_linea_pct   DECIMAL(9,4)  NOT NULL,
    descuento_linea_bdt   DECIMAL(18,2) NOT NULL,
    cupones_bdt           DECIMAL(18,2) NOT NULL,   -- cupón asignado al producto
    cogs_bdt              DECIMAL(18,2) NOT NULL,
    margen_post_cupon_bdt DECIMAL(18,2) NOT NULL,
    fuente                VARCHAR(100)  NOT NULL,
    fecha_carga           DATETIME2(0)  NOT NULL DEFAULT SYSDATETIME(),
    CONSTRAINT PK_FACT_ESCENARIO PRIMARY KEY (escenario, producto_key)
);
GO
DELETE FROM dbo.FACT_ESCENARIO WHERE escenario = 'E1';
INSERT INTO dbo.FACT_ESCENARIO (escenario, producto_key, descripcion, unidades, ventas_lista_bdt,
       descuento_linea_pct, descuento_linea_bdt, cupones_bdt, cogs_bdt, margen_post_cupon_bdt, fuente)
SELECT 'E1', f.producto_key, 'Línea base S0 (política actual)',
       SUM(f.quantity),
       SUM(f.quantity * f.unit_price),
       SUM(f.descuento_linea) * 100.0 / NULLIF(SUM(f.quantity * f.unit_price), 0),
       SUM(f.descuento_linea),
       SUM(f.descuento_cupon_prorr),
       SUM(f.costo_linea),
       SUM(f.margen_bruto_linea),
       'JuiceCorner_DW.FACT_VENTAS'
FROM dbo.FACT_VENTAS f
GROUP BY f.producto_key;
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
