# ADR - Seguridad del transporte

## Estado

Aceptada e implementada en el entorno local.

## Contexto

La topología anterior utilizaba HTTP entre el navegador,
Gateway y los servicios de negocio. La autenticación
no proporcionaba cifrado de transporte.

## Decisión

- Incorporar Nginx como proxy inverso.
- Admitir TLS 1.2 y 1.3.
- Redirigir HTTP mediante código 308.
- Generar una CA local y certificados individuales.
- Validar la cadena de confianza y la identidad del servidor.
- Habilitar TLS nativo en FastAPI y GraphQL.
- Utilizar HTTPS en las dependencias HTTP internas.
- Eliminar los puertos publicados de Frontend y Gateway.
- Conservar el modo HTTP para reproducción histórica.

## Alternativas

La terminación TLS únicamente en Nginx no protege las
solicitudes posteriores a Gateway y los microservicios.
Una malla de servicios o mTLS añade complejidad operativa
que queda fuera de este incremento.

## Consecuencias

Los certificados requieren gestión de vigencia y rotación.
Las claves privadas se generan localmente y se excluyen
del repositorio y del contexto de construcción.

Se conserva la autenticación mediante tokens y credenciales.
No se implementa mTLS.

## Validación

La ejecución 20261208_220726 registra 87 controles
aprobados, dos ciclos completos y ocho recorridos trazados.

- [Resultado](../evaluacion/evidencias/TLS/20261208_220726/resultado_integracion_tls.json)
- [Transporte interno](../evaluacion/evidencias/TLS/20261208_220726/transporte_interno.txt)
- [Transporte perimetral](../evaluacion/evidencias/TLS/20261208_220726/transporte_perimetral.txt)

## Continuidad

TLS permanece pendiente en Vault, MongoDB, ActiveMQ
y el enlace Nginx a Frontend.

La solución no constituye una configuración de producción.
