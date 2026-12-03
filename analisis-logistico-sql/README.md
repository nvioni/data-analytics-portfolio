# Análisis de costos e ingresos logísticos con SQL

**Ejercicio de portfolio | Data Analytics y finanzas | 2026**

## Objetivo

Analizar una operación logística ficticia, identificar cambios en su margen de contribución y evaluar un método sencillo de proyección de costos mensuales. No utiliza información de Mercado Libre ni de clientes reales.

Ejercicio demostrativo elaborado con asistencia de IA para practicar SQL y análisis financiero. No corresponde a experiencia laboral en logística ni a un modelo predictivo implementado en producción.

## Datos y metodología

- 528 registros simulados de enero a junio de 2026, en tres zonas y con dos operadores ficticios.
- Cada fila representa un envío. Los importes de ingreso y costo directo se almacenan en centavos de ARS para conservar su precisión.
- Para este ejercicio los envíos cancelados tienen ingresos y costos iguales a cero y se excluyen de los indicadores de envíos entregados. En una operación real podrían tener costos asociados.
- La contribución se calcula como ingresos menos costos directos; el margen porcentual es contribución / ingresos × 100. No equivale a rentabilidad neta.
- El pronóstico utiliza el promedio de los tres meses inmediatamente anteriores; la validación retrospectiva de abril a junio solo usa información disponible antes de cada mes evaluado.

## Resultados

![Evolución mensual de ingresos y costos](evolucion-logistica.png)

| Indicador | Enero | Junio |
|---|---:|---:|
| Envíos entregados | 62 | 105 |
| Ingresos (ARS) | 285.066 | 505.095 |
| Costos directos (ARS) | 219.507 | 435.989 |
| Margen de contribución | 23,00 % | 13,68 % |

El margen disminuye aunque aumentan los ingresos. Para investigar el cambio, se propone comparar costo por envío, volumen y composición por zona y operador, sin atribuir causas a partir de una correlación.

## Pronóstico y validación

El promedio móvil arroja un costo estimado de ARS 378.889 para julio de 2026 (mes hipotético siguiente al período de datos). En los tres meses de validación el WAPE es 19,86 %: suma de errores absolutos dividida por la suma de costos reales, multiplicada por 100. El pronóstico subestima los costos en esos tres meses. Esto sugiere revisar un método que contemple volumen y tendencia; no acredita precisión suficiente para uso productivo.

## Consultas SQL

- Resumen mensual: `GROUP BY`, `SUM`, `AVG`, `NULLIF`.
- Comparación por zona y operador.
- Variación mensual: CTE y `LAG`.
- Pronóstico: ventana móvil de tres meses sin incluir el mes evaluado.
- Validación retrospectiva: error absoluto y porcentual.

## Reproducir el análisis

Requiere Python 3.9+ con SQLite 3.25+ (incluido habitualmente en Python). No requiere librerías externas para ejecutar las consultas.

```bash
python ejecutar.py
```

El script crea una base SQLite en memoria, carga el CSV, comprueba cantidad de filas, meses y coherencia de cancelaciones, ejecuta las cinco consultas y exporta los resultados a `resultados/`. El gráfico PNG se incluye como visualización de los resultados de ejemplo.

## Archivos

| Archivo | Contenido |
|---|---|
| `envios_simulados.csv` | Datos sintéticos |
| `esquema.sql` | Definición de la tabla |
| `consultas.sql` | Consultas analíticas y pronóstico |
| `ejecutar.py` | Carga, controles y ejecución |
| `resultados/` | Resultados exportados en CSV |
| `evolucion-logistica.png` | Gráfico de ingresos y costos |

## Próximos pasos

Practicar y explicar cada consulta, explorar un modelo basado en volumen y costo unitario, ampliar el historial de validación y construir un dashboard de indicadores. Los resultados corresponden exclusivamente al conjunto simulado.
