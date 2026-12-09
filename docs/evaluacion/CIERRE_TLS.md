# Cierre de validación TLS

Fecha: 8 de diciembre de 2026.

Base Git: 44e5a1783d2626663d16e3891a050dcd75ea3800.

Ejecución aprobada: 20261208_220726.

| Grupo | Aprobados | Fallidos |
|---|---:|---:|
| Configuración y aislamiento | 15 | 0 |
| Suites de transporte | 2 | 0 |
| Ciclo funcional 1 | 30 | 0 |
| Ciclo funcional 2 | 30 | 0 |
| Trazabilidad distribuida | 8 | 0 |
| Integridad de trazabilidad | 1 | 0 |
| Independencia de ciclos | 1 | 0 |
| Total | 87 | 0 |

Los dos ciclos incluyen 46 controles HTTP y 14 de
persistencia. Las suites de transporte se contabilizan
como dos controles dentro del total.

Los siete servicios internos negociaron TLS 1.3.
Se comprobó el rechazo de CA no confiable, identidad
incorrecta y HTTP sin cifrar.

## Incidencia

La ejecución 20261208_220231 se detuvo en F01.
El registro devolvió HTTP 201, pero la prueba exigía
incorrectamente conservar el identificador externo.

Se corrigió el script para validar el identificador
generado por Gateway y comprobar su propagación
mediante los registros de los servicios.

No se modificó el mecanismo de seguridad de Gateway.
La repetición obtuvo 87 aprobaciones y cero fallos.

## Evidencias

- [Ejecución inicial](evidencias/TLS/20261208_220231/resultado_integracion_tls.json)
- [Ejecución aprobada](evidencias/TLS/20261208_220726/resultado_integracion_tls.json)
- [Trazabilidad](evidencias/TLS/20261208_220726/trazabilidad_tls.json)
- [Transporte perimetral](evidencias/TLS/20261208_220726/transporte_perimetral.txt)
- [Transporte interno](evidencias/TLS/20261208_220726/transporte_interno.txt)
- [Comparación GraphQL 1](evidencias/TLS/20261208_220726/graphql_comparacion_ciclo_1.json)
- [Comparación GraphQL 2](evidencias/TLS/20261208_220726/graphql_comparacion_ciclo_2.json)

## Interpretación

Los 87 controles incluyen repeticiones y suites.
No equivalen a 87 casos únicos adicionales.

No se suman al inventario histórico de 216 casos.

Se utiliza una CA local, datos ficticios y pago
y correo DEMO.

No se acredita mTLS ni cifrado en MongoDB, Vault,
ActiveMQ o el enlace Nginx a Frontend.

Las pruebas visuales, de carga y recuperación
históricas conservan sus condiciones originales.
