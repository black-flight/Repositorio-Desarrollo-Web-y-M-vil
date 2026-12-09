# Tokyo Noodles - Indice final de evidencias

Fecha de consolidacion: 8 de diciembre de 2026.

Base de consolidación: `9665510`.

Versión técnica de referencia: `1a5847e721369fa123edfd497330e13abd2075bb`.

Los registros anteriores conservan sus versiones y resultados.

## Requisitos y evidencias

### R01 - catalogo

**Estado:** DEMOSTRADO

Catalogo real operativo. Estado vacio y aviso de error visibles. Recuperacion de los ocho productos visibles sin perdida del catalogo.

**Alcance:** Estado vacio provocado mediante consulta controlada. La recuperacion requirio dos intentos. La captura de recuperacion conserva ambos resultados de la consola.

- [preflight_20261203_211704.json](evidencias/preflight_20261203_211704.json)
- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [preflight_20261203_225114.json](evidencias/INSTALACION_LIMPIA/preflight_20261203_225114.json)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [8.png](evidencias/E3_capturas_finales/8.png)
- [3.png](evidencias/E3_capturas_finales/3.png)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)
- [R01_INDISPONIBILIDAD_20261208_004436.jsonl](evidencias/CIERRE_COMPLEMENTARIO/R01_INDISPONIBILIDAD_20261208_004436.jsonl)
- [R01_CATALOGO_VACIO.png](evidencias/CIERRE_COMPLEMENTARIO/R01_CATALOGO_VACIO.png)
- [R01_CATALOGO_RECUPERADO.png](evidencias/CIERRE_COMPLEMENTARIO/R01_CATALOGO_RECUPERADO.png)
- [preflight_20261208_004603.json](evidencias/preflight_20261208_004603.json)

### R02 - registro

**Estado:** DEMOSTRADO

8/8 controles reales aprobados. Compensacion verificada en MongoDB. Registro posterior consistente.

**Alcance:** Se induce indisponibilidad de Clients. No cubre todas las modalidades de fallo distribuido.

- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json](evidencias/run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json](evidencias/INSTALACION_LIMPIA/run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json)
- [run_catalogo_registro_aislado_20261204_141506.json](evidencias/CIERRE_COMPLEMENTARIO/run_catalogo_registro_aislado_20261204_141506.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)
- [run_registro_compensacion_real_20261208_004828.json](evidencias/CIERRE_COMPLEMENTARIO/run_registro_compensacion_real_20261208_004828.json)
- [preflight_20261208_004921.json](evidencias/preflight_20261208_004921.json)

### R03 - login

**Estado:** DEMOSTRADO

Identidad, permisos y revocacion. Expiracion inducida.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json](evidencias/run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json)
- [SEG_VAULT_FINAL_20261203_211428.txt](evidencias/SEG_VAULT_FINAL_20261203_211428.txt)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json](evidencias/INSTALACION_LIMPIA/run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json)

### R04 - carrito

**Estado:** DEMOSTRADO

Precios contrastados con Inventory y MongoDB reales. Manipulaciones rechazadas. Fallos de Inventory adicionales validados en aislamiento.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json](evidencias/run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json](evidencias/INSTALACION_LIMPIA/run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json)
- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)
- [PERSISTENCIA_RESTAURADA_20261203_233807.txt](evidencias/PERSISTENCIA_RESTAURADA_20261203_233807.txt)
- [7.png](evidencias/E3_capturas_finales/7.png)

### R05 - carrito

**Estado:** DEMOSTRADO

Idempotencia, conflicto y concurrencia sin duplicados.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json](evidencias/run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json](evidencias/INSTALACION_LIMPIA/run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json)

### R06 - gestion

**Estado:** DEMOSTRADO

Pago simulado unico y confirmacion administrativa protegida.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json](evidencias/run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [TRAZABILIDAD_VISUAL_20261203_215300.txt](evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json](evidencias/INSTALACION_LIMPIA/run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json)
- [PERSISTENCIA_RESTAURADA_20261203_233807.txt](evidencias/PERSISTENCIA_RESTAURADA_20261203_233807.txt)
- [6.png](evidencias/E3_capturas_finales/6.png)
- [5.png](evidencias/E3_capturas_finales/5.png)
- [2.png](evidencias/E3_capturas_finales/2.png)

### R07 - carrito

**Estado:** DEMOSTRADO

Limites 2.999 y 3.001 km y coordenadas invalidas comprobados en integracion real. Casos adicionales aislados.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json](evidencias/run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json](evidencias/INSTALACION_LIMPIA/run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json)
- [run_pedidos_delivery_aislado_20261204_131221.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_aislado_20261204_131221.json)
- [run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json](evidencias/CIERRE_COMPLEMENTARIO/run_pedidos_delivery_real_be7a0cb5-cd6e-4a37-bdc6-c5fd43bc201c.json)

### R08 - network+logs

**Estado:** DEMOSTRADO

Trazabilidad real desde navegador. Insercion original con respuesta Gateway 502 y reintento HTTP 200 sin duplicacion. Operaciones diferenciadas.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [SEG_VAULT_FINAL_20261203_211428.txt](evidencias/SEG_VAULT_FINAL_20261203_211428.txt)
- [TRAZABILIDAD_VISUAL_20261203_215300.txt](evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json](evidencias/INSTALACION_LIMPIA/run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json)
- [R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_CATALOGO_20261204_141930.txt)
- [R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_CIERRE_DOCUMENTAL_CATALOGO_20261204_143858.txt)
- [R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt](evidencias/CIERRE_COMPLEMENTARIO/R08_TRAZABILIDAD_PEDIDO_20261204_175753.txt)
- [PERSISTENCIA_RESTAURADA_20261203_233807.txt](evidencias/PERSISTENCIA_RESTAURADA_20261203_233807.txt)
- [R08_01_CATALOGO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_01_CATALOGO_NETWORK.png)
- [R08_02_PEDIDO_NETWORK.png](evidencias/CIERRE_COMPLEMENTARIO/R08_02_PEDIDO_NETWORK.png)

### R09 - resumen GraphQL

**Estado:** DEMOSTRADO

14/14 controles reales aprobados. Agregacion, permisos, limites, respuesta parcial y recuperacion.

**Alcance:** Los fallos se comprobaron mediante API real. No se repitio la interfaz visual durante cada fallo.

- [run_e3_20261203_211708.json](evidencias/run_e3_20261203_211708.json)
- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json](evidencias/run_seguridad_adff53e3-9c65-41b7-9540-5df1bef0f587.json)
- [run_e3_20261203_225119.json](evidencias/INSTALACION_LIMPIA/run_e3_20261203_225119.json)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json](evidencias/INSTALACION_LIMPIA/run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json)
- [run_graphql_aislado_20261204_135413.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_aislado_20261204_135413.json)
- [7.png](evidencias/E3_capturas_finales/7.png)
- [run_graphql_real_20261208_005631.json](evidencias/CIERRE_COMPLEMENTARIO/run_graphql_real_20261208_005631.json)
- [preflight_20261208_005745.json](evidencias/preflight_20261208_005745.json)

### R10 - preparacion tras pago

**Estado:** DEMOSTRADO

Configuracion sin credenciales predeterminadas y autenticacion contra broker real. Regresion de recuperacion aprobada.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json](evidencias/run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json)
- [SEG_INFRAESTRUCTURA_20261203_194424.txt](evidencias/SEG_INFRAESTRUCTURA_20261203_194424.txt)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [TRAZABILIDAD_VISUAL_20261203_215300.txt](evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json](evidencias/INSTALACION_LIMPIA/run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json)
- [SEG_STOMP_CONFIG_20261204_024639.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_CONFIG_20261204_024639.txt)
- [SEG_STOMP_REVALIDACION_20261204_122243.txt](evidencias/CIERRE_COMPLEMENTARIO/SEG_STOMP_REVALIDACION_20261204_122243.txt)
- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)
- [PERSISTENCIA_RESTAURADA_20261203_233807.txt](evidencias/PERSISTENCIA_RESTAURADA_20261203_233807.txt)

### R11 - verificar-correo

**Estado:** DEMOSTRADO EN DEMO

Sin entrega externa de correo.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json](evidencias/run_limites_73e881a0-6356-460e-b380-edc45e9a1a6a.json)
- [TRAZABILIDAD_VISUAL_20261203_215300.txt](evidencias/TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json](evidencias/INSTALACION_LIMPIA/run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json)

### R12 - comprobante/reporte

**Estado:** DEMOSTRADO

Comprobante y reporte contrastados con persistencia. Comprobante no tributario.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [run_ampliada_20261203_211935.json](evidencias/run_ampliada_20261203_211935.json)
- [run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json](evidencias/run_recuperacion_863251cd-fae7-4a52-8ef2-56c6f3088f9a.json)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [run_ampliada_20261203_225700.json](evidencias/INSTALACION_LIMPIA/run_ampliada_20261203_225700.json)
- [run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json](evidencias/INSTALACION_LIMPIA/run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json)
- [REGRESION_STOMP_FINAL_20261206_160730.txt](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_STOMP_FINAL_20261206_160730.txt)
- [run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json](evidencias/CIERRE_COMPLEMENTARIO/run_recuperacion_887fcf67-b82a-4a23-867f-387f32eaae58.json)
- [4.png](evidencias/E3_capturas_finales/4.png)
- [1.png](evidencias/E3_capturas_finales/1.png)

### R13 - responsive

**Estado:** DEMOSTRADO

Login correcto e incorrecto, catalogo y carrito comprobados en 390x844 y 918x768 mediante DevTools. No dispositivo fisico.

**Alcance:** Conserva el alcance y las condiciones de las ejecuciones historicas.

- [regresion_frontend_20261203_212739.txt](evidencias/regresion_frontend_20261203_212739.txt)
- [PERSISTENCIA_VISUAL_20261203_214829.txt](evidencias/PERSISTENCIA_VISUAL_20261203_214829.txt)
- [R13_CIERRE_M04_20261206_160554.txt](evidencias/CIERRE_COMPLEMENTARIO/R13_CIERRE_M04_20261206_160554.txt)
- [1.png](evidencias/E3_capturas_finales/1.png)
- [2.png](evidencias/E3_capturas_finales/2.png)
- [3.png](evidencias/E3_capturas_finales/3.png)
- [4.png](evidencias/E3_capturas_finales/4.png)
- [5.png](evidencias/E3_capturas_finales/5.png)
- [6.png](evidencias/E3_capturas_finales/6.png)
- [7.png](evidencias/E3_capturas_finales/7.png)
- [8.png](evidencias/E3_capturas_finales/8.png)
- [R13_03_CATALOGO_MOVIL_MEDICION_390x844.png](evidencias/CIERRE_COMPLEMENTARIO/R13_03_CATALOGO_MOVIL_MEDICION_390x844.png)
- [R13_04_CATALOGO_ESCRITORIO_MEDICION.png](evidencias/CIERRE_COMPLEMENTARIO/R13_04_CATALOGO_ESCRITORIO_MEDICION.png)
- [R13_05_MOVIL_LOGIN_ERROR.png](evidencias/CIERRE_COMPLEMENTARIO/R13_05_MOVIL_LOGIN_ERROR.png)
- [R13_06_MOVIL_LOGIN_CORRECTO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_06_MOVIL_LOGIN_CORRECTO.png)
- [R13_07_MOVIL_CARRITO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_07_MOVIL_CARRITO.png)
- [R13_08_ESCRITORIO_LOGIN_ERROR.png](evidencias/CIERRE_COMPLEMENTARIO/R13_08_ESCRITORIO_LOGIN_ERROR.png)
- [R13_09_ESCRITORIO_LOGIN_CORRECTO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_09_ESCRITORIO_LOGIN_CORRECTO.png)
- [R13_10_ESCRITORIO_CARRITO.png](evidencias/CIERRE_COMPLEMENTARIO/R13_10_ESCRITORIO_CARRITO.png)

## Rendimiento

| Ejecucion | Solicitudes | Errores | p95 ms | req/s |
|---|---:|---:|---:|---:|
| [1](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002223_146875.json) | 160 | 0 | 512.59 | 23.62 |
| [2](evidencias/RENDIMIENTO_FINAL/run_carga_20261208_002908_328378.json) | 160 | 0 | 270.81 | 28.45 |

Ambas ejecuciones cumplen los objetivos establecidos.

El reporte historico se conserva por separado. Las diferencias de entorno impiden atribuir toda la mejora a una unica optimizacion.

## Incidencias y limitaciones

- Se conserva el primer HTTP 503 de autenticacion.
- Inventory requirio dos intentos de recuperacion.
- Los pagos y el correo corresponden al alcance DEMO.
- La interfaz movil se comprobo mediante emulacion.
- Las pruebas no certifican seguridad de produccion.
- Los recuentos de distintas suites no equivalen a casos unicos.

## Documentos relacionados

- [Matriz de trazabilidad](MATRIZ_TRAZABILIDAD_E3.csv)
- [Matriz ampliada](MATRIZ_AMPLIADA_E3.csv)
- [Plan de validacion](PLAN_VALIDACION_E3.md)
- [Reporte historico de carga](REPORTE_CARGA.md)
- [Inventario de archivos](INVENTARIO_EVIDENCIAS_FINAL.csv)


## Regresion final

- [Registro original](evidencias/CIERRE_COMPLEMENTARIO/REGRESION_FINAL_20261208_012245.json)
- [Rectificacion del resultado](RECTIFICACION_REGRESION_FINAL.md)
- [Integracion 14/14](evidencias/run_e3_20261208_012251.json)
- [Seguridad 11/11](evidencias/run_seguridad_e9fca826-065e-428d-a2b0-c4af3a088d56.json)
- [Limites 7/7](evidencias/run_limites_c7061002-4539-460a-8d5e-703b3a395de6.json)

Resultado tecnico: 15/15 controles aprobados.


## Arquitectura final

- [Modelo C4](../arquitectura/TokyoNoodles.dsl)
- [Validacion Structurizr](evidencias/CIERRE_COMPLEMENTARIO/VALIDACION_DSL_FINAL.json)


## Integridad de la distribucion

El inventario SHA-256 corresponde a los bytes almacenados en Git y distribuidos en el ZIP final. Las huellas registradas durante ejecuciones locales pueden diferir por la normalizacion LF/CRLF de Git.


## Inventario consolidado de pruebas

[Inventario de casos y ejecuciones](INVENTARIO_PRUEBAS_FINAL.csv). Cada fila conserva los identificadores de origen y las referencias de las observaciones. Los archivos originales permanecen en sus rutas.

## Referencias audiovisuales

- [Índice audiovisual](INDICE_VIDEO.md)
- [Matriz de mejoras E2](MATRIZ_MEJORAS_RECUPERACION_E2.md)

## Ampliación TLS

- [Cierre TLS](CIERRE_TLS.md)
- [Instalación TLS](GUIA_TLS.md)
- [Ejecución aprobada](evidencias/TLS/20261208_220726/resultado_integracion_tls.json)
- [Incidencia inicial](evidencias/TLS/20261208_220231/resultado_integracion_tls.json)
- [Trazabilidad](evidencias/TLS/20261208_220726/trazabilidad_tls.json)
- [Modelo C4](../arquitectura/TokyoNoodles_TLS.dsl)
- [Validación DSL](evidencias/TLS/VALIDACION_DSL_TLS.json)

Los resultados históricos conservan su alcance original.


## Evidencias visuales HTTPS S01

Fecha: 8 de diciembre de 2026.

Version de referencia: `33930c598a0f19ab64e628a749131695828f3a6a`.

- EV-0219: [S01_01_CERTIFICADO_CATALOGO.png](evidencias/TLS/FRONTEND_HTTPS/S01_01_CERTIFICADO_CATALOGO.png). Catalogo visible y conexion reconocida como segura.
- EV-0220: [S01_02_FORMULARIO_LOGIN.png](evidencias/TLS/FRONTEND_HTTPS/S01_02_FORMULARIO_LOGIN.png). Formulario de autenticacion servido mediante HTTPS.
- EV-0221: [S01_03_AUTENTICACION_PERFIL.png](evidencias/TLS/FRONTEND_HTTPS/S01_03_AUTENTICACION_PERFIL.png). Perfil de usuario ficticio obtenido tras autenticacion.
- EV-0222: [S01_04_PEDIDO_GRAPHQL.png](evidencias/TLS/FRONTEND_HTTPS/S01_04_PEDIDO_GRAPHQL.png). Pedido registrado y resumen GraphQL visible.
- EV-0223: [S01_05_MOVIL_CONSOLA.png](evidencias/TLS/FRONTEND_HTTPS/S01_05_MOVIL_CONSOLA.png). Catalogo en emulacion movil de 390 x 844.

Estas capturas complementan las pruebas automatizadas TLS. No constituyen por si solas una prueba de persistencia ni una nueva auditoria integral. La comprobacion movil utiliza emulacion. La consola conserva las advertencias observadas durante la captura.
