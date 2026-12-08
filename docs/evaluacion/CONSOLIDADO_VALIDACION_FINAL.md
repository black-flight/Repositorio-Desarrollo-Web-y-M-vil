# Consolidado de validación de Tokyo Noodles

> Registro histórico correspondiente al 3 de diciembre de 2026. Consultar el [informe técnico final](../../README.md) para los resultados posteriores.

## Identificación

- Proyecto: Tokyo Noodles.
- Fecha de ejecución: 3 de diciembre de 2026.
- Sistema operativo: Windows.
- Navegador: Brave.
- Python: 3.14.
- Node.js local: 22.15.0.
- Docker Engine: 29.9.3.
- Docker Compose: 5.7.0.
- MongoDB: 7.
- HashiCorp Vault: 1.20.
- ActiveMQ Classic: 6.1.7.
- Referencia inicial del repositorio: aa8a184.
- Estado al momento de esta ejecución: anterior a la publicación definitiva.

## Objetivo

Comprobar la continuidad funcional de Tokyo Noodles después de fortalecer los mecanismos de autenticación, autorización, administración de secretos y persistencia.

## Mejoras implementadas

- Distribución selectiva de variables de entorno.
- Separación del token raíz de Vault.
- Generación automática del token de Gateway.
- Política de lectura restringida en Vault.
- Almacenamiento privado del token con permisos 600.
- Montaje de credenciales de solo lectura en Gateway.
- Autenticación obligatoria en MongoDB.
- Usuarios y permisos diferenciados por colección.
- Autenticación obligatoria en ActiveMQ.
- Volumen persistente para ActiveMQ.
- Cuenta independiente de auditoría.
- Rotación de secretos internos.
- Conservación de los datos existentes.

## Resultados automatizados

| Conjunto | Aprobadas | Fallidas | Bloqueadas |
| :--- | :---: | :---: | :---: |
| Vault | 8 | 0 | 0 |
| MongoDB y ActiveMQ | 7 | 0 | 0 |
| Conectividad | 5 | 0 | 0 |
| Integración principal | 14 | 0 | 0 |
| Suite ampliada | 24 | 0 | 0 |
| Seguridad | 11 | 0 | 0 |
| Límites | 7 | 0 | 0 |
| Recuperación | 4 | 0 | 0 |
| Persistencia visual | 8 | 0 | 0 |
| Total | 88 | 0 | 0 |

El total corresponde a la suma de los últimos resultados observados de cada conjunto de pruebas.

Los conjuntos pueden contener comprobaciones relacionadas o repetidas.

La auditoría de infraestructura de siete controles corresponde a la configuración anterior a la última rotación de secretos.

El resultado no representa la cobertura completa del código ni incluye las ejecuciones históricas fallidas o bloqueadas.

La regresión del cliente JavaScript verificó adicionalmente siete solicitudes mediante respuestas simuladas y la representación de errores HTTP 422.

## Evidencias automatizadas

Los archivos se encuentran en la carpeta evidencias.

| Conjunto | Archivo |
| :--- | :--- |
| Vault | SEG_VAULT_FINAL_20261203_211428.txt |
| Infraestructura | SEG_INFRAESTRUCTURA_20261203_194424.txt |
| Conectividad | preflight_20261203_211704.json |
| Integración | run_e3_20261203_211708.json |
| Suite ampliada | run_ampliada_20261203_211935.json |
| Seguridad | run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json |
| Límites | run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json |
| Recuperación | run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json |
| Frontend | regresion_frontend_20261203_212739.txt |
| Persistencia visual | PERSISTENCIA_VISUAL_20261203_214829.txt |

## Recorridos desde el navegador

### Escritorio

- Pedido: ORD-087457C9D2D5.
- Pago: PAY-A0D182291F5A.
- Cliente: USR-951352087.
- Productos: Soukai y Veggie Miso Especial.
- Cantidad: una unidad de cada producto.
- Modalidad: retiro.
- Total: 24910 CLP.
- Estado final del pedido: listo.
- Estado del pago: pagado.
- Evento consumido: ORDER_PAID:ORD-087457C9D2D5.
- Identificador de operación del evento: df3ddbfd-1539-4f72-b0b3-fde0f342639a.

Se observó la consulta del catálogo, creación del pedido, solicitud de pago, resumen GraphQL, confirmación administrativa, actualización de estado y consulta del comprobante.

Las solicitudes de creación del pedido y del pago devolvieron HTTP 201.

La consulta GraphQL, confirmación del pago y consultas posteriores devolvieron HTTP 200.

### Móvil

- Dimensiones emuladas: 390 x 844.
- Pedido: ORD-2881799A1C5C.
- Pago: PAY-1E2459B53878.
- Cliente: USR-951352087.
- Producto: Shio Ramen.
- Cantidad: una unidad.
- Modalidad: retiro.
- Total: 13800 CLP.
- Estado final del pedido: pagado.
- Estado del pago: pagado.
- Evento consumido: ORDER_PAID:ORD-2881799A1C5C.
- Identificador de operación del evento: d8054fb7-5c90-41cd-9481-2a050a9196a0.

Se observó la adaptación del catálogo, gestión administrativa y comprobante comercial mediante emulación móvil de Brave.

### Conciliación

Ambos pedidos fueron consultados directamente en MongoDB mediante una cuenta independiente de auditoría.

Se comprobó la existencia del pedido, asociación con el pago confirmado, estado posterior al pago y existencia de un único evento consumido por pedido.

Los ocho controles fueron aprobados.

Las dos compras corresponden a operaciones diferentes realizadas con el mismo cliente. No se presentan como recorridos efectuados con cuentas independientes.

Las fechas almacenadas por el backend utilizan UTC. Por este motivo, algunas operaciones realizadas durante la noche del 3 de diciembre aparecen registradas con fecha 4 de diciembre.

## Seguridad de infraestructura

### Vault

La lectura autorizada devolvió HTTP 200.

Las operaciones de escritura, acceso administrativo y acceso anónimo devolvieron HTTP 403.

El token raíz no se encuentra disponible en las variables de entorno de Gateway.

El token de lectura se obtiene desde un archivo privado montado en modo de solo lectura.

### MongoDB

Se comprobó que Orders puede consultar pedidos, pero no puede consultar usuarios de Auth.

Las conexiones anónimas y las contraseñas incorrectas fueron rechazadas.

Antes y después de la migración se contabilizaron 35 pedidos existentes.

La comprobación de cantidad permite acreditar la conservación observada de registros, pero no constituye una comparación íntegra de todos los documentos.

### ActiveMQ

Antes de la intervención, las conexiones STOMP con credenciales incorrectas y sin credenciales eran aceptadas.

Después de configurar la autenticación, ambas conexiones fueron rechazadas.

Las conexiones con credenciales válidas continuaron funcionando.

## Recuperación de servicios

La auditoría de recuperación comprobó el comportamiento del sistema durante la interrupción de ActiveMQ.

- Pedido utilizado: ORD-62D6E688C2AD.
- Total: 13800 CLP.
- El pago permaneció confirmado durante la interrupción.
- El publicador registró el fallo de comunicación.
- Después de recuperar ActiveMQ se observó el consumo del evento.
- Un reintento posterior no produjo registros duplicados.

El reporte comercial consultado en esa ejecución coincidió con la lectura independiente de MongoDB.

Se observaron tres pedidos pagados por un total de 41400 CLP durante el período consultado.

Este resultado pertenece al momento de ejecución de la auditoría y puede variar al incorporar nuevas compras.

## Incidencias y correcciones

| Incidencia | Acción | Resultado |
| :--- | :--- | :--- |
| Motor Docker no disponible | Inicio de Docker Desktop | Recuperado |
| Descarga de imágenes agotó el tiempo de conexión | Uso temporal de imágenes locales y descarga posterior | Recuperado |
| Gateway sin respuesta durante el arranque | Repetición del preflight | 5 de 5 aprobadas |
| GraphQL devolvió HTTP 502 | Comprobación interna y repetición de integración | 14 de 14 aprobadas |
| Token personalizado de Vault generó advertencia criptográfica | Generación automática del token mediante Vault | 8 de 8 aprobadas |
| ActiveMQ aceptaba conexiones anónimas | Configuración de autenticación | Conexiones no autorizadas rechazadas |
| MongoDB carecía de autenticación | Usuarios y permisos diferenciados | Controles aprobados |
| Auditorías bloqueadas por referencia a Auth | Uso de una cuenta independiente | 22 de 22 aprobadas |
| MongoDB presentó estado unhealthy durante el despliegue | Comprobación posterior de salud y conectividad | Healthy |

Las incidencias transitorias de conectividad no tienen una causa raíz completamente demostrada.

Los registros originales fallidos y bloqueados se conservan para mantener el historial de ejecución.

## Limitaciones

- El despliegue está destinado a desarrollo local.
- Vault funciona en modo de desarrollo.
- El token restringido de Vault requiere regeneración al expirar.
- Las comunicaciones internas no utilizan TLS.
- Los pagos son simulados.
- El correo DEMO no demuestra entrega externa.
- El comprobante comercial no tiene carácter tributario.
- La distancia de despacho es aproximada y no representa una ruta vial.
- La recepción de eventos se comprueba mediante MongoDB.
- El campo event_status no constituye una confirmación transaccional de consumo.
- La prueba móvil utiliza emulación y no un dispositivo físico.
- Los resultados no garantizan ausencia de defectos fuera de los escenarios ejecutados.

## Comprobaciones pendientes de cierre

- Conciliación definitiva de requisitos, criterios y evidencias.
- Correlación de los identificadores de operación con los registros correspondientes.
- Revisión de los mensajes de consola del navegador.
- Verificación de una instalación independiente.
- Confirmación de la versión publicada.
- Registro del video complementario.

## Conclusión

Las ejecuciones observadas respaldan la integración de los servicios y la continuidad de las operaciones comerciales después del fortalecimiento de la infraestructura.

Se comprobaron escenarios exitosos, rechazos de acceso, validaciones de límites, persistencia, idempotencia y recuperación de mensajería.

Las mejoras reducen la exposición de secretos y restringen el acceso a los componentes internos.

La instalación independiente y la conciliación definitiva de evidencias deben completarse antes de cerrar la versión publicada.

## Actualizacion de cierre y reproducibilidad

Consultar [Cierre de validacion](CIERRE_VALIDACION_E3.md)
para los indicadores finales, resultados comparativos,
incidencias, limitaciones y evidencias de recuperacion.

La instalacion independiente reprodujo 65/65 controles
de las seis suites comparables.

La recuperacion de la instalacion principal registro
5/5 comprobaciones de conectividad y 8/8 comprobaciones
de persistencia de los pedidos seleccionados.

Los registros anteriores se conservan como historial.

## Actualización de validación complementaria

Se incorporan los resultados posteriores del [cierre complementario](CIERRE_COMPLEMENTARIO_E3.md), incluyendo sus evidencias, incidencias y limitaciones.

Los resultados actualizados complementan las ejecuciones históricas descritas en este documento. Para el estado técnico de cierre se deben consultar las matrices actualizadas y el informe complementario.
