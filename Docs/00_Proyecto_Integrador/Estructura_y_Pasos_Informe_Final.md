# Estructura y pasos detallados para el informe final — Juice Corner BD

Guía para quien redacte el informe final (persona o IA). Tiene cuatro partes: reglas, estructura, pasos en orden y lista de verificación.

Documento de referencia de formato y estructura: informe de ejemplo `PROYECTO_Elite_Retail` (portada, tres índices, resumen, introducción, seis fases, conclusiones generales y referencias). Solo se imita la forma; el contenido es el de este proyecto.

Fuente de verdad del contenido: `Capitulo_I_Marco_Introductorio_Limpio.md`, `Informe_Consolidado_Fases_1_a_4.md`, `base_oficial/`, `JUICE_FIN_NOV2026.xlsx` y las vistas de `JuiceCorner_DW`.

---

## 0. Estado de partida (4 de diciembre de 2026)

| Parte | Estado | Qué falta |
|---|---|---|
| Cap. I (Fase 1) | Vigente | Objetivo nuevo, matriz SMART, H₀, glosario, y agregar variables empresariales y escenarios |
| Cap. II (Fase 2, DW v3.0 y SSIS) | Vigente | Renumerar figuras y tablas y aplicar el glosario |
| Cap. III 3.1–3.5 (estadística) | Vigente | Recompilar el `.Rmd` y reemplazar las Figuras 4 y 5 |
| Cap. III 3.6 (MCO) | **Desactualizado** (versión anterior sin efectos fijos) | Reescribir con `modelizacion_mco.py` v3.0 |
| Cap. IV (Fase 5, LP E3) | Vigente | Actualizar la cita de β₁ (línea ~743) y agregar la verificación de ventas netas |
| Excel financiero y `base_oficial/` | Alineados con el glosario y las metas (5 archivos modificados) | Ver advertencias de la sección 0.1 |
| Fase 4 (Marketing y Finanzas) | **Sin redactar** | Todo |
| Fase 6 (BI) | **Sin construir** | Tablero y texto |
| Resumen, Introducción, Conclusiones, Referencias de métodos, Anexos | **Sin redactar** | Todo |

### 0.1 Advertencias sobre los archivos ya alineados

1. **El Excel ya tiene valores guardados** (verificado el 4 de diciembre de 2026: ventas netas 1.062.541.146,50, margen sobre ventas netas 50,64 % y ganancia final 261.824.905,31 BDT). Se puede leer con `openpyxl` o `pandas`. Si se regenera con `actualizar_excel_finanzas.py`, hay que volver a abrirlo y guardarlo en Excel, porque el script lo guarda sin valores.
2. **Restos de términos viejos.** Quedan fuera de los 5 archivos modificados:
   - `base_oficial/05_estado_resultados_s0.csv`: columnas de nota y de nombre original con "COGS", "OPEX" y "EBIT".
   - `base_oficial/README.md`: "OPEX", "EBIT" y "COGS".
   - Los nombres técnicos de columnas y claves (`cogs_*`, `ebit_bdt`, `opex_26pct_bdt`, `descuento_linea_bdt`, `precio_lista_bdt`) se conservan para no romper los scripts. Es válido, pero **el texto del informe nunca los usa**.
   - En la hoja `Estado_Resultados` del Excel quedan "Ventas brutas a precio de lista" y "Subtotal neto (base S0)"; en `Supuestos`, "Ventas post-descuento de linea".
   - En el cuadro de metas del Excel, "Productos con margen de lista <45 %" muestra **3** en la columna Situación actual, y la meta es "0 en promoción". Son dos conteos distintos (3 productos en el tramo; 1 de ellos, Club Sandwich, con rebaja). En el informe cada tabla debe decir cuál usa.
3. **La hoja `products` del Excel perdió dos bloques** que tenía antes: la tabla de indicadores unitarios (costo variable unitario promedio, margen unitario) y el desglose 16 % + 2 % + 2 % + 6 % (este último sigue en la hoja `Supuestos`). No citar esos indicadores unitarios en el informe.

---

## 1. Reglas que no se rompen

1. **Objetivos, hipótesis y marco metodológico.** No se cambian por iniciativa propia. El único cambio autorizado es el del objetivo general (sección 1.2).
2. **Todo sale de los archivos del repositorio.** No inventar cifras, resultados ni datos de publicación en las referencias.
3. **Observado frente a simulado.**
   - La situación actual es observada.
   - Todo lo del período meta es simulado, a volumen, precios de carta y carta constantes.
   - Se escribe "se estima", "se proyecta" o "a volumen constante". Nunca "se logró" ni "se ahorró".
4. **Cada margen dice su denominador.** Margen total de 50,64 % sobre ventas netas; 49,41 % y 51,84 % sobre subtotal neto.
5. **Sin afirmaciones causales no probadas.** El dataset es sintético y no hay datos de respuesta de la demanda. Se dice "no se observa evidencia de…" y se propone el piloto con grupo de control.
6. **Formato:** punto para miles, coma para decimales y moneda BDT.
7. **Figuras y tablas (APA 7 y pedido del docente):**
   - Línea en negrita "Tabla N" o "Figura N", y título en cursiva debajo.
   - Debajo, "*Nota.* Fuente: Elaboración propia" o "Fuente: Apellido (año)".
   - Numeración consecutiva en **todo** el informe.
   - Cada una se cita y se explica en el texto. No debe quedar ninguna "Captura".
8. **Citas:** cada método lleva su autor, y cada cita lleva su entrada en las referencias (y al revés).

### 1.1 Glosario único (terminología del Excel)

Solo esta tabla muestra los términos antiguos, como equivalencia de reemplazo. En el resto del informe se usa **únicamente la columna "Término a usar"**.

| Término antiguo | Término a usar |
|---|---|
| S₀ | **Situación actual** (11/01/2026 08:00 a 21/06/2026 07:59; 162 fechas) |
| S₁ | **Período meta** (162 días; mismo volumen, precios de carta y carta) |
| COGS | **Costo de ingredientes** (incluye 12 % de merma en frescos y empaque) |
| Descuento de línea | **Rebajas en productos** |
| Cupón | **Cupones** |
| Costo de descuentos | **Costo total de descuentos** = rebajas en productos + cupones |
| Precio de lista | **Precio de carta** |
| Margen a lista | **Margen de lista**; con rebaja, **margen efectivo** |
| Margen bruto post-cupón | **Margen total** = ventas netas − costo de ingredientes |
| OPEX | **Gastos fijos y operativos** (26 % de ventas netas = 16 % sueldos y producción + 2 % publicidad + 2 % depreciación + 6 % alquiler y servicios) |
| EBIT | **Ganancia final del negocio** |
| Tramos | **<45 %**, **45-60 %** y **≥60 %** (margen de lista) |

**Excepciones que se mantienen:**
- Escenarios **E1, E2 y E3**.
- **Umbral de caída de volumen**, que no es lo mismo que el **punto de equilibrio** (gastos fijos y operativos ÷ margen de contribución).
- El objetivo general se transcribe con sus palabras; se aclara una vez que "lista" = precio de carta, y "margen bruto" = margen total.

### 1.2 Objetivo general (vigente)

> **Diseñar una política de descuentos alineada con la rentabilidad de cada uno de los 20 productos de Juice Corner BD, que reduzca el costo de los descuentos y eleve el margen bruto sin disminuir las ventas netas, manteniendo los precios de lista y la composición de la carta, durante un período de operación de 162 días.**

**Dónde van ahora las cifras.** El objetivo no lleva números. Las metas se miden en la matriz SMART y en los KPI:

| Meta | Situación actual | Período meta |
|---|---:|---:|
| Costo total de descuentos (% del subtotal neto) | 7,24 % | **≤ 5,00 %** |
| Margen total (% de ventas netas) | 50,64 % | **≥ 51,75 %** |
| Ventas netas (BDT) | 1.062.541.146,50 | **≥ 1.062.541.146,50** |
| Productos con margen de lista < 45 % en promoción | — | **0** |
| Ganancia final del negocio | 24,64 % de ventas netas | **Se reporta (no es meta)** |

**Documentos que deben quedar coherentes con este objetivo:**
- `Capitulo_I_Marco_Introductorio_Limpio.md`: título, objetivo, matriz SMART, hipótesis y OE6.
- `README.md` y `Docs/meth/Especificaciones_Informe.md` (sección 3 todavía trae el texto numérico anterior).
- Si el docente pidió el texto numérico anterior, confirmarle el cambio antes de entregar.

**Hipótesis (H₀).** Hoy se apoya en el umbral de equilibrio del margen. Con el nuevo objetivo debe reformularse con la condición de **no disminuir las ventas netas**. Se mantienen H₀,₁ (correlación descuento–margen) y H₀,₂ (homogeneidad de la demanda).

### 1.3 Convención de gastos fijos y operativos (resuelta)

**El problema.** El Excel y E3 calculan los gastos fijos y operativos como **26 % de las ventas netas**. El Cap. I los presentaba como 255.009.875,16 BDT fijos más 2 % de publicidad variable. En la situación actual ambos dan lo mismo (276.260.698,09 BDT), porque 255.009.875,16 = 24 % de las ventas netas actuales. En el período meta **divergen**, porque las ventas netas suben:

| Convención | Gastos en el período meta (E3) | Ganancia final | % de ventas netas |
|---|---:|---:|---:|
| **A. 26 % proporcional** (Excel, E3) | 288.629.525,46 | 297.028.490,89 | 26,76 % |
| **B. Fijo + 2 % variable** (Cap. I) | 277.212.146,35 | 308.445.870,00 | 27,79 % |
| Diferencia | 11.417.379,11 | 11.417.379,11 | |

**Qué no cambia.** El LP maximiza el margen total, y los gastos no entran en su función objetivo. Por eso la política E3, el costo total de descuentos (2,77 %), el margen total (52,76 %) y las ventas netas **no dependen de esta convención**. Solo cambia la ganancia final, que es un resultado reportado y no una meta.

**Solución adoptada (base conservadora y caso alternativo):**
1. **Cifra principal: convención A.** Es la del Excel, de `base_oficial/` y de E3, así que no hay que tocar ningún archivo. Es conservadora: no suma ganancia que dependa de un supuesto.
2. **Declarar el límite de A.** Supone que sueldos, alquiler y depreciación suben con las ventas netas. No es realista a volumen constante: en 162 días esos costos no cambian porque se otorguen menos rebajas.
3. **Mostrar B como caso alternativo** en la sensibilidad de 4.2, con esta frase: "Si los gastos distintos de publicidad se mantienen fijos en el período meta, la ganancia final estimada sería de 308,4 M BDT (27,79 % de las ventas netas), 11,4 M BDT más que en el caso base".
4. **Tabla de sensibilidad del período meta (E3):**

| Supuesto de gastos | Gastos (BDT) | Ganancia final (BDT) | % de ventas netas |
|---|---:|---:|---:|
| 20 % proporcional | 222.022.711,89 | 363.635.304,46 | 32,76 % |
| **26 % proporcional (base)** | **288.629.525,46** | **297.028.490,89** | **26,76 %** |
| 28 % proporcional | 310.831.796,65 | 274.826.219,70 | 24,76 % |
| Fijo (24 % de las ventas netas actuales) + 2 % variable | 277.212.146,35 | 308.445.870,00 | 27,79 % |

5. **Redacción.** Hablar de "ganancia final estimada entre 297,0 y 308,4 M BDT según el supuesto de gastos", sin presentar una sola cifra como definitiva.

**Si prefieren la convención B como base**, hay que cambiarla en `construir_base_oficial.py`, `actualizar_excel_finanzas.py`, `optimizacion_lp_e3.py`, `estado_resultados_e3.csv`, el Excel y los README, y la ganancia final de E3 pasa de 26,76 % a 27,79 %. No se recomienda: es más trabajo y no cambia ninguna meta.

---

## 2. Estructura del informe

### Preliminares
- **Portada:**
  - Título más grande que el resto.
  - Sin la etiqueta "Nombre del proyecto".
  - Integrantes debajo del título, alineados a la izquierda, con nombre y correo.
  - Carrera, grupo, docente, ciudad y fecha.
- **Índices:** contenido, figuras y tablas, con páginas.
- **Resumen (150–200 palabras) y palabras clave.** Debe incluir:
  - Qué se analizó: 1.000.000 de órdenes y 20 productos.
  - Qué se construyó: DW con SSIS, pruebas estadísticas, MCO y optimización LP.
  - Hallazgo central: costo total de descuentos de 7,24 % desalineado del margen (r = +0,0045).
  - Resultado de E3, sus condiciones y que es simulado.
  - Recomendación de un piloto con grupo de control.
- **Introducción (1–1,5 páginas).**
  - Contexto y problema.
  - Cómo se encadenan las fases.
  - Convención de nombres (el glosario reducido).
  - Nota de datos sintéticos (thesohanur, s. f.) y de moneda.

### Fase 1. Identificación del problema empresarial
1.1 **Identificación del problema u oportunidad:**
- Contextualización.
- Diagnóstico de la situación actual (4 distorsiones).
- Consecuencias de la inacción.
- Árbol del problema.
- Tabla de evidencia cuantitativa.
- Formulación y pregunta de investigación.

1.2 **Objetivos:** general (sección 1.2 de esta guía), OE1–OE6 con entregables y matriz SMART.

1.3 **Requerimientos de información:** disponible en el DW, y faltante con sus supuestos.

1.4 **KPI:** tabla con fórmula, situación actual, meta y fuente en el DW, con las definiciones de subtotal neto, ventas netas y costo de ingredientes.

1.5 **Variables empresariales (agregar):**
- Principales: ventas, rebajas en productos, cupones, costo de ingredientes, unidades, canal y sucursal.
- Calculadas: tasa de rebaja, margen de lista, margen efectivo y margen total.
- De decisión: rebaja por producto y reglas de cupones.

1.6 **Posibles escenarios (agregar):** E1, E2 y E3, con tabla comparativa de lo que cambia en cada uno.

1.7 **Marco metodológico:** enfoque cuantitativo, diseño no experimental transversal, alcance correlacional y explicativo, hipótesis, métodos, población (censo) y justificación. Citar a Bernal (2016), Hernández-Sampieri et al. (2014) y SMART.

### Fase 2. Construcción y organización de los datos
2.1 Fuentes de datos. 2.2 Integración y limpieza (ISO 8000, ISO/IEC 25012 y DMBOK). 2.3 ETL: PowerShell/SqlBulkCopy y SSIS (14 tareas). 2.4 Modelo en estrella (Kimball y Ross, 2013). 2.5 Construcción del DW y controles de validación del 03/12/2026. 2.6 Limitaciones.

### Fase 3. Análisis estadístico y modelización empresarial
3.1 **Análisis estadístico** (Pearson, Spearman, ANOVA, Kruskal-Wallis, chi-cuadrado, V de Cramér y tamaño del efecto, cada uno con su cita).

3.2 **Modelización MCO** (v3.0):
- Panel `v_panel_diario`: 19.200 observaciones = 160 días × 20 productos × 3 sucursales × 2 canales.
- Efectos fijos por producto. Con ellos **la elasticidad-precio no es identificable en la situación actual**, y eso debe decirse con claridad.
- Errores estándar agrupados por producto (CR1, 20 clústeres), con diagnósticos de Jarque-Bera y VIF. Breusch-Pagan y Durbin-Watson no se calculan en el script y se declaran como pendientes (opción A, decidida el 4 de diciembre de 2026).
- Cita a Gujarati y Porter (2010) para el modelo lineal.

3.3 **Análisis de escenarios:**
- E1 y E2 con la regla oficial 45 % / 60 % (587,65 M BDT, 52,84 % de margen).
- **Dos umbrales de caída de volumen:** el del margen (8,43 % en E2) y el de las ventas netas (ver 3.3 en pasos).
- Síntesis e indicadores de seguimiento.

### Fase 4. Dirección de Marketing y Dirección Financiera
Ver la sección 4 de esta guía.

### Fase 5. Optimización empresarial
5.1 Formulación y variables. 5.2 Datos de respaldo (`base_oficial/`). 5.3 Función objetivo y restricciones del LP de 21 variables (Hillier y Lieberman, 2021). 5.4 Solución (`linprog`, HiGHS) y política por producto. 5.5 Mejor alternativa. 5.6 Alcance de las restricciones. 5.7 **Verificación de metas e hipótesis (KPI 3):** descuentos, margen total, ventas netas, productos < 45 % en promoción, y correlación r.

### Fase 6. Integración y solución de Business Intelligence
6.1 Arquitectura OLTP → SSIS → DW → R y Python → Power BI. 6.2 Tablero de KPI (tabla y capturas). 6.3 Presentación de resultados. 6.4 Recomendaciones accionables. Enlace al repositorio: https://github.com/JoseFerM/JuiceCorner-DataScience

### Cierre
- **Conclusiones generales:** responder la pregunta, verificar cada OE1–OE6 con cifras, estado de las hipótesis, limitaciones y próximos pasos.
- **Referencias (APA 7).** Ya están: Bernal, Hernández-Sampieri et al., Kimball y Ross, thesohanur y la guía de la Univalle. Faltan, con datos verificados: Pearson, Spearman, ANOVA, Kruskal-Wallis, chi-cuadrado y V de Cramér, tamaño del efecto, Wooldridge, Hillier y Lieberman, y el texto de finanzas y de marketing de la carrera.
- **Anexos:** diccionario del DW, scripts, tablas completas (política E3 por producto, coeficientes MCO y diagnósticos) y checklist del docente.

---

## 3. Pasos a seguir, en orden

### Paso 0. Preparar la base
1. ~~Abrir el Excel y guardarlo para fijar los valores~~ (hecho; ver 0.1).
2. Confirmar con el equipo el objetivo general (1.2). La convención de gastos fijos y operativos ya está resuelta en 1.3.
3. Ejecutar `construir_base_oficial.py` para que `base_oficial/` y el JSON queden sincronizados con el Excel.
4. Comprobar que las cifras de la sección 5 de esta guía coinciden con `base_oficial/05_estado_resultados_s0.csv`.

### Paso 1. Fase 1 (Cap. I) — HECHO en `Capitulo_I_Marco_Introductorio_Limpio.md`, `README.md` y `Especificaciones_Informe.md`
Pendiente de este paso: copiar los mismos cambios al Capítulo I dentro de `Informe_Consolidado_Fases_1_a_4.md`, regenerar los `.html` y `.docx`, y renumerar las tablas (el Cap. I ahora llega hasta la Tabla 8).
1. Reemplazar el objetivo general por el de la sección 1.2.
2. Reescribir la fila "General" de la matriz SMART, OE6 y H₀ (sección 1.2).
3. Agregar la meta de ventas netas a la tabla de metas y a los KPI.
4. Agregar 1.5 (variables empresariales) y 1.6 (escenarios).
5. Aplicar el glosario en todo el capítulo.
6. Sincronizar `README.md` y `Docs/meth/Especificaciones_Informe.md`.

### Paso 2. Fase 2
1. Aplicar el glosario y renumerar figuras y tablas dentro de la numeración global.
2. Comprobar que cada figura y tabla tenga fuente y explicación.

### Paso 3. Recompilar la estadística (3.1)
1. Con SQL Server activo, compilar `Fase3_Analisis_Estadistico_JuiceCorner.Rmd` contra `JuiceCorner_DW`.
2. Reemplazar en el informe las Figuras 4 y 5 por las nuevas.
3. Verificar que las pruebas (Pearson r = +0,0045; ANOVA p = 0,819; Kruskal-Wallis p = 0,908) coinciden con el DW. Si cambian, **usar los nuevos** y documentar el motivo.

### Paso 4. Reescribir la modelización (3.2 y 3.3)
1. Ejecutar `modelizacion_mco.py` v3.0 y guardar las salidas en `resultados_modelizacion/`.
2. Reemplazar el texto de 3.6: nueva muestra (19.200 observaciones), efectos fijos y diagnósticos.
3. Explicar que la elasticidad-precio no es identificable en la situación actual. Los escenarios deben apoyarse en el **umbral de caída de volumen**, no en una elasticidad estimada.
4. Rehacer la tabla de escenarios con la regla 45 % / 60 % (E2: 587,65 M BDT, 52,84 %, umbral 8,43 %).
5. **Calcular, para E1, E2 y E3, el umbral de caída de volumen de las ventas netas** (volumen a partir del cual las ventas netas del período meta bajan de 1.062.541.146,50 BDT).
   - `modelizacion_mco.py` ya lo calcula y lo guarda en `resultados_modelizacion/umbrales_volumen_e1_e2_e3.csv` (requiere haber corrido antes `optimizacion_lp_e3.py`, que genera `estado_resultados_e3.csv`). Resultado: **E2 4,46 %** (ventas netas) frente a 8,43 % (margen); **E3 4,29 %** (ventas netas) frente a 8,12 % (margen). Manda el de ventas netas.
   - La condición que manda es la más estricta de los dos umbrales (ventas netas o margen).
6. Actualizar la cita de β₁ = −0,0792 en el Cap. IV (línea ~743).

### Paso 5. Redactar la Fase 4

Antes de empezar, resolver las cifras de la sección 6 de esta guía.

**4.1 Marketing:**
1. Alcance, datos y supuestos:
   - Fuente: vistas del DW y la hoja `products` del Excel.
   - Volumen, precios de carta y carta constantes.
   - No hay datos de respuesta de la demanda.
2. Indicadores de marketing:
   - Costo total de descuentos 7,24 % (78.843.703,50 BDT) = rebajas en productos 52.376.310 BDT (4,81 %) + cupones 26.467.393,50 BDT (2,43 %).
   - Órdenes con cupón 38,65 % (386.527) y cupón medio 68,48 BDT.
   - 9 de 20 productos con rebaja (6,67 % a 11,11 %).
3. Análisis de mercado: demanda plana (≈ 250.000 unidades por producto, CV 0,26 %). Las diferencias de rebaja entre productos no responden a rotación.
4. Segmentación por tramo de margen de lista:

| Tramo | Productos | Regla | Rebaja posible en E3 |
|---|---:|---|---|
| <45 % | 3 (ids 9, 11, 18) | Excluir de promoción | 0 % |
| 45-60 % | 10 (ids 4, 5, 6, 7, 8, 10, 12, 15, 17, 20) | Limitar | 0 a 5 % |
| ≥60 % | 7 (ids 1, 2, 3, 13, 14, 16, 19) | Promover | 4 a 12 % |

5. Oportunidades: el 71,4 % de las rebajas de la situación actual (37,41 M BDT) está en 6 productos de margen < 60 %. Blue Lagoon (margen de lista 68,72 %) tiene la tasa más alta, y Club Sandwich (40,63 %) también recibe rebaja.
6. Reglas de cupones:
   - Incumplimientos observados: EID50 fuera de vigencia en 94,4 % de sus usos, VIP100 bajo el mínimo en 18,7 %, y 5 cupones sobre su límite de usos.
   - Propuesta: validar vigencia, ticket mínimo y límite de usos en caja.
7. Comparación de escenarios E1, E2 y E3 desde marketing.
8. Piloto con grupo de control para medir la respuesta real del volumen.
9. Calidad de datos y limitaciones.

**4.2 Finanzas:**
1. Estado de resultados (tabla de la sección 5, situación actual y período meta de E3).
2. Fundamentación del costo de ingredientes (45 insumos, 20 recetas, 12 % de merma y empaque).
3. Impacto financiero a volumen constante y comparación de E1, E2 y E3.
4. Gastos fijos y operativos: base del 26 % proporcional, con la tabla de sensibilidad y el caso alternativo de la sección 1.3 (ganancia final entre 297,0 y 308,4 M BDT).
5. Punto de equilibrio: 545.523.531,99 BDT (2.564.697 unidades).
6. Umbrales de volumen: margen y ventas netas. Concluir con el más estricto.
7. Tamaño de muestra y potencia del piloto, y conclusión.

### Paso 6. Actualizar la Fase 5
1. Aplicar el glosario.
2. Reemplazar la cita de β₁ y la sensibilidad por los resultados del Paso 4.
3. En 5.7 agregar la verificación de **ventas netas ≥ 1.062.541.146,50 BDT** junto con descuentos y margen total.

### Paso 7. Construir la Fase 6 (BI)
1. Crear el tablero en Power BI sobre las vistas del DW. No hay archivo `.pbix` en el repositorio.
2. Páginas sugeridas: resumen ejecutivo, productos y tramos, cupones, y escenarios con umbrales.
3. Tabla de KPI (valor, origen y lectura) y capturas de cada página.
4. Redactar 6.3 y 6.4 con recomendaciones accionables.

### Paso 8. Resumen, introducción, conclusiones, referencias y anexos
1. Redactar al final, cuando todas las cifras estén cerradas.
2. Reunir las referencias pendientes con datos verificados (no inventar).
3. Armar los anexos.

### Paso 9. Ensamblado y control de calidad
1. Unir todo en `Informe_Consolidado_Fases_1_a_4.md` (o en un archivo nuevo si cambia el nombre).
2. Renumerar figuras y tablas de forma consecutiva y generar los tres índices.
3. Regenerar `.html` y `.docx` con el procedimiento que se usó antes (confirmar cuál es, ya que `pandoc` no está instalado en esta máquina).
4. Pasar la lista de verificación de la sección 7.

---

## 4. Guía de redacción de la Fase 4 (resumen)

- **Situación actual = observado; período meta = simulado.** Siempre "a volumen constante".
- **Un solo término por concepto** (sección 1.1).
- **Cada tabla y figura se explica** en el texto y lleva fuente.
- **Qué se puede afirmar:** lo que muestra el DW sobre la situación actual (descuentos, cupones, márgenes, incumplimientos de reglas).
- **Qué no se puede afirmar:** que los cupones generen o no fidelidad, que delivery "crece" o que el volumen caerá solo 0,38 %, salvo que el dato esté documentado.

---

## 5. Cifras de referencia (a volumen constante)

Fuente: `resultados_modelizacion/estado_resultados_e3.csv` y `base_oficial/05_estado_resultados_s0.csv`.

| Concepto (BDT) | Situación actual | Período meta (E3) |
|---|---:|---:|
| Ventas brutas a precio de carta | 1.141.384.850,00 | 1.141.384.850,00 |
| (−) Rebajas en productos | −52.376.310,00 | −14.150.517,80 |
| **Subtotal neto** | **1.089.008.540,00** | **1.127.234.332,20** |
| (−) Cupones | −26.467.393,50 | −17.120.772,75 |
| **Ventas netas** | **1.062.541.146,50** | **1.110.113.559,45** |
| (−) Costo de ingredientes | −524.455.543,10 | −524.455.543,10 |
| **Margen total** | **538.085.603,40** | **585.658.016,35** |
| (−) Gastos fijos y operativos (26 % de ventas netas) | −276.260.698,09 | −288.629.525,46 |
| **Ganancia final del negocio** | **261.824.905,31** | **297.028.490,89** |

| Indicador | Situación actual | Período meta (E3) |
|---|---:|---:|
| Costo total de descuentos (% del subtotal neto) | 7,24 % | 2,77 % |
| Margen total (% de ventas netas) | 50,64 % | 52,76 % |
| Margen total (% del subtotal neto) | 49,41 % | 51,96 % |
| Ganancia final (% de ventas netas) | 24,64 % | 26,76 % |
| Punto de equilibrio | 545.523.531,99 BDT (2.564.697 unidades) | — |

Datos fijos: 1.000.000 de órdenes, 2.498.660 líneas, 4.995.377 unidades, 20 productos, 3 sucursales, 2 canales y 6 cupones.

---

## 6. Cifras que hay que verificar antes de redactar

| Cifra | Problema |
|---|---|
| Cupón medio 68,47 BDT (Finanzas) frente a 68,48 BDT (Cap. I) | Unificar. El cálculo da 26.467.393,50 ÷ 386.527 |
| "−42,12 BDT netos por orden con cupón" | No se ve cómo se calcula. No usar hasta definirlo |
| "+22,3 % de tracción de delivery" | Sin fuente documentada. No redactar como hallazgo hasta tenerla |
| "Tope de 50 BDT por cupón" | Contrastar con la tabla `coupons` antes de proponerlo |
| Caída esperada de volumen de 0,38 % | Depende del MCO que se está reescribiendo. Revisar tras el Paso 4 |
| Productos con margen de lista < 45 %: 3 frente a 1 | Son 3 en el tramo y 1 en promoción en la situación actual (Club Sandwich). Cada tabla debe decir cuál cuenta |
| Umbral de ventas netas (E2 4,46 %; E3 4,29 %) | Verificado con `umbrales_volumen_e1_e2_e3.csv`. Falta regenerarlo si cambian E2 o E3 |

---

## 7. Lista de verificación final

- [ ] Portada según las reglas del docente.
- [ ] Tres índices generados y actualizados.
- [ ] Objetivo general igual al de la sección 1.2 en el informe, el Cap. I, el README y las Especificaciones.
- [ ] Ninguna sigla antigua (S₀, S₁, COGS, OPEX, EBIT) fuera del glosario.
- [ ] Metas del período meta presentes: costo total de descuentos ≤ 5,00 %, margen total ≥ 51,75 %, ventas netas ≥ situación actual y 0 productos < 45 % en promoción.
- [ ] Ganancia final del negocio presentada como resultado reportado, no como meta.
- [ ] Convención de gastos fijos y operativos declarada, con sensibilidad.
- [ ] Umbral de volumen de ventas netas calculado para E1, E2 y E3.
- [ ] Figuras 4 y 5 regeneradas; 3.6 y la cita de β₁ del Cap. IV actualizadas.
- [ ] Fase 4 y Fase 6 redactadas, con las cifras de la sección 6 resueltas.
- [ ] Numeración de figuras y tablas consecutiva; cada una con fuente y explicación; ninguna "Captura".
- [ ] Cada método citado con su autor; toda cita tiene entrada en las referencias, y viceversa.
- [ ] `.html` y `.docx` regenerados.
