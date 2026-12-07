# Metodología y fórmulas

## Preparación de datos (Google Sheets)

En la hoja original, E e F contienen ingresos y costos en centavos. H, I y J corresponden a ingresos, costos y contribución en pesos:

```text
H2 = E2/100
I2 = F2/100
J2 = H2-I2
```

Para los costos mensuales, la pestaña Forecast contiene las fechas del primer día de cada mes en A2:A8. Los costos observados se calculan de B2 a B7:

```text
=SUMAR.SI.CONJUNTO('Hoja 1'!$I:$I;'Hoja 1'!$B:$B;">="&A2;'Hoja 1'!$B:$B;"<"&A3)
```

B8 se deja vacío. En C5:C8 se aplica el promedio móvil de tres meses, comenzando por `=PROMEDIO(B2:B4)`. Los errores solo se calculan en D5:F7, comenzando con `=B5-C5`, `=ABS(D5)` y `=E5/B5`, respectivamente. MAE y MAPE se obtienen promediando E5:E7 y F5:F7. Se mantienen los decimales internos y se redondea solo al mostrar los resultados.

## Looker Studio

Margen de contribución:

```sql
SUM(contribucion_pesos) / NULLIF(SUM(ingreso_pesos), 0)
```

Envíos entregados (agregación SUM):

```sql
CASE WHEN estado = "Entregado" THEN 1 ELSE 0 END
```

Crecimiento de ingresos, para el dataset de 2026 (formato porcentaje):

```sql
SUM(CASE WHEN MONTH(fecha) = 6 THEN ingreso_pesos END)
/ NULLIF(SUM(CASE WHEN MONTH(fecha) = 1 THEN ingreso_pesos END), 0) - 1
```

Para el crecimiento de costos, sustituir `ingreso_pesos` por `costo_pesos`. Para la variación de margen en puntos porcentuales se resta el margen de enero al de junio y se multiplica por 100. Las tarjetas de crecimiento requieren enero y junio completos en el filtro de fecha; el dataset solo contiene 2026.

En la segunda página, MAE = AVG(error_absoluto) y MAPE = AVG(error_porcentual), excluyendo los meses sin error observado. La tarjeta de pronóstico de julio utiliza costo_pronosticado con un filtro exclusivo para julio de 2026. Los valores faltantes no equivalen a cero. La validación se limita a abril-junio de 2026.
