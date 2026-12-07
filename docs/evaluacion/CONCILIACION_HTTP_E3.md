# Conciliacion de evidencias HTTP - Evaluacion 3

## Ejecucion anterior

- RUN: 8df428f3-f2b6-4e3e-8ded-6e69f77ba8ee
- Fecha UTC: 2026-11-27T22:08:54.503811+00:00
- Fuente: evidencias/run_ampliada_20261127_190854.json
- Aprobadas: 18
- Fallidas: 1
- Bloqueadas: 5

P30 devolvio HTTP 401 en lugar de HTTP 200.
P31 a P35 quedaron bloqueadas.

## Ultima ejecucion HTTP recuperada

- RUN: d645cf25-3d54-42dd-80c0-38efed3a48f6
- Fecha UTC: 2026-11-27T22:11:33.947664+00:00
- Fuente: evidencias/run_ampliada_20261127_191133.json
- Aprobadas: 24
- Fallidas: 0
- Bloqueadas: 0

P30 devolvio HTTP 200.
P31 a P35 finalizaron aprobadas.

## Indicadores de la suite HTTP

| Indicador | Anterior | Ultima |
|---|---:|---:|
| Planificadas | 24 | 24 |
| Ejecutadas | 19 | 24 |
| Aprobadas | 18 | 24 |
| Fallidas | 1 | 0 |
| Bloqueadas | 5 | 0 |
| Ejecucion del plan de la suite | 79.17% | 100% |
| Aprobacion observada | 94.74% | 100% |

## Interpretacion y limitaciones

Se observa recuperacion de las seis pruebas afectadas.
La causa del fallo administrativo no esta confirmada.

Las nueve comprobaciones de E3_rechazos_y_limites.txt
son un subconjunto de las 24 pruebas, no pruebas adicionales.

Se vincularon nueve requisitos con resultados HTTP historicos.

Cuatro requisitos requieren otras fuentes de evidencia.

Los reportes no identifican un commit definitivo.

Las pruebas HTTP no sustituyen la validacion E2E
desde el navegador.

Ningun requisito se declara completamente demostrado
solo por esta conciliacion.

Los porcentajes corresponden a la suite HTTP,
no al cumplimiento global de Evaluacion 3.

## Actualizacion de cierre y reproducibilidad

Consultar [Cierre de validacion](CIERRE_VALIDACION_E3.md)
para los indicadores finales, resultados comparativos,
incidencias, limitaciones y evidencias de recuperacion.

La instalacion independiente reprodujo 65/65 controles
de las seis suites comparables.

La recuperacion de la instalacion principal registro
5/5 comprobaciones de conectividad y 8/8 comprobaciones
de persistencia de los pedidos seleccionados.

Los registros anteriores se conservan como historial.
