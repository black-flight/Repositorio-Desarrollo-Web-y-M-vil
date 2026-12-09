# Tokyo Noodles — Informe técnico final

- **Autor:** Patricio Frez Valenzuela
- **Fecha de cierre:** 8 de diciembre de 2026
- **Versión:** entrega final de integración
- **Rama:** `evaluacion3-tls`
- **Base de consolidación:** `9665510`
- **Versión técnica de referencia:** `1a5847e721369fa123edfd497330e13abd2075bb`

## Índice

1. Descripción y objetivos
2. Alcance funcional
3. Línea base y evolución
4. Arquitectura
5. Contratos e integración
6. Reglas del negocio
7. Seguridad
8. Estrategia incremental
9. Plan y metodología de validación
10. Resultados
11. Trazabilidad y persistencia
12. Rendimiento
13. Incidencias y correcciones
14. Indicadores
15. Decisiones arquitectónicas
16. Instalación y reproducción
17. Limitaciones y trabajo futuro
18. Conclusiones
19. Documentación y contribuciones

## 1. Descripción y objetivos

Tokyo Noodles es una plataforma web para la gestión de pedidos, clientes, productos y operaciones comerciales de un restaurante especializado en comida japonesa.

La solución adapta el caso Fukusuke Sushi Delivery a una plataforma responsiva basada en servicios independientes, comunicación HTTPS en servicios de negocio, persistencia documental y mensajería.

El objetivo es integrar las operaciones comerciales con mecanismos de autenticación, autorización, consistencia, trazabilidad y recuperación que permitan verificar el comportamiento del sistema ante operaciones válidas, solicitudes rechazadas y fallos controlados.

### Objetivos específicos

- Centralizar el acceso a los servicios mediante un API Gateway.
- Mantener responsabilidades diferenciadas entre los servicios de negocio.
- Proteger las operaciones y los datos de cada usuario.
- Validar precios, disponibilidad y condiciones de despacho desde el backend.
- Evitar duplicaciones de pedidos y pagos durante los reintentos.
- Integrar consultas REST y GraphQL.
- Publicar y consumir eventos asociados a pedidos pagados.
- Permitir la instalación y validación reproducible del sistema.

## 2. Alcance funcional

### Clientes

- Consulta del menú y promociones.
- Registro, inicio y cierre de sesión.
- Gestión del perfil personal.
- Carrito de compras.
- Pedidos con retiro en local o despacho.
- Solicitudes de pago simulado.
- Historial y seguimiento de pedidos.
- Consulta agregada de pedidos mediante GraphQL.
- Comprobantes comerciales.

### Administración y operación

- Gestión de productos y disponibilidad.
- Consulta y gestión de pedidos.
- Confirmación administrativa de pagos simulados.
- Actualización de estados de preparación.
- Consulta de reportes de ventas.

### Delimitación del caso comercial

| Capacidad | Alcance implementado |
|---|---|
| Catálogo y disponibilidad | Consulta y mantenimiento de productos |
| Registro de clientes | Identidad y perfil persistentes |
| Verificación de correo | Modalidad DEMO y configuración externa opcional |
| Pedidos | Retiro y despacho con validaciones |
| Pagos | Solicitud persistente y confirmación simulada |
| Preparación | Transiciones de estado autorizadas |
| Comprobantes | Documentos comerciales informativos |
| Reportes | Consulta de ventas por período |
| Inventario | Disponibilidad, sin reserva cuantitativa |
| Caja y despacho | Alcance parcial mediante gestión de pedidos y pagos |

No se acredita la implementación completa de todos los procesos comerciales del caso original. La facturación tributaria, la integración bancaria real, la gestión administrativa integral de usuarios y la impresión especializada de despacho permanecen fuera del alcance demostrado.

## 3. Línea base y evolución

La línea base del proyecto incluía servicios REST, persistencia MongoDB, autenticación, un API Gateway, consultas GraphQL y mensajería.

Las primeras ejecuciones permitieron identificar oportunidades de mejora relacionadas con la integración visual, los tiempos de respuesta, los permisos de infraestructura, la consistencia distribuida y la reproducción del despliegue.

La evolución incorporó:

| Área | Evolución |
|---|---|
| Frontend | Integración de recorridos comerciales y tratamiento de errores |
| Gateway | Autorización, correlación y orquestación de registro |
| Vault | Token restringido y política de lectura |
| MongoDB | Autenticación y permisos diferenciados por colección |
| ActiveMQ | Credenciales obligatorias y almacenamiento persistente |
| Orders | Validación de precios, límites e idempotencia |
| GraphQL | Restricciones de consulta y tratamiento de dependencias |
| Validación | Pruebas automatizadas, fallos inducidos y evidencias |
| Despliegue | Inicialización reproducible mediante Docker Compose |

La base Git de consolidación corresponde al commit `9665510`. Las modificaciones posteriores incorporan los controles complementarios, el tratamiento visual del catálogo, los registros de rendimiento y el cierre documental.

Las ejecuciones históricas conservan sus fechas y condiciones originales.

## 4. Arquitectura

### 4.1. Componentes

| Componente | Responsabilidad | Tecnología |
|---|---|---|
| Frontend | Interfaz comercial responsiva | PHP, HTML, CSS, JavaScript, Bootstrap |
| Nginx | Proxy inverso HTTPS | Nginx |
| API Gateway | Entrada HTTPS privada, autorización y orquestación | Python, FastAPI, HTTPX |
| Auth Service | Identidad, roles y sesiones | Python, FastAPI |
| Inventory | Productos, precios y disponibilidad | Python, FastAPI |
| Clients | Perfiles y verificación de correo | Python, FastAPI |
| Orders | Pedidos, reglas comerciales y estados | Python, FastAPI |
| Payments | Solicitudes y confirmaciones de pago | Python, FastAPI |
| GraphQL Gateway | Composición de consultas | Node.js, Express, Apollo Server |
| MongoDB | Persistencia documental | MongoDB 7 |
| Vault | Secretos de integración | HashiCorp Vault 1.20 |
| ActiveMQ | Mensajería | ActiveMQ Classic 6.1.7 |
| Events Consumer | Consumo y registro de eventos | Python, STOMP |

Vault Init y Mongo Init realizan tareas de inicialización. Mongo Audit se activa temporalmente durante las auditorías autorizadas.

### 4.2. Modelo de arquitectura TLS

```mermaid
flowchart LR
    U[Navegador]
    N[Nginx TLS 1.2 y 1.3]
    F[Frontend PHP]
    G[API Gateway]
    A[Auth]
    I[Inventory]
    C[Clients]
    O[Orders]
    P[Payments]
    Q[GraphQL]
    V[Vault]
    M[(MongoDB autenticado)]
    B[ActiveMQ]
    S[Events Consumer]

    U -->|HTTPS 8443| N
    U -.->|HTTP 8081 redireccion 308| N
    N -->|HTTP privado| F
    N -->|HTTPS verificado| G
    G -->|HTTPS| A
    G -->|HTTPS| I
    G -->|HTTPS| C
    G -->|HTTPS| O
    G -->|HTTPS| P
    G -->|HTTPS| Q
    Q -->|HTTPS| O
    Q -->|HTTPS| I
    O -->|HTTPS| I
    O -->|HTTPS| C
    P -->|HTTPS| O
    G -->|HTTP KV v2| V
    A --> M
    I --> M
    C --> M
    O --> M
    P --> M
    S --> M
    O -->|STOMP autenticado| B
    B -->|STOMP| S
```

El navegador accede mediante Nginx. Las solicitudes de API utilizan HTTPS verificado hacia Gateway. Frontend permanece en HTTP privado.

### 4.3. Diagramas complementarios

El modelo C4 contiene siete vistas:

- Contexto del sistema.
- Contenedores.
- Componentes del API Gateway.
- Despliegue local.
- Flujo de compra.
- Flujo de registro y compensación.
- Flujo de consulta GraphQL.

Archivos:

- [Modelo Structurizr TLS](docs/arquitectura/TokyoNoodles_TLS.dsl)
- [Modelo HTTP histórico](docs/arquitectura/TokyoNoodles.dsl)
- [Diagrama Mermaid TLS](docs/arquitectura/ARQUITECTURA_TLS.mmd)
- [Documentación de arquitectura](docs/arquitectura/README.md)
- [UML de dominio](docs/uml/UML_Dominio.png)
- [UML del Gateway](docs/uml/UML_Gateway.png)

## 5. Contratos e integración

### 5.1. API REST

| Método | Ruta pública del Gateway | Propósito |
|---|---|---|
| GET | `/api/public/products` | Catálogo público |
| POST | `/api/auth/register` | Registro |
| POST | `/api/auth/login` | Inicio de sesión |
| POST | `/api/auth/logout` | Cierre de sesión |
| GET | `/api/auth/me` | Identidad actual |
| GET | `/api/products` | Consulta autenticada de productos |
| GET | `/api/orders` | Consulta de pedidos autorizados |
| POST | `/api/orders` | Creación de pedido |
| GET | `/api/orders/{id}` | Consulta de pedido |
| POST | `/api/payments` | Solicitud de pago |
| POST | `/api/payments/{id}/test-confirm` | Confirmación administrativa DEMO |
| POST | `/api/graphql` | Consulta agregada privada |

Las operaciones protegidas utilizan tokens Bearer. El Gateway transmite la identidad validada y las credenciales internas correspondientes.

Los códigos HTTP permiten distinguir operaciones exitosas, entradas inválidas, falta de autenticación, permisos insuficientes, conflictos e indisponibilidad de dependencias.

### 5.2. GraphQL

La consulta `resumenPedido` combina información de Orders e Inventory.

```graphql
query Resumen($id: ID!) {
  resumenPedido(id: $id) {
    id
    estado
    total
    modalidad
    items {
      productId
      nombre
      cantidad
      precioUnitario
      subtotal
      disponibleActual
    }
    advertencias
  }
}
```

El acceso requiere una sesión válida y autorización sobre el pedido.

Si Inventory no responde, se conserva la información del pedido y se incorpora una advertencia. La disponibilidad no comprobada se representa mediante valores nulos.

Si Orders no responde, la consulta devuelve un error controlado sin presentar un pedido inexistente como resultado exitoso.

### 5.3. Mensajería

Orders publica el evento `order.paid` después de la confirmación del pedido.

ActiveMQ entrega el mensaje al consumidor independiente, que registra su recepción utilizando un identificador único.

El estado del pedido y del pago permanece persistido aunque falle la publicación. La recuperación permite reintentar el envío y comprobar que no se duplique el registro lógico del evento.

## 6. Reglas del negocio

- Los precios oficiales se consultan desde Inventory.
- Las cantidades deben ser válidas y los productos deben estar disponibles.
- Los importes manipulados por el cliente son rechazados.
- El código de compra permite controlar reintentos.
- Una solicitud equivalente puede recuperar el pedido existente.
- Un contenido diferente asociado al mismo código produce un conflicto.
- Cada pago se asocia a un pedido único.
- La confirmación simulada requiere autorización administrativa.
- El despacho utiliza un radio máximo aproximado de 3 kilómetros.
- Las transiciones de estado respetan las condiciones del pedido.
- Los usuarios no pueden acceder a pedidos ajenos sin autorización.

## 7. Seguridad

### 7.1. Identidad y acceso

Las contraseñas se almacenan mediante PBKDF2-HMAC-SHA256 con salt y 250.000 iteraciones.

Las sesiones utilizan tokens opacos, expiración de 15 minutos, introspección y revocación.

Los controles de acceso consideran identidad, rol, operación y propiedad del recurso.

### 7.2. Vault

Gateway utiliza un token restringido a la lectura de la ruta KV v2 autorizada.

La credencial raíz no se entrega al Gateway.

El token se genera mediante Vault Init, se conserva en un archivo privado y se monta en modo de solo lectura.

La vigencia configurada del token es de 168 horas.

### 7.3. MongoDB

MongoDB exige autenticación y no publica su puerto en el anfitrión.

Los servicios utilizan usuarios independientes y permisos diferenciados por colección.

El perfil de auditoría utiliza una cuenta separada para las verificaciones autorizadas.

### 7.4. ActiveMQ

El productor y el consumidor requieren credenciales válidas.

Se eliminó la dependencia de credenciales predeterminadas en los componentes de mensajería.

El broker dispone de almacenamiento persistente.

### 7.5. GraphQL

| Control | Límite |
|---|---:|
| Profundidad máxima | 5 |
| Campos máximos | 25 |
| Longitud de consulta | 2.000 caracteres |
| Tamaño del cuerpo | 8.192 bytes |

Las mutaciones, la introspección, los fragmentos y las operaciones múltiples se encuentran restringidos por el contrato implementado.

### 7.6. Protección de secretos

Las credenciales se generan localmente mediante `.env.example` y el script de inicialización.

El archivo `.env`, los respaldos privados y las claves no forman parte de la distribución.

La auditoría previa a la publicación contrastó 40 valores de credenciales locales contra los 349 archivos de la versión técnica, sin coincidencias detectadas.

Este resultado corresponde a los archivos revisados en esa ejecución y no constituye una certificación exhaustiva de seguridad.

### 7.7. Seguridad del transporte

Nginx admite TLS 1.2 y 1.3 y redirige HTTP a HTTPS.
Gateway, Auth, Inventory, Clients, Orders, Payments y
GraphQL utilizan certificados individuales de una CA local.

Las conexiones verifican la cadena de confianza y
la identidad del servidor. Las claves privadas no
forman parte del paquete.

- [ADR de transporte](docs/decisiones/ADR_TLS.md)
- [Validación TLS](docs/evaluacion/CIERRE_TLS.md)

## 8. Estrategia incremental

| Incremento | Objetivo | Comprobación |
|---|---|---|
| I01 | Servicios y contratos | Solicitudes HTTP |
| I02 | Integración comercial | Recorrido desde frontend |
| I03 | Protección de infraestructura | Auditorías de Vault, MongoDB y STOMP |
| I04 | Consistencia de negocio | Persistencia, concurrencia y reintentos |
| I05 | Reproducción independiente | Instalación con credenciales y volúmenes nuevos |
| I06 | Validación complementaria | Límites, errores y recuperación |
| I07 | Rendimiento | Mediciones de lectura comparables |
| I08 | Cierre técnico | Regresión, trazabilidad y documentación |

Cada incremento conserva los resultados anteriores y registra las verificaciones posteriores.

Los resultados fallidos o bloqueados no se eliminan del historial.

## 9. Plan y metodología de validación

Se definieron 13 requisitos con criterios de aceptación y referencias a pruebas.

Los recorridos críticos comprenden lectura de catálogo, escritura persistente mediante compra y pago, y acceso a recursos protegidos.

Los controles adicionales consideran registro, compensación, despacho, GraphQL, mensajería, correo, comprobantes y diseño responsivo.

### Procedimiento

1. Identificar la versión y las condiciones iniciales.
2. Preparar datos ficticios.
3. Ejecutar el protocolo correspondiente.
4. Comparar resultados esperados y observados.
5. Contrastar respuestas, registros y persistencia.
6. Registrar fallos, bloqueos y limitaciones.
7. Corregir cuando corresponda.
8. Repetir la prueba y las regresiones afectadas.

Las comprobaciones incluyen solicitudes HTTP reales, pruebas aisladas con dobles controlados, inspecciones de MongoDB, registros de servicios y observaciones desde el navegador.

Los distintos niveles de prueba se identifican por separado.

### Documentos de validación

- [Plan de validación](docs/evaluacion/PLAN_VALIDACION_E3.md)
- [Protocolos ampliados](docs/evaluacion/PROTOCOLOS_AMPLIADOS_E3.md)
- [Protocolo de seguridad](docs/evaluacion/PROTOCOLO_SEGURIDAD.md)
- [Matriz de trazabilidad](docs/evaluacion/MATRIZ_TRAZABILIDAD_E3.csv)
- [Matriz ampliada](docs/evaluacion/MATRIZ_AMPLIADA_E3.csv)

## 10. Resultados

### 10.1. Instalaciones comparables del 3 de diciembre

| Conjunto | Principal | Independiente |
|---|---:|---:|
| Preflight | 5/5 | 5/5 |
| Integración | 14/14 | 14/14 |
| Suite ampliada | 24/24 | 24/24 |
| Seguridad | 11/11 | 11/11 |
| Límites | 7/7 | 7/7 |
| Recuperación | 4/4 | 4/4 |
| Total | 65/65 | 65/65 |

La instalación independiente utilizó archivos fuente, credenciales, redes y volúmenes separados. Se reutilizaron capas de construcción disponibles.

Los resultados corresponden a las versiones ejecutadas en esa fecha. No implican una nueva instalación independiente de todas las modificaciones posteriores.

### 10.2. Controles complementarios

| Conjunto | Resultado |
|---|---:|
| Catálogo y registro aislados | 13/13 |
| Pedidos y delivery aislados | 16/16 |
| GraphQL aislado | 19/19 |
| Pedidos y delivery reales | 8/8 |
| Configuración STOMP aislada | 12/12 |
| Autenticación STOMP real revalidada | 4/4 |
| Recuperación de mensajería | 4/4 |
| Registro y compensación reales | 8/8 |
| GraphQL real | 14/14 |

Las cantidades representan controles de cada ejecución, no casos únicos acumulados.

### 10.3. Regresión final del 8 de diciembre

| Conjunto | Resultado |
|---|---:|
| Integración | 14/14 |
| Seguridad | 11/11 |
| Límites | 7/7 |
| Preflight inicial | 5/5 |
| Preflight posterior | 5/5 |
| Servicios principales activos | 12/12 |
| Controles generales | 15/15 |

También se comprobó la sintaxis del código Python, el cliente JavaScript, la configuración Docker Compose y la coincidencia del catálogo desplegado con su archivo fuente.

El procedimiento general devolvió inicialmente código de salida 1 debido a una condición de conteo incorrecta. Los 15 controles individuales fueron aprobados. El registro original se conserva junto con su rectificación.

- [Regresión original](docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO/REGRESION_FINAL_20261208_012245.json)
- [Rectificación](docs/evaluacion/RECTIFICACION_REGRESION_FINAL.md)
- [Integración final](docs/evaluacion/evidencias/run_e3_20261208_012251.json)
- [Seguridad final](docs/evaluacion/evidencias/run_seguridad_e9fca826-065e-428d-a2b0-c4af3a088d56.json)
- [Límites finales](docs/evaluacion/evidencias/run_limites_c7061002-4539-460a-8d5e-703b3a395de6.json)

### 10.4. Conclusiones por requisito

| ID | Requisito | Resultado técnico |
|---|---|---|
| R01 | Catálogo | Consulta, vacío, fallo y recuperación comprobados |
| R02 | Registro | Alta y compensación real comprobadas |
| R03 | Identidad | Autenticación, permisos y revocación comprobados |
| R04 | Pedidos | Precios y persistencia contrastados |
| R05 | Duplicados | Idempotencia, conflicto y concurrencia comprobados |
| R06 | Pagos | Unicidad y confirmación DEMO protegida |
| R07 | Despacho | Límites y coordenadas inválidas comprobados |
| R08 | Correlación | Solicitudes, registros y persistencia vinculados |
| R09 | GraphQL | Agregación, permisos, límites y recuperación comprobados |
| R10 | Mensajería | Autenticación, consumo y recuperación comprobados |
| R11 | Correo | Demostrado exclusivamente en modalidad DEMO |
| R12 | Comprobantes y reportes | Contraste con registros persistentes |
| R13 | Interfaz responsiva | Recorridos comprobados en dos resoluciones |

El alcance específico de cada conclusión se encuentra en las columnas de cierre de ambas matrices.

## 11. Trazabilidad y persistencia

### 11.1. Recorridos visuales

| Campo | Escritorio | Móvil emulado |
|---|---|---|
| Pedido | ORD-087457C9D2D5 | ORD-2881799A1C5C |
| Pago | PAY-A0D182291F5A | PAY-1E2459B53878 |
| Total CLP | 24.910 | 13.800 |
| Estado observado | listo | pagado |

Las compras corresponden a operaciones diferentes realizadas con la misma cuenta de prueba.

Se verificaron pedidos, pagos y registros de eventos mediante consultas independientes de MongoDB.

La comprobación de persistencia posterior a la restauración obtuvo ocho controles aprobados de ocho ejecutados.

### 11.2. Correlación

Operaciones de los recorridos visuales:

- Escritorio: `df3ddbfd-1539-4f72-b0b3-fde0f342639a`
- Móvil: `d8054fb7-5c90-41cd-9481-2a050a9196a0`

La correlación de estas operaciones se comprobó en el backend.

Posteriormente se registraron solicitudes adicionales desde Network, con identificadores de operación y comprobaciones de persistencia. Estas solicitudes pertenecen a ejecuciones diferentes y no se presentan como parte de los recorridos anteriores.

### 11.3. Evidencias principales

- [Capturas finales](docs/evaluacion/evidencias/E3_capturas_finales/)
- [Trazabilidad visual](docs/evaluacion/evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [Persistencia final](docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO/PERSISTENCIA_FINAL_20261206_170828.txt)
- [Correlación del catálogo](docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt)
- [Correlación del pedido](docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)
- [Validación responsiva](docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO/R13_CIERRE_M04_20261206_160554.txt)

## 12. Rendimiento

### 12.1. Protocolo

La medición utiliza 160 solicitudes de lectura distribuidas entre cuatro escenarios, con seis trabajadores concurrentes.

- Catálogo.
- Listado de pedidos.
- Consulta de pedido propio.
- Resumen GraphQL.

Cada escenario contiene 40 solicitudes. La autenticación y el calentamiento se realizan fuera del tramo medido.

Los objetivos locales son:

| Indicador | Objetivo |
|---|---:|
| Latencia p95 | Máximo 1.000 ms |
| Throughput | Mínimo 8 solicitudes por segundo |
| Errores | Máximo 1 % |

### 12.2. Resultados

| Indicador | Histórico | Actual A | Actual B |
|---|---:|---:|---:|
| Solicitudes | 160 | 160 | 160 |
| Concurrencia | 6 | 6 | 6 |
| Latencia p95 | 5.690,38 ms | 512,59 ms | 270,81 ms |
| Throughput | 1,39 req/s | 23,62 req/s | 28,45 req/s |
| Errores | 0 | 0 | 0 |

Las dos ejecuciones actuales cumplen los objetivos establecidos.

Entre las ejecuciones A y B se observa una reducción del p95 de aproximadamente 47,17 % y un aumento del throughput de aproximadamente 20,45 %.

La comparación histórica es descriptiva porque existen diferencias de infraestructura y versión. No permite atribuir toda la mejora a una única modificación.

Las mediciones actuales tampoco constituyen una prueba causal aislada de una optimización específica.

El script de carga conserva los informes mediante nombres independientes para evitar sobrescribir los resultados históricos.

### 12.3. Evidencias

- [Reporte histórico](docs/evaluacion/REPORTE_CARGA.md)
- [Medición A](docs/evaluacion/evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002223_146875.json)
- [Medición B](docs/evaluacion/evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002908_328378.json)

La prueba no representa usuarios reales, escrituras concurrentes masivas ni capacidad de producción.

## 13. Incidencias y correcciones

| Incidencia | Observación | Acción y resultado |
|---|---|---|
| INC-01 | Tiempo de espera durante construcción independiente | Construcción individual y despliegue posterior exitoso |
| INC-02 | Acceso administrativo rechazado en primera suite ampliada | Ejecución con credencial local correcta, 24/24 |
| INC-03 | MongoDB temporalmente no disponible | Arranque recuperado sin eliminar volúmenes |
| INC-04 | Permisos excesivos de infraestructura | Usuarios diferenciados, Vault restringido y auditorías |
| INC-05 | Fallos de autenticación STOMP | Configuración obligatoria y revalidación real |
| INC-06 | Respuesta transitoria 502 durante compra | Conciliación de persistencia y reintento sin duplicación |
| INC-07 | Catálogo sin tratamiento visual suficiente | Estado vacío, aviso de error y recuperación |
| INC-08 | Registro incompleto ante caída de Clients | Compensación de Auth comprobada en ocho controles |
| INC-09 | Cobertura insuficiente de fallos GraphQL reales | Catorce controles de agregación, límites y recuperación |
| INC-10 | Conteo incorrecto de controles de regresión | Rectificación documental sin alterar resultados |

Las causas exactas de algunas interrupciones transitorias no fueron determinadas. Se distinguen las correcciones verificadas de las hipótesis sobre tiempos de espera y disponibilidad.

La evidencia original de los fallos permanece disponible.

## 14. Indicadores

El [inventario de pruebas](docs/evaluacion/INVENTARIO_PRUEBAS_FINAL.csv) consolida retrospectivamente los casos del plan, sus ampliaciones y las evidencias disponibles. La referencia técnica es `1a5847e`. Las fechas y versiones de cada ejecución se conservan en los registros originales.

### 14.1. Método de consolidación

Se identifica cada caso por su objetivo, condición y nivel de prueba. Los identificadores equivalentes se agrupan, mientras que las verificaciones aisladas, de integración real y de interfaz se distinguen cuando prueban condiciones diferentes. Las repeticiones por entorno, viewport o reintento se conservan en el historial. Las solicitudes de carga, capturas auxiliares y resúmenes de suites no se suman como casos adicionales.

El estado del ciclo del 3 al 8 de diciembre corresponde a la última observación registrada de cada caso en ese período. Los resultados intermitentes y los bloqueos anteriores permanecen en el historial. El inventario distingue los casos sin nueva ejecución durante el ciclo de los que carecen de un recorrido completo acreditado. Se trata de una conciliación documental posterior, no de un plan íntegramente fijado antes de las ejecuciones.

### 14.2. Resultados del plan consolidado

| Estado | Casos distintos |
|---|---:|
| Aprobados | 200 |
| Fallidos | 0 |
| Bloqueados | 0 |
| Sin ejecución acreditada en el ciclo | 16 |
| Total | 216 |

De los 16 casos sin ejecución acreditada durante el ciclo, nueve tienen observaciones visuales históricas y siete carecen de un recorrido completo documentado. Se conservan 11 registros adicionales de precondiciones o interrupciones de suites, sin tratarlos como casos de negocio nuevos.

### 14.3. Indicadores

| Indicador | Cálculo | Resultado |
|---|---|---:|
| Cobertura del diseño | 13/13 requisitos con criterios y pruebas | 100 % |
| Ejecución del plan consolidado | 200/216 casos distintos | 92,59 % |
| Aprobación observada en el ciclo | 200/200 casos ejecutados, según último resultado | 100 % |
| Logro demostrado conservador | 12/13 requisitos | 92,31 % |

R11 está demostrado en modalidad DEMO. La clasificación corresponde a los criterios técnicos de las matrices, no a la totalidad de procesos comerciales del caso original.

### 14.4. Revalidación del 8 de diciembre y comparación histórica

El 8 de diciembre se acreditaron 63 casos distintos aprobados del inventario. Los 153 restantes no se revalidaron individualmente ese día. Este subconjunto no representa una nueva ejecución íntegra de los 216 casos sobre el commit publicado.

Las seis suites comparables registraron 65/65 controles aprobados en cada instalación el 3 de diciembre. En la instalación independiente, incluyendo el primer intento de la suite ampliada, se registraron 83 aprobaciones, una falla y cinco bloqueos en 89 resultados. La aprobación de ejecuciones efectivas fue 83/84 = 98,81 % y la ejecución registrada fue 84/89 = 94,38 %. Estos recuentos históricos incluyen repeticiones y no se suman al indicador de casos distintos.

### 14.5. Validación adicional TLS

La ejecución 20261208_220726 registra 87 controles
aprobados, dos ciclos completos y ocho recorridos
con trazabilidad distribuida.

Los resultados se mantienen separados del inventario
histórico de 216 casos.

- [Cierre TLS](docs/evaluacion/CIERRE_TLS.md)
- [Resultado TLS](docs/evaluacion/evidencias/TLS/20261208_220726/resultado_integracion_tls.json)

## 15. Decisiones arquitectónicas

### REST frente a gRPC

Se conserva REST con mensajes JSON porque los contratos actuales utilizan operaciones de tamaño acotado y no requieren streaming.

No se ha acreditado una necesidad que justifique incorporar servidores y clientes gRPC adicionales.

### GraphQL

Se utiliza para consultas agregadas que requieren información de Orders e Inventory.

No reemplaza las operaciones transaccionales de los servicios.

### Analítica

Los reportes permanecen en los servicios actuales. No se incorpora un servicio analítico independiente porque no se dispone de una caracterización de volumen que justifique esa separación.

### Persistencia

MongoDB se mantiene como infraestructura compartida con usuarios y permisos diferenciados por colección.

La separación lógica de responsabilidades no implica bases de datos físicas independientes.

### Mensajería

ActiveMQ desacopla el consumo de eventos de la confirmación comercial.

La idempotencia del consumidor reduce duplicaciones, pero no garantiza atomicidad distribuida ni entrega exactamente una vez en todos los escenarios.

Registro completo: [ADR de analítica y comunicación](docs/decisiones/ADR_Analitica_y_Comunicacion.md).

## 16. Instalación y reproducción

### 16.1. Requisitos

- Docker Desktop con contenedores Linux.
- Docker Compose.
- Python 3.14.
- Node.js para las pruebas JavaScript.
- Git.
- Navegador actualizado.
- Conexión a Internet para la construcción inicial.

### 16.2. Despliegue HTTPS

Consultar la [guía TLS](docs/evaluacion/GUIA_TLS.md).

La aplicación se encuentra en https://localhost:8443
cuando se activa compose.tls.yaml.

La guía incluye generación de certificados, despliegue,
validación, confianza del navegador y recuperación.

Los procedimientos siguientes corresponden al modo
HTTP histórico. Detener primero el perfil TLS.

### 16.2.1. Configuración HTTP histórica

Desde la raíz del repositorio:

```powershell
py -3.14 backend/scripts/init_local_env.py
docker compose config --quiet
docker compose up -d --build
docker compose ps -a
```

Los inicializadores Vault Init y Mongo Init deben finalizar con código 0.

MongoDB debe alcanzar el estado healthy.

Las credenciales se generan en `.env` y no deben compartirse.

### 16.3. Acceso en modo HTTP histórico

| Componente | Dirección |
|---|---|
| Aplicación | http://127.0.0.1:8080 |
| API Gateway | http://127.0.0.1:8000/docs |
| Vault | http://127.0.0.1:8200 |
| ActiveMQ | http://127.0.0.1:8161 |

### 16.4. Preparación de pruebas

```powershell
py -3.14 -m pip install httpx==0.28.1
py -3.14 backend/scripts/preflight_e3.py
```

### 16.5. Integración y regresión

```powershell
py -3.14 backend/pruebas/ejecutar_integracion_e3_cliente_nuevo.py
py -3.14 backend/pruebas/pruebas_ampliadas_e3.py
node frontend/tests/api-client.test.js
```

### 16.6. Auditorías

```powershell
docker compose --profile auditoria up -d mongo-audit

py -3.14 backend/pruebas/auditoria_seguridad_e3.py
py -3.14 backend/pruebas/auditoria_limites_e3.py
py -3.14 backend/pruebas/auditoria_recuperacion_e3.py
py -3.14 backend/pruebas/auditoria_registro_compensacion.py
py -3.14 backend/pruebas/auditoria_graphql_real.py

docker compose --profile auditoria rm --stop --force mongo-audit
```

Las auditorías deben realizarse exclusivamente en un entorno controlado con datos ficticios.

Algunos procedimientos interrumpen temporalmente servicios o requieren cuentas de prueba y pedidos previamente registrados.

Las referencias a pedidos concretos deben adaptarse a los datos del entorno cuando corresponda.

No deben ejecutarse estas pruebas destructivas contra una instalación de producción.

### 16.7. Rendimiento

```powershell
py -3.14 backend/pruebas/prueba_carga.py
```

Utilizar una cuenta ficticia con pedidos disponibles.

Las credenciales solicitadas durante la ejecución no deben incorporarse a los informes.

### 16.8. Protocolo manual responsivo

1. Abrir la aplicación en un navegador.
2. Consultar el catálogo.
3. Intentar iniciar sesión con credenciales inválidas.
4. Iniciar sesión con una cuenta ficticia válida.
5. Agregar productos al carrito.
6. Verificar cantidades, importes y mensajes.
7. Completar un pedido de prueba.
8. Confirmar el pago desde una cuenta administrativa.
9. Consultar el pedido y su comprobante.
10. Registrar dimensiones, resultados y referencias de operación.

Repetir las comprobaciones en escritorio y móvil emulado.

Las dimensiones documentadas incluyen 918 x 768 y 390 x 844.

### 16.9. Recuperación

Para restaurar servicios después de una interrupción controlada:

```powershell
docker compose start clients inventory orders activemq
docker compose ps -a
py -3.14 backend/scripts/preflight_e3.py
```

Para regenerar el token restringido del Gateway con Vault disponible:

```powershell
docker compose run --rm --no-deps vault-init
```

Para detener la instalación conservando los datos:

```powershell
docker compose down
```

No utilizar `docker compose down -v` sobre la instalación principal, ya que elimina volúmenes.

Una instalación independiente debe utilizar un nombre de proyecto diferente, credenciales propias y volúmenes separados. Los puertos del anfitrión deben quedar disponibles antes de iniciarla.

La comprobación de persistencia posterior al arranque no equivale a una prueba completa de restauración desde un respaldo externo.

## 17. Alcance de la validación y continuidad

| Aspecto | Condición evaluada |
|---|---|
| Infraestructura | Despliegue local mediante Docker Compose, Vault en modo desarrollo. HTTPS en los servicios de negocio. TLS pendiente en Vault, MongoDB, ActiveMQ y Nginx a Frontend. |
| Integraciones externas | Pagos y correo en modalidad DEMO. Los comprobantes son comerciales y no tributarios. |
| Reglas comerciales | Disponibilidad de productos y distancia de despacho aproximada en línea recta, sin reserva cuantitativa de inventario. |
| Consistencia | Compensación de registros, idempotencia y recuperación de eventos en los escenarios documentados. No se acredita atomicidad distribuida ni entrega transaccional general. |
| Interfaz | Escritorio y móvil emulado en las dimensiones registradas. |
| Datos y rendimiento | Datos ficticios y cargas controladas en el entorno local. |
| Cobertura | Controles funcionales y de seguridad identificados en las matrices. Los escenarios complementarios de fallo GraphQL se verificaron mediante API. |
| Reproducción | Instalación independiente del 3 de diciembre y regresión posterior en la instalación principal. |

Las prioridades de continuidad corresponden a TLS de infraestructura, configuración de infraestructura para producción, observabilidad, restauración desde respaldos, proveedores externos y evaluación de capacidad con cargas representativas.

La instalación independiente histórica se realizó
en modo HTTP. La ampliación TLS se validó sobre la
instalación principal mediante dos ciclos automatizados.

Las mediciones de carga y capturas históricas no
corresponden al despliegue TLS.

Consultar el [plan de continuidad](docs/evaluacion/CONTINUIDAD_TLS_INFRAESTRUCTURA.md).

## 18. Conclusiones

La ampliación TLS incorpora cifrado y validación de
identidad en las comunicaciones HTTP de negocio.
La última ejecución registra 87 controles aprobados.

Tokyo Noodles integra una interfaz comercial con servicios de identidad, catálogo, clientes, pedidos, pagos, consultas agregadas y mensajería.

Las ejecuciones documentadas respaldan el funcionamiento de los recorridos comerciales evaluados, la protección de recursos, la persistencia, el control de duplicaciones y la recuperación frente a fallos específicos.

La instalación independiente permitió reproducir las seis suites comparables con datos y credenciales separados.

Las mediciones actuales cumplen los objetivos locales de rendimiento definidos.

La clasificación técnica de cierre identifica doce requisitos demostrados y uno demostrado en modalidad DEMO, con las limitaciones registradas en las matrices.

El sistema constituye una implementación funcional dentro del entorno evaluado, respaldada por los procedimientos de instalación, pruebas y evidencias documentados.

## 19. Documentación y contribuciones

### Documentos principales

| Documento | Contenido |
|---|---|
| [Índice final](docs/evaluacion/INDICE_EVIDENCIAS_FINAL.md) | Requisitos y evidencias |
| [Inventario](docs/evaluacion/INVENTARIO_EVIDENCIAS_FINAL.csv) | Identificadores, rutas y SHA-256 |
| [Matriz de trazabilidad](docs/evaluacion/MATRIZ_TRAZABILIDAD_E3.csv) | Criterios, pruebas y conclusiones |
| [Matriz ampliada](docs/evaluacion/MATRIZ_AMPLIADA_E3.csv) | Detalle de validación |
| [Cierre de validación](docs/evaluacion/CIERRE_VALIDACION_E3.md) | Resultados históricos comparables |
| [Cierre complementario](docs/evaluacion/CIERRE_COMPLEMENTARIO_E3.md) | Validaciones adicionales |
| [Registro de ejecuciones](docs/evaluacion/REGISTRO_EJECUCIONES_E3.md) | Historial de pruebas |
| [Historial de cambios](docs/evaluacion/HISTORIAL_CAMBIOS_FINAL.md) | Versiones e incrementos |
| [Declaración de herramientas utilizadas](docs/evaluacion/DECLARACION_USO_IA.md) | Asistencia durante el desarrollo |

Los documentos históricos conservan las conclusiones correspondientes a sus fechas de elaboración. El presente informe y las columnas de cierre final de las matrices consolidan el estado posterior.

### Contribuciones

Patricio Frez Valenzuela es el responsable de la integración, ejecución local de pruebas, revisión de resultados y preparación de la entrega.

Las contribuciones técnicas se respaldan mediante el historial Git, los archivos fuente, los registros de ejecución y las evidencias correspondientes.

El material audiovisual complementa la documentación y las pruebas reproducibles.

### Repositorio

https://github.com/black-flight/Repositorio-Desarrollo-Web-y-M-vil

## Referencias audiovisuales

- [Índice audiovisual](docs/evaluacion/INDICE_VIDEO.md)
- [Matriz de mejoras de Evaluación 2](docs/evaluacion/MATRIZ_MEJORAS_RECUPERACION_E2.md)
