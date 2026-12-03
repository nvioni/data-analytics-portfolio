# Evaluación económica de alternativas tecnológicas

**Caso demostrativo para portfolio | Análisis de datos y finanzas**

Adaptación didáctica de la metodología utilizada en un proyecto académico grupal de transformación digital (UBA, 2026). Los proveedores, importes y puntajes de esta versión son ficticios. No se incluyen datos, documentos ni accesos del cliente original. El ejemplo reproducible en Python se preparó con asistencia de IA para este portfolio y debe distinguirse de los entregables originales.

## Problema de negocio

Una empresa que necesita integrar su operación debe elegir entre dos soluciones tecnológicas. El menor precio no necesariamente representa la alternativa que mejor responde a los requerimientos del negocio.

## Método de análisis

1. Identificar la inversión inicial, el equipamiento y los abonos mensuales.
2. Proyectar los desembolsos y su acumulación durante 36 meses.
3. Evaluar cobertura funcional, acompañamiento del proveedor, costo y capacidad técnica mediante una matriz ponderada.
4. Contrastar costo y adecuación al negocio para fundamentar una recomendación condicionada.

## Proyección a 36 meses

| Concepto | Proveedor A | Proveedor B |
|---|---:|---:|
| Implementación | $2.800.000 | $950.000 |
| Equipamiento | $1.400.000 | $1.400.000 |
| Abono mensual | $240.000 | $95.000 |
| Inicio de abonos | Mes 3 | Mes 1 |
| Costo acumulado a 12 meses | $6.600.000 | $3.490.000 |
| Costo acumulado a 36 meses | $12.360.000 | $5.770.000 |

Importes en ARS constantes y sin ajustes futuros. El mes 0 representa la inversión inicial. El cálculo es ilustrativo y no incluye un retorno de inversión ni beneficios monetizados.

![Gráfico de evolución de costos simulados](evolucion-costos.png)

La diferencia de costo a 36 meses es $6.590.000: aproximadamente un 114,2 % adicional respecto de B.

## Matriz de evaluación ponderada

| Aspecto | Peso | Proveedor A | Proveedor B |
|---|---:|---:|---:|
| Funcional | 35 % | 90 | 58 |
| Acompañamiento del proveedor | 30 % | 82 | 28 |
| Económico | 20 % | 40 | 78 |
| Técnico | 15 % | 84 | 62 |
| **Resultado ponderado** | **100 %** | **76,70** | **53,60** |

Cada puntaje de aspecto (0–100) se multiplica por su peso y se suman los aportes. Los puntajes de este ejemplo fueron definidos de manera ilustrativa, no medidos en proveedores reales.

## Interpretación y recomendación

A obtiene una mayor adecuación ponderada, especialmente en funcionalidad y acompañamiento. B presenta una ventaja económica. En este escenario, se propone avanzar en la evaluación de A únicamente si se verifican las capacidades críticas y la inversión es sostenible. Si no se cumplen esas condiciones, corresponde reconsiderar el alcance o la alternativa.

## Datos y reproducibilidad

- [Costos mensuales simulados (CSV)](costos_simulados.csv)
- [Matriz de evaluación simulada (CSV)](evaluacion_simulada.csv)
- [Script de generación y análisis (Python)](analisis.py)

Para regenerar el gráfico y los datos, instalar `matplotlib` y ejecutar `python analisis.py` desde esta carpeta. El script también calcula los resultados ponderados y los costos acumulados de ambos proveedores.

**Competencias ilustradas:** presupuestación, proyección de costos, análisis cuantitativo, evaluación multicriterio, comunicación de resultados y visualización de datos.
