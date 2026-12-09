# Cierre de validación complementaria

> Documento histórico. El estado posterior se consolida en el [informe técnico final](../../README.md) y el [índice final](INDICE_EVIDENCIAS_FINAL.md).

**Proyecto:** Tokyo Noodles

**Responsable:** Patricio Frez

**Fecha de cierre:** 2026-12-06T16:20:34.717004-03:00

## 1. Alcance

Se incorporan comprobaciones adicionales de seguridad, reglas de negocio, trazabilidad, mensajería y adaptación de la interfaz.

Las ejecuciones reales se realizaron en la instalación independiente `tokyo-noodles-limpio`, con datos ficticios y volúmenes separados.

## 2. Resultados complementarios

| Requisito | Validación | Aprobadas |
|---|---|---:|
| R01 | Catálogo aislado | 5/5 |
| R02 | Registro aislado | 8/8 |
| R04 | Pedidos aislados | 7/7 |
| R04 | Integración real | 4/4 |
| R07 | Delivery aislado | 9/9 |
| R07 | Integración real | 4/4 |
| R08 | Trazabilidad catálogo | 5/5 |
| R08 | Trazabilidad pedido | 11/11 |
| R09 | GraphQL aislado | 19/19 |
| R10 | Configuración STOMP simulada | 12/12 |
| R10 | Autenticación STOMP real | 4/4 |
| R10 | Recuperación | 4/4 |
| R13 | Protocolo M04 | 8/8 |
| **Total** | **Controles complementarios** | **100/100** |

El recuento corresponde a controles de distintos niveles y ejecuciones. No equivale a requisitos independientes ni a una calificación académica.

## 3. Evidencias por requisito

### R01

**Pruebas:** CP-R01-01 a CP-R01-05

**Evaluación:** PARCIAL

Catalogo real operativo. Estados vacio y error validados en Gateway aislado; no se acredita su presentacion visual completa.

- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)

### R02

**Pruebas:** CP-R02-01 a CP-R02-08

**Evaluación:** PARCIAL

Registro real operativo. Compensacion Auth ante fallo de Clients validada con servicios simulados; no con fallo real inducido.

- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R04

**Pruebas:** CP-R04-01 a CP-R04-07, INT-R04-01 a INT-R04-04

**Evaluación:** DEMOSTRADO

Precios contrastados con Inventory y MongoDB reales. Manipulaciones rechazadas. Fallos de Inventory adicionales validados en aislamiento.

- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R07

**Pruebas:** CP-R07-01 a CP-R07-09, INT-R07-01 a INT-R07-04

**Evaluación:** DEMOSTRADO

Limites 2.999 y 3.001 km y coordenadas invalidas comprobados en integracion real. Casos adicionales aislados.

- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R08

**Pruebas:** CP-R08-01 a CP-R08-16

**Evaluación:** DEMOSTRADO

Trazabilidad real desde navegador. Insercion original con respuesta Gateway 502 y reintento HTTP 200 sin duplicacion. Operaciones diferenciadas.

- [R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt)
- [R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt)
- [R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)
- [R08_02_PEDIDO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_02_PEDIDO_NETWORK.png)

### R09

**Pruebas:** CP-R09-01 a CP-R09-19

**Evaluación:** PARCIAL

Agregacion real previamente acreditada. Limites, fallos y recuperacion comprobados en prueba aislada; no todos en servicios reales.

- [run_graphql_aislado_20261204_135413.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_aislado_20261204_135413.json)

### R10

**Pruebas:** SEG-STOMP configuracion y autenticacion, F01-F04

**Evaluación:** DEMOSTRADO

Configuracion sin credenciales predeterminadas y autenticacion contra broker real. Regresion de recuperacion aprobada.

- [SEG_STOMP_CONFIG_20261204_024639.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_CONFIG_20261204_024639.txt)
- [SEG_STOMP_REVALIDACION_20261204_122243.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_REVALIDACION_20261204_122243.txt)
- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)

### R12

**Pruebas:** F04 revalidada

**Evaluación:** DEMOSTRADO

Comprobante y reporte contrastados con persistencia. Comprobante no tributario.

- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)

### R13

**Pruebas:** M04-01 a M04-08

**Evaluación:** DEMOSTRADO

Login correcto e incorrecto, catalogo y carrito comprobados en 390x844 y 918x768 mediante DevTools. No dispositivo fisico.

- [R13_CIERRE_M04_20261206_160554.txt](evidencias/CIERRE_COMPLEMENTARIO/R13_CIERRE_M04_20261206_160554.txt)
- [R13_03_CATALOGO_MOVIL_MEDICION_390x844.png](evidencias/CIERRE_COMPLEMENTARIO/R13_03_CATALOGO_MOVIL_MEDICION_390x844.png)
- [R13_04_CATALOGO_ESCRITORIO_MEDICION.png](evidencias/CIERRE_COMPLEMENTARIO/R13_04_CATALOGO_ESCRITORIO_MEDICION.png)
- [R13_05_MOVIL_LOGIN_ERROR.png](evidencias/CIERRE_COMPLEMENTARIO/R13_05_MOVIL_LOGIN_ERROR.png)
- [R13_06_MOVIL_LOGIN_CORRECTO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_06_MOVIL_LOGIN_CORRECTO.png)
- [R13_07_MOVIL_CARRITO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_07_MOVIL_CARRITO.png)
- [R13_08_ESCRITORIO_LOGIN_ERROR.png](evidencias/CIERRE_COMPLEMENTARIO/R13_08_ESCRITORIO_LOGIN_ERROR.png)
- [R13_09_ESCRITORIO_LOGIN_CORRECTO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_09_ESCRITORIO_LOGIN_CORRECTO.png)
- [R13_10_ESCRITORIO_CARRITO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_10_ESCRITORIO_CARRITO.png)

## 4. Incidencias conservadas

Las ejecuciones inicialmente bloqueadas por indisponibilidad HTTP se conservan sin modificaciones.

- [Integración inicial bloqueada](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_e50df930-3580-4201-ac37-61e45a72f3b8.json)
- [Revalidación de integración aprobada](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)
- [Recuperación inicial bloqueada](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_RECUPERACION_20261204_122454.txt)
- [Regresión de recuperación aprobada](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)

La nueva ejecución de pedidos y delivery aprobó ocho controles. Se crearon dos pedidos válidos y ninguna solicitud rechazada generó persistencia.

La regresión de mensajería finalizó con ActiveMQ operativo y preflight posterior aprobado.

## 5. Limitaciones

- Las pruebas aisladas utilizan dobles de servicios o broker simulado cuando corresponde.
- No todos los escenarios de fallo aislados se reprodujeron con servicios reales.
- Los pagos corresponden a una modalidad de prueba.
- Las notificaciones de correo en modo DEMO no acreditan entrega externa.
- La comprobación responsive utiliza dos resoluciones emuladas.
- No se acredita compatibilidad universal ni seguridad de producción.

## 6. Conclusión

Las ejecuciones complementarias planificadas finalizaron con controles aprobados en sus respectivos niveles. Se mantienen identificadas las limitaciones de cobertura y las incidencias anteriores.

La restauración del entorno principal actualizado y la revisión del paquete final se registran por separado.
