# Cierre de validaci?n complementaria

> Documento historico. El estado posterior se consolida en el [informe tecnico final](../../README.md) y el [indice final](INDICE_EVIDENCIAS_FINAL.md).

**Proyecto:** Tokyo Noodles

**Responsable:** Patricio Frez

**Fecha de cierre:** 2026-12-06T16:20:34.717004-03:00

## 1. Alcance

Se incorporan comprobaciones adicionales de seguridad, reglas de negocio, trazabilidad, mensajer?a y adaptaci?n de la interfaz.

Las ejecuciones reales se realizaron en la instalaci?n independiente `tokyo-noodles-limpio`, con datos ficticios y vol?menes separados.

## 2. Resultados complementarios

| Requisito | Validaci?n | Aprobadas |
|---|---|---:|
| R01 | Cat?logo aislado | 5/5 |
| R02 | Registro aislado | 8/8 |
| R04 | Pedidos aislados | 7/7 |
| R04 | Integraci?n real | 4/4 |
| R07 | Delivery aislado | 9/9 |
| R07 | Integraci?n real | 4/4 |
| R08 | Trazabilidad cat?logo | 5/5 |
| R08 | Trazabilidad pedido | 11/11 |
| R09 | GraphQL aislado | 19/19 |
| R10 | Configuraci?n STOMP simulada | 12/12 |
| R10 | Autenticaci?n STOMP real | 4/4 |
| R10 | Recuperaci?n | 4/4 |
| R13 | Protocolo M04 | 8/8 |
| **Total** | **Controles complementarios** | **100/100** |

El recuento corresponde a controles de distintos niveles y ejecuciones. No equivale a requisitos independientes ni a una calificaci?n acad?mica.

## 3. Evidencias por requisito

### R01

**Pruebas:** CP-R01-01 a CP-R01-05

**Evaluaci?n:** PARCIAL

Catalogo real operativo. Estados vacio y error validados en Gateway aislado; no se acredita su presentacion visual completa.

- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)

### R02

**Pruebas:** CP-R02-01 a CP-R02-08

**Evaluaci?n:** PARCIAL

Registro real operativo. Compensacion Auth ante fallo de Clients validada con servicios simulados; no con fallo real inducido.

- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R04

**Pruebas:** CP-R04-01 a CP-R04-07, INT-R04-01 a INT-R04-04

**Evaluaci?n:** DEMOSTRADO

Precios contrastados con Inventory y MongoDB reales. Manipulaciones rechazadas. Fallos de Inventory adicionales validados en aislamiento.

- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R07

**Pruebas:** CP-R07-01 a CP-R07-09, INT-R07-01 a INT-R07-04

**Evaluaci?n:** DEMOSTRADO

Limites 2.999 y 3.001 km y coordenadas invalidas comprobados en integracion real. Casos adicionales aislados.

- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R08

**Pruebas:** CP-R08-01 a CP-R08-16

**Evaluaci?n:** DEMOSTRADO

Trazabilidad real desde navegador. Insercion original con respuesta Gateway 502 y reintento HTTP 200 sin duplicacion. Operaciones diferenciadas.

- [R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt)
- [R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt)
- [R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)
- [R08_02_PEDIDO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_02_PEDIDO_NETWORK.png)

### R09

**Pruebas:** CP-R09-01 a CP-R09-19

**Evaluaci?n:** PARCIAL

Agregacion real previamente acreditada. Limites, fallos y recuperacion comprobados en prueba aislada; no todos en servicios reales.

- [run_graphql_aislado_20261204_135413.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_aislado_20261204_135413.json)

### R10

**Pruebas:** SEG-STOMP configuracion y autenticacion, F01-F04

**Evaluaci?n:** DEMOSTRADO

Configuracion sin credenciales predeterminadas y autenticacion contra broker real. Regresion de recuperacion aprobada.

- [SEG_STOMP_CONFIG_20261204_024639.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_CONFIG_20261204_024639.txt)
- [SEG_STOMP_REVALIDACION_20261204_122243.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_REVALIDACION_20261204_122243.txt)
- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)

### R12

**Pruebas:** F04 revalidada

**Evaluaci?n:** DEMOSTRADO

Comprobante y reporte contrastados con persistencia. Comprobante no tributario.

- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)

### R13

**Pruebas:** M04-01 a M04-08

**Evaluaci?n:** DEMOSTRADO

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

- [Integraci?n inicial bloqueada](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_e50df930-3580-4201-ac37-61e45a72f3b8.json)
- [Revalidaci?n de integraci?n aprobada](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)
- [Recuperaci?n inicial bloqueada](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_RECUPERACION_20261204_122454.txt)
- [Regresi?n de recuperaci?n aprobada](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)

La nueva ejecuci?n de pedidos y delivery aprob? ocho controles. Se crearon dos pedidos v?lidos y ninguna solicitud rechazada gener? persistencia.

La regresi?n de mensajer?a finaliz? con ActiveMQ operativo y preflight posterior aprobado.

## 5. Limitaciones

- Las pruebas aisladas utilizan dobles de servicios o broker simulado cuando corresponde.
- No todos los escenarios de fallo aislados se reprodujeron con servicios reales.
- Los pagos corresponden a una modalidad de prueba.
- Las notificaciones de correo en modo DEMO no acreditan entrega externa.
- La comprobaci?n responsive utiliza dos resoluciones emuladas.
- No se acredita compatibilidad universal ni seguridad de producci?n.

## 6. Conclusi?n

Las ejecuciones complementarias planificadas finalizaron con controles aprobados en sus respectivos niveles. Se mantienen identificadas las limitaciones de cobertura y las incidencias anteriores.

La restauraci?n del entorno principal actualizado y la revisi?n del paquete final se registran por separado.
