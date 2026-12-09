# Historial de cambios

Historial Git de la implementación hasta el cierre técnico del 8 de diciembre de 2026.

La versión técnica de referencia corresponde al commit `1a5847e721369fa123edfd497330e13abd2075bb`, publicado en la rama `evaluacion3-entrega-final`.

El cierre incorpora las pruebas complementarias, rendimiento, matrices, diagramas y el informe técnico principal.

```text
1a5847e | 2026-12-08 | Consolidar entrega final E3 con pruebas, arquitectura e informe tecnico
9665510 | 2026-12-06 | Consolidar seguridad, integracion, pruebas y documentacion de Tokyo Noodles
aa8a184 | 2026-11-23 | Merge pull request #14 from black-flight/evaluacion3-integracion
b2ef4bd | 2026-11-23 | Evaluacion 3: integracion, validacion y evidencias
ba9cb0f | 2026-11-09 | Merge pull request #13 from black-flight/evaluacion2-final
11d37a2 | 2026-11-09 | entrega final
c4e2d04 | 2026-11-09 | Entrega evaluación 2
ffd52c4 | 2026-11-08 | Merge pull request #12 from black-flight/pr11
8a49fe8 | 2026-11-08 | documentación arquitectura
4348d9f | 2026-11-02 | Merge pull request #11 from black-flight/pr10
91ca070 | 2026-11-02 | mensajeria con activemq
527dc28 | 2026-10-04 | Merge pull request #10 from black-flight/pr9
814a16a | 2026-10-04 | autenticacion e identidad
80809f7 | 2026-09-28 | Merge pull request #9 from black-flight/pr8
9dc42ae | 2026-09-28 | vault y api gateway
b873108 | 2026-09-28 | orden de estructura del proyecto
ffaa325 | 2026-09-22 | Merge pull request #8 from black-flight/pr4
d104576 | 2026-09-22 | sketches
9281c05 | 2026-09-22 | Merge pull request #7 from black-flight/pr7
8de97d1 | 2026-09-22 | Entrega front End final
18876a2 | 2026-09-22 | actualización front
61d9dbe | 2026-09-21 | avance frontend responsivo
88bfb63 | 2026-09-17 | Merge pull request #6 from black-flight/pr7
3cd79d3 | 2026-09-17 | apis + apigateway para enrutamiento
37d3a43 | 2026-09-14 | Merge pull request #5 from black-flight/pr6
6dbe066 | 2026-09-14 | api rest bascia para consultar productos
f193626 | 2026-09-07 | Merge remote-tracking branch 'origin/pr5'
bf1079c | 2026-09-06 | graphql (server y usuario)pr5
02023d1 | 2026-09-06 | Merge remote-tracking branch 'origin/pr4'
2e9f354 | 2026-09-06 | sketch
c25981f | 2026-08-31 | cambios de nuevo xd
6d58aaa | 2026-08-31 | Añadidos de css en el inicio
590b45e | 2026-08-31 | inicio pr4 - creación del pr para editarlo luego
fe56649 | 2026-08-31 | Merge remote-tracking branch 'origin/pr3'
0840fde | 2026-08-31 | Merge remote-tracking branch 'origin/pr2'
48a57a8 | 2026-08-31 | Merge remote-tracking branch 'origin/black-flight-patch-1'
e27b2e5 | 2026-08-30 | Actualización cambios finales pr3
3e338b9 | 2026-08-22 | verificación de tipo de datos en consola
110ee89 | 2026-08-22 | js para cargar productos
3ebc244 | 2026-08-17 | Mejora de contenido de las páginas
25c6718 | 2026-08-17 | Estructura inicial y navegación php
94a48d5 | 2026-08-10 | Rename PR 1 to Frontend Responsivo PR1
f843d0c | 2026-08-10 | Update PR 1
b4473c7 | 2026-08-10 | Create PR 1

```

## Incremento TLS

Base: 44e5a1783d2626663d16e3891a050dcd75ea3800.

Rama: evaluacion3-tls.

Se incorporan Nginx, certificados individuales,
TLS interno y pruebas de transporte.

Se corrigió una incidencia del script de correlación
y se completaron dos ciclos funcionales.

Responsable de integración y ejecución local:
Patricio Frez Valenzuela.

- [Cierre TLS](CIERRE_TLS.md)
- [ADR](../decisiones/ADR_TLS.md)
