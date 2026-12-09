# Continuidad de seguridad de infraestructura

Los procedimientos siguientes son propuestas pendientes.

## Vault

1. Migrar desde el modo desarrollo a una configuración persistente.
2. Configurar un listener TLS con certificado para vault.
3. Montar el certificado y clave con acceso restringido.
4. Actualizar VAULT_ADDR y VAULT_CACERT.
5. Incorporar la CA a la confianza de HTTPX.
6. Revalidar lectura autorizada, rechazo de escritura y CA inválida.

## MongoDB

1. Respaldar y comprobar restauración de los datos.
2. Generar certificados compatibles con MongoDB.
3. Configurar net.tls.mode en requireTLS.
4. Montar certificados y CA.
5. Adaptar PyMongo, Motor, mongosh e inicializadores.
6. Revalidar roles, persistencia y rechazo de conexiones sin TLS.

## ActiveMQ

1. Configurar un conector STOMP sobre TLS.
2. Preparar almacenes de claves y confianza.
3. Adaptar productor y consumidor para verificar el broker.
4. Conservar autenticación y permisos.
5. Rechazar conexiones sin TLS.
6. Repetir publicación, consumo, recuperación y deduplicación.

## Frontend

Configurar TLS en Apache y verificar su certificado
desde Nginx.

## Producción

Gestionar rotación, revocación y protección de claves.
Revisar exposición de puertos, secretos, respaldos,
observabilidad, capacidad y disponibilidad.

La CA de desarrollo no debe reutilizarse en producción.
