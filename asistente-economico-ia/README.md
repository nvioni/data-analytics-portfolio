# Asistente de análisis económico con IA — diseño y demostración

**Portfolio | Finanzas, Data Analytics y GenAI | 2026**

## Contexto y objetivo

Caso demostrativo basado en un proyecto académico grupal de la UBA. Busca apoyar a los responsables de una empresa en la interpretación de costos, gastos, márgenes y escenarios económicos mediante cálculos trazables y, como evolución propuesta, consultas en lenguaje natural.

Esta adaptación para portfolio utiliza exclusivamente datos sintéticos. El motor Python y sus pruebas fueron preparados con asistencia de IA como complemento posterior al trabajo académico. No existe conexión con un modelo generativo ni con sistemas empresariales reales.

## Diseño funcional

```mermaid
flowchart LR
 A[Consulta del usuario] --> B[Verificación de datos]
 B --> C[Cálculos verificables]
 B --> D[Solicitar datos faltantes]
 C --> E[Explicación con fórmulas]
 E --> F[Revisión humana]
```

El modelo generativo propuesto interpretaría y explicaría resultados calculados por reglas. No debería inventar cifras ni ejecutar decisiones operativas. La integración con un modelo y la validación con usuarios siguen pendientes.

## Ejemplo de análisis

Importes ficticios en ARS.

| Indicador | Enero | Febrero |
|---|---:|---:|
| Ventas | 2.000.000 | 2.300.000 |
| Costos variables | 1.100.000 | 1.350.000 |
| Gastos fijos | 600.000 | 650.000 |
| Contribución | 900.000 | 950.000 |
| Resultado operativo simplificado | 300.000 | 300.000 |

**Interpretación:** las ventas aumentan un 15%, pero el resultado operativo simplificado se mantiene, porque el incremento de costos y gastos absorbe los ingresos adicionales. No se atribuyen causas que no puedan demostrarse con los datos.

### Simulación de escenarios

Si los costos variables de febrero aumentaran un 10%, manteniendo ventas y gastos fijos constantes, el resultado operativo simplificado disminuiría de $300.000 a $165.000. Es una simulación de sensibilidad, no un pronóstico.

### Fórmulas

- Contribución = ventas − costos variables.
- Margen de contribución (%) = contribución / ventas × 100.
- Resultado operativo simplificado = contribución − gastos fijos.
- Punto de equilibrio en ventas = gastos fijos / tasa de contribución positiva. Supone proporciones de costos constantes.

## Validación y reproducibilidad

El motor controla datos faltantes, importes inválidos, ventas cero y contribución no positiva. Incluye diez pruebas unitarias automatizadas para los cálculos y casos límite. Estas pruebas no equivalen a una evaluación de un modelo generativo ni acreditan la validación con clientes. La hipótesis académica de diez respuestas correctas y comprensibles sobre diez consultas sigue pendiente de validación integral.

### Cómo ejecutar

Requiere Python 3, sin dependencias externas. Desde esta carpeta:

```bash
python analisis.py
python -m unittest -v
```

## Archivos

- `datos_simulados.csv`: datos de ejemplo.
- `analisis.py`: motor de indicadores, comparación y escenarios.
- `test_analisis.py`: pruebas automatizadas.

## Competencias demostradas por el caso

Análisis económico, control de calidad de datos, modelización por reglas, pruebas reproducibles, diseño de consultas con IA y supervisión humana.
