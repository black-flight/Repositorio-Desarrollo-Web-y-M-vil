# Arquitectura de Tokyo Noodles

## Descripción

Tokyo Noodles utiliza una arquitectura de microservicios orientada a la gestión de clientes, productos, pedidos, pagos y operaciones comerciales.

La aplicación separa la presentación, autenticación, lógica de negocio, persistencia, administración de secretos y comunicación mediante eventos.

## Componentes

| Componente | Tecnología | Responsabilidad |
| :--- | :--- | :--- |
| Frontend | PHP, Bootstrap y JavaScript | Interfaz web responsiva |
| API Gateway | FastAPI y HTTPX | Acceso centralizado a servicios comerciales |
| Auth Service | FastAPI y MongoDB | Identidad, credenciales y sesiones |
| Inventory | FastAPI y MongoDB | Productos, precios y disponibilidad |
| Clients | FastAPI y MongoDB | Perfiles y verificación de correo |
| Orders | FastAPI y MongoDB | Pedidos, estados, totales y ventas |
| Payments | FastAPI y MongoDB | Solicitudes y confirmación de pagos simulados |
| GraphQL Gateway | Express y Apollo Server | Agregación de Orders e Inventory |
| Events Consumer | Python y STOMP | Recepción y deduplicación de eventos |
| MongoDB | MongoDB 7 | Persistencia |
| Vault | HashiCorp Vault 1.20 | Administración de secretos |
| ActiveMQ | Apache ActiveMQ Classic 6.1.7 | Comunicación mediante eventos |

## Despliegue

Los componentes se ejecutan mediante Docker Compose.

La configuración principal se encuentra en compose.yaml.

La configuración complementaria de seguridad se encuentra en compose.override.yaml.

MongoDB y los microservicios de negocio no publican sus puertos directamente al anfitrión.

Las interfaces disponibles localmente son:

| Componente | Dirección |
| :--- | :--- |
| Frontend | http://127.0.0.1:8080 |
| Gateway | http://127.0.0.1:8000 |
| Vault | http://127.0.0.1:8200 |
| ActiveMQ | http://127.0.0.1:8161 |
| STOMP | 127.0.0.1:61613 |

La exposición de Vault y ActiveMQ está restringida a la interfaz local del anfitrión.

Esta configuración no constituye aislamiento completo entre todos los contenedores.

## Identidad y autorización

Auth Service almacena las contraseñas mediante PBKDF2-HMAC-SHA256 con salt.

Las sesiones utilizan tokens opacos con expiración y mecanismos de revocación.

Gateway consulta Auth Service mediante introspección.

Las operaciones protegidas comprueban identidad, roles y propiedad de recursos.

Los roles principales son user, staff y admin.

Las restricciones de la interfaz se complementan con controles en el backend.

## Administración de secretos

Vault almacena secretos de integración mediante KV v2.

El servicio vault-init configura los secretos y la política gateway-read.

Vault genera automáticamente un token restringido para Gateway.

La política autoriza la lectura de secret/data/gateway.

Gateway no recibe el token raíz.

El token restringido se almacena en un archivo privado con permisos 600 dentro del volumen vault_gateway_token.

El volumen se monta en modo de solo lectura para Gateway.

La credencial tiene una vigencia configurada de 168 horas.

El token puede regenerarse mediante vault-init.

Cada microservicio recibe una selección de las variables necesarias para sus operaciones.

Los secretos de integración compartidos se conservan únicamente donde son necesarios.

## Persistencia y permisos

MongoDB utiliza la base de datos tokyo_noodles_eval2.

La autenticación es obligatoria.

El servicio mongo-init configura los usuarios y roles personalizados.

| Usuario | Colecciones autorizadas |
| :--- | :--- |
| tokyo_auth | auth_users, auth_sessions |
| tokyo_inventory | products |
| tokyo_clients | clients, email_verifications, inserción en notifications |
| tokyo_orders | orders |
| tokyo_payments | payments, inserción en notifications |
| tokyo_events | events_consumed |
| tokyo_audit | Lectura de la base y actualización de auth_sessions |

La administración de MongoDB utiliza una cuenta independiente.

El servicio mongo-audit pertenece al perfil de auditoría y no forma parte de la ejecución comercial habitual.

Su permiso de actualización de sesiones permite comprobar escenarios de expiración inducida.

Debe utilizarse exclusivamente en un entorno controlado.

El volumen mongo_data conserva los registros persistentes.

## Pedidos e idempotencia

Orders obtiene los precios oficiales y disponibilidad desde Inventory.

Los importes se calculan en el backend.

Cada pedido utiliza un codigo_compra asociado al cliente.

Un índice único permite controlar la creación concurrente de pedidos.

La huella del contenido permite detectar el uso del mismo código para una solicitud diferente.

Los reintentos válidos recuperan el pedido existente.

Los reintentos con contenido incompatible reciben HTTP 409.

Payments mantiene una solicitud de pago única por pedido.

## Pagos

La integración de pagos funciona en modalidad simulada.

La confirmación requiere una identidad administrativa autorizada.

Payments solicita a Orders la actualización protegida del pedido.

La persistencia del pago y el pedido no depende de que ActiveMQ esté disponible.

No existe una integración bancaria real.

## GraphQL

GraphQL Gateway proporciona la consulta resumenPedido.

La consulta combina el pedido registrado en Orders con la disponibilidad actual de Inventory.

Gateway valida la identidad y reenvía la operación mediante una credencial interna.

GraphQL aplica controles sobre propiedad, tamaño, profundidad y cantidad de campos.

La agregación está disponible desde el carrito de compras.

Los errores de las dependencias se representan como errores de consulta.

## Mensajería

Orders publica el evento order.paid después de confirmar el pago.

ActiveMQ exige credenciales válidas para las conexiones STOMP.

Events Consumer registra los eventos recibidos en MongoDB.

La unicidad de event_id evita duplicar registros de consumo.

ActiveMQ utiliza un volumen persistente dedicado.

El campo event_published representa el registro de envío del publicador.

No constituye un acuse transaccional de consumo.

Si ActiveMQ no está disponible, el pago se conserva y el fallo de publicación queda registrado.

La recuperación permite reintentar la publicación mediante una operación autorizada.

## Correo y comprobantes

Clients administra los códigos y estados de verificación de correo.

Payments registra notificaciones relacionadas con el comprobante comercial.

Cuando no existe un proveedor externo configurado, se utiliza la modalidad DEMO.

Esta modalidad no acredita entrega de correo ni existencia del buzón.

El comprobante comercial es informativo y no constituye una boleta tributaria.

## Despacho

Orders valida un radio máximo de 3 kilómetros mediante una aproximación de distancia en línea recta.

Las coordenadas deben ser válidas y finitas.

La comparación con el límite se realiza antes del redondeo de la distancia.

No se utiliza geocodificación ni cálculo de rutas viales.

## Trazabilidad

El identificador X-Operacion permite correlacionar solicitudes HTTP y registros de servicios.

Gateway registra la lectura de secretos y la introspección.

Orders y Payments registran las operaciones de persistencia.

El evento order.paid conserva el identificador de operación.

Events Consumer registra la recepción y persistencia del evento.

Las evidencias de trazabilidad se encuentran en docs/evaluacion/evidencias.

## Decisiones de arquitectura

REST se utiliza para las operaciones comerciales.

GraphQL se utiliza para consultas agregadas.

STOMP se utiliza para la comunicación mediante eventos.

Los reportes de ventas se obtienen desde Orders y MongoDB.

No se incorpora gRPC ni un servicio analítico independiente porque las necesidades actuales no justifican su complejidad.

La decisión se encuentra documentada en docs/decisiones/ADR_Analitica_y_Comunicacion.md.

## Limitaciones

Vault opera en modo de desarrollo y requiere inicialización después de perder su estado en memoria.

Las comunicaciones internas no utilizan TLS.

La autorización del broker no está diferenciada por cola.

La cuenta de auditoría dispone de permisos amplios de lectura y debe mantenerse fuera de la ejecución comercial habitual.

No existe garantía de entrega transaccional de eventos ante todos los escenarios de fallo.

El despliegue está destinado a desarrollo y validación local.

## Actualización TLS

La descripción precedente conserva la topología HTTP.
El despliegue TLS incorpora Nginx y protege las
comunicaciones HTTP de los servicios de negocio.

- [Modelo C4 actualizado](../arquitectura/TokyoNoodles_TLS.dsl)
- [Diagrama TLS](../arquitectura/ARQUITECTURA_TLS.mmd)
- [ADR](../decisiones/ADR_TLS.md)
