# Paquete SSIS — carga de JuiceCorner_DW

Esta carpeta contiene el proceso ETL de la Fase 2.

| Archivo | Contenido |
| :--- | :--- |
| `DW_JUICE_CORNER/` | Proyecto de Visual Studio (Integration Services) con el paquete `DW_JUICE_CORNER.dtsx` |
| `SSIS_JuiceCorner_DW_consultas.sql` | Consulta o sentencia SQL de cada tarea (T0 a T14) |

## Ejecución

1. Restaurar `JuiceCorner_OLTP` y `JuiceCorner_DW` en la misma instancia de SQL Server (2014 o superior).
2. Abrir `DW_JUICE_CORNER.sln` en Visual Studio con la extensión *SQL Server Integration Services Projects*.
3. Ajustar el servidor de las conexiones `CM_OLTP` y `CM_DW`.
4. Ejecutar el paquete (F5). Todas las tareas deben terminar en verde; la tarea T14 detiene la carga si algo no cuadra.
5. Validar con `sql_dw/Controles_DW.sql` y `sql_dw/Validacion_Costos_DW.sql`.

El paquete tiene destino SSIS 2017 (versión mínima disponible en la herramienta) y se ejecuta desde Visual Studio contra SQL Server 2014.
