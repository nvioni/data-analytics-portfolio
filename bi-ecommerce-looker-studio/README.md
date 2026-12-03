# Business Intelligence aplicado al e-commerce

**Proyecto final integrador del curso de Business Intelligence | 2025**

Proyecto académico individual de Noelia Vioni. Análisis de ventas de un comercio electrónico y diseño de un dashboard interactivo para apoyar decisiones comerciales.

## Objetivo

Integrar información comercial, analizar indicadores de ventas y presentar los resultados mediante visualizaciones que permitan identificar oportunidades por categoría, región, producto y medio de pago.

## Dashboard original

![Dashboard de ventas desarrollado en Looker Studio](dashboard-original.png)

*Vista estática del informe original. Los controles de filtro pertenecen al informe interactivo de Looker Studio.*

## Datos y metodología

- Consolidación de tablas de ventas, clientes, productos, categorías y medios de pago en una tabla de trabajo.
- Análisis de 3.000 registros de ventas de 2024, 326 clientes y 38 productos.
- Elaboración de indicadores, tablas dinámicas y visualizaciones.
- Segmentación por categoría, región, medio de pago y período.
- Evaluación de calidad de visualizaciones y comunicación de resultados mediante storytelling.
- Revisión de aspectos éticos, privacidad y fuentes de datos.

## Resultados del conjunto de datos del curso

| Indicador | Resultado |
|---|---:|
| Registros de ventas | 3.000 |
| Total de ventas según la tabla de trabajo | 103.103,19 |
| Clientes distintos | 326 |
| Productos distintos | 38 |
| Categoría con mayor total de ventas | Carnicería (27.924,82) |
| Región con mayor total de ventas | Buenos Aires |

La categoría Carnicería representa aproximadamente el 27,1% del total. El bajo valor de enero requiere revisar la cobertura temporal del conjunto de datos antes de interpretar estacionalidad. Los totales reproducen la métrica del trabajo original; no equivalen necesariamente a ingresos netos ni a ventas efectivamente cobradas.

## Decisiones de visualización

El proyecto combina tarjetas de indicadores, barras apiladas por categoría y región, evolución mensual, ranking de productos y distribución por medio de pago. También incluye una revisión crítica de gráficos con demasiadas categorías, escalas poco claras y elementos superpuestos; se propone un gráfico de barras ordenado para facilitar la comparación de categorías.

## Herramientas

Google Sheets / Excel · Looker Studio · Tablas dinámicas · Visualización de datos · Data storytelling

## Archivos públicos

- `dashboard-original.png`: captura del dashboard original del curso.
- `ventas_por_categoria.csv`: ventas agregadas por categoría.
- `ventas_por_mes.csv`: ventas agregadas por período mensual.
- `ventas_por_region.csv`: ventas agregadas por región.
- `ventas_por_medio_pago.csv`: ventas agregadas por medio de pago.

Los CSV son extractos agregados preparados para esta publicación a partir de la tabla de trabajo original. No contienen nombres, apellidos, correos, identificadores individuales ni registros a nivel de cliente. No se publica la planilla original. No se afirma que los datos representen transacciones reales de una empresa.
