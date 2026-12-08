# Cierre de validación de Tokyo Noodles

> Documento historico. El estado posterior se consolida en el [informe tecnico final](../../README.md) y el [indice final](INDICE_EVIDENCIAS_FINAL.md).

Fecha de ejecución: 03-12-2026.

## 1. Objetivo

Consolidar los resultados funcionales, de seguridad,
persistencia y reproducibilidad obtenidos en la instalación
principal y en una instalación independiente.

Se conservan los criterios originales del plan de validación
y el historial de ejecuciones, incluyendo fallos y bloqueos.

## 2. Resultados comparativos

| Conjunto | Principal | Independiente |
|---|---:|---:|
| Preflight | 5/5 | 5/5 |
| Integración principal | 14/14 | 14/14 |
| Suite ampliada | 24/24 | 24/24 |
| Seguridad | 11/11 | 11/11 |
| Límites | 7/7 | 7/7 |
| Recuperación | 4/4 | 4/4 |
| Total comparable | 65/65 | 65/65 |

Ambas instalaciones aprobaron las siete solicitudes
simuladas de la regresión JavaScript.

La instalación principal registró adicionalmente ocho
controles de Vault, siete controles de infraestructura
y ocho comprobaciones de persistencia visual.

El consolidado anterior de la instalación principal
corresponde a 88 controles aprobados.

Estos valores representan comprobaciones realizadas,
no casos únicos ni cobertura completa del código.

## 3. Indicadores

### I01. Cobertura del diseño

Requisitos asociados a criterios y pruebas / requisitos
identificados.

Resultado: 13/13 = 100 %.

Este indicador mide vinculación documental, no demuestra
por sí mismo la calidad ni el cumplimiento de los criterios.

### I02. Ejecución de suites comparables

Controles ejecutados / controles previstos para las seis
suites comparables.

Resultado final: 65/65 = 100 % por instalación.

El denominador corresponde a las seis suites seleccionadas
y no incluye todos los protocolos manuales del proyecto.

### I03. Aprobación observada

Pruebas aprobadas / (aprobadas + fallidas).

Últimas ejecuciones: 65/65 = 100 % en cada instalación.

Historial de las seis suites en la instalación independiente,
incluyendo la primera ejecución ampliada:

- Aprobadas: 83.
- Fallidas: 1.
- Bloqueadas: 5.
- Total de resultados registrados: 89.
- Resultados efectivamente ejecutados: 84.

Aprobación histórica: 83/84 = 98,81 %.

Ejecución histórica: 84/89 = 94,38 %.

Los diagnósticos adicionales, controles de infraestructura
y pruebas JavaScript se contabilizan por separado.

### I04. Demostración de criterios de aceptación

Evaluación conservadora según los resultados revisados:

| ID | Evidencia | Conclusión |
|---|---|---|
| R01 | P01, P05, capturas | Parcial. Falta acreditar vacío y error |
| R02 | P15-P17, L01-L02 | Parcial. Falta reversión ante caída de Clients |
| R03 | P02-P06, C02, C03, M06 | Demostrado |
| R04 | P07, P09, P20, P23 | Parcial. Falta contraste explícito del cálculo desde Inventory |
| R05 | P08, P21-P22, P39, L05 | Demostrado |
| R06 | P10-P11, P24-P26, P31-P32, L06 | Demostrado |
| R07 | P27-P28, L03-L04 | Parcial. Falta prueba explícita de coordenadas inválidas |
| R08 | Logs correlacionados y MongoDB | Parcial. Falta cadena completa desde Network |
| R09 | P12, P29, C03e | Parcial. Falta acreditar límites y recuperación en versión final |
| R10 | F01-F03 | Demostrado |
| R11 | L07 | Demostrado exclusivamente en modo DEMO |
| R12 | P33-P34, F04 y capturas | Demostrado |
| R13 | Capturas PC y móvil emulado | Parcial. Falta completar protocolo en ambos viewports |

Resultado conservador de criterios técnicos demostrados:

6/13 = 46,15 %.

Criterios parcialmente demostrados:

7/13 = 53,85 %.

Esta clasificación no equivale a un porcentaje de
funcionalidades operativas ni a una calificación.

La demostración integral según todas las evidencias
planeadas requiere completar la conciliación documental.

## 4. Instalación independiente

Se generó una copia de 76 archivos fuente.

No se reutilizó el archivo .env principal ni sus respaldos
privados.

Se generaron credenciales nuevas y se configuraron redes,
volúmenes e imágenes independientes mediante Docker Compose.

Se verificaron nueve imágenes de aplicación, 14 contenedores,
tres volúmenes identificados y una red.

MongoDB configuró siete usuarios con permisos diferenciados.

Vault generó automáticamente el token de lectura del Gateway.

Los dos inicializadores finalizaron con código 0.

La construcción reutilizó capas de caché disponibles.
No constituye una prueba de construcción sin caché.

## 5. Incidencias y recuperación

### INC-01. Construcción simultánea

Resultado observado: context deadline exceeded.

Acción: construcción individual del frontend y verificación
de las imágenes disponibles.

Resultado posterior: nueve imágenes disponibles y
despliegue independiente exitoso.

La causa interna exacta del tiempo de espera no se determinó.

### INC-02. Acceso administrativo

Resultado inicial de la suite ampliada:

18 aprobadas, una fallida y cinco bloqueadas.

El diagnóstico comprobó la coincidencia de la credencial
generada con Auth y el hash almacenado en MongoDB.

La repetición utilizó la credencial local mediante un
mecanismo de ejecución que no muestra su valor.

Resultado posterior: 24/24 aprobadas.

No se modificaron contraseñas ni criterios de aprobación.

### INC-03. Recuperación de MongoDB principal

Durante el arranque, MongoDB presentó estado unhealthy.

Los servicios dependientes no iniciaron.

Una comprobación posterior confirmó estado healthy,
cinco controles de salud correctos y ping exitoso.

Se completó el arranque sin eliminar volúmenes ni
reconstruir imágenes.

La causa exacta del retraso no se determinó.

Resultado posterior: preflight 5/5.

## 6. Persistencia tras recuperación

Se verificaron los dos pedidos utilizados en las
evidencias visuales anteriores.

| Campo | Escritorio | Móvil |
|---|---|---|
| Pedido | ORD-087457C9D2D5 | ORD-2881799A1C5C |
| Pago | PAY-A0D182291F5A | PAY-1E2459B53878 |
| Total CLP | 24910 | 13800 |
| Estado | listo | pagado |
| Pago confirmado | Sí | Sí |
| Evento consumido único | Sí | Sí |

Resultado: 8/8 comprobaciones aprobadas.

La lectura posterior se realizó directamente sobre MongoDB
mediante el perfil de auditoría.

No se crearon pedidos ni se modificaron documentos
durante esta comprobación.

## 7. Evidencias de instalación independiente

Directorio: evidencias/INSTALACION_LIMPIA/

- DESPLIEGUE_LIMPIO_20261203_225111.txt
- preflight_20261203_225114.json
- run_e3_20261203_225119.json
- run_ampliada_20261203_225157.json
- run_ampliada_20261203_225700.json
- run_seguridad_0c024a42-2253-40cd-8ad4-5b1bbf5d93d4.json
- run_limites_51bf00a0-988b-4fab-9a88-e2161c329489.json
- run_recuperacion_67ae0b86-d993-4bf5-8300-18f952abd133.json
- regresion_frontend_limpio_20261203_225836.txt

Evidencia del preflight tras restaurar la instalación principal:

- evidencias/preflight_20261203_232753.json

Los registros RESTAURACION_PRINCIPAL y
PERSISTENCIA_RESTAURADA se conservan con sus
respectivas marcas de tiempo.

## 8. Limitaciones

- El pago es simulado y no acredita una pasarela real.
- El correo DEMO no acredita entrega externa.
- El comprobante comercial no tiene carácter tributario.
- Vault funciona en modo desarrollo.
- La expiración de sesión se comprobó mediante una
  fecha inducida, no mediante espera natural.
- El móvil corresponde a emulación del navegador.
- Las capturas de escritorio y móvil utilizan la misma
  cuenta, aunque corresponden a pedidos diferentes.
- Los controles negativos específicos de infraestructura
  no se repitieron íntegramente en el entorno independiente.
- El identificador de versión Git definitivo debe
  incorporarse antes de publicar el paquete.
- La validación no acredita preparación para producción
  ni cobertura exhaustiva de seguridad.

## 9. Conclusión

La instalación independiente reprodujo las seis suites
comparables utilizando datos y credenciales nuevos.

Los resultados respaldan la integración funcional, el
control de acceso, la persistencia, la idempotencia y la
recuperación de mensajería en los escenarios ejecutados.

La recuperación posterior de la instalación principal
confirmó la conservación de los pedidos seleccionados.

Se mantiene el historial de fallos y correcciones como
parte del proceso de validación.

Los resultados se interpretan dentro de los límites de
las pruebas y no sustituyen una validación de producción.

## Actualizaci?n de validaci?n complementaria

Se incorporan los resultados posteriores del [cierre complementario](CIERRE_COMPLEMENTARIO_E3.md), incluyendo sus evidencias, incidencias y limitaciones.

Los resultados actualizados complementan las ejecuciones hist?ricas descritas en este documento. Para el estado t?cnico de cierre se deben consultar las matrices actualizadas y el informe complementario.
