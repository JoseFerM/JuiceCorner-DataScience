/* =============================================================================
   Validacion_Costos_DW.sql — Columnas nuevas de JuiceCorner_DW
   (costos, fecha diaria y banderas de cupón). Ejecutar con F5 y pegar resultados.
   ============================================================================= */
USE JuiceCorner_DW;
SET NOCOUNT ON;

-- A) Tipo y precisión de las columnas nuevas
SELECT OBJECT_NAME(c.object_id) AS tabla, c.name AS columna, TYPE_NAME(c.user_type_id) AS tipo,
       c.precision, c.scale, c.is_nullable
FROM sys.columns c
WHERE c.name IN ('precio_lista','cogs_unitario','margen_lista_pct','tramo_margen','fecha_pedido','hora_pedido',
                 'costo_unitario','costo_linea','margen_bruto_linea','cupon_fuera_vigencia','cupon_bajo_minimo')
ORDER BY tabla, columna;

-- B) Nulos donde no debería haber (todo debe dar 0)
SELECT
  (SELECT COUNT(*) FROM dbo.DIM_PRODUCTO WHERE cogs_unitario IS NULL OR precio_lista IS NULL OR tramo_margen IS NULL) AS prod_sin_costo,
  (SELECT COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE costo_unitario IS NULL OR costo_linea IS NULL OR margen_bruto_linea IS NULL) AS lineas_sin_costo,
  (SELECT COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE fecha_pedido IS NULL OR hora_pedido IS NULL) AS lineas_sin_fecha,
  (SELECT COUNT_BIG(*) FROM dbo.FACT_VENTAS WHERE codigo_cupon IS NOT NULL AND (cupon_fuera_vigencia IS NULL OR cupon_bajo_minimo IS NULL)) AS cupon_sin_bandera;

-- C) Costos por producto (comparar con base_oficial/03_costos_y_margenes_productos.csv)
SELECT product_id_nk, name, precio_lista, cogs_unitario, margen_lista_pct, tramo_margen
FROM dbo.DIM_PRODUCTO ORDER BY product_id_nk;

-- D) Totales — esperado: COGS 524.455.543,10 | pre-cupón 564.552.996,90 | post-cupón 538.085.603,40
SELECT SUM(costo_linea)                                             AS cogs_dw,
       SUM(margen_bruto_linea)                                      AS suma_margen_bruto_linea,
       SUM(subtotal) - SUM(costo_linea)                             AS margen_pre_cupon,
       SUM(subtotal) - SUM(descuento_cupon_prorr) - SUM(costo_linea) AS margen_post_cupon
FROM dbo.FACT_VENTAS;

-- E) Coherencia línea a línea (todo debe dar 0)
SELECT
  SUM(CASE WHEN ABS(f.costo_linea - f.quantity * f.costo_unitario) > 0.01 THEN 1 ELSE 0 END) AS costo_linea_mal,
  SUM(CASE WHEN f.costo_unitario <> p.cogs_unitario THEN 1 ELSE 0 END)                   AS costo_distinto_dim
FROM dbo.FACT_VENTAS f JOIN dbo.DIM_PRODUCTO p ON p.producto_key = f.producto_key;

-- F) Fecha y hora diarias (esperado: 0 | 2026-01-11 | 2026-06-21 | 162)
SELECT COUNT_BIG(*) AS fechas_mal
FROM dbo.FACT_VENTAS f JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = f.order_id
WHERE f.fecha_pedido <> CAST(o.placed_at AS DATE)
   OR f.hora_pedido  <> DATEPART(HOUR, o.placed_at)
   OR f.tiempo_key   <> YEAR(f.fecha_pedido) * 100 + MONTH(f.fecha_pedido);
SELECT MIN(fecha_pedido) AS desde, MAX(fecha_pedido) AS hasta, COUNT(DISTINCT fecha_pedido) AS dias
FROM dbo.FACT_VENTAS;

-- G) Banderas de cupón por código, en pedidos (no líneas)
SELECT codigo_cupon,
       COUNT(DISTINCT order_id) AS pedidos,
       COUNT(DISTINCT CASE WHEN cupon_fuera_vigencia = 'S' THEN order_id END) AS fuera_vigencia,
       COUNT(DISTINCT CASE WHEN cupon_bajo_minimo   = 'S' THEN order_id END) AS bajo_minimo
FROM dbo.FACT_VENTAS
WHERE codigo_cupon IS NOT NULL
GROUP BY codigo_cupon
ORDER BY codigo_cupon;

-- Valores que usan las banderas (para revisar el criterio si G no cuadra)
SELECT DISTINCT cupon_fuera_vigencia, cupon_bajo_minimo FROM dbo.FACT_VENTAS;
