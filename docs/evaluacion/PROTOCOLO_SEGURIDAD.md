# Protocolo de seguridad de Tokyo Noodles

## Objetivo

Fortalecer la protección de los servicios, las credenciales de integración y la persistencia, conservando las funcionalidades existentes de la plataforma.

## Alcance

* API Gateway.
* Auth Service.
* HashiCorp Vault.
* MongoDB.
* ActiveMQ.
* Inventory.
* Clients.
* Orders.
* Payments.
* GraphQL Gateway.
* Frontend.

## Línea base

La referencia del repositorio corresponde al commit aa8a184.

La copia local incorpora modificaciones posteriores que todavía no se encuentran versionadas, incluyendo auditorías, correcciones y registros de funcionamiento.

Las evidencias anteriores se conservan como registros históricos.

## Controles de aceptación

| ID | Control | Resultado esperado |
| :--- | :--- | :--- |
| SEG01 | Protección de credenciales | Los archivos privados quedan excluidos del repositorio y de las imágenes Docker. |
| SEG02 | Distribución de secretos | Cada servicio recibe únicamente las credenciales necesarias para su funcionamiento. |
| SEG03 | Permisos de Vault | El Gateway puede consultar sus secretos, pero no modificarlos ni acceder a rutas no autorizadas. |
| SEG04 | Comunicación interna | Los servicios rechazan solicitudes sin credenciales válidas. |
| SEG05 | Persistencia protegida | MongoDB exige autenticación y restringe el acceso según los permisos asignados. |
| SEG06 | Identidad | Las sesiones inválidas, expiradas o revocadas son rechazadas. |
| SEG07 | Autorización | Los usuarios no pueden acceder a operaciones o recursos que excedan sus permisos. |
| SEG08 | Mensajería | El broker rechaza conexiones con credenciales incorrectas. |
| SEG09 | Recuperación | Los fallos de comunicación se gestionan sin producir modificaciones indebidas. |
| SEG10 | Regresión | Las funcionalidades existentes continúan operando después de los cambios. |
| SEG11 | Reproducción | El sistema puede iniciarse utilizando una configuración local nueva. |
| SEG12 | Protección de evidencias | Los registros compartidos no contienen credenciales ni información sensible. |

## Prioridades

### Crítica

* Exposición de credenciales.
* Acceso no autorizado.
* Suplantación de identidad.
* Modificaciones indebidas de pedidos y pagos.

### Alta

* Permisos excesivos.
* Acceso directo a servicios privados.
* Acceso no autorizado a MongoDB.
* Recuperación de dependencias.
* Duplicación de operaciones.

### Media

* Configuración del entorno local.
* Organización de registros.
* Claridad de los mensajes de error.

## Procedimiento

1. Registrar el estado inicial de los servicios.
2. Identificar la versión utilizada.
3. Aplicar los cambios de configuración.
4. Comprobar el inicio de los componentes.
5. Ejecutar las pruebas de seguridad.
6. Ejecutar las pruebas de integración existentes.
7. Repetir los recorridos afectados desde la interfaz.
8. Verificar los registros persistentes.
9. Documentar los resultados y las incidencias.
10. Repetir las pruebas después de cada corrección.

## Recorridos críticos

### RC01. Catálogo

Consulta de productos, disponibilidad, tratamiento de errores y recuperación de Inventory.

### RC02. Identidad y acceso

Registro, autenticación, consulta de recursos propios, rechazo de recursos ajenos, expiración y revocación de sesiones.

### RC03. Compra

Creación de pedidos, cálculo de precios, control de duplicados, solicitud de pago, confirmación autorizada, mensajería y consulta posterior.

Cada recorrido contempla escenarios exitosos, rechazos, límites y recuperación cuando corresponda.

Los identificadores existentes de requisitos y pruebas se mantienen en las matrices originales.

## Registros

Cada ejecución debe identificar:

* Versión del código.
* Fecha y hora.
* Entorno.
* Cuenta y rol utilizados.
* Condiciones iniciales.
* Resultado esperado.
* Resultado observado.
* Identificador de operación.
* Evidencias relacionadas.
* Estado de la prueba.

Los estados posibles son aprobado, fallido, bloqueado y no ejecutado.

## Condiciones de prueba

Las pruebas utilizan cuentas y datos ficticios en un entorno local.

Los recorridos críticos deben repetirse desde condiciones iniciales controladas, utilizando escritorio y móvil.

Los resultados anteriores se conservan sin modificaciones.

Las credenciales no deben aparecer en capturas, registros ni demostraciones.

## Restauración

Los datos originales deben conservarse antes de realizar cambios de infraestructura.

Las pruebas que requieran eliminar volúmenes se ejecutarán exclusivamente sobre entornos descartables.

## Cierre

Los controles se consideran aprobados únicamente cuando existe evidencia suficiente de su ejecución.

Las limitaciones y los resultados pendientes deben permanecer registrados.

## Transporte TLS

- [Guía de instalación y pruebas](GUIA_TLS.md)
- [Resultados](CIERRE_TLS.md)
- [Continuidad de infraestructura](CONTINUIDAD_TLS_INFRAESTRUCTURA.md)
