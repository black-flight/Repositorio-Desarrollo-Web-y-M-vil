# Protocolos ampliados E3 — versión simplificada

| ID | Precondición | Procedimiento | Esperado | Evidencias necesarias |
|---|---|---|---|---|
| M01 | Docker arriba, usuario registrado y token | Crear pedido desde carrito, observar `POST /api/orders` y `X-Operacion` | Correlación mediante X-Operacion entre respuesta, servicios y persistencia | Network depurado, logs por ID, lectura Mongo |
| M02 | Pedido de prueba pendiente, cuenta admin | Confirmar pago; ver `event_status`, cola ActiveMQ, registro de consumer; parar broker y reintentar | Evento `order.paid` solo tras pago; 1 recepción lógica por `event_id`; caída no elimina pedido | pagos+orders+eventos Mongo, logs broker y consumer |
| M03 | Cuenta con email ficticio o proveedor HTTP | Crear cuenta; solicitar/introducir código; comparar modo demo y HTTP | DEMO no marca `correo_verificado`; HTTP solo con código entrado y API aceptada marca verificado | `notifications`, perfil de cliente y evidencia email externa SOLO si real |
| M04 | Browser PC + móvil emulado | Repetir login, menú, carrito, mensajes de error en ambos | Acciones y mensajes visibles en los viewports registrados | Capturas con dimensiones y versión |
| M05 | Cuenta logueada | Crear dos POST simultáneos con mismo `codigo_compra`, luego payload distinto | Un solo `ORD` y HTTP 200/201, diferente 409 | RUN pruebas script, consulta única Mongo |
| M06 | Admin y usuario normal | Intentar modificar producto, ver pedido ajeno, confirmar pago demo | Acceso denegado por servidor; ningún cambio indebido | respuestas 403 + inspección Mongo |
| M07 | Compra real confirmada en modo prueba | Consultar comprobante y reporte por período | Comprobante no tributario, reporte suma ventas del período | recibo, consulta y Mongo |
| M08 | GraphQL privado | Consulta `resumenPedido` a través de Gateway, exceso de tamaño o consulta no permitida | Agregación autorizada, errores no aparentan datos completos | Network + servicio Node + Orders/Inventory |

Para cada protocolo completar antes/después: R/CA/P/RUN/E, versión/commit, fecha/hora, navegador, viewport, rol, datos ficticios, solicitud, resultado esperado, observado, estado APROBADA/FALLIDA/BLOQUEADA/NO EJECUTADA, limitaciones, responsable y restauración. En caso de fallo, abrir INC con causa (hipótesis o confirmada), commit de corrección, nueva ejecución y regresión. No inventar resultados.

**Restauración:** `docker compose down -v` solo en entorno de prueba tras respaldo de registros; recrear `.env` si se requieren credenciales nuevas y documentarlo. El pago demo no acredita proveedor real y la recepción SMTP ya no existe (se utiliza REST o bitácora ficticia).


## Preparación y reproducción

**Versión técnica de referencia:** 1a5847e721369fa123edfd497330e13abd2075bb

Trabajar desde la raíz del repositorio con Docker Desktop, contenedores Linux, Python 3.14, Node.js y navegador actualizado.

    py -3.14 backend/scripts/init_local_env.py
    docker compose config --quiet
    docker compose up -d --build
    docker compose ps -a
    py -3.14 -m pip install httpx==0.28.1
    py -3.14 backend/scripts/preflight_e3.py

Comprobar MongoDB healthy, inicializadores con código 0 y preflight 5/5.

Las contraseñas locales de los usuarios de prueba se encuentran en las variables AUTH_PASSWORD_ANA, AUTH_PASSWORD_PEDRO y AUTH_PASSWORD_ERNESTO del archivo .env. No incorporar sus valores a las evidencias.

### Suites automatizadas

    py -3.14 backend/pruebas/ejecutar_integracion_e3_cliente_nuevo.py
    py -3.14 backend/pruebas/pruebas_ampliadas_e3.py
    node frontend/tests/api-client.test.js

    docker compose --profile auditoria up -d mongo-audit

    py -3.14 backend/pruebas/auditoria_seguridad_e3.py
    py -3.14 backend/pruebas/auditoria_limites_e3.py
    py -3.14 backend/pruebas/auditoria_recuperacion_e3.py
    py -3.14 backend/pruebas/auditoria_registro_compensacion.py
    py -3.14 backend/pruebas/auditoria_graphql_real.py

Las suites solicitan las credenciales locales cuando corresponde.

Las auditorías de registro y GraphQL utilizan el proyecto tokyo-noodles-e3.

Para reproducir GraphQL con datos nuevos, crear un pedido propio de ana y otro perteneciente a un usuario diferente. Ajustar las constantes PEDIDO y PEDIDO_AJENO en una copia de trabajo del script.

### Catálogo R01

Abrir el menú y comprobar la consulta normal.

Para reproducir el estado vacío de forma controlada, ejecutar en la consola del navegador:

    const catalogoOriginal = TokyoAPI.getCatalog;
    try {
        TokyoAPI.getCatalog = async () => ({products: []});
        await cargarCatalogo();
    } finally {
        TokyoAPI.getCatalog = catalogoOriginal;
    }

Comprobar el mensaje de catálogo vacío. Recargar la página para recuperar la consulta normal.

Para comprobar la indisponibilidad real:

    docker compose stop inventory

Recargar el menú y registrar el mensaje de error.

    docker compose start inventory

Esperar la disponibilidad y comprobar nuevamente el catálogo.

### Registro R02

Con mongo-audit disponible, ejecutar la auditoría de compensación. El procedimiento utiliza una identidad ficticia, detiene Clients, comprueba la reversión y repite el registro tras recuperar el servicio.

### GraphQL R09

Ejecutar la auditoría con Orders e Inventory disponibles. Verificar autorización, límites, respuesta ante indisponibilidad y recuperación.

### Interfaz R13

Utilizar las dimensiones 390 x 844 y 918 x 768 mediante DevTools. Comprobar catálogo, inicio de sesión inválido y válido, carrito y ausencia de desbordamiento en las pantallas evaluadas.

### Rendimiento

    py -3.14 backend/pruebas/prueba_carga.py

Utilizar una cuenta ficticia y un pedido disponible. Mantener 160 solicitudes, concurrencia 6 y los cuatro grupos de lectura. Comparar p95, solicitudes por segundo y errores con los umbrales del informe técnico.

### Recuperación

Si una interrupción impide la recuperación automática:

    docker compose start clients inventory orders activemq
    docker compose ps -a
    py -3.14 backend/scripts/preflight_e3.py
    docker compose --profile auditoria rm --stop --force mongo-audit

### Instalación independiente

Detener la instalación principal con docker compose down, sin eliminar volúmenes.

Utilizar una copia separada del repositorio, generar su propio .env y ejecutar:

    $env:COMPOSE_PROJECT_NAME = "tokyo-noodles-limpio"
    docker compose up -d --build
    docker compose ps -a
    py -3.14 backend/scripts/preflight_e3.py

Repetir las suites comparables. Los scripts con nombre de proyecto fijo deben ejecutarse en el proyecto que indican.

Al terminar, detener la instalación independiente desde su directorio y retirar la variable COMPOSE_PROJECT_NAME antes de volver al proyecto principal.

Restablecer la instalación principal y comprobar conectividad y persistencia.

No utilizar down -v sobre la instalación principal.

## Referencias

- [Inventario de pruebas](INVENTARIO_PRUEBAS_FINAL.csv)
- [Registro de ejecuciones](REGISTRO_EJECUCIONES_E3.md)
- [Índice de evidencias](INDICE_EVIDENCIAS_FINAL.md)
- [Informe técnico](../../README.md)
