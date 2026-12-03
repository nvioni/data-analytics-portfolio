-- resumen_mensual
SELECT substr(fecha,1,7) AS mes, COUNT(*) AS envios,
 ROUND(SUM(ingreso_centavos)/100.0,2) AS ingresos,
 ROUND(SUM(costo_centavos)/100.0,2) AS costos,
 ROUND(SUM(ingreso_centavos-costo_centavos)/100.0,2) AS contribucion,
 ROUND(100.0*SUM(ingreso_centavos-costo_centavos)/NULLIF(SUM(ingreso_centavos),0),2) AS margen_pct,
 ROUND(AVG(costo_centavos)/100.0,2) AS costo_por_envio
FROM envios WHERE estado='Entregado' GROUP BY mes ORDER BY mes;

-- resumen_zona
SELECT zona, operador, COUNT(*) AS envios,
 ROUND(SUM(costo_centavos)/100.0,2) AS costos,
 ROUND(AVG(costo_centavos)/100.0,2) AS costo_por_envio,
 ROUND(100.0*SUM(ingreso_centavos-costo_centavos)/NULLIF(SUM(ingreso_centavos),0),2) AS margen_pct
FROM envios WHERE estado='Entregado' GROUP BY zona, operador ORDER BY zona, costo_por_envio;

-- variacion_mensual
WITH mensual AS (
 SELECT substr(fecha,1,7) mes, SUM(costo_centavos)/100.0 costo
 FROM envios WHERE estado='Entregado' GROUP BY mes
), anterior AS (
 SELECT *, LAG(costo) OVER (ORDER BY mes) costo_anterior FROM mensual
)
SELECT mes,costo,costo_anterior,
 ROUND(100.0*(costo-costo_anterior)/NULLIF(costo_anterior,0),2) AS variacion_pct
FROM anterior ORDER BY mes;

-- validacion_pronostico
WITH mensual AS (
 SELECT substr(fecha,1,7) mes, SUM(costo_centavos)/100.0 real
 FROM envios WHERE estado='Entregado' GROUP BY mes
), estimacion AS (
 SELECT mes, real,
 AVG(real) OVER (ORDER BY mes ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS pronostico,
 COUNT(*) OVER (ORDER BY mes ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS meses_previos
 FROM mensual
)
SELECT mes,real,ROUND(pronostico,2) pronostico,
 ROUND(ABS(real-pronostico),2) error_absoluto,
 ROUND(100.0*ABS(real-pronostico)/NULLIF(real,0),2) error_pct
FROM estimacion WHERE meses_previos=3 ORDER BY mes;

-- pronostico_julio
WITH mensual AS (
 SELECT substr(fecha,1,7) mes, SUM(costo_centavos)/100.0 costo
 FROM envios WHERE estado='Entregado' GROUP BY mes
), ultimos AS (SELECT costo FROM mensual ORDER BY mes DESC LIMIT 3)
SELECT '2026-07' AS mes, ROUND(AVG(costo),2) AS costo_estimado FROM ultimos;
