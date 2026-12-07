# Logistics Performance & Forecasting

**Noelia Vioni | Business Intelligence · Análisis financiero · Validación de pronósticos | 2026**

[**Ver dashboard interactivo en Looker Studio**](https://datastudio.google.com/reporting/594c2d63-19e5-489f-b4b0-8424ad5836a7)

## Objetivo

Analizar el desempeño económico y operativo de una operación logística simulada, identificar cambios en los márgenes y estimar el costo del mes siguiente. El proyecto complementa el [análisis logístico con SQL](../analisis-logistico-sql/), utilizando el mismo conjunto de 528 envíos simulados de enero a junio de 2026. No contiene datos reales de Mercado Libre ni de clientes.

## Dashboard

- **Logistics Performance:** seis KPIs, evolución mensual de ingresos, costos y margen, comparación de zonas y operadores, filtros de período, zona y operador.
- **Cost Forecasting:** promedio móvil de tres meses, comparación de costos observados y estimados, errores mensuales, MAE, MAPE y explicación de metodología y limitaciones.

## Preparación de datos

1. Importación del CSV de envíos a Google Sheets.
2. Conversión de importes en centavos a pesos argentinos (ARS).
3. Cálculo de contribución por envío (ingresos menos costos directos).
4. Agregación mensual de costos y preparación de la tabla de pronósticos.
5. Conexión de las fuentes a Looker Studio, definición de métricas y visualizaciones.

## Resultados del semestre completo

| Indicador | Resultado |
|---|---:|
| Envíos registrados | 528 |
| Envíos entregados | 496 |
| Ingresos | $2.384.839 |
| Costos directos | $1.950.193 |
| Contribución | $434.646 |
| Margen de contribución | 18,23 % |
| Crecimiento de ingresos (enero a junio) | 77,2 % |
| Crecimiento de costos (enero a junio) | 98,6 % |
| Variación del margen (enero a junio) | −9,3 puntos porcentuales |

El crecimiento de los costos supera al de los ingresos. Se recomienda profundizar el análisis del costo por envío y de la contribución por zona y operador. El margen se calcula como la suma de la contribución dividida por la suma de los ingresos, no como el promedio de márgenes individuales.

Los indicadores de crecimiento comparan enero y junio de 2026; para interpretar los resultados correctamente, ambos meses deben estar incluidos completos en el filtro de fechas. El diagnóstico escrito corresponde al conjunto completo de datos.

## Pronóstico y validación

Se utiliza un promedio móvil de tres meses: cada pronóstico se calcula con los tres costos mensuales observados anteriores. La validación es retrospectiva de un paso por vez (abril, mayo y junio), sin usar costos futuros. Julio no tiene costo observado y se excluye del cálculo del error.

| Mes | Costo observado | Pronóstico | Error absoluto | Error porcentual absoluto |
|---|---:|---:|---:|---:|
| Abril | $311.668 | $271.175,33 | $40.492,67 | 12,99 % |
| Mayo | $389.010 | $301.895,67 | $87.114,33 | 22,39 % |
| Junio | $435.989 | $337.848,67 | $98.140,33 | 22,51 % |
| Julio | Sin observación | $378.889 | — | — |

- **MAE:** $75.249,11; promedio de los errores absolutos.
- **MAPE:** 19,30 %; promedio de los errores porcentuales absolutos.
- **Pronóstico para julio de 2026:** $378.889, calculado como el promedio de abril, mayo y junio.

El promedio móvil subestima los costos en los tres meses evaluados. Como mejora futura, se propone comparar métodos que incorporen tendencia, por ejemplo regresión lineal o suavizamiento exponencial con tendencia, sobre un período de validación más amplio. Con seis meses de datos simulados y solo tres errores observados, no es posible afirmar que el modelo sea robusto para producción. No se han implementado ni validado los métodos alternativos.

## Archivos y reproducibilidad

- [resumen_mensual.csv](resumen_mensual.csv): indicadores mensuales derivados de los envíos originales; importes en ARS y margen como proporción.
- [forecast.csv](forecast.csv): costos mensuales, pronósticos y errores; valores ausentes en blanco, error porcentual como proporción (0,1299 equivale a 12,99 %).
- [Datos originales y consultas SQL](../analisis-logistico-sql/).
- [Metodología y fórmulas](metodologia.md).

## Herramientas y autoría

Google Sheets, Looker Studio, SQL y análisis financiero. Dashboard construido por Noelia Vioni en un ejercicio práctico guiado con asistencia de IA; dataset sintético y documentación complementaria preparados con asistencia de IA. Proyecto demostrativo para portfolio profesional.
