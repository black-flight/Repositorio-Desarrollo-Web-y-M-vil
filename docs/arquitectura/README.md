# Arquitectura de Tokyo Noodles

## Diagramas

- [Modelo C4](TokyoNoodles.dsl)
- [Arquitectura simplificada](ARQUITECTURA_SIMPLIFICADA.mmd)

## Vistas

| Vista | Descripcion |
|---|---|
| Contexto | Usuarios y sistemas externos |
| Contenedores | Servicios y dependencias |
| ComponentesGateway | Responsabilidades internas del Gateway |
| DespliegueLocal | Infraestructura Docker Compose |
| FlujoCompra | Pedido, pago DEMO y persistencia |
| FlujoRegistro | Escenario de fallo y compensacion |
| FlujoGraphQL | Consulta agregada y autorizacion |

## Consideraciones

- Los componentes del Gateway representan responsabilidades logicas.
- JavaScript realiza las solicitudes desde el navegador.
- Los servicios privados no publican puertos en el host.
- Vault opera en modo desarrollo.
- MongoDB utiliza autenticacion y permisos por coleccion.
- Vault Init y Mongo Init son tareas de inicializacion.
- Mongo Audit pertenece al perfil opcional de auditoria.
- Los pagos corresponden a una simulacion.
- El correo externo es opcional.
- GraphQL consulta Orders e Inventory.
- Si Inventory falla, GraphQL puede devolver datos parciales.
- Si Orders falla, GraphQL devuelve un error controlado.
- El registro intenta compensar la identidad cuando falla Clients.
- La compensacion no garantiza atomicidad distribuida.
- La arquitectura corresponde a un entorno local de validacion.

## Arquitectura TLS

- [Modelo C4 TLS](TokyoNoodles_TLS.dsl)
- [Diagrama TLS](ARQUITECTURA_TLS.mmd)
- [Decisión arquitectónica](../decisiones/ADR_TLS.md)

El modelo original conserva la topología HTTP histórica.
Nginx constituye el acceso publicado a la aplicación.
Vault y ActiveMQ mantienen sus puertos locales.
El enlace Nginx a Frontend permanece en HTTP privado.
