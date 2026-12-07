# Índice completo de capturas — Tokyo Noodles, Evaluación 3

**Período:** 27–28 de noviembre de 2026 (Chile).\
**Alcance:** 50 capturas (26 del primer ZIP, 17 del segundo y 7 del tercero).\
**Carpeta prevista:** una única carpeta de capturas dentro de `docs/evaluacion/evidencias/` (por ejemplo, `E3_capturas_ensayo/`).

## 1. Organización y uso

Extraer `E3_capturas_ensayo.zip`, `E3_capturas_adicionales.zip` y `E3_capturas_cierre.zip` en la misma carpeta. Reemplazar cualquier índice anterior (incluido `INDICE_CAPTURAS (1).md`) por este `INDICE_CAPTURAS.md`. Se conservan intactos los nombres 01–43 y se añaden 44–50; los enlaces son relativos a la carpeta de imágenes. Se numeran únicamente archivos existentes: el número 45 se reasigna a la pantalla inicial de Structurizr, pues la recuperación de Vault se recibió como texto y no como captura. El orden numérico no es estrictamente cronológico.

Las capturas se conservan como originales sin edición. Las horas de los archivos de origen corresponden a los registros de carga, no necesariamente a la hora local de ejecución. Las imágenes de preparación, errores esperados y diagnóstico se distinguen de las que demuestran resultados. No reemplazan los logs, matrices, protocolos o RUN originales.

**Antes de entregar o publicar:** ocultar códigos DEMO visibles (28, 32 y 33), datos personales de pestañas y marcadores, cualquier credencial o información privada. No incluir `.env`, respaldos privados de MongoDB ni logs sin depurar. Mantener los originales de forma privada y utilizar copias depuradas con los mismos nombres si corresponde.

## 2. Capturas del primer ZIP (01–26)

| Archivo | Observación |
|---|---|
| [01_catalogo_escritorio_network.png](01_catalogo_escritorio_network.png) | Catálogo visible y products 200. |
| [02_catalogo_x_operacion.png](02_catalogo_x_operacion.png) | Cabecera X-Operacion de catálogo. |
| [03_login_escritorio.png](03_login_escritorio.png) | Login y me 200. |
| [04_carrito_escritorio.png](04_carrito_escritorio.png) | Shio Ramen por 13800. |
| [05_compra_escritorio_cargando.png](05_compra_escritorio_cargando.png) | Creación de pedido y pago en curso. |
| [06_compra_escritorio_resultado.png](06_compra_escritorio_resultado.png) | Pedido, pago y GraphQL exitosos. |
| [07_pago_confirmacion_demo.png](07_pago_confirmacion_demo.png) | Diálogo de confirmación simulada. |
| [08_pago_confirmado.png](08_pago_confirmado.png) | Pedido pagado y test-confirm 200. |
| [09_comprobante_comercial.png](09_comprobante_comercial.png) | Comprobante no tributario, HTTP 200. |
| [10_reporte_ventas.png](10_reporte_ventas.png) | Reporte HTTP 200; total aún no contrastado independientemente. |
| [11_catalogo_movil.png](11_catalogo_movil.png) | Viewport emulado 390 x 844. |
| [12_compra_movil.png](12_compra_movil.png) | Segundo pedido y pago creados, GraphQL 200. |
| [13_mis_pedidos_movil.png](13_mis_pedidos_movil.png) | Listado de pedidos recuperado. |
| [14_persistencia_movil.png](14_persistencia_movil.png) | Ambos pedidos visibles después de recarga. |
| [15_restriccion_visual_cliente.png](15_restriccion_visual_cliente.png) | Panel de gestión restringido. |
| [16_reporte_cliente_403.png](16_reporte_cliente_403.png) | Reporte administrativo denegado. |
| [17_graphql_introspeccion_400.png](17_graphql_introspeccion_400.png) | Introspección rechazada. |
| [18_graphql_sin_token_401.png](18_graphql_sin_token_401.png) | Consulta sin token rechazada. |
| [19_pedido_ajeno_rest_graphql.png](19_pedido_ajeno_rest_graphql.png) | REST 403, GraphQL 200 con error y sin datos. |
| [20_graphql_intento_interrumpido_401.png](20_graphql_intento_interrumpido_401.png) | Intento de límite bloqueado por falta de token; causa exacta no confirmada. |
| [21_graphql_limite_413.png](21_graphql_limite_413.png) | Consulta propia 200 y consulta sobredimensionada 413 tras login. |
| [22_graphql_inventory_detenido.png](22_graphql_inventory_detenido.png) | Disponibilidad null y advertencia. |
| [23_docker_inventory_detenido.png](23_docker_inventory_detenido.png) | Estado detenido en Docker. |
| [24_graphql_inventory_recuperado.png](24_graphql_inventory_recuperado.png) | Disponibilidad true y advertencias vacías. |
| [25_docker_inventory_recuperado.png](25_docker_inventory_recuperado.png) | Contenedor activo. |
| [26_regresion_422_frontend.png](26_regresion_422_frontend.png) | Formulario muestra campo comuna y restricción; HTTP 422. |

## 3. Capturas adicionales del segundo ZIP (27–43)

| Archivo | Área | Observación |
|---|---|---|
| [27_registro_422_repeticion.png](27_registro_422_repeticion.png) | Registro y perfil | Repetición del rechazo por comuna de un carácter (HTTP 422). Complementa la captura 26. |
| [28_registro_exitoso_201_codigo_demo.png](28_registro_exitoso_201_codigo_demo.png) | Registro y correo DEMO | Registro corregido: HTTP 201; confirmación de cuenta y generación del código DEMO. El código es visible: ocultarlo antes de compartir. |
| [29_login_nuevo_cliente_200.png](29_login_nuevo_cliente_200.png) | Autenticación | Regreso al menú después del login; solicitudes login y me con HTTP 200, tras el registro 201. |
| [30_sesion_activa_nuevo_cliente.png](30_sesion_activa_nuevo_cliente.png) | Autenticación | Pantalla de acceso confirma sesión activa de regresion422_e3, ID USR-882351374, rol user; me 200. |
| [31_perfil_nuevo_cliente_200.png](31_perfil_nuevo_cliente_200.png) | Registro y perfil | Perfil obtenido mediante Auth, Gateway y Clients; comuna Maipú, cuenta activa y consulta del perfil HTTP 200. Datos ficticios declarados para la prueba. |
| [32_correo_demo_nuevo_codigo_200.png](32_correo_demo_nuevo_codigo_200.png) | Correo DEMO | Solicitud send-code HTTP 200; nuevo código y estado registrado_demo_sin_entrega; no se envió correo real. Ocultar código antes de compartir. |
| [33_correo_demo_codigo_validado_200.png](33_correo_demo_codigo_validado_200.png) | Correo DEMO | verify HTTP 200; estado codigo_demo_validado_sin_verificacion_externa; correo verificado externamente: false. Ocultar código antes de compartir. |
| [34_delivery_formulario_cobertura.png](34_delivery_formulario_cobertura.png) | Delivery | Formulario de delivery: cobertura de 3 km en línea recta y campos de dirección/coordenadas; preparación de la prueba. |
| [35_delivery_fuera_radio_solicitud.png](35_delivery_fuera_radio_solicitud.png) | Delivery | Datos de prueba fuera de cobertura enviados; orders todavía pendiente. Evidencia de ejecución en curso, no del resultado. |
| [36_delivery_fuera_radio_422.png](36_delivery_fuera_radio_422.png) | Delivery | POST orders HTTP 422 y formulario conservado. Mensaje de error parcialmente oculto por el modal; se completa con la captura 37. |
| [37_delivery_fuera_radio_mensaje_carrito.png](37_delivery_fuera_radio_mensaje_carrito.png) | Delivery | Mensaje completo: destino fuera del radio de 3 km; distancia recta 11.423 km. HTTP 422, producto y subtotal de $13.800 conservados. Ausencia de inserciones pendiente de comprobación independiente. |
| [38_logout_token_presente.png](38_logout_token_presente.png) | Sesiones | Token disponible en memoria temporal para la prueba de revocación (true), sin mostrar su valor; preparación. |
| [39_logout_revocacion_200_401.png](39_logout_revocacion_200_401.png) | Sesiones | Mismo token: HTTP 200 antes del logout; eliminación local true; HTTP 401 al reutilizarlo después; revocación comprobada. No se ve el HTTP específico del endpoint logout en esta captura. |
| [40_docker_volumenes_servicios_activos.png](40_docker_volumenes_servicios_activos.png) | Despliegue | Diagnóstico previo: volumen mongo_data del proyecto identificado, 12 contenedores activos y MongoDB saludable. No acredita recreación de los contenedores. |
| [41_docker_compose_servicios_configurados.png](41_docker_compose_servicios_configurados.png) | Despliegue | Diagnóstico previo de Compose: lista de 13 servicios (incluye vault-init), volumen mongo_data y comandos de inspección. Captura complementaria con historial de terminal. |
| [42_docker_compose_diagnostico_comandos.png](42_docker_compose_diagnostico_comandos.png) | Despliegue | Vista complementaria de los comandos de diagnóstico, con salida parcial y parte del historial de la recuperación de Inventory. |
| [43_docker_build_definitivo_9_de_9.png](43_docker_build_definitivo_9_de_9.png) | Despliegue | Construcción de las nueve imágenes completada y mensaje de respaldo privado generado; los contenedores anteriores permanecen activos. No demuestra despliegue ni restauración del respaldo. |

## 4. Capturas nuevas del tercer ZIP (44–50)

| Archivo | Área | Observación |
|---|---|---|
| [44_incidencia_despliegue_definitivo.png](44_incidencia_despliegue_definitivo.png) | Despliegue | Imágenes definitivas verificadas en los servicios visibles; Auth, Inventory y Orders reiniciándose, consultas MongoDB fallidas por contenedor detenido. Conservación del ID no implica que el servicio esté activo. |
| [45_structurizr_vistas_disponibles.png](45_structurizr_vistas_disponibles.png) | Arquitectura | Structurizr local reconoce Contexto, Contenedores y ComponentesGateway. Miniaturas aún no disponibles; aparecen ocho indicadores de inspección sin detalle abierto. No es captura de recuperación de Vault. |
| [46_DSL_C1_Contexto.png](46_DSL_C1_Contexto.png) | Arquitectura C1 | Diagrama renderizado: visitante, cliente, administrador y operador técnico; Tokyo Noodles, Vault, API de correo opcional y ActiveMQ. Describe el contexto lógico. |
| [47_DSL_C2_Contenedores.png](47_DSL_C2_Contenedores.png) | Arquitectura C2 | Vista renderizada con frontend, API Gateway, Auth, Inventory, Clients, Orders, Payments, GraphQL, MongoDB y Events Consumer; relaciones con Vault, ActiveMQ y correo opcional. La escala reduce la legibilidad; usar el DSL original para ampliar. |
| [48_DSL_C3_Componentes.png](48_DSL_C3_Componentes.png) | Arquitectura C3 | Componentes del Gateway: entrada HTTP, autenticación, políticas de rutas, cliente Vault, proxy REST y proxy GraphQL; dependencias visibles. Modelo conceptual, no traza de una ejecución. |
| [49_GraphQL_validacion_definitiva.png](49_GraphQL_validacion_definitiva.png) | GraphQL definitivo | Brave, viewport emulado 1024 × 844. Pedido ORD-69EF06D0B7EB: pagado, total 13800, Shio Ramen ×1, disponibleActual=true, advertencias=[], Sin errores=true. Coincide con persistencia anterior. |
| [50_GraphQL_consulta_preliminar.png](50_GraphQL_consulta_preliminar.png) | GraphQL definitivo | Consulta previa en consola desde Mis pedidos; devuelve objeto data con resumenPedido plegado. Complementaria; los valores completos están en la captura 49. |

## 5. Referencia rápida por recorrido

| Recorrido o control | Capturas | Alcance observado |
|---|---|---|
| Catálogo y trazabilidad | 01–02, 11 | Catálogo, HTTP 200 y X-Operacion. |
| Registro y perfil | 26–31 | Rechazo 422, corrección 201 y consulta del perfil. |
| Correo DEMO | 28, 32–33 | Generación y validación interna, sin correo real ni verificación externa. |
| Autenticación y sesiones | 03, 29–30, 38–39 | Login, sesión activa y rechazo del mismo token tras logout. |
| Compra y pago | 04–08, 12–14 | Dos compras observadas; pago simulado confirmado en la primera. |
| Comprobante y reporte | 09–10 | Consultas exitosas; comprobante no tributario y reporte de prueba. |
| Seguridad y GraphQL | 15–21 | Restricciones de rol, autenticación, aislamiento, introspección y tamaño. |
| Degradación y recuperación | 22–25 | Inventory detenido y recuperado; GraphQL conserva el pedido. |
| Delivery | 34–37 | Rechazo fuera de 3 km y carrito conservado. |
| Preparación del despliegue | 40–43 | Configuración, diagnóstico, respaldo reportado y construcción. No prueba arranque definitivo. |
| Incidencia del despliegue | 44 | Fallo inicial y contenedores de aplicación en versión definitiva. Recuperación acreditada por logs de texto, no por imagen. |
| Arquitectura C4 | 45–48 | Workspace disponible y tres vistas renderizadas en Structurizr local. |
| GraphQL definitivo | 49–50 | Consulta autenticada con datos correctos y sin errores, después del despliegue. |

## 6. Evidencia complementaria de texto

Resultado de persistencia del rechazo 422 de registro (transcripción de la salida de PowerShell compartida; no archivo original):

```json
{"usuarios":0,"clientes_por_correo":0,"clientes_por_email":0}
```

Consulta filtrada por usuario `regresion422_e3` y correo `regresion422@example.com`, antes del registro exitoso. No prueba ausencia de cualquier otro registro.

Archivos de texto cuya creación fue confirmada por el usuario en su equipo (no incluidos en los ZIP de imágenes):

- `E3_compra_ORD-69EF06D0B7EB.txt`
- `E3_pago_ActiveMQ_ORD-69EF06D0B7EB.txt`
- `E3_movil_ORD-2FE3A6909739.txt`
- `regresion_frontend_20261127_223305.txt`

### Registros posteriores al despliegue definitivo (28 de noviembre)

Los siguientes archivos fueron reportados como generados en `docs/evaluacion/evidencias/` del equipo del usuario; no se incluyen en el ZIP de capturas:

- `preflight_20261128_021828.json`: 5/5 comprobaciones aprobadas.
- `run_ampliada_20261128_021905.json`: 24 aprobadas, 0 fallidas, 0 bloqueadas; RUN `d0190a5f-2815-45b3-9eb9-cadf588df1d6`. Los códigos HTTP no sustituyen la verificación semántica ni las pruebas de navegador.
- `E3_VALIDACION_DEFINITIVA.txt`: IDs de imágenes Docker, cuatro huellas SHA256 de archivos, operaciones correlacionadas y consultas directas a MongoDB. Pedido `ORD-0CBB3028E7C0`, total 13800, pagado; pago `PAY-C2AD1C5DA48D` pagado; evento `ORDER_PAID:ORD-0CBB3028E7C0` almacenado por el consumidor. El publicador no recibe confirmación directa del consumo.

Otras salidas textuales compartidas en el chat (no se afirma que existan como archivos individuales en el repositorio):

- Infraestructura detenida con código 255; MongoDB, Vault y ActiveMQ reiniciados; se conservaron los pedidos `ORD-69EF06D0B7EB` y `ORD-2FE3A6909739`. Causa original de la detención simultánea no confirmada.
- Catálogo HTTP 503 por acceso a Vault HTTP 403; vault-init falló con código 2 e invalid token. Comparación sin mostrar secretos: Vault antiguo no coincidía con Gateway ni vault-init definitivos. Tras recrear Vault e inicializar secretos, vault-init salió con 0 y catálogo devolvió 200, `kv_read status=ok` y `secret_check=ok`, operación `1077a66e-04db-4d7a-9759-818016b0e990`. MongoDB conservado.
- Regresión aislada del frontend: 7 solicitudes verificadas, regresión 422 aprobada, salida 0.
- Structurizr: comando de validación con salida 0; tres vistas renderizadas posteriormente (46–48). La captura 45 no permite identificar el detalle de las ocho inspecciones.

## 7. Estado al cierre de este índice

- Despliegue de aplicación, recuperación del catálogo, persistencia y mensajería verificados en texto; capturas 44–50 complementan estos registros. No se inventaron capturas de terminal para resultados recibidos solo como texto.
- DSL presente y visualizado en C1, C2 y C3. Pendiente de examinar los detalles de Inspections; no se recibió captura de esa pantalla. Se recomienda exportar C2/C3 en alta resolución si se usan en el informe.
- Pendiente de verificar independientemente que el rechazo de delivery no generó registros, contrastar los totales del reporte, revisar persistencia de verificación DEMO si se exige, y determinar si falta repetir recorridos críticos en la versión final según la pauta.
- Pendiente de conciliar matrices, indicadores, cobertura y versión del código (las huellas disponibles identifican imágenes y cuatro archivos, no todo el código), auditar la rúbrica, grabar, defender y entregar. La restauración del respaldo privado no está acreditada.
- Este índice documenta evidencias disponibles; no declara cumplimiento total de la rúbrica ni una calificación oficial.

## 8. Convención para futuras capturas

Continuar desde `51_...png`. Agregar una fila con resultado observado, ejecución correspondiente y alcance. No renombrar 01–50 sin actualizar las referencias. Los registros de texto son evidencia independiente, no capturas PNG.
