# Plan de validación E3

**Proyecto:** Tokyo Noodles

**Responsable:** Patricio Frez Valenzuela

**Protocolo inicial:** vSIMPL-1

**Versión técnica de referencia:** 1a5847e721369fa123edfd497330e13abd2075bb

## 1. Objetivo y alcance

Validar la integración funcional, seguridad, persistencia, recuperación y rendimiento de Tokyo Noodles en Docker Compose local con datos ficticios.

Esta revisión consolida el plan inicial, sus ampliaciones y los registros de ejecución. Los documentos anteriores permanecen disponibles en el historial Git.

## 2. Inventario de flujos

| Requisito | Flujo | Pantalla | Rol | Servicios |
|---|---|---|---|---|
| R01 | F01 | catalogo | visitante | Gateway,Inventory,Mongo |
| R02 | F02 | registro | visitante | Gateway,Auth,Clients,Mongo |
| R03 | F03 | login | usuario | Gateway,Auth,Vault |
| R04 | F04 | carrito | usuario | Gateway,Orders,Clients,Inventory,Mongo |
| R05 | F04 | carrito | usuario | Orders,Mongo |
| R06 | F05 | gestion | admin | Payments,Orders,Mongo |
| R07 | F06 | carrito | usuario | Gateway,Orders,MongoDB |
| R08 | F07 | network+logs | usuario | Gateway,Vault,Auth,Orders,Mongo |
| R09 | F08 | resumen GraphQL | usuario | Gateway,GraphQL,Orders,Inventory |
| R10 | F09 | preparacion tras pago | admin,staff | Orders,ActiveMQ,Consumer,Mongo |
| R11 | F10 | verificar-correo | usuario | Clients,Mongo,API HTTP opcional |
| R12 | F11 | comprobante/reporte | admin,usuario | Orders,Mongo |
| R13 | F12 | responsive | visitante,usuario | Frontend,Gateway |

## 3. Riesgos y prioridades

| Requisito | Prioridad | Impacto |
|---|---|---|
| R01 | Alta | Imposibilidad de consultar productos |
| R02 | Alta | Cuenta o perfil inconsistente |
| R03 | Crítica | Acceso indebido |
| R04 | Crítica | Pedidos o importes incorrectos |
| R05 | Crítica | Duplicación de operaciones |
| R06 | Crítica | Estado de pago inconsistente |
| R07 | Alta | Despacho inválido |
| R08 | Alta | Pérdida de trazabilidad |
| R09 | Alta | Agregación incorrecta o acceso indebido |
| R10 | Alta | Pérdida o duplicación de eventos |
| R11 | Media | Validación de correo inconsistente |
| R12 | Media | Información comercial incorrecta |
| R13 | Alta | Interrupción de recorridos visuales |

La clasificación individual formaliza la priorización al cierre documental. Se priorizan identidad, integridad de pedidos, idempotencia, pagos y recuperación.

## 4. Criterios de aceptación

| Requisito | Criterio | Condición observable | Pruebas iniciales |
|---|---|---|---|
| R01 | CA01 | Catálogo de Inventory mediante Gateway. Estados normal, vacío, error y recuperación visibles. | P01 |
| R02 | CA02 | Alta de cuenta y perfil consistente. Validación y compensación si Clients falla. | P15 |
| R03 | CA03 | Autenticación, roles, propiedad, expiración y revocación aplicadas por el servidor. | P02,P18,P19 |
| R04 | CA04 | Pedido persistido con precios y totales calculados por el servidor. Manipulaciones rechazadas. | P07,P09,P23 |
| R05 | CA05 | Mismo cliente, código y contenido conservan un pedido. Contenido distinto genera conflicto. | P08,P20-P22,P39 |
| R06 | CA06 | Un pago por pedido. Confirmación DEMO protegida y estado pagado persistido. | P10-P11,P24-P26,P31-P32 |
| R07 | CA07 | Despacho dentro de 3 km. Rechazo fuera del radio y de coordenadas inválidas. | P27-P28 |
| R08 | CA08 | Correlación de solicitud, respuesta, registros y persistencia mediante X-Operacion. | M01 |
| R09 | CA09 | Resumen privado de Orders e Inventory con autorización, límites y recuperación. | P12,P29 |
| R10 | CA10 | Evento posterior al pago, autenticación STOMP, consumo lógico único y recuperación. | M02 |
| R11 | CA11 | Validación interna de código y persistencia en modalidad DEMO. | M03 |
| R12 | CA12 | Comprobante comercial y reporte por período contrastados con persistencia. | P33-P34 |
| R13 | CA13 | Catálogo, login, carrito y mensajes comprobados en las dimensiones registradas. | M04 |

## 5. Recorridos críticos

| Recorrido | Flujos | Éxito | Rechazo, fallo o límite | Recuperación |
|---|---|---|---|---|
| Lectura | F01, F07, F08 | Catálogo y resumen disponibles | Vacío, dependencia detenida y consulta excesiva | Catálogo y agregación recuperados |
| Escritura persistente | F04, F05, F06, F09, F11 | Pedido, pago, evento y comprobante | Manipulación, duplicado, fuera de radio y broker detenido | Reintento idempotente y recuperación |
| Acceso protegido | F02, F03, F08 | Registro, sesión y recurso propio | Datos inválidos, sesión ausente o expirada y recurso ajeno | Compensación y nueva sesión |

F01 a F12 identifican los flujos funcionales de las matrices. Los casos F01 a F04 de la suite de recuperación se interpretan dentro de esa suite. M01 a M08 identifican protocolos manuales.

## 6. Estrategia de ejecución

1. Preparar datos ficticios y cuentas por rol.
2. Registrar versión, estado inicial y conectividad.
3. Ejecutar integración, seguridad y límites.
4. Verificar recorridos desde navegador.
5. Provocar fallos controlados y comprobar recuperación y persistencia.
6. Repetir pruebas afectadas y registrar cada ejecución por separado.
7. Comparar rendimiento bajo condiciones equivalentes.

Consultar los [protocolos ampliados](PROTOCOLOS_AMPLIADOS_E3.md).

## 7. Inventario consolidado

El [inventario de pruebas](INVENTARIO_PRUEBAS_FINAL.csv) contiene 216 casos distintos según el criterio de agrupación descrito en el informe técnico.

| Requisito | Casos asociados | Aprobados en el ciclo | Sin ejecución acreditada en el ciclo |
|---|---:|---:|---:|
| R01 | 13 | 13 | 0 |
| R02 | 24 | 21 | 3 |
| R03 | 36 | 32 | 4 |
| R04 | 18 | 17 | 1 |
| R05 | 4 | 4 | 0 |
| R06 | 14 | 12 | 2 |
| R07 | 18 | 16 | 2 |
| R08 | 15 | 15 | 0 |
| R09 | 39 | 36 | 3 |
| R10 | 34 | 32 | 2 |
| R11 | 2 | 1 | 1 |
| R12 | 5 | 4 | 1 |
| R13 | 4 | 4 | 0 |

Los controles transversales permanecen en el inventario. Los subtotales por requisito no se suman para obtener indicadores globales porque un caso puede relacionarse con varios requisitos.

La conciliación del 3 al 8 de diciembre y la revalidación del 8 de diciembre se informan por separado. El commit de referencia identifica la consolidación técnica y no sustituye las versiones originales de ejecución.

## 8. Registro y cierre

Registrar requisito, criterio, caso, ejecución, fecha, versión, entorno, rol, precondición, resultado esperado, resultado observado, estado y evidencia.

Conservar resultados iniciales, incidencias, recuperaciones y regresiones.

- [Matriz de trazabilidad](MATRIZ_TRAZABILIDAD_E3.csv)
- [Matriz ampliada](MATRIZ_AMPLIADA_E3.csv)
- [Registro de ejecuciones](REGISTRO_EJECUCIONES_E3.md)
- [Índice de evidencias](INDICE_EVIDENCIAS_FINAL.md)
- [Informe técnico](../../README.md)
