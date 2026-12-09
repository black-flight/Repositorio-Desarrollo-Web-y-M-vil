# Informe de Evaluación 3

> Documento histórico. El estado posterior se consolida en el [informe técnico final](../../README.md) y el [índice final](INDICE_EVIDENCIAS_FINAL.md).

## Integración y validación de Tokyo Noodles

Proyecto: Tokyo Noodles\
Integrante: Patricio Frez\
Fecha de validación complementaria: 3 de diciembre de 2026\
Entorno: Windows, Brave y Docker Compose\
Referencia inicial de Git: aa8a184\
Estado al momento de esta validación: anterior al cierre técnico publicado.

## 1. Objetivo

Validar la integración de Tokyo Noodles desde la interfaz web hasta los servicios privados, incluyendo autenticación, autorización, persistencia, pedidos, pagos simulados y recuperación de mensajería.

El trabajo considera el fortalecimiento de los mecanismos de seguridad y la comprobación de continuidad de las funcionalidades existentes.

## 2. Alcance funcional

La validación se organiza en tres recorridos críticos.

### RC01. Catálogo

Consulta del menú, precios y disponibilidad mediante Inventory y API Gateway.

### RC02. Identidad y acceso

Registro de clientes, autenticación, consulta de perfiles, restricciones de propiedad, permisos administrativos, expiración y revocación de sesiones.

### RC03. Compra y pago

Creación de pedidos, cálculo de importes, validación de despacho, solicitud de pago, confirmación simulada, actualización de estados, comprobantes y publicación de eventos.

Los requisitos R01 a R13 conservan sus identificadores originales en las matrices.

## 3. Arquitectura

La aplicación utiliza PHP, HTML, CSS, Bootstrap y JavaScript para la interfaz web.

El API Gateway centraliza las solicitudes comerciales y comprueba la identidad mediante Auth Service.

Inventory, Clients, Orders y Payments administran las operaciones de negocio.

GraphQL integra información procedente de Orders e Inventory.

MongoDB mantiene la persistencia y ActiveMQ permite la publicación y recepción de eventos mediante STOMP.

HashiCorp Vault proporciona secretos de integración al Gateway mediante una política restringida.

La descripción de los componentes y sus relaciones se encuentra en INFORME_ARQUITECTURA.md y en los diagramas de arquitectura.

## 4. Fortalecimiento de seguridad

Se incorporaron los siguientes controles:

- Exclusión de archivos privados del repositorio y de las imágenes Docker.
- Distribución selectiva de variables de entorno.
- Separación del token raíz de Vault.
- Generación automática del token de Gateway mediante Vault.
- Política de lectura restringida.
- Archivo privado de credenciales con permisos 600.
- Montaje de solo lectura para el token de Gateway.
- Autenticación obligatoria de MongoDB.
- Usuarios y permisos diferenciados por colección.
- Autenticación obligatoria de ActiveMQ.
- Volumen persistente dedicado a la mensajería.
- Cuenta independiente para las auditorías.
- Rotación de secretos internos.

La migración conservó los 35 pedidos contabilizados antes de la intervención.

Esta comparación acredita la cantidad observada de pedidos, pero no una verificación íntegra de todos los documentos.

## 5. Metodología de validación

Se utilizaron pruebas HTTP, consultas independientes de MongoDB, comprobaciones de permisos, registros de servicios y recorridos desde el navegador.

Las ejecuciones utilizaron datos ficticios.

Los escenarios contemplan resultados exitosos, rechazo de operaciones no autorizadas, entradas inválidas, concurrencia, reintentos, límites de despacho y recuperación de ActiveMQ.

Los protocolos y criterios se mantienen en los siguientes documentos:

- PLAN_VALIDACION_E3.md
- PROTOCOLOS_AMPLIADOS_E3.md
- PROTOCOLO_SEGURIDAD.md
- MATRIZ_TRAZABILIDAD_E3.csv
- MATRIZ_AMPLIADA_E3.csv

## 6. Resultados observados

| Conjunto | Aprobadas | Fallidas | Bloqueadas |
| :--- | :---: | :---: | :---: |
| Seguridad de Vault | 8 | 0 | 0 |
| MongoDB y ActiveMQ | 7 | 0 | 0 |
| Conectividad | 5 | 0 | 0 |
| Integración principal | 14 | 0 | 0 |
| Suite ampliada | 24 | 0 | 0 |
| Auditoría de seguridad | 11 | 0 | 0 |
| Auditoría de límites | 7 | 0 | 0 |
| Auditoría de recuperación | 4 | 0 | 0 |
| Persistencia visual | 8 | 0 | 0 |
| Total | 88 | 0 | 0 |

El total reúne los últimos resultados de cada conjunto y puede contener escenarios relacionados o repetidos.

La auditoría de siete controles de infraestructura fue ejecutada antes de la última rotación de secretos.

La regresión del cliente JavaScript verificó siete solicitudes simuladas y la representación de errores HTTP 422.

Los registros históricos fallidos y bloqueados permanecen disponibles.

El detalle de archivos, versiones y resultados se encuentra en CONSOLIDADO_VALIDACION_FINAL.md y REGISTRO_EJECUCIONES_E3.md.

## 7. Recorridos visuales y persistencia

| Entorno | Pedido | Pago | Total CLP | Estado |
| :--- | :--- | :--- | :---: | :--- |
| Escritorio | ORD-087457C9D2D5 | PAY-A0D182291F5A | 24910 | listo |
| Móvil emulado | ORD-2881799A1C5C | PAY-1E2459B53878 | 13800 | pagado |

El recorrido de escritorio incluye evidencia de creación de pedido, solicitud de pago, consulta GraphQL, confirmación administrativa, transición de estado y comprobante.

La prueba móvil se realizó mediante emulación de 390 x 844 en Brave.

Las compras corresponden a operaciones distintas realizadas con el mismo cliente.

La comprobación independiente de MongoDB confirmó los pedidos, pagos asociados y un registro de evento consumido por cada compra.

Los ocho controles de persistencia fueron aprobados.

## 8. Trazabilidad

### Escritorio

Identificador de operación:

df3ddbfd-1539-4f72-b0b3-fde0f342639a

### Móvil

Identificador de operación:

d8054fb7-5c90-41cd-9481-2a050a9196a0

Ambas operaciones aparecen en los registros de Gateway, Auth, Payments, Orders y Events Consumer.

Se observó lectura de secretos desde Vault, introspección autorizada, confirmación del pago, publicación STOMP, registro de notificación DEMO y persistencia del evento consumido.

Las evidencias principales son:

- evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt
- evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt
- evidencias/E3_capturas_finales/

La correlación fue comprobada en el backend.

La cabecera X-Operacion del navegador no se vinculó directamente a estas dos operaciones en las capturas finales.

## 9. Recuperación y consistencia

La auditoría de recuperación utilizó el pedido ORD-62D6E688C2AD por 13800 CLP.

Durante la interrupción de ActiveMQ, el pedido y su pago permanecieron confirmados.

El sistema registró el fallo de publicación.

Después de recuperar el broker se observó un evento consumido y persistido.

Un reintento posterior no produjo registros duplicados.

La consulta de ventas coincidió con la lectura independiente de MongoDB, registrando tres pedidos pagados por 41400 CLP durante el período consultado.

Estos importes corresponden al momento de ejecución de la auditoría.

## 10. Incidencias y aprendizaje

Las ejecuciones permitieron identificar y corregir problemas de arranque, configuración y permisos.

Entre las principales incidencias se encuentran:

- Inicialización del entorno Docker.
- Descarga de imágenes base.
- Respuestas transitorias de Gateway y GraphQL.
- Presentación de errores HTTP 422 en JavaScript.
- Autenticación insuficiente de ActiveMQ.
- Ausencia de autenticación en MongoDB.
- Permisos excesivos de las credenciales de integración.
- Referencias de las auditorías al contenedor Auth.
- Advertencia de Vault por el uso de identificadores personalizados.

Las correcciones se contrastaron mediante nuevas ejecuciones.

Las causas exactas de algunas interrupciones transitorias de conectividad no fueron determinadas.

El historial de incidencias y los reportes originales se mantienen disponibles para revisión.

## 11. Indicadores

### Cobertura de diseño

Las matrices identifican 13 requisitos y sus referencias a criterios y pruebas.

La cobertura completa de criterios debe calcularse mediante la conciliación individual de cada requisito.

### Ejecución del plan

La ejecución se calcula dividiendo las pruebas ejecutadas, aprobadas y fallidas, por las pruebas planificadas.

Los casos bloqueados o no ejecutados deben mantenerse diferenciados.

### Aprobación observada

Los últimos resultados de los nueve conjuntos registran 88 comprobaciones aprobadas y ninguna fallida.

La aprobación observada en ese conjunto consolidado es del 100 por ciento.

Este resultado no representa todas las ejecuciones históricas ni la cobertura completa del sistema.

### Logro demostrado

El logro demostrado se determina mediante requisitos respaldados por sus criterios, ejecuciones y evidencias correspondientes.

No se equipara automáticamente con la aprobación de las suites.

La conciliación definitiva queda registrada en las matrices y el consolidado de validación.

## 12. Limitaciones

- El despliegue corresponde a un entorno local.
- Vault opera en modo de desarrollo.
- Las comunicaciones internas no utilizan TLS.
- Los pagos son simulados.
- El correo DEMO no acredita entrega externa.
- Los comprobantes no constituyen documentos tributarios.
- El radio de despacho se calcula mediante distancia aproximada en línea recta.
- La disponibilidad no representa reservas cuantitativas de inventario.
- La mensajería no garantiza entrega transaccional en todos los escenarios.
- La validación móvil utiliza emulación.
- Las compras visuales finales utilizaron el mismo cliente.
- La instalación independiente debe comprobarse antes de publicar la versión definitiva.

La ausencia de gRPC y de un servicio analítico independiente se fundamenta en ADR_Analitica_y_Comunicacion.md.

## 13. Conclusión

Los resultados respaldan la integración de los componentes de Tokyo Noodles y la continuidad de sus operaciones después de fortalecer la infraestructura.

Las pruebas demostraron restricciones de acceso, conservación de registros, idempotencia, validación de límites y recuperación de mensajería.

La comparación anterior y posterior a las modificaciones permitió verificar mejoras concretas en Vault, MongoDB y ActiveMQ.

La aplicación mantiene las limitaciones propias de un entorno local y no se presenta como una implementación certificada para producción.

La versión definitiva deberá incluir el código correspondiente, instrucciones de instalación reproducibles, resultados originales, matrices de trazabilidad y material audiovisual complementario.

## Actualización de validación complementaria

Se incorporan los resultados posteriores del [cierre complementario](CIERRE_COMPLEMENTARIO_E3.md), incluyendo sus evidencias, incidencias y limitaciones.

Los resultados actualizados complementan las ejecuciones históricas descritas en este documento. Para el estado técnico de cierre se deben consultar las matrices actualizadas y el informe complementario.

## Ampliación final TLS

La ejecución 20261208_220726 acredita 87 controles
aprobados en el entorno HTTPS local.

Se mantienen separados los resultados históricos
y las pruebas posteriores de transporte.

- [Cierre de validación](CIERRE_TLS.md)
- [Guía reproducible](GUIA_TLS.md)
