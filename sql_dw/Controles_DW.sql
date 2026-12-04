/* =============================================================================
   Controles_DW.sql — Validación de JuiceCorner_DW contra JuiceCorner_OLTP
   Ejecutar en SSMS con ambas bases restauradas en la MISMA instancia.
   Cada bloque devuelve una tabla con: control | valor_oltp | valor_dw | estado.
   Pegar los resultados (o una captura) para revisarlos.
   ============================================================================= */
SET NOCOUNT ON;

/* ---------------------------------------------------------------------------
   0. INVENTARIO: todas las tablas y filas de ambas bases
      (sirve para ver exactamente qué datos nuevos se cargaron)
   --------------------------------------------------------------------------- */
SELECT 'OLTP' AS base, s.name AS esquema, t.name AS tabla, SUM(p.rows) AS filas
FROM JuiceCorner_OLTP.sys.tables t
JOIN JuiceCorner_OLTP.sys.schemas s ON s.schema_id = t.schema_id
JOIN JuiceCorner_OLTP.sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0,1)
GROUP BY s.name, t.name
UNION ALL
SELECT 'DW', s.name, t.name, SUM(p.rows)
FROM JuiceCorner_DW.sys.tables t
JOIN JuiceCorner_DW.sys.schemas s ON s.schema_id = t.schema_id
JOIN JuiceCorner_DW.sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0,1)
GROUP BY s.name, t.name
ORDER BY base, esquema, tabla;

/* Columnas del DW (para ver columnas nuevas, p. ej. costos o fecha diaria) */
SELECT t.name AS tabla, c.column_id, c.name AS columna, ty.name AS tipo, c.is_nullable
FROM JuiceCorner_DW.sys.tables t
JOIN JuiceCorner_DW.sys.columns c ON c.object_id = t.object_id
JOIN JuiceCorner_DW.sys.types ty ON ty.user_type_id = c.user_type_id
ORDER BY t.name, c.column_id;

/* ---------------------------------------------------------------------------
   1. CUADRE DE VOLUMEN Y MONTOS (OLTP vs DW)
   --------------------------------------------------------------------------- */
USE JuiceCorner_DW;

WITH o AS (
    SELECT
        (SELECT COUNT_BIG(*) FROM JuiceCorner_OLTP.dbo.order_items)                AS lineas,
        (SELECT COUNT_BIG(*) FROM JuiceCorner_OLTP.dbo.orders)                     AS pedidos,
        (SELECT SUM(CAST(quantity AS BIGINT)) FROM JuiceCorner_OLTP.dbo.order_items) AS unidades,
        (SELECT SUM(subtotal) FROM JuiceCorner_OLTP.dbo.orders)                    AS subtotal,
        (SELECT SUM(discount) FROM JuiceCorner_OLTP.dbo.order_items)               AS desc_linea,
        (SELECT SUM(coupon_discount) FROM JuiceCorner_OLTP.dbo.orders)             AS cupones,
        (SELECT SUM(delivery_fee) FROM JuiceCorner_OLTP.dbo.orders)                AS envio,
        (SELECT SUM(tax) FROM JuiceCorner_OLTP.dbo.orders)                         AS impuesto,
        (SELECT SUM(total_amount) FROM JuiceCorner_OLTP.dbo.orders)                AS total,
        (SELECT COUNT_BIG(*) FROM JuiceCorner_OLTP.dbo.orders WHERE order_type = 'delivery') AS ped_delivery,
        (SELECT MIN(placed_at) FROM JuiceCorner_OLTP.dbo.orders)                   AS desde,
        (SELECT MAX(placed_at) FROM JuiceCorner_OLTP.dbo.orders)                   AS hasta
), d AS (
    SELECT COUNT_BIG(*)                        AS lineas,
           COUNT_BIG(DISTINCT order_id)        AS pedidos,
           SUM(CAST(quantity AS BIGINT))       AS unidades,
           SUM(subtotal)                       AS subtotal,
           SUM(descuento_linea)                AS desc_linea,
           SUM(descuento_cupon_prorr)          AS cupones,
           SUM(costo_envio_prorr)              AS envio,
           SUM(impuesto_prorr)                 AS impuesto,
           SUM(monto_neto)                     AS total,
           COUNT_BIG(DISTINCT CASE WHEN tipo_pedido = 'delivery' THEN order_id END) AS ped_delivery
    FROM dbo.FACT_VENTAS
)
SELECT v.control, v.oltp, v.dw,
       CASE WHEN ABS(v.oltp - v.dw) <= v.tolerancia THEN 'OK' ELSE 'REVISAR' END AS estado
FROM o CROSS JOIN d
CROSS APPLY (VALUES
    ('Filas FACT = order_items',      CAST(o.lineas AS DECIMAL(20,4)),   CAST(d.lineas AS DECIMAL(20,4)),   0),
    ('Pedidos distintos = orders',    o.pedidos,  d.pedidos,  0),
    ('Unidades',                      o.unidades, d.unidades, 0),
    ('Subtotal (BDT)',                o.subtotal, d.subtotal, 1),
    ('Descuento de línea (BDT)',      o.desc_linea, d.desc_linea, 1),
    ('Cupones prorrateados (BDT)',    o.cupones,  d.cupones,  1),
    ('Envío prorrateado (BDT)',       o.envio,    d.envio,    1),
    ('Impuesto prorrateado (BDT)',    o.impuesto, d.impuesto, 1),
    ('monto_neto = total_amount',     o.total,    d.total,    1),
    ('Pedidos delivery',              o.ped_delivery, d.ped_delivery, 0)
) v(control, oltp, dw, tolerancia);

/* Rango de fechas cargado (¿cambió el horizonte de 162 días?) */
SELECT MIN(placed_at) AS primera_orden, MAX(placed_at) AS ultima_orden,
       DATEDIFF(DAY, MIN(placed_at), MAX(placed_at)) + 1 AS dias
FROM JuiceCorner_OLTP.dbo.orders;

/* ---------------------------------------------------------------------------
   2. INTEGRIDAD DEL HECHO
   --------------------------------------------------------------------------- */
SELECT 'order_item_id duplicados' AS control, COUNT(*) AS casos
FROM (SELECT order_item_id FROM dbo.FACT_VENTAS GROUP BY order_item_id HAVING COUNT(*) > 1) x
UNION ALL
SELECT 'Líneas OLTP que no llegaron al DW', COUNT_BIG(*)
FROM JuiceCorner_OLTP.dbo.order_items oi
WHERE NOT EXISTS (SELECT 1 FROM dbo.FACT_VENTAS f WHERE f.order_item_id = oi.id)
UNION ALL
SELECT 'Líneas DW sin origen en OLTP', COUNT_BIG(*)
FROM dbo.FACT_VENTAS f
WHERE NOT EXISTS (SELECT 1 FROM JuiceCorner_OLTP.dbo.order_items oi WHERE oi.id = f.order_item_id)
UNION ALL
SELECT 'Líneas con subtotal distinto al OLTP', COUNT_BIG(*)
FROM dbo.FACT_VENTAS f JOIN JuiceCorner_OLTP.dbo.order_items oi ON oi.id = f.order_item_id
WHERE f.subtotal <> oi.subtotal OR f.quantity <> oi.quantity OR f.descuento_linea <> oi.discount
UNION ALL
SELECT 'Pedidos descuadrados (monto_neto vs total_amount > 0,01)', COUNT_BIG(*)
FROM (SELECT f.order_id, SUM(f.monto_neto) AS neto FROM dbo.FACT_VENTAS f GROUP BY f.order_id) x
JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = x.order_id
WHERE ABS(x.neto - o.total_amount) > 0.01
UNION ALL
SELECT 'Filas en audit.AUDITORIA_CUADRE_PEDIDOS', COUNT_BIG(*) FROM audit.AUDITORIA_CUADRE_PEDIDOS
UNION ALL
SELECT 'Delivery con zona -1', COUNT_BIG(DISTINCT order_id) FROM dbo.FACT_VENTAS WHERE tipo_pedido = 'delivery' AND zona_key = -1
UNION ALL
SELECT 'Dine-in con zona distinta de -1', COUNT_BIG(DISTINCT order_id) FROM dbo.FACT_VENTAS WHERE tipo_pedido <> 'delivery' AND zona_key <> -1
UNION ALL
SELECT 'Delivery sin repartidor (esperado 19)', COUNT_BIG(DISTINCT order_id) FROM dbo.FACT_VENTAS WHERE tipo_pedido = 'delivery' AND repartidor_key = -1
UNION ALL
SELECT 'Pedidos método "Sin pago" (esperado 50)', COUNT_BIG(DISTINCT order_id) FROM dbo.FACT_VENTAS WHERE metodo_pago_key = -1
UNION ALL
SELECT 'Líneas con calificación (esperado 748.743)', COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE calificacion IS NOT NULL
UNION ALL
SELECT 'Líneas con cupón en DW', COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE codigo_cupon IS NOT NULL
UNION ALL
SELECT 'Pedidos con cupón en OLTP', COUNT_BIG(*) FROM JuiceCorner_OLTP.dbo.orders WHERE coupon_id IS NOT NULL
UNION ALL
SELECT 'Pedidos con cupón en DW', COUNT_BIG(DISTINCT order_id) FROM dbo.FACT_VENTAS WHERE codigo_cupon IS NOT NULL
UNION ALL
SELECT 'Líneas con minutos_entrega negativos', COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE minutos_entrega < 0;

/* ---------------------------------------------------------------------------
   3. CLAVES FORÁNEAS HUÉRFANAS (deben ser 0 aunque falte la FK física)
   --------------------------------------------------------------------------- */
SELECT 'tiempo' AS dimension, COUNT_BIG(*) AS huerfanas FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_TIEMPO d WHERE d.tiempo_key = f.tiempo_key)
UNION ALL SELECT 'cliente',    COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_CLIENTE d       WHERE d.cliente_key = f.cliente_key)
UNION ALL SELECT 'producto',   COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_PRODUCTO d      WHERE d.producto_key = f.producto_key)
UNION ALL SELECT 'sucursal',   COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_SUCURSAL d      WHERE d.sucursal_key = f.sucursal_key)
UNION ALL SELECT 'zona',       COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_ZONA_ENTREGA d  WHERE d.zona_key = f.zona_key)
UNION ALL SELECT 'repartidor', COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_REPARTIDOR d    WHERE d.repartidor_key = f.repartidor_key)
UNION ALL SELECT 'metodo_pago',COUNT_BIG(*) FROM dbo.FACT_VENTAS f WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_METODO_PAGO d   WHERE d.metodo_pago_key = f.metodo_pago_key);

/* Claves foráneas físicas declaradas y si están confiables (is_not_trusted = 1 => cargadas con NOCHECK) */
SELECT fk.name, OBJECT_NAME(fk.parent_object_id) AS tabla, fk.is_disabled, fk.is_not_trusted
FROM sys.foreign_keys fk ORDER BY tabla, fk.name;

/* ---------------------------------------------------------------------------
   4. DIMENSIONES: filas, comodines y claves naturales
   --------------------------------------------------------------------------- */
SELECT 'DIM_CLIENTE' AS dim, COUNT(*) AS filas, SUM(CASE WHEN cliente_key = -1 THEN 1 ELSE 0 END) AS comodin,
       (SELECT COUNT(*) FROM JuiceCorner_OLTP.dbo.customers) + 1 AS esperado FROM dbo.DIM_CLIENTE
UNION ALL SELECT 'DIM_PRODUCTO', COUNT(*), 0, (SELECT COUNT(*) FROM JuiceCorner_OLTP.dbo.products) FROM dbo.DIM_PRODUCTO
UNION ALL SELECT 'DIM_SUCURSAL', COUNT(*), 0, (SELECT COUNT(*) FROM JuiceCorner_OLTP.dbo.branches) FROM dbo.DIM_SUCURSAL
UNION ALL SELECT 'DIM_ZONA_ENTREGA', COUNT(*), SUM(CASE WHEN zona_key = -1 THEN 1 ELSE 0 END),
       (SELECT COUNT(*) FROM JuiceCorner_OLTP.dbo.delivery_zones) + 1 FROM dbo.DIM_ZONA_ENTREGA
UNION ALL SELECT 'DIM_REPARTIDOR', COUNT(*), SUM(CASE WHEN repartidor_key = -1 THEN 1 ELSE 0 END),
       (SELECT COUNT(*) FROM JuiceCorner_OLTP.dbo.delivery_personnel) + 1 FROM dbo.DIM_REPARTIDOR
UNION ALL SELECT 'DIM_METODO_PAGO', COUNT(*), SUM(CASE WHEN metodo_pago_key = -1 THEN 1 ELSE 0 END), 7 FROM dbo.DIM_METODO_PAGO
UNION ALL SELECT 'DIM_TIEMPO', COUNT(*), 0,
       (SELECT COUNT(DISTINCT EOMONTH(placed_at)) FROM JuiceCorner_OLTP.dbo.orders) FROM dbo.DIM_TIEMPO;

/* Cada mes con ventas debe existir en DIM_TIEMPO y viceversa (si se cargan solo meses con pedidos) */
SELECT d.tiempo_key, d.nombre_mes, COUNT_BIG(f.venta_key) AS lineas
FROM dbo.DIM_TIEMPO d LEFT JOIN dbo.FACT_VENTAS f ON f.tiempo_key = d.tiempo_key
GROUP BY d.tiempo_key, d.nombre_mes ORDER BY d.tiempo_key;

/* El tiempo_key de cada línea coincide con el mes real del pedido */
SELECT COUNT_BIG(*) AS lineas_con_mes_equivocado
FROM dbo.FACT_VENTAS f JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = f.order_id
WHERE f.tiempo_key <> YEAR(o.placed_at) * 100 + MONTH(o.placed_at);

/* Producto: la clave sustituta apunta al producto correcto */
SELECT COUNT_BIG(*) AS lineas_con_producto_equivocado
FROM dbo.FACT_VENTAS f
JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key
JOIN JuiceCorner_OLTP.dbo.order_items oi ON oi.id = f.order_item_id
WHERE p.product_id_nk <> oi.product_id;

/* ---------------------------------------------------------------------------
   5. KPIs DE NEGOCIO DESDE EL DW (deben coincidir con base_oficial/)
      Esperado S0: subtotal 1.089.008.540 | desc. línea 52.376.310 |
      cupones 26.467.393,50 | costo de descuentos 7,24 % del subtotal
   --------------------------------------------------------------------------- */
SELECT SUM(subtotal)                    AS subtotal_neto,
       SUM(descuento_linea)             AS descuento_linea,
       SUM(descuento_cupon_prorr)       AS cupones,
       SUM(subtotal) - SUM(descuento_cupon_prorr) AS ventas_netas,
       CAST((SUM(descuento_linea) + SUM(descuento_cupon_prorr)) / SUM(subtotal) * 100 AS DECIMAL(6,2)) AS costo_descuentos_pct
FROM dbo.FACT_VENTAS;

/* Por producto (comparar con base_oficial/04_productos_oficiales_s0.csv) */
SELECT p.product_id_nk, p.name,
       SUM(f.quantity) AS unidades, SUM(f.subtotal) AS subtotal_neto, SUM(f.descuento_linea) AS descuento_linea
FROM dbo.FACT_VENTAS f JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key
GROUP BY p.product_id_nk, p.name ORDER BY p.product_id_nk;

/* Si ya agregaron costos al DW, descomentar y ajustar nombres de columna.
   Esperado: COGS 524.455.543,10 | margen post-cupón 538.085.603,40 (50,64 % s/ ventas netas)
SELECT SUM(f.quantity * p.cogs_unitario_bdt) AS cogs,
       SUM(f.subtotal) - SUM(f.descuento_cupon_prorr) - SUM(f.quantity * p.cogs_unitario_bdt) AS margen_post_cupon
FROM dbo.FACT_VENTAS f JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key;
*/
