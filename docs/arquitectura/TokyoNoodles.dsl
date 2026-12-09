workspace "Tokyo Noodles" "Arquitectura de la plataforma comercial Tokyo Noodles" {

    !identifiers hierarchical

    model {

        visitante = person "Visitante" "Consulta el catalogo y puede registrarse."
        cliente = person "Cliente" "Gestiona su perfil, pedidos y pagos."
        administrador = person "Administrador" "Gestiona productos, pedidos, pagos DEMO y reportes."
        cocina = person "Personal de cocina" "Gestiona la preparacion de pedidos segun sus permisos."
        operador = person "Operador tecnico" "Configura el entorno y ejecuta verificaciones."

        correo = softwareSystem "API de correo opcional" "Proveedor HTTP externo. Sin configuracion se utiliza el modo DEMO."

        tokyo = softwareSystem "Tokyo Noodles" "Plataforma comercial responsiva con servicios de negocio independientes." {

            tags "SistemaPrincipal"

            frontend = container "Frontend web" "Sirve paginas PHP y recursos web. JavaScript ejecutado en el navegador realiza las solicitudes al API Gateway." "PHP, HTML, CSS, JavaScript, Bootstrap y Apache" {
                tags "Frontend"
            }

            gateway = container "API Gateway" "Punto de entrada HTTP. Aplica autenticacion, autorizacion, CORS, trazabilidad, orquestacion y reenvio de solicitudes." "Python, FastAPI y HTTPX" {

                tags "Gateway"

                entrada = component "Entrada HTTP" "Recibe solicitudes publicas y protegidas." "FastAPI"

                autenticacion = component "Autenticacion" "Valida tokens Bearer mediante introspeccion." "Python y HTTPX"

                rutas = component "Autorizacion" "Aplica permisos por ruta, metodo y rol." "Python"

                secretos = component "Cliente Vault" "Recupera secretos KV v2 con un token restringido." "HTTPX"

                registro = component "Orquestador de registro" "Crea identidad y perfil. Intenta compensar Auth si falla Clients." "Python y HTTPX"

                sesion = component "Gestion de sesiones" "Reenvia inicio y cierre de sesion." "Python y HTTPX"

                proxyRest = component "Proxy REST" "Reenvia solicitudes permitidas con identidad y credenciales internas." "HTTPX"

                proxyGraphql = component "Proxy GraphQL" "Reenvia consultas autorizadas con una credencial especifica." "HTTPX"

                pagoDemo = component "Confirmacion DEMO" "Autoriza la confirmacion administrativa de pagos simulados." "Python y HTTPX"
            }

            auth = container "Auth Service" "Usuarios, hashes de contrasenas, roles, sesiones, expiracion e introspeccion." "Python y FastAPI" {
                tags "Seguridad"
            }

            inventory = container "Inventory" "Catalogo, precios, disponibilidad y mantenimiento de productos." "Python y FastAPI" {
                tags "Microservicio"
            }

            clients = container "Clients" "Perfiles, propiedad de recursos y verificacion de correo." "Python y FastAPI" {
                tags "Microservicio"
            }

            orders = container "Orders" "Pedidos, precios oficiales, radio de delivery, idempotencia, estados y publicacion de eventos." "Python y FastAPI" {
                tags "Microservicio"
            }

            payments = container "Payments" "Solicitudes de pago persistentes, unicidad por pedido y confirmacion simulada protegida." "Python y FastAPI" {
                tags "Microservicio"
            }

            graphql = container "GraphQL Gateway" "Agrega Orders e Inventory mediante resumenPedido. Aplica identidad validada, limites de consulta e introspeccion deshabilitada." "Node.js, Express, Apollo Server y GraphQL" {
                tags "GraphQL"
            }

            mongo = container "MongoDB" "Persistencia autenticada con usuarios independientes y permisos por coleccion." "MongoDB 7" {
                tags "Datos"
            }

            vault = container "HashiCorp Vault" "Almacena secretos de integracion KV v2. Despliegue local en modo desarrollo." "Vault 1.20" {
                tags "Infraestructura"
            }

            broker = container "ActiveMQ" "Broker persistente con autenticacion STOMP." "ActiveMQ Classic 6.1.7" {
                tags "Mensajeria"
            }

            events = container "Events Consumer" "Consume eventos order.paid y registra una recepcion por event_id." "Python y STOMP" {
                tags "Mensajeria"
            }

            vaultInit = container "Vault Init" "Configura secretos, politica de lectura y token restringido. Tarea de inicializacion." "Vault CLI y Shell" {
                tags "Infraestructura"
            }

            mongoInit = container "Mongo Init" "Configura usuarios y roles por coleccion. Tarea de inicializacion." "Mongo Shell" {
                tags "Infraestructura"
            }

            mongoAudit = container "Mongo Audit" "Auditoria temporal de persistencia. No participa en la operacion normal." "Python y MongoDB" {
                tags "Infraestructura"
            }
        }

        visitante -> tokyo.frontend "Consulta el sitio y completa el registro" "Navegador"
        cliente -> tokyo.frontend "Realiza compras y consulta sus pedidos" "Navegador"
        administrador -> tokyo.frontend "Utiliza el panel administrativo" "Navegador"
        cocina -> tokyo.frontend "Gestiona la preparacion de pedidos" "Navegador"

        operador -> tokyo.gateway "Ejecuta verificaciones HTTP" "HTTP/JSON"
        operador -> tokyo.mongoAudit "Ejecuta auditorias controladas" "Docker CLI"
        operador -> tokyo.events "Inspecciona registros de mensajeria" "Docker CLI"

        tokyo.frontend -> tokyo.gateway "JavaScript en el navegador realiza solicitudes fetch" "HTTP/JSON, Bearer y X-Operacion"

        tokyo.gateway -> tokyo.auth "Registro, sesiones e introspeccion" "HTTP/JSON"
        tokyo.gateway -> tokyo.inventory "Consulta y administra productos" "HTTP/JSON"
        tokyo.gateway -> tokyo.clients "Gestiona perfiles y verificacion de correo" "HTTP/JSON"
        tokyo.gateway -> tokyo.orders "Crea, consulta y administra pedidos" "HTTP/JSON"
        tokyo.gateway -> tokyo.payments "Gestiona pagos autorizados" "HTTP/JSON"
        tokyo.gateway -> tokyo.graphql "Reenvia consultas privadas" "HTTP/GraphQL"
        tokyo.gateway -> tokyo.vault "Lee secretos de integracion" "HTTP KV v2"

        tokyo.orders -> tokyo.inventory "Consulta precios y disponibilidad oficiales" "HTTP/JSON"
        tokyo.orders -> tokyo.clients "Consulta el perfil asociado" "HTTP/JSON"

        tokyo.payments -> tokyo.orders "Consulta importes y solicita transiciones protegidas" "HTTP/JSON"
        tokyo.payments -> tokyo.clients "Consulta datos del cliente" "HTTP/JSON"

        tokyo.graphql -> tokyo.orders "Consulta pedido autorizado" "HTTP/JSON"
        tokyo.graphql -> tokyo.inventory "Consulta disponibilidad actual" "HTTP/JSON"

        tokyo.auth -> tokyo.mongo "Persiste usuarios y sesiones" "Driver MongoDB"
        tokyo.inventory -> tokyo.mongo "Persiste productos" "Driver MongoDB"
        tokyo.clients -> tokyo.mongo "Persiste perfiles y verificaciones" "Driver MongoDB"
        tokyo.orders -> tokyo.mongo "Persiste pedidos" "Driver MongoDB"
        tokyo.payments -> tokyo.mongo "Persiste pagos y notificaciones DEMO" "Driver MongoDB"
        tokyo.events -> tokyo.mongo "Registra eventos consumidos" "Driver MongoDB"

        tokyo.orders -> tokyo.broker "Publica order.paid" "STOMP autenticado"
        tokyo.broker -> tokyo.events "Entrega eventos al consumidor" "STOMP"

        tokyo.clients -> correo "Solicita envio de codigo si esta configurado" "HTTP/JSON"
        tokyo.payments -> correo "Solicita envio de comprobante si esta configurado" "HTTP/JSON"

        tokyo.vaultInit -> tokyo.vault "Inicializa secretos y politica" "Vault CLI"
        tokyo.vaultInit -> tokyo.gateway "Proporciona token restringido mediante volumen compartido" "Archivo de solo lectura"
        tokyo.mongoInit -> tokyo.mongo "Configura usuarios y roles" "Mongo Shell"
        tokyo.mongoAudit -> tokyo.mongo "Verifica persistencia y controles autorizados" "Driver MongoDB"

        tokyo.gateway.entrada -> tokyo.gateway.autenticacion "Deriva solicitudes protegidas"
        tokyo.gateway.entrada -> tokyo.gateway.registro "Deriva registro publico"
        tokyo.gateway.entrada -> tokyo.gateway.sesion "Deriva inicio de sesion"
        tokyo.gateway.entrada -> tokyo.gateway.proxyRest "Deriva catalogo publico"

        tokyo.gateway.autenticacion -> tokyo.gateway.secretos "Solicita secreto de introspeccion"
        tokyo.gateway.autenticacion -> tokyo.auth "Comprueba token y roles"
        tokyo.gateway.autenticacion -> tokyo.gateway.rutas "Entrega identidad validada"

        tokyo.gateway.rutas -> tokyo.gateway.proxyRest "Autoriza operaciones REST"
        tokyo.gateway.rutas -> tokyo.gateway.proxyGraphql "Autoriza consultas GraphQL"
        tokyo.gateway.rutas -> tokyo.gateway.pagoDemo "Autoriza confirmacion administrativa"
        tokyo.gateway.autenticacion -> tokyo.gateway.sesion "Permite cierre de sesion"

        tokyo.gateway.secretos -> tokyo.vault "Recupera secretos KV v2"

        tokyo.gateway.registro -> tokyo.gateway.secretos "Obtiene credenciales internas"
        tokyo.gateway.registro -> tokyo.auth "Crea identidad o solicita compensacion"
        tokyo.gateway.registro -> tokyo.clients "Crea perfil y solicita codigo de correo"

        tokyo.gateway.sesion -> tokyo.auth "Inicia o revoca sesion"

        tokyo.gateway.proxyRest -> tokyo.gateway.secretos "Obtiene secreto interno"
        tokyo.gateway.proxyRest -> tokyo.inventory "Reenvia operaciones de productos"
        tokyo.gateway.proxyRest -> tokyo.clients "Reenvia operaciones de perfiles"
        tokyo.gateway.proxyRest -> tokyo.orders "Reenvia operaciones de pedidos"
        tokyo.gateway.proxyRest -> tokyo.payments "Reenvia operaciones de pagos"

        tokyo.gateway.proxyGraphql -> tokyo.gateway.secretos "Obtiene secreto GraphQL"
        tokyo.gateway.proxyGraphql -> tokyo.graphql "Reenvia consulta autorizada"

        tokyo.gateway.pagoDemo -> tokyo.gateway.secretos "Obtiene secreto de confirmacion"
        tokyo.gateway.pagoDemo -> tokyo.payments "Confirma pago simulado"

        deploymentEnvironment "Local" {

            deploymentNode "Equipo local" "Entorno de desarrollo y validacion" "Windows y Docker Desktop" {

                deploymentNode "Docker Compose" "Red interna del proyecto tokyo-noodles-e3" "Docker" {

                    deploymentNode "Frontend" "Puerto local 8080 hacia puerto 80" "Apache y PHP" {
                        containerInstance tokyo.frontend
                    }

                    deploymentNode "Gateway" "Puerto local 8000" "FastAPI" {
                        containerInstance tokyo.gateway
                    }

                    deploymentNode "Auth" "Servicio privado" "Docker" {
                        containerInstance tokyo.auth
                    }

                    deploymentNode "Inventory" "Servicio privado" "Docker" {
                        containerInstance tokyo.inventory
                    }

                    deploymentNode "Clients" "Servicio privado" "Docker" {
                        containerInstance tokyo.clients
                    }

                    deploymentNode "Orders" "Servicio privado" "Docker" {
                        containerInstance tokyo.orders
                    }

                    deploymentNode "Payments" "Servicio privado" "Docker" {
                        containerInstance tokyo.payments
                    }

                    deploymentNode "GraphQL" "Servicio privado" "Docker" {
                        containerInstance tokyo.graphql
                    }

                    deploymentNode "Events Consumer" "Consumidor privado" "Docker" {
                        containerInstance tokyo.events
                    }

                    deploymentNode "MongoDB" "Sin puerto publicado. Volumen mongo_data." "MongoDB 7" {
                        containerInstance tokyo.mongo
                    }

                    deploymentNode "Vault" "Puerto local 8200. Modo desarrollo." "Vault 1.20" {
                        containerInstance tokyo.vault
                    }

                    deploymentNode "ActiveMQ" "Puertos locales 8161 y 61613. Volumen activemq_data." "ActiveMQ Classic" {
                        containerInstance tokyo.broker
                    }

                    deploymentNode "Vault Init" "Finaliza tras inicializar Vault" "Docker" {
                        containerInstance tokyo.vaultInit
                    }

                    deploymentNode "Mongo Init" "Finaliza tras configurar permisos" "Docker" {
                        containerInstance tokyo.mongoInit
                    }

                    deploymentNode "Perfil auditoria" "Contenedor opcional y temporal" "Docker" {
                        containerInstance tokyo.mongoAudit
                    }
                }
            }
        }
    }

    views {

        systemContext tokyo "Contexto" {
            include *
            autoLayout lr
        }

        container tokyo "Contenedores" {
            include *
            autoLayout lr
        }

        component tokyo.gateway "ComponentesGateway" {
            include *
            autoLayout lr
        }

        deployment tokyo "Local" "DespliegueLocal" {
            include *
            autoLayout lr
        }

        dynamic tokyo "FlujoCompra" {
            cliente -> tokyo.frontend "Selecciona productos y confirma carrito"
            tokyo.frontend -> tokyo.gateway "POST /api/orders"
            tokyo.gateway -> tokyo.auth "Valida identidad"
            tokyo.gateway -> tokyo.orders "Solicita creacion idempotente"
            tokyo.orders -> tokyo.inventory "Consulta precios oficiales"
            tokyo.orders -> tokyo.clients "Consulta perfil"
            tokyo.orders -> tokyo.mongo "Persiste pedido pendiente"
            tokyo.frontend -> tokyo.gateway "Solicita pago asociado"
            tokyo.gateway -> tokyo.payments "Crea solicitud de pago"
            tokyo.payments -> tokyo.orders "Consulta importe oficial"
            tokyo.payments -> tokyo.mongo "Persiste pago"
            administrador -> tokyo.frontend "Confirma pago DEMO"
            tokyo.frontend -> tokyo.gateway "Solicita confirmacion administrativa"
            tokyo.gateway -> tokyo.auth "Valida sesion administrativa"
            tokyo.gateway -> tokyo.payments "Autoriza confirmacion DEMO"
            tokyo.payments -> tokyo.orders "Solicita transicion a pagado"
            tokyo.orders -> tokyo.mongo "Actualiza estado del pedido"
            tokyo.orders -> tokyo.broker "Publica order.paid"
            tokyo.broker -> tokyo.events "Entrega evento order.paid"
            tokyo.events -> tokyo.mongo "Registra recepcion idempotente"
            autoLayout lr
        }

        dynamic tokyo "FlujoRegistro" {
            visitante -> tokyo.frontend "Completa formulario de registro"
            tokyo.frontend -> tokyo.gateway "POST /api/auth/register"
            tokyo.gateway -> tokyo.vault "Obtiene secretos internos"
            tokyo.gateway -> tokyo.auth "Crea identidad"
            tokyo.auth -> tokyo.mongo "Persiste usuario"
            tokyo.gateway -> tokyo.clients "Intenta crear perfil durante el fallo controlado"
            tokyo.gateway -> tokyo.auth "Solicita compensacion al fallar Clients"
            tokyo.auth -> tokyo.mongo "Elimina identidad incompleta si la compensacion se completa"
            autoLayout lr
        }

        dynamic tokyo "FlujoGraphQL" {
            cliente -> tokyo.frontend "Consulta resumen de pedido"
            tokyo.frontend -> tokyo.gateway "POST /api/graphql"
            tokyo.gateway -> tokyo.auth "Comprueba sesion"
            tokyo.gateway -> tokyo.graphql "Reenvia consulta autorizada"
            tokyo.graphql -> tokyo.orders "Consulta pedido bajo control de propiedad"
            tokyo.graphql -> tokyo.inventory "Consulta disponibilidad si Orders responde"
            autoLayout lr
        }

        styles {

            element "Person" {
                shape Person
                background #31465B
                color #FFFFFF
            }

            element "SistemaPrincipal" {
                background #243F5C
                color #FFFFFF
            }

            element "Frontend" {
                background #456C96
                color #FFFFFF
            }

            element "Gateway" {
                background #3564A0
                color #FFFFFF
            }

            element "Seguridad" {
                background #986B3E
                color #FFFFFF
            }

            element "Microservicio" {
                background #32765E
                color #FFFFFF
            }

            element "GraphQL" {
                background #685C96
                color #FFFFFF
            }

            element "Datos" {
                shape Cylinder
                background #5E6878
                color #FFFFFF
            }

            element "Mensajeria" {
                background #66798C
                color #FFFFFF
            }

            element "Infraestructura" {
                background #777777
                color #FFFFFF
            }

            element "Component" {
                background #315B80
                color #FFFFFF
            }
        }
    }
}
