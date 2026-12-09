# Tokyo Noodles - Matriz de mejoras de Evaluación 2

**Alumno:** Patricio Frez Valenzuela

**Sección:** 2 - XP17

**Diagnóstico original:** 75,25/100, nota 5,5.

**Fuente:** Retroalimentacion_DWM_45_60.pdf, página 17.

**Versión de referencia de recuperación:** 9665510.

**Versión técnica de cierre E3:** 1a5847e721369fa123edfd497330e13abd2075bb.

## Mejoras y evidencias

| Criterio | Aspecto identificado | Mejora | Evidencias | Resultado | Minuto de recuperación |
|---|---|---|---|---|---|
| C8 | Frontend desconectado e integración parcial. | Integración de catálogo, pedidos, pago DEMO y comprobante. | [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)<br>[R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)<br>[4.png](evidencias/E3_capturas_finales/4.png) | Catálogo HTTP 200, pedido registrado y comprobante disponible. | 02:18, 05:18, 11:03 y 29:18 |
| C3, C8 | Consistencia distribuida por fortalecer. | Verificación de pedidos, pagos y eventos después de restaurar el entorno. | [PERSISTENCIA_FINAL_20261206_170828.txt](evidencias/CIERRE_COMPLEMENTARIO/PERSISTENCIA_FINAL_20261206_170828.txt) | 8/8 controles de persistencia aprobados. | 29:48 y 30:03 |
| C4, C5 | Protección de servicios y comunicaciones. | Permisos MongoDB por servicio, Vault de solo lectura y autenticación STOMP. | [SEG_VAULT_FINAL_20261203_211428.txt](evidencias/SEG_VAULT_FINAL_20261203_211428.txt)<br>[mongo_roles.js](../../backend/scripts/mongo_roles.js)<br>[SEG_STOMP_REVALIDACION_20261204_122243.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_REVALIDACION_20261204_122243.txt)<br>[run_seguridad_e9fca826-065e-428d-a2b0-c4af3a088d56.json](evidencias/run_seguridad_e9fca826-065e-428d-a2b0-c4af3a088d56.json) | 8/8 controles Vault, 4/4 STOMP real y regresión de seguridad 11/11. | 22:18, 22:48 y 23:18 |
| C6 | Agregación GraphQL por consolidar. | Integración del resumen Orders e Inventory con autorización y límites. | [run_graphql_aislado_20261204_135413.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_aislado_20261204_135413.json)<br>[run_graphql_real_20261208_005631.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_real_20261208_005631.json) | 19/19 pruebas aisladas y 14/14 controles posteriores con servicios reales. | 05:33, 07:18 y 27:33 |
| C8 | Idempotencia e integridad de operaciones. | Validación de importes, radio de despacho y reintentos. | [R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)<br>[run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json) | 8/8 pruebas de pedidos y despacho. Reintentos sin duplicación en los casos registrados. | 25:18 y 26:33 |
| C8, C9 | Recuperación ante fallos. | Conservación del pago, recuperación del broker y deduplicación. | [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)<br>[REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt) | 4/4 pruebas de recuperación aprobadas. | 28:18 |
| C9 | Reproducibilidad del despliegue. | Instalación independiente y restauración del entorno principal. | [DESPLIEGUE_LIMPIO_20261203_225111.txt](evidencias/INSTALACION_LIMPIA/DESPLIEGUE_LIMPIO_20261203_225111.txt)<br>[RESTAURACION_FINAL_20261206_164855.txt](evidencias/CIERRE_COMPLEMENTARIO/RESTAURACION_FINAL_20261206_164855.txt)<br>[README.md](../../README.md) | Instalación independiente operativa y restauración aprobada. | 31:18 y 32:03 |
| C7.1, C7.2 | Rendimiento inferior a los objetivos. | Mediciones comparables de lectura y revisión de conexiones y agregaciones. | [run_carga_20261208_002223_146875.json](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002223_146875.json)<br>[run_carga_20261208_002908_328378.json](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002908_328378.json)<br>[ADR_Analitica_y_Comunicacion.md](../decisiones/ADR_Analitica_y_Comunicacion.md) | p95 de 512,59 y 270,81 ms. Throughput de 23,62 y 28,45 req/s. Cero errores en ambas ejecuciones. | Evidencia posterior del 8 de diciembre |
| C3, C8 | Robustez de la consistencia distribuida. | Compensación de registro ante indisponibilidad de Clients. | [run_registro_compensacion_real_20261208_004828.json](evidencias/CIERRE_COMPLEMENTARIO/run_registro_compensacion_real_20261208_004828.json) | 8/8 controles aprobados. Reversión y nuevo registro verificados. | Evidencia posterior del 8 de diciembre |

## Rendimiento

La evaluación anterior registró p95 de 5.690,38 ms y throughput de 1,39 solicitudes por segundo.

Las dos mediciones del 8 de diciembre superan los objetivos de p95 inferior o igual a 1.000 ms y throughput de al menos 8 solicitudes por segundo.

Ambas mediciones actuales utilizan 160 solicitudes, concurrencia 6 y cuatro grupos de lectura. La medición histórica corresponde a condiciones diferentes y se conserva como antecedente.

## Alcance

La protección de servicios corresponde al entorno local documentado. La ampliación posterior acredita HTTPS perimetral y TLS en siete servicios internos. Vault, MongoDB, ActiveMQ y el enlace Nginx a Frontend permanecen sin TLS.

Los minutos de recuperación corresponden a la matriz audiovisual de esa entrega. Las pruebas del 8 de diciembre complementan el cierre técnico y no se atribuyen a grabaciones anteriores.

- [Índice audiovisual](INDICE_VIDEO.md)
- [Informe técnico](../../README.md)
- [Índice de evidencias](INDICE_EVIDENCIAS_FINAL.md)


## Ampliación posterior de transporte

| Criterio | Mejora | Resultado |
|---|---|---|
| C4, C5, C8 | HTTPS perimetral y TLS interno | [87 controles aprobados](CIERRE_TLS.md) |

La ampliación es posterior a las grabaciones anteriores.
No se atribuye a ellas la demostración de TLS.
