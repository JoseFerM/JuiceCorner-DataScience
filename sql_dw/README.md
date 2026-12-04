# Scripts del Data Warehouse (v3.0)

Orden de uso sobre una base `JuiceCorner_DW` creada con `JuiceCorner_DW.sql`:

| Orden | Archivo | Qué hace |
| :---: | :--- | :--- |
| 1 | `Completar_DW_Fases_3_a_6.sql` | Agrega costos a `DIM_PRODUCTO`, crea `DIM_CUPON`, `PARAM_FINANCIEROS` y `FACT_ESCENARIO`, y ajusta el redondeo del prorrateo |
| 2 | `Vistas_DW_Fases_3_a_6.sql` | Crea las 7 vistas de lectura por fase (compatible con SQL Server 2014) |
| 3 | Paquete SSIS (`SSIS/`) | Carga y recarga el DW con todas las reglas |
| 4 | `Controles_DW.sql` | Cuadre OLTP vs. DW, integridad y claves huérfanas |
| 5 | `Validacion_Costos_DW.sql` | Costos, fecha diaria y banderas de cupón |

Valores esperados: 2.498.660 líneas, cupones 26.467.393,50 BDT, COGS 524.455.543,10 BDT, margen después de cupón 538.085.603,40 BDT (50,64 % de las ventas netas) y 0 pedidos descuadrados.
