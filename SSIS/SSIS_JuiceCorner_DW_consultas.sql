/* =============================================================================
   SSIS_JuiceCorner_DW_consultas.sql
   Consultas y sentencias para armar el paquete SSIS "Juice Corner.dtsx" en
   Visual Studio (SQL Server Data Tools), versión de destino: SQL Server 2014.

   CÓMO USAR ESTE ARCHIVO
   Cada bloque "TAREA n" corresponde a una tarea del Flujo de control.
   - [Execute SQL]  -> pegar el bloque en la propiedad SQLStatement de la tarea.
   - [Data Flow]    -> pegar la consulta en el OLE DB Source (modo "SQL command").
   Conexiones del paquete (OLE DB, proveedor SQL Server Native Client 11.0):
   - CM_OLTP -> base JuiceCorner_OLTP
   - CM_DW   -> base JuiceCorner_DW
   Ambas bases deben estar en la misma instancia (las consultas cruzan bases).

   ORDEN DEL FLUJO DE CONTROL (conectar con flechas verdes = Success)
     T0  FOTO PREVIA              [Execute SQL, CM_DW]   (opcional, primera vez)
     T1  LIMPIEZA                 [Execute SQL, CM_DW]
     T2  DIM_TIEMPO               [Execute SQL, CM_DW]
     T3  DIM_METODO_PAGO          [Execute SQL, CM_DW]
     T4  DIM_CLIENTE              [Data Flow: CM_OLTP -> Slowly Changing Dimension -> CM_DW]
     T5  DIM_SUCURSAL             [Data Flow, igual que T4]
     T6  DIM_ZONA_ENTREGA         [Data Flow, igual que T4]
     T7  DIM_REPARTIDOR           [Data Flow, igual que T4]
     T8  DIM_PRODUCTO             [Data Flow, igual que T4]
     T9  DIM_CUPON                [Execute SQL, CM_DW]
     T10 PARAM_FINANCIEROS        [Execute SQL, CM_DW]
     T11 FACT_VENTAS              [Data Flow: CM_OLTP -> OLE DB Destination CM_DW]
     T12 AUDITORIA DE CUADRE      [Execute SQL, CM_DW]
     T13 ESCENARIO E1             [Execute SQL, CM_DW]
     T14 CONTROL FINAL            [Execute SQL, CM_DW]  (falla el paquete si algo no cuadra)

   POR QUÉ LAS DIMENSIONES NO SE VACÍAN
   Las dimensiones se actualizan con el componente "Slowly Changing Dimension"
   (tipo 1: sobrescribe atributos) usando la clave natural *_nk. Así las claves
   sustitutas no cambian entre cargas: FACT_ESCENARIO (resultados de Python)
   sigue apuntando al producto correcto y los miembros comodín -1 se conservan.
   Solo FACT_VENTAS se vacía y se vuelve a cargar completa.
   ============================================================================= */


/* =============================================================================
   T0. FOTO PREVIA [Execute SQL, CM_DW] — opcional, solo la primera vez
   Guarda los totales actuales para comparar después de ejecutar el paquete.
   ============================================================================= */
IF OBJECT_ID('audit.FOTO_PREVIA_SSIS') IS NOT NULL DROP TABLE audit.FOTO_PREVIA_SSIS;
SELECT COUNT_BIG(*)                         AS lineas,
       SUM(subtotal)                        AS subtotal,
       SUM(descuento_cupon_prorr)           AS cupones,
       SUM(costo_envio_prorr)               AS envio,
       SUM(impuesto_prorr)                  AS impuesto,
       SUM(monto_neto)                      AS monto_neto,
       SUM(costo_linea)                     AS cogs,
       SUM(margen_bruto_linea)              AS margen,
       SUM(CASE WHEN en_promocion = 'S' THEN 1 ELSE 0 END)       AS lineas_en_promocion,
       SUM(CASE WHEN calificacion IS NOT NULL THEN 1 ELSE 0 END) AS lineas_con_calificacion,
       SUM(CASE WHEN cupon_fuera_vigencia = 'S' THEN 1 ELSE 0 END) AS lineas_fuera_vigencia,
       SUM(CASE WHEN cupon_bajo_minimo = 'S' THEN 1 ELSE 0 END)    AS lineas_bajo_minimo
INTO audit.FOTO_PREVIA_SSIS
FROM dbo.FACT_VENTAS;


/* =============================================================================
   T1. LIMPIEZA [Execute SQL, CM_DW]
   Vacía solo el hecho y la auditoría. No toca dimensiones ni FACT_ESCENARIO.
   ============================================================================= */
TRUNCATE TABLE dbo.FACT_VENTAS;
TRUNCATE TABLE audit.AUDITORIA_CUADRE_PEDIDOS;


/* =============================================================================
   T2. DIM_TIEMPO [Execute SQL, CM_DW]
   Calendario mensual continuo 2025-2026 (agrega solo los meses que falten).
   ============================================================================= */
;WITH RangoMeses AS (
    SELECT CAST('2025-01-01' AS DATE) AS FechaMes
    UNION ALL
    SELECT DATEADD(MONTH, 1, FechaMes) FROM RangoMeses WHERE FechaMes < '2026-12-01'
)
INSERT INTO dbo.DIM_TIEMPO (tiempo_key, mes, nombre_mes, semestre, [año])
SELECT YEAR(FechaMes) * 100 + MONTH(FechaMes),
       CAST(MONTH(FechaMes) AS TINYINT),
       CASE MONTH(FechaMes) WHEN 1 THEN 'Enero' WHEN 2 THEN 'Febrero' WHEN 3 THEN 'Marzo'
            WHEN 4 THEN 'Abril' WHEN 5 THEN 'Mayo' WHEN 6 THEN 'Junio' WHEN 7 THEN 'Julio'
            WHEN 8 THEN 'Agosto' WHEN 9 THEN 'Septiembre' WHEN 10 THEN 'Octubre'
            WHEN 11 THEN 'Noviembre' ELSE 'Diciembre' END,
       CASE WHEN MONTH(FechaMes) <= 6 THEN 1 ELSE 2 END,
       CAST(YEAR(FechaMes) AS SMALLINT)
FROM RangoMeses r
WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_TIEMPO t WHERE t.tiempo_key = YEAR(r.FechaMes) * 100 + MONTH(r.FechaMes));


/* =============================================================================
   T3. DIM_METODO_PAGO [Execute SQL, CM_DW]
   Agrega al catálogo cualquier método de pago del OLTP que todavía no exista.
   ============================================================================= */
INSERT INTO dbo.DIM_METODO_PAGO (codigo_metodo, nombre_metodo)
SELECT DISTINCT p.method, p.method
FROM JuiceCorner_OLTP.dbo.payments p
WHERE NOT EXISTS (SELECT 1 FROM dbo.DIM_METODO_PAGO m WHERE m.codigo_metodo = p.method);


/* =============================================================================
   T4. DIM_CLIENTE [Data Flow]
   OLE DB Source (CM_OLTP, SQL command):
   Slowly Changing Dimension -> tabla dbo.DIM_CLIENTE, business key customer_id_nk,
   resto de columnas = "Changing attribute".
   ============================================================================= */
SELECT c.id                                              AS customer_id_nk,
       c.name                                            AS name,
       c.phone                                           AS phone,
       c.email                                           AS email,
       CAST(CASE WHEN c.phone_verified = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS phone_verified,
       CAST(CASE WHEN c.email_verified = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS email_verified,
       CAST(CASE WHEN c.referred_by IS NOT NULL THEN 'S' ELSE 'N' END AS CHAR(1)) AS es_referido,
       c.created_at                                      AS fecha_registro
FROM dbo.customers c;


/* =============================================================================
   T5. DIM_SUCURSAL [Data Flow] — business key branch_id_nk
   ============================================================================= */
SELECT b.id AS branch_id_nk, b.name, b.address, b.phone, b.latitude, b.longitude,
       CAST(CASE WHEN b.is_active = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS is_active
FROM dbo.branches b;


/* =============================================================================
   T6. DIM_ZONA_ENTREGA [Data Flow] — business key zone_id_nk
   ============================================================================= */
SELECT z.id AS zone_id_nk, z.name, z.delivery_fee AS tarifa_base, z.min_order_amount,
       z.estimated_minutes,
       CAST(CASE WHEN z.is_active = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS is_active
FROM dbo.delivery_zones z;


/* =============================================================================
   T7. DIM_REPARTIDOR [Data Flow] — business key delivery_person_id_nk
   (no se cargan license_number, availability ni ubicación: datos excluidos)
   ============================================================================= */
SELECT d.id AS delivery_person_id_nk, d.name, d.phone, d.vehicle_type, d.vehicle_number
FROM dbo.delivery_personnel d;


/* =============================================================================
   T8. DIM_PRODUCTO [Data Flow] — business key product_id_nk
   Une el catálogo con los costos auditados de la Etapa 1 (esquema auditado).
   ============================================================================= */
SELECT p.id                                   AS product_id_nk,
       p.name                                 AS name,
       p.description                          AS description,
       CAST(CASE WHEN p.is_seasonal  = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS is_seasonal,
       CAST(CASE WHEN p.is_available = 1 THEN 'S' ELSE 'N' END AS CHAR(1)) AS is_available,
       c.name                                 AS category_name,
       c.description                          AS category_description,
       CAST(p.price AS DECIMAL(12,2))                                  AS precio_lista,
       CAST(ISNULL(p.discounted_price, p.price) AS DECIMAL(12,2))      AS precio_efectivo,
       TRY_CAST(a.cogs_unitario_bdt     AS DECIMAL(12,2))              AS cogs_unitario,
       TRY_CAST(a.costo_ingred_bdt      AS DECIMAL(12,2))              AS costo_ingred,
       TRY_CAST(a.costo_merma_12pct_bdt AS DECIMAL(12,2))              AS costo_merma,
       TRY_CAST(a.costo_empaque_bdt     AS DECIMAL(12,2))              AS costo_empaque,
       TRY_CAST(a.margen_lista_pct      AS DECIMAL(6,2))               AS margen_lista_pct,
       CAST(a.tramo_margen      AS VARCHAR(40))                        AS tramo_margen,
       CAST(a.categoria         AS VARCHAR(100))                       AS categoria,
       CAST(a.regla_politica_s1 AS VARCHAR(30))                        AS regla_politica_s1,
       TRY_CAST(a.d_min_sugerido AS DECIMAL(6,4))                      AS d_min,
       TRY_CAST(a.d_max_sugerido AS DECIMAL(6,4))                      AS d_max
FROM dbo.products p
JOIN dbo.categories c ON c.id = p.category_id
LEFT JOIN auditado.parametros_optimizacion_lp a ON TRY_CAST(a.product_id AS INT) = p.id;


/* =============================================================================
   T9. DIM_CUPON [Execute SQL, CM_DW]
   Copia completa de las reglas de cada cupón (valor, mínimo, vigencia, límites).
   Se recrea en cada carga porque copia todas las columnas de coupons (incluida
   su columna id IDENTITY, que el componente SCD no puede insertar). Ninguna
   tabla tiene FK hacia DIM_CUPON: el hecho se relaciona por codigo_cupon = code.
   ============================================================================= */
IF OBJECT_ID('dbo.DIM_CUPON') IS NOT NULL DROP TABLE dbo.DIM_CUPON;
SELECT c.* INTO dbo.DIM_CUPON FROM JuiceCorner_OLTP.dbo.coupons c;
ALTER TABLE dbo.DIM_CUPON ALTER COLUMN code VARCHAR(50) NOT NULL;
ALTER TABLE dbo.DIM_CUPON ADD CONSTRAINT PK_DIM_CUPON PRIMARY KEY (code);
IF OBJECT_ID('dbo.v_cupones_cumplimiento', 'V') IS NOT NULL EXEC sp_refreshview 'dbo.v_cupones_cumplimiento';


/* =============================================================================
   T10. PARAM_FINANCIEROS [Execute SQL, CM_DW]
   Supuestos de la Etapa 1 (Excel JUICE_FIN_NOV2026 / base_financiera_auditada.json).
   ============================================================================= */
DELETE FROM dbo.PARAM_FINANCIEROS;
INSERT INTO dbo.PARAM_FINANCIEROS (parametro, valor, unidad, tipo_costo, fuente) VALUES
 ('opex_sueldos_pct',            16.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_publicidad_pct',          2.00, '% ventas netas',    'VARIABLE', 'Excel Supuestos, Opción A'),
 ('opex_depreciacion_pct',        2.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_alquiler_servicios_pct',  6.00, '% ventas netas S0', 'FIJO',     'Excel Supuestos, Opción A'),
 ('opex_fijo_s0_bdt',     255009875.16, 'BDT período',       'FIJO',     '16 + 2 + 6 % de ventas netas S0'),
 ('ventas_netas_s0_bdt', 1062541146.50, 'BDT período',       NULL,       'base_financiera_auditada.json'),
 ('cupones_s0_bdt',        26467393.50, 'BDT período',       NULL,       'Suma de orders.coupon_discount'),
 ('merma_fresca_pct',            12.00, '% costo fruta y verdura fresca', NULL, 'Auditoría Etapa 1'),
 ('empaque_bebida_bdt',           7.00, 'BDT por unidad',    NULL,       'Catálogo insumo 44'),
 ('empaque_comida_bdt',          12.00, 'BDT por unidad',    NULL,       'Catálogo insumo 45'),
 ('dias_periodo_s0',            162.00, 'fechas (161 x 24 h)', NULL,     '11/01 08:00 a 21/06 07:59'),
 ('meta_descuentos_max_pct',      5.00, '% subtotal neto',   NULL,       'Metas S1'),
 ('meta_margen_post_min_pct_vn', 51.75, '% ventas netas',    NULL,       'Metas S1 (Capítulo I)');


/* =============================================================================
   T11. FACT_VENTAS [Data Flow]
   OLE DB Source (CM_OLTP, SQL command) -> OLE DB Destination (CM_DW,
   dbo.FACT_VENTAS, "Table or view - fast load", Table lock, Check constraints).
   En Mappings: venta_key queda <ignore> (es IDENTITY); el resto por nombre.

   Reglas que aplica:
   - Claves sustitutas buscadas en las dimensiones del DW; -1 cuando no hay dato.
   - Cupón, envío, impuesto y descuento de pedido repartidos por peso de línea,
     redondeados a 2 decimales; la última línea de cada pedido recibe el resto,
     para que cada pedido y el total cuadren al centavo.
   - monto_neto = subtotal - cupón + envío + impuesto.
   - Costo y margen post-cupón con el COGS auditado de DIM_PRODUCTO.
   - Banderas de cupón: fuera de vigencia (fecha fuera de start_date..end_date)
     y bajo mínimo (venta a lista del pedido < min_order_amount). 'N' si no hay cupón.
   ============================================================================= */
WITH pago AS (
    SELECT order_id, method,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY amount DESC, id) AS rn
    FROM dbo.payments
    WHERE status = 'paid'
), entrega AS (
    SELECT order_id, delivery_person_id, delivered_at,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY id DESC) AS rn
    FROM dbo.deliveries
), resena AS (
    SELECT order_id, product_id, rating,
           ROW_NUMBER() OVER (PARTITION BY order_id, product_id ORDER BY created_at DESC, id DESC) AS rn
    FROM dbo.reviews
    WHERE is_approved = 1
), lin AS (
    SELECT oi.id AS order_item_id, oi.order_id, oi.product_id, oi.quantity, oi.unit_price,
           oi.discount AS descuento_linea, oi.subtotal,
           o.order_number, o.customer_id, o.branch_id, o.address_id, o.table_id, o.coupon_id,
           o.order_type, o.status, o.placed_at,
           o.discount_amount, o.coupon_discount, o.delivery_fee, o.tax,
           CAST(o.placed_at AS DATE) AS fecha,
           CAST(oi.subtotal AS DECIMAL(18,6)) / NULLIF(SUM(oi.subtotal) OVER (PARTITION BY oi.order_id), 0) AS peso,
           ROW_NUMBER() OVER (PARTITION BY oi.order_id ORDER BY oi.id DESC) AS rn_ult,
           SUM(oi.quantity * oi.unit_price) OVER (PARTITION BY oi.order_id) AS venta_lista_pedido
    FROM dbo.order_items oi
    JOIN dbo.orders o ON o.id = oi.order_id
), partes AS (
    SELECT lin.*,
           CAST(ROUND(discount_amount * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS dped_r,
           CAST(ROUND(coupon_discount * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS cup_r,
           CAST(ROUND(delivery_fee    * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS env_r,
           CAST(ROUND(tax             * ISNULL(peso, 0), 2) AS DECIMAL(12,2)) AS imp_r
    FROM lin
), prorr AS (
    SELECT partes.*,
           CASE WHEN rn_ult = 1 THEN discount_amount - (SUM(dped_r) OVER (PARTITION BY order_id) - dped_r) ELSE dped_r END AS dped,
           CASE WHEN rn_ult = 1 THEN coupon_discount - (SUM(cup_r)  OVER (PARTITION BY order_id) - cup_r)  ELSE cup_r  END AS cup,
           CASE WHEN rn_ult = 1 THEN delivery_fee    - (SUM(env_r)  OVER (PARTITION BY order_id) - env_r)  ELSE env_r  END AS env,
           CASE WHEN rn_ult = 1 THEN tax             - (SUM(imp_r)  OVER (PARTITION BY order_id) - imp_r)  ELSE imp_r  END AS imp
    FROM partes
)
SELECT
    x.order_item_id,
    x.order_id,
    x.order_number,
    YEAR(x.placed_at) * 100 + MONTH(x.placed_at)                          AS tiempo_key,
    ISNULL(dc.cliente_key, -1)                                            AS cliente_key,
    dp.producto_key                                                       AS producto_key,
    ds.sucursal_key                                                       AS sucursal_key,
    CASE WHEN x.order_type = 'delivery' THEN ISNULL(dz.zona_key, -1) ELSE -1 END AS zona_key,
    CASE WHEN x.order_type = 'delivery' THEN ISNULL(dr.repartidor_key, -1) ELSE -1 END AS repartidor_key,
    ISNULL(dm.metodo_pago_key, -1)                                        AS metodo_pago_key,
    x.order_type                                                          AS tipo_pedido,
    x.status                                                              AS estado_pedido,
    cu.code                                                               AS codigo_cupon,
    dt.table_number                                                       AS numero_mesa,
    CAST(CASE WHEN EXISTS (SELECT 1
                           FROM dbo.product_promotions pp
                           JOIN dbo.promotions pr ON pr.id = pp.promotion_id
                           WHERE pp.product_id = x.product_id
                             AND x.fecha BETWEEN pr.start_date AND pr.end_date)
              THEN 'S' ELSE 'N' END AS CHAR(1))                           AS en_promocion,
    x.quantity,
    x.unit_price,
    x.descuento_linea,
    x.subtotal,
    CAST(x.dped AS DECIMAL(12,4))                                         AS descuento_pedido_prorr,
    CAST(x.cup  AS DECIMAL(12,4))                                         AS descuento_cupon_prorr,
    CAST(x.env  AS DECIMAL(12,4))                                         AS costo_envio_prorr,
    CAST(x.imp  AS DECIMAL(12,4))                                         AS impuesto_prorr,
    CAST(x.subtotal - x.cup + x.env + x.imp AS DECIMAL(12,4))             AS monto_neto,
    CAST(r.rating AS TINYINT)                                             AS calificacion,
    CASE WHEN x.order_type = 'delivery' AND e.delivered_at IS NOT NULL
         THEN DATEDIFF(MINUTE, x.placed_at, e.delivered_at) END           AS minutos_entrega,
    CAST(1 AS TINYINT)                                                    AS line_count,
    x.fecha                                                               AS fecha_pedido,
    CAST(DATEPART(HOUR, x.placed_at) AS TINYINT)                          AS hora_pedido,
    dp.cogs_unitario                                                      AS costo_unitario,
    CAST(x.quantity * dp.cogs_unitario AS DECIMAL(14,4))                  AS costo_linea,
    CAST(x.subtotal - x.cup - x.quantity * dp.cogs_unitario AS DECIMAL(14,4)) AS margen_bruto_linea,
    CAST(CASE WHEN cu.id IS NULL THEN 'N'
              WHEN x.fecha < CAST(cu.start_date AS DATE) OR x.fecha > CAST(cu.end_date AS DATE) THEN 'S'
              ELSE 'N' END AS CHAR(1))                                    AS cupon_fuera_vigencia,
    CAST(CASE WHEN cu.id IS NULL THEN 'N'
              WHEN x.venta_lista_pedido < cu.min_order_amount THEN 'S'
              ELSE 'N' END AS CHAR(1))                                    AS cupon_bajo_minimo
FROM prorr x
JOIN JuiceCorner_DW.dbo.DIM_PRODUCTO     dp ON dp.product_id_nk = x.product_id
JOIN JuiceCorner_DW.dbo.DIM_SUCURSAL     ds ON ds.branch_id_nk  = x.branch_id
LEFT JOIN JuiceCorner_DW.dbo.DIM_CLIENTE dc ON dc.customer_id_nk = x.customer_id
LEFT JOIN dbo.customer_addresses ca          ON ca.id = x.address_id
LEFT JOIN JuiceCorner_DW.dbo.DIM_ZONA_ENTREGA dz ON dz.zone_id_nk = ca.zone_id
LEFT JOIN entrega e                          ON e.order_id = x.order_id AND e.rn = 1
LEFT JOIN JuiceCorner_DW.dbo.DIM_REPARTIDOR dr ON dr.delivery_person_id_nk = e.delivery_person_id
LEFT JOIN pago pg                            ON pg.order_id = x.order_id AND pg.rn = 1
LEFT JOIN JuiceCorner_DW.dbo.DIM_METODO_PAGO dm ON dm.codigo_metodo = pg.method
LEFT JOIN resena r                           ON r.order_id = x.order_id AND r.product_id = x.product_id AND r.rn = 1
LEFT JOIN dbo.coupons cu                     ON cu.id = x.coupon_id
LEFT JOIN dbo.dining_tables dt               ON dt.id = x.table_id;


/* =============================================================================
   T12. AUDITORÍA DE CUADRE [Execute SQL, CM_DW]
   Registra cada pedido cuyo monto_neto no coincide con orders.total_amount.
   ============================================================================= */
INSERT INTO audit.AUDITORIA_CUADRE_PEDIDOS (order_id, order_number, total_amount_tps, suma_monto_neto_dw, diferencia)
SELECT o.id, o.order_number, o.total_amount, f.neto, o.total_amount - f.neto
FROM (SELECT order_id, SUM(monto_neto) AS neto FROM dbo.FACT_VENTAS GROUP BY order_id) f
JOIN JuiceCorner_OLTP.dbo.orders o ON o.id = f.order_id
WHERE o.total_amount <> f.neto;


/* =============================================================================
   T13. ESCENARIO E1 [Execute SQL, CM_DW]
   Recalcula la línea base en FACT_ESCENARIO (E2/E3 los escribe Python).
   ============================================================================= */
DELETE FROM dbo.FACT_ESCENARIO WHERE escenario = 'E1';
INSERT INTO dbo.FACT_ESCENARIO (escenario, producto_key, descripcion, unidades, ventas_lista_bdt,
       descuento_linea_pct, descuento_linea_bdt, cupones_bdt, cogs_bdt, margen_post_cupon_bdt, fuente)
SELECT 'E1', f.producto_key, 'Línea base S0 (política actual)',
       SUM(f.quantity), SUM(f.quantity * f.unit_price),
       SUM(f.descuento_linea) * 100.0 / NULLIF(SUM(f.quantity * f.unit_price), 0),
       SUM(f.descuento_linea), SUM(f.descuento_cupon_prorr), SUM(f.costo_linea),
       SUM(f.margen_bruto_linea), 'JuiceCorner_DW.FACT_VENTAS (SSIS)'
FROM dbo.FACT_VENTAS f
GROUP BY f.producto_key;


/* =============================================================================
   T14. CONTROL FINAL [Execute SQL, CM_DW]
   Si algo no cuadra, lanza un error y el paquete termina en rojo.
   ============================================================================= */
DECLARE @lineas BIGINT, @lineas_oltp BIGINT, @cup DECIMAL(18,2), @cup_oltp DECIMAL(18,2),
        @cogs DECIMAL(18,2), @descuadres INT, @prod_sin_costo INT;
SELECT @lineas = COUNT_BIG(*), @cup = SUM(descuento_cupon_prorr), @cogs = SUM(costo_linea) FROM dbo.FACT_VENTAS;
SELECT @lineas_oltp = COUNT_BIG(*) FROM JuiceCorner_OLTP.dbo.order_items;
SELECT @cup_oltp = SUM(coupon_discount) FROM JuiceCorner_OLTP.dbo.orders;
SELECT @descuadres = COUNT(*) FROM audit.AUDITORIA_CUADRE_PEDIDOS;
SELECT @prod_sin_costo = COUNT(*) FROM dbo.DIM_PRODUCTO WHERE cogs_unitario IS NULL;

IF @lineas <> @lineas_oltp OR @cup <> @cup_oltp OR @descuadres > 0 OR @prod_sin_costo > 0
    RAISERROR('CONTROL FINAL FALLÓ: lineas=%I64d/%I64d descuadres=%d productos_sin_costo=%d', 16, 1,
              @lineas, @lineas_oltp, @descuadres, @prod_sin_costo);
ELSE
    PRINT 'CONTROL FINAL OK';


/* =============================================================================
   DESPUÉS DE LA PRIMERA EJECUCIÓN (en SSMS, no en el paquete)
   Comparar contra la foto previa y correr Controles_DW.sql y Validacion_Costos_DW.sql.
   Diferencias esperadas: ninguna, salvo las banderas de cupón en pedidos sin cupón
   (antes NULL, ahora 'N'), que no cambian los conteos de 'S'.
   ============================================================================= */
-- SELECT * FROM audit.FOTO_PREVIA_SSIS;
-- SELECT COUNT_BIG(*) AS lineas, SUM(subtotal) AS subtotal, SUM(descuento_cupon_prorr) AS cupones,
--        SUM(costo_envio_prorr) AS envio, SUM(impuesto_prorr) AS impuesto, SUM(monto_neto) AS monto_neto,
--        SUM(costo_linea) AS cogs, SUM(margen_bruto_linea) AS margen,
--        SUM(CASE WHEN en_promocion = 'S' THEN 1 ELSE 0 END) AS lineas_en_promocion,
--        SUM(CASE WHEN calificacion IS NOT NULL THEN 1 ELSE 0 END) AS lineas_con_calificacion,
--        SUM(CASE WHEN cupon_fuera_vigencia = 'S' THEN 1 ELSE 0 END) AS lineas_fuera_vigencia,
--        SUM(CASE WHEN cupon_bajo_minimo = 'S' THEN 1 ELSE 0 END) AS lineas_bajo_minimo
-- FROM dbo.FACT_VENTAS;
