# Informe de resultados

## Reconstrucción desde las ejecuciones y reportes individuales

| Indicador | Resultado |
|---|---:|
| Casos ejecutados | 17 |
| Exitosos | 10 (58,82 %) |
| Fallidos | 7 (41,18 %) |
| Reportes individuales | 7 |
| Severidad alta / media / baja | 2 / 4 / 1 |
| Prioridad alta / media / baja | 4 / 1 / 2 |

El estado se reconstruyó comparando la intención de cada caso con las conclusiones y los reportes. Algunos casos exitosos contienen conclusiones parciales, por lo que el resultado no certifica la totalidad de los criterios de aceptación.

## Diferencias con el original
- Páginas 33–34: los gráficos originales indican 9 éxitos y 8 bugs encontrados. No se identifica un octavo reporte individual. La presente versión utiliza 10 éxitos y 7 fallas reconstruidos; no modifica el PDF original.
- Página 34: gráfico de severidad original 1 alta / 5 media / 1 baja; los siete registros individuales arrojan 2 / 4 / 1.
- Página 35: el gráfico original indica 8 casos positivos y 9 negativos. La reclasificación explícita del CSV considera 9 positivos y 8 negativos, según si las entradas y condiciones deberían permitir la operación o provocar su rechazo. Esta clasificación es distinta del resultado exitoso/fallido.
- En C007, D007 y D009 algunos pasos o resultados esperados del diseño original contradicen el objetivo del caso. Se usa el objetivo y el criterio funcional para reconstruir el esperado; se conserva la conclusión histórica.
- Los identificadores D0001–D0010 de ejecución se normalizaron a D001–D010 del diseño. Los identificadores de bugs se preservan.

## Hallazgos y recomendaciones
Los seis defectos del formulario muestran falta de validación de campos obligatorios o del formato de correo. El séptimo muestra que el flujo de compra demo acepta una entrada no numérica como tarjeta. Priorizar las reglas de validación, añadir pruebas de regresión y verificar resultados después de corregirlos. No se infiere una vulnerabilidad bancaria real.

No se efectuaron pruebas nuevas ni se verificó el estado actual de Demoblaze.
