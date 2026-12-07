# Plan y estrategia de pruebas

**Proyecto integrador METCAMP Testing · Noelia Vioni · 2023**

## Objetivo y alcance
Evaluar la funcionalidad de Demoblaze respecto de dos historias de usuario: contacto y compra. Se aplicaron técnicas de caja negra. No se incluyeron pruebas de volumen ni carga.

## Historias de usuario y criterios de aceptación (síntesis del original, pp. 2–3)

| Historia | Criterios |
|---|---|
| US01 — Como usuario quiero realizar consultas mediante un formulario de contacto | 1.1 Modal con correo, nombre y mensaje obligatorios, botones enviar y cancelar. 1.2 Si se completan solo algunos campos, advertir que todos son obligatorios. |
| US02 — Como usuario quiero agregar productos al carrito para comprarlos con una tarjeta válida | 2.1 Carrito vacío al inicio. 2.2 Confirmación al agregar producto. 2.3 Lista de productos, imagen, título, precio, total y opciones Delete y Place Order. 2.4 Eliminar producto y actualizar total. 2.5 Formulario de compra, nombre y tarjeta obligatorios, confirmación de compra y carrito vacío al finalizar. |

## Diseño y ejecución
- US01: tabla de decisión; US02: técnica de árbol, según el diseño original.
- Casos con precondiciones, pasos, datos de entrada, resultados esperados y evidencias de ejecución.
- Ambiente consignado en las ejecuciones: Testing, versión 1.0, notebook HP con Windows 10. El plan también contemplaba otros dispositivos; no se acredita su ejecución.
- El plan proponía pruebas de usabilidad, seguridad, performance y aceptación. No se presentan como pruebas especializadas ejecutadas: la evidencia disponible es principalmente funcional.

## Gestión de incidencias
Detección, registro, clasificación por severidad y prioridad, resolución y verificación antes del cierre. El proyecto documenta los defectos, no su resolución.

## Riesgos del plan original (p. 6)
| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Incumplir plazos | Baja | Alto | Monitorear el burndown chart |
| Subestimar tamaño del proyecto | Baja | Alto | Comunicación diaria con el equipo y Scrum Master |
| Formación insuficiente | Media | Medio | Capacitación y seguimiento individual |

## Automatización
El trabajo original (p. 36) declara el uso de Selenium IDE y prioriza el flujo de compra por su relevancia comercial. El archivo `.side` o grabación original no está disponible en los materiales revisados; por ello no se incluye ni se afirma haber vuelto a ejecutar la automatización.

