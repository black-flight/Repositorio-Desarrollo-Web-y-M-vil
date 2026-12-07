# Tokyo Noodles

Plataforma web para la gestión de pedidos, clientes, productos y operaciones comerciales de un restaurante especializado en comida japonesa.

## Funcionalidades

### Clientes

- Consulta del menú y promociones.
- Registro e inicio de sesión.
- Gestión del perfil personal.
- Carrito de compras.
- Pedidos con retiro en local o despacho a domicilio.
- Solicitudes de pago simulado.
- Historial y seguimiento de pedidos.
- Comprobantes comerciales.

### Administración

- Gestión del catálogo y disponibilidad.
- Consulta de pedidos.
- Confirmación de pagos simulados.
- Actualización de estados de preparación.
- Reportes de ventas.

## Tecnologías

| Área | Tecnologías |
| :--- | :--- |
| Frontend | PHP, HTML, CSS, JavaScript, Bootstrap |
| Backend | Python, FastAPI, Node.js, Express |
| Consultas | REST, GraphQL, Apollo Server |
| Persistencia | MongoDB |
| Seguridad | HashiCorp Vault |
| Mensajería | Apache ActiveMQ, STOMP |
| Infraestructura | Docker, Docker Compose |

## Arquitectura

El frontend se comunica con un API Gateway que centraliza el acceso a los servicios comerciales.

Auth Service administra usuarios, roles y sesiones.

Inventory, Clients, Orders y Payments mantienen las operaciones de negocio.

GraphQL Gateway integra pedidos y disponibilidad de productos.

ActiveMQ permite publicar eventos que son procesados por un consumidor independiente.

MongoDB conserva los registros persistentes y Vault administra los secretos de integración utilizados por Gateway.

Los diagramas se encuentran en docs/arquitectura.

## Estructura

```text
frontend/
backend/
    api-gateway/
    auth-service/
    inventory/
    clients/
    orders/
    payments/
    graphql-gateway/
    mensajeria/
    common/
    domain/
    pruebas/
    scripts/
docs/
compose.yaml
compose.override.yaml
Dockerfile.frontend
Dockerfile.python
Dockerfile.graphql
requirements.txt
.env.example
.gitignore
.dockerignore
```

## Requisitos

- Docker Desktop con contenedores Linux.
- Docker Compose.
- Python 3.14 para los scripts locales.
- Node.js para las pruebas JavaScript.
- Git.
- Navegador web actualizado.
- Conexión a Internet durante la construcción inicial.

## Instalación

Abrir PowerShell en la carpeta raíz del proyecto.

### Configurar el entorno

```powershell
py -3.14 backend/scripts/init_local_env.py
```

El script utiliza .env.example para generar credenciales locales.

Si el archivo .env ya existe, conserva su configuración.

### Iniciar los servicios

```powershell
docker compose config --quiet
docker compose up -d --build
docker compose ps -a
```

Los servicios vault-init y mongo-init realizan tareas de inicialización y deben finalizar con código de salida 0.

MongoDB debe alcanzar el estado healthy.

### Acceso

| Componente | Dirección |
| :--- | :--- |
| Aplicación | http://127.0.0.1:8080 |
| API Gateway | http://127.0.0.1:8000/docs |
| Vault | http://127.0.0.1:8200 |
| ActiveMQ | http://127.0.0.1:8161 |

Las credenciales locales se encuentran en .env.

No deben compartirse ni incorporarse al repositorio.

### Detener la aplicación

```powershell
docker compose down
```

Los volúmenes persistentes se conservan.

## Seguridad

### Autenticación y autorización

Las contraseñas se almacenan mediante PBKDF2-HMAC-SHA256 con salt.

Las sesiones utilizan tokens opacos con expiración, introspección y revocación.

Las operaciones protegidas comprueban roles y propiedad de los recursos.

### Vault

Gateway utiliza un token generado automáticamente por Vault.

La política de acceso restringe las operaciones a la lectura de la ruta de secretos autorizada.

El token se almacena en un archivo privado montado en modo de solo lectura.

La credencial raíz no se entrega a Gateway.

El token restringido dispone de una vigencia configurada de 168 horas.

Para regenerarlo con Vault disponible:

```powershell
docker compose run --rm --no-deps vault-init
```

### MongoDB

La base de datos exige autenticación.

Los microservicios utilizan usuarios independientes con permisos diferenciados por colección.

MongoDB no publica su puerto directamente al anfitrión.

### ActiveMQ

El broker exige credenciales válidas para establecer conexiones STOMP.

Los eventos se conservan mediante un volumen persistente.

El consumidor utiliza identificadores únicos para evitar registros duplicados.

### Archivos privados

Los siguientes archivos y directorios no deben publicarse:

- .env y archivos con credenciales.
- Tokens y claves privadas.
- Respaldos privados.
- Bases de datos locales.
- Registros con información sensible.
- Dependencias descargadas.
- Archivos temporales.

## Flujo de compra

1. El cliente consulta el catálogo.
2. Selecciona productos y cantidades.
3. Inicia sesión y registra el pedido.
4. Orders calcula los importes con precios oficiales.
5. Payments registra la solicitud de pago.
6. Un usuario autorizado confirma el pago simulado.
7. Orders actualiza el estado del pedido.
8. Se publica el evento order.paid.
9. Events Consumer registra su recepción.
10. El cliente consulta el pedido y su comprobante.

## Reglas del negocio

- Los precios se obtienen desde Inventory.
- Los productos deben encontrarse disponibles.
- Las cantidades deben ser válidas.
- Los pedidos utilizan un código de compra para controlar reintentos.
- Los pagos se asocian a un pedido único.
- La confirmación de pagos requiere autorización.
- El despacho considera un radio máximo de 3 kilómetros.
- Los cambios de estado respetan las condiciones del pedido.

## Pruebas

Instalar la dependencia HTTP de los scripts locales.

```powershell
py -3.14 -m pip install httpx==0.28.1
```

### Conectividad

```powershell
py -3.14 backend/scripts/preflight_e3.py
```

### Integración

```powershell
py -3.14 backend/pruebas/ejecutar_integracion_e3_cliente_nuevo.py
py -3.14 backend/pruebas/pruebas_ampliadas_e3.py
```

### Auditorías

Iniciar el servicio independiente de auditoría.

```powershell
docker compose --profile auditoria up -d mongo-audit
```

Ejecutar las pruebas.

```powershell
py -3.14 backend/pruebas/auditoria_seguridad_e3.py
py -3.14 backend/pruebas/auditoria_limites_e3.py
py -3.14 backend/pruebas/auditoria_recuperacion_e3.py
```

Eliminar el contenedor temporal al finalizar.

```powershell
docker compose --profile auditoria rm --stop --force mongo-audit
```

Las auditorías deben ejecutarse con datos ficticios en un entorno controlado.

La auditoría de recuperación interrumpe temporalmente ActiveMQ.

### Cliente JavaScript

```powershell
node frontend/tests/api-client.test.js
```

## Limitaciones

- El despliegue está destinado a desarrollo local.
- Vault funciona en modo de desarrollo.
- Las comunicaciones internas no utilizan TLS.
- Los pagos no realizan cargos bancarios.
- El correo DEMO no acredita entrega externa.
- Los comprobantes son documentos comerciales informativos.
- El radio de despacho utiliza distancia aproximada en línea recta.
- La disponibilidad no representa reservas cuantitativas de inventario.
- El envío de eventos no constituye una confirmación transaccional de consumo.

## Autor

Patricio Frez

Repositorio:

https://github.com/black-flight/Repositorio-Desarrollo-Web-y-M-vil
