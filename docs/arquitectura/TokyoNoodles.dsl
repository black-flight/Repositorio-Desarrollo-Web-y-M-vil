workspace "Tokyo Noodles" "Arquitectura C4 de la plataforma comercial Tokyo Noodles" {

    !identifiers hierarchical

    model {

        visitante = person "Visitante" "Consulta el sitio web, el menu y las promociones."

        cliente = person "Cliente" "Consulta el catálogo y realiza solicitudes autenticadas de perfil, pedidos y pagos."

        administrador = person "Administrador" "Utiliza operaciones administrativas protegidas."

        operador = person "Operador tecnico" "Configura el entorno y ejecuta verificaciones HTTP."


        tokyo = softwareSystem "Tokyo Noodles" "Plataforma comercial con frontend responsivo y backend de microservicios." {

            tags "SistemaPrincipal"


            frontend = container "Frontend responsivo" "Interfaz web de catálogo, promociones, login y carrito; consume el API Gateway mediante fetch, Bearer y X-Operacion y codigo_compra en JSON." "PHP, HTML, CSS, JavaScript y Bootstrap" {
                tags "Frontend"
            }


            gateway = container "API Gateway" "Punto de entrada HTTP en el puerto 8000. Gestiona CORS local, catálogo público mediado, autenticación, rutas autorizadas, secretos, trazabilidad y reenvío de solicitudes." "Python, FastAPI y HTTPX" {
                tags "Gateway"

                entrada = component "Entrada HTTP" "Recibe solicitudes REST, autenticacion y consultas GraphQL mediante rutas externas definidas." "FastAPI" {
                    tags "Componente"
                }

                autenticacion = component "Autenticacion" "Valida tokens Bearer mediante introspeccion del Auth Service." "FastAPI y HTTPX" {
                    tags "Componente"
                }

                secretos = component "Cliente Vault" "Recupera secretos KV v2 mediante un token generado por Vault, con politica de lectura y archivo privado montado en modo de solo lectura." "HTTPX" {
                    tags "Componente"
                }

                rutas = component "Politicas de rutas" "Restringe rutas y metodos HTTP segun los roles verificados." "Python" {
                    tags "Componente"
                }

                proxyRest = component "Proxy REST" "Reenvia las operaciones permitidas hacia los servicios de negocio con identidad y credencial interna." "HTTPX" {
                    tags "Componente"
                }

                proxyGraphql = component "Proxy GraphQL" "Reenvia consultas autorizadas al GraphQL Gateway con una credencial particular." "HTTPX" {
                    tags "Componente"
                }
            }


            auth = container "Auth Service" "Administra usuarios, credenciales, roles, sesiones, expiracion e introspeccion de tokens." "Python, FastAPI y MongoDB" {
                tags "Seguridad"
            }


            inventory = container "Inventory" "Administra el catalogo de productos, sus precios, disponibilidad y operaciones de mantenimiento." "Python, FastAPI y MongoDB" {
                tags "Microservicio"
            }


            clients = container "Clients" "Gestiona los perfiles y datos personales de clientes, con controles de identidad y propiedad del recurso." "Python, FastAPI y MongoDB" {
                tags "Microservicio"
            }


            orders = container "Orders" "Registra pedidos, calcula totales con precios oficiales, valida el radio de delivery, evita duplicados por codigo_compra y publica order.paid tras confirmar el pago." "Python, FastAPI y MongoDB" {
                tags "Microservicio"
            }


            payments = container "Payments" "Administra solicitudes de pago persistentes y su unicidad por pedido; permite confirmación simulada protegida y registra notificaciones de comprobante en modo DEMO cuando no hay proveedor externo." "Python, FastAPI y MongoDB" {
                tags "Microservicio"
            }


            graphql = container "GraphQL Gateway" "Expone la consulta privada resumenPedido y agrega informacion de Orders e Inventory sin modificar datos transaccionales." "Node.js, Express, Apollo Server y GraphQL" {
                tags "GraphQL"
            }


            mongo = container "MongoDB" "Persiste los datos de negocio en tokyo_noodles_eval2 con autenticacion obligatoria, usuarios independientes y permisos por coleccion." "MongoDB" {
                tags "Datos"
            }


            eventsConsumer = container "Events Consumer" "Consume eventos order.paid publicados por Orders mediante ActiveMQ y registra cada event_id una sola vez en MongoDB; no confirma directamente el consumo al publicador." "Python y STOMP" {
                tags "Mensajeria"
            }
        }


        vault = softwareSystem "HashiCorp Vault" "Administrador KV v2 en modo desarrollo. Vault Init configura secretos, politica de lectura y token restringido para Gateway." {
            tags "Infraestructura"
        }


        correoHttp = softwareSystem "API de correo opcional" "Acepta HTTP POST con cuerpo JSON; sin configurar se registra DEMO en MongoDB" {
            tags "Infraestructura"
        }

        broker = softwareSystem "ActiveMQ" "Broker persistente que exige autenticacion STOMP y entrega eventos order.paid a Events Consumer." {
            tags "Infraestructura"
        }


        visitante -> tokyo.frontend "Consulta el catálogo, menú y promociones" "Navegador web"

        tokyo.frontend -> tokyo.gateway "Consulta catálogo, login, pedidos, pagos y resumen GraphQL" "HTTP/JSON + Bearer"

        cliente -> tokyo.frontend "Navega, inicia sesión y realiza pedidos" "Navegador web"

        cliente -> tokyo.gateway "Puede ejecutar verificaciones HTTP autenticadas" "HTTP/JSON"

        administrador -> tokyo.gateway "Ejecuta operaciones de administracion autorizadas" "HTTP/JSON"

        operador -> tokyo.gateway "Realiza pruebas y verifica endpoints" "HTTP/JSON"

        operador -> tokyo.eventsConsumer "Observa logs y estado STOMP" "Terminal"


        tokyo.gateway -> vault "Obtiene secretos de integracion en KV v2" "HTTP"

        tokyo.gateway -> tokyo.auth "Registra usuarios, inicia y cierra sesiones; introspecta tokens" "HTTP/JSON"

        tokyo.gateway -> tokyo.inventory "Consulta y administra productos" "HTTP/JSON"

        tokyo.gateway -> tokyo.clients "Gestiona perfiles de clientes mediante rutas autorizadas" "HTTP/JSON"

        tokyo.gateway -> tokyo.orders "Crea y consulta pedidos; solicita anulaciones y cambios administrativos" "HTTP/JSON"

        tokyo.gateway -> tokyo.payments "Inicia y consulta solicitudes de pago" "HTTP/JSON"

        tokyo.gateway -> tokyo.graphql "Reenvia la consulta resumenPedido con identidad validada y secreto de servicio" "HTTP/GraphQL"


        tokyo.clients -> correoHttp "Solicita envío de código por HTTP si configurado" "HTTP/JSON"
        tokyo.payments -> correoHttp "Solicita aviso de comprobante por HTTP si configurado" "HTTP/JSON"

        tokyo.orders -> tokyo.inventory "Obtiene productos, precios y disponibilidad para crear pedidos" "HTTP/JSON"

        tokyo.orders -> tokyo.clients "Comprueba los datos del cliente asociado al pedido" "HTTP/JSON"

        tokyo.payments -> tokyo.orders "Consulta importes oficiales y solicita transiciones de pago protegidas" "HTTP/JSON"

        tokyo.payments -> tokyo.clients "Consulta el perfil del cliente asociado al pago" "HTTP/JSON"

        tokyo.graphql -> tokyo.orders "Consulta un pedido bajo control de propiedad" "HTTP/JSON"

        tokyo.graphql -> tokyo.inventory "Consulta el catalogo para incorporar disponibilidad actual" "HTTP/JSON"


        tokyo.auth -> tokyo.mongo "Persiste usuarios y hashes de sesiones" "Driver MongoDB para Python"

        tokyo.inventory -> tokyo.mongo "Lee y modifica productos" "Driver MongoDB para Python"

        tokyo.clients -> tokyo.mongo "Lee y modifica perfiles" "Driver MongoDB para Python"

        tokyo.orders -> tokyo.mongo "Lee y modifica pedidos" "Driver MongoDB para Python"

        tokyo.payments -> tokyo.mongo "Lee y modifica solicitudes de pago" "Driver MongoDB para Python"


        tokyo.orders -> broker "Publica order.paid después de pago" "STOMP"
        broker -> tokyo.eventsConsumer "Entrega mensaje al consumidor" "STOMP"
        tokyo.eventsConsumer -> tokyo.mongo "Persiste una recepción por event_id" "Driver MongoDB para Python"


        tokyo.gateway.entrada -> tokyo.gateway.autenticacion "Deriva solicitudes que necesitan identidad"

        tokyo.gateway.autenticacion -> tokyo.gateway.secretos "Solicita la credencial de introspeccion"

        tokyo.gateway.secretos -> vault "Recupera valores de secretos" "HTTP"

        tokyo.gateway.autenticacion -> tokyo.auth "Comprueba el estado del token" "HTTP/JSON"

        tokyo.gateway.autenticacion -> tokyo.gateway.rutas "Entrega identidad y roles verificados"

        tokyo.gateway.rutas -> tokyo.gateway.proxyRest "Autoriza operaciones REST"

        tokyo.gateway.rutas -> tokyo.gateway.proxyGraphql "Autoriza consultas GraphQL"

        tokyo.gateway.proxyRest -> tokyo.inventory "Reenvia solicitudes de catalogo" "HTTP/JSON"

        tokyo.gateway.proxyRest -> tokyo.clients "Reenvia solicitudes de perfiles" "HTTP/JSON"

        tokyo.gateway.proxyRest -> tokyo.orders "Reenvia solicitudes de pedidos" "HTTP/JSON"

        tokyo.gateway.proxyRest -> tokyo.payments "Reenvia solicitudes de pago" "HTTP/JSON"

        tokyo.gateway.proxyGraphql -> tokyo.graphql "Reenvia consultas agregadas" "HTTP/GraphQL"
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

            element "Componente" {
                background #315B80
                color #FFFFFF
            }
        }
    }
}
