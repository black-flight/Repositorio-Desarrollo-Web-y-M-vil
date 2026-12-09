# Tokyo Noodles - Índice audiovisual

## 1. Grabaciones originales de Evaluación 3

Las cuatro partes constituyen una secuencia de aproximadamente 20 minutos y 26 segundos.

Los minutos indicados son referencias dentro de cada archivo individual.

| Archivo | Duración aproximada | Minuto de referencia | Contenido observable | Requisitos relacionados |
|---|---|---|---|---|
| video3_parte_01.mp4 | 05:07 | 01:15 | Catálogo y Network | R01, R08 |
| video3_parte_01.mp4 | 05:07 | 02:15 | Formulario de registro | R02 |
| video3_parte_01.mp4 | 05:07 | 04:15 | Verificación de correo DEMO | R11 |
| video3_parte_01.mp4 | 05:07 | 04:55 | Producto agregado al carrito | R04 |
| video3_parte_02.mp4 | 05:07 | 00:15 | Pedido registrado y resumen GraphQL | R04, R09 |
| video3_parte_02.mp4 | 05:07 | 01:15 | Consulta de respuesta en Network | R08, R09 |
| video3_parte_02.mp4 | 05:07 | 03:15 | Registros técnicos y solicitud del pedido | R08 |
| video3_parte_03.mp4 | 05:07 | 00:15 | Panel de gestión | R06 |
| video3_parte_03.mp4 | 05:07 | 01:15 | Pedidos y confirmación de pago DEMO | R06 |
| video3_parte_03.mp4 | 05:07 | 03:15 | Registros de ejecución y gestión | R06, R08 |
| video3_parte_04.mp4 | 05:07 | 02:15 | Documentación y resultados de pruebas | Validación transversal |
| video3_parte_04.mp4 | 05:07 | 03:15 | Panel de gestión | R06 |
| video3_parte_04.mp4 | 05:07 | 04:15 | Catálogo y registros técnicos | R01, R08 |

Las grabaciones originales corresponden a una etapa anterior al cierre técnico del 8 de diciembre. No se les asigna retrospectivamente el commit de cierre.

## 2. Grabación complementaria de recuperación E2

Duración de referencia: 35:06.

Versión de referencia de la matriz de recuperación: 9665510.

| Minuto | Contenido | Requisitos relacionados |
|---|---|---|
| 02:18 | Catálogo HTTP 200 | R01, R08 |
| 05:18 | Pedido registrado | R04 |
| 05:33 | Resumen GraphQL en interfaz | R09 |
| 07:18 | Respuesta GraphQL | R09 |
| 11:03 | Confirmación de pago de prueba | R06 |
| 22:18 | Política y controles Vault | R03 |
| 22:48 | Roles MongoDB | R03 |
| 23:18 | Autenticación STOMP | R10 |
| 25:18 | Trazabilidad y pedido único | R05, R08 |
| 26:33 | Pruebas de precios y despacho | R04, R07 |
| 27:33 | Pruebas GraphQL aisladas | R09 |
| 28:18 | Recuperación de mensajería | R10 |
| 29:18 | Comprobante comercial | R12 |
| 29:48 | Registros persistidos | R04, R06, R10 |
| 30:03 | Controles de persistencia 8/8 | Validación transversal |
| 31:18 | Registro de instalación independiente | Reproducibilidad |
| 32:03 | Volúmenes y restauración | Reproducibilidad |

Los minutos de esta sección corresponden a la matriz audiovisual de recuperación.

## 3. Validación técnica posterior

Versión técnica de referencia: 1a5847e721369fa123edfd497330e13abd2075bb.

Las pruebas del 8 de diciembre se acreditan mediante sus registros originales.

- [Catálogo vacío](evidencias/CIERRE_COMPLEMENTARIO/R01_CATALOGO_VACIO.png)
- [Recuperación de catálogo](evidencias/CIERRE_COMPLEMENTARIO/R01_CATALOGO_RECUPERADO.png)
- [Compensación de registro](evidencias/CIERRE_COMPLEMENTARIO/run_registro_compensacion_real_20261208_004828.json)
- [GraphQL con dependencias reales](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_real_20261208_005631.json)
- [Integración](evidencias/run_e3_20261208_012251.json)
- [Seguridad](evidencias/run_seguridad_e9fca826-065e-428d-a2b0-c4af3a088d56.json)
- [Límites](evidencias/run_limites_c7061002-4539-460a-8d5e-703b3a395de6.json)
- [Rendimiento A](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002223_146875.json)
- [Rendimiento B](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002908_328378.json)

## 4. Referencias

Las grabaciones complementan el paquete de evidencias. Los archivos de ejecución, capturas, matrices y procedimientos constituyen el respaldo técnico de cada resultado.

- [Matriz de mejoras E2](MATRIZ_MEJORAS_RECUPERACION_E2.md)
- [Matriz de trazabilidad E3](MATRIZ_TRAZABILIDAD_E3.csv)
- [Índice de evidencias](INDICE_EVIDENCIAS_FINAL.md)
- [Informe técnico](../../README.md)
