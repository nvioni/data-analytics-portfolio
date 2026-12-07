# Reportes de defectos

Registro histórico de 2023; no se comprobó su vigencia actual. Todos fueron clasificados originalmente como funcionales no bloqueantes, estado Nuevo, versión 1.0. Los datos de entrada fueron generalizados.

## B0002C0001 — Contacto sin mensaje

- Caso: C001
- Fecha original: 29/08/2023 10:38
- Severidad: Media · Prioridad: Baja
- Reproducción histórica: Abrir Contact; completar nombre y correo de prueba; dejar mensaje vacío; Send Message.
- Esperado: Advertencia de campos obligatorios.
- Observado: Mensaje aceptado.
- Evidencia original: página 15.

## B0002C0002 — Contacto sin correo

- Caso: C002
- Fecha original: 29/08/2023 10:49
- Severidad: Media · Prioridad: Alta
- Reproducción histórica: Abrir Contact; completar nombre y mensaje; dejar correo vacío; Send Message.
- Esperado: Advertencia de campos obligatorios.
- Observado: Mensaje aceptado.
- Evidencia original: página 16.

## B0002C0003 — Contacto sin nombre

- Caso: C003
- Fecha original: 29/08/2023 10:56
- Severidad: Media · Prioridad: Media
- Reproducción histórica: Abrir Contact; completar correo de prueba y mensaje; dejar nombre vacío; Send Message.
- Esperado: Advertencia de campos obligatorios.
- Observado: Mensaje aceptado.
- Evidencia original: página 16.

## B0002C0004 — Contacto sin nombre ni correo

- Caso: C004
- Fecha original: 29/08/2023 11:02
- Severidad: Media · Prioridad: Alta
- Reproducción histórica: Abrir Contact; completar solo mensaje; Send Message.
- Esperado: Advertencia de campos obligatorios.
- Observado: Mensaje aceptado.
- Evidencia original: página 17.

## B0002C0005 — Contacto vacío

- Caso: C005
- Fecha original: 29/08/2023 11:13
- Severidad: Baja · Prioridad: Baja
- Reproducción histórica: Abrir Contact; dejar los tres campos vacíos; Send Message.
- Esperado: Advertencia de campos obligatorios.
- Observado: Mensaje aceptado.
- Evidencia original: página 18.

## B0002C0006 — Correo con formato inválido

- Caso: C007
- Fecha original: 06/09/2023 13:13
- Severidad: Alta · Prioridad: Alta
- Reproducción histórica: Abrir Contact; completar nombre y mensaje; ingresar texto sin arroba en correo; Send Message.
- Esperado: Rechazar correo inválido.
- Observado: Mensaje aceptado.
- Evidencia original: página 19.

## B0002C0007 — Compra con tarjeta no numérica

- Caso: D009
- Fecha original: 06/09/2023 13:32
- Severidad: Alta · Prioridad: Alta
- Reproducción histórica: Agregar producto; Place Order; completar nombre de prueba y texto no numérico en tarjeta; Purchase.
- Esperado: Rechazar la compra.
- Observado: Compra confirmada por la interfaz demo.
- Evidencia original: página 25.

El sitio es una demostración: una confirmación de compra no prueba que haya existido procesamiento bancario real.
