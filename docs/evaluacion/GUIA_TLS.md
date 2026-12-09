# Instalación y validación HTTPS

## Requisitos

Windows, Docker Desktop con contenedores Linux,
Docker Compose compatible con !reset, Python 3.14 y Git.

Ejecutar desde la raíz del repositorio.
Utilizar exclusivamente datos ficticios.

## Preparación

```powershell
py -3.14 backend/scripts/init_local_env.py
py -3.14 -m venv .tls-local/venv
& ".tls-local/venv/Scripts/python.exe" -m pip install -r requirements-tls.txt
& ".tls-local/venv/Scripts/python.exe" backend/scripts/generar_certificados_tls.py
```

Los certificados y claves se generan localmente.
No se distribuyen credenciales ni claves privadas.

## Despliegue

```powershell
$C = @("-f","compose.yaml","-f","compose.override.yaml","-f","compose.tls.yaml")
docker compose @C config --quiet
docker compose @C up -d --build
docker compose @C ps -a
```

Los inicializadores deben finalizar correctamente.

Aplicación: https://localhost:8443

Redirección: http://localhost:8081

Gateway y Frontend no publican directamente los puertos
8000 y 8080 en el modo TLS.

## Validación

```powershell
& ".tls-local/venv/Scripts/python.exe" backend/scripts/verificar_https.py
Get-Content backend/scripts/verificar_tls_interno.py -Raw | docker compose @C exec -T gateway python -
& ".tls-local/venv/Scripts/python.exe" backend/scripts/auditoria_integracion_tls.py
```

La auditoría crea clientes, pedidos y pagos ficticios.
Requiere pago y correo DEMO.

## Navegador

La CA privada no se reconoce automáticamente.
En un equipo de pruebas, verificar previamente su huella
y confiar explícitamente en la CA generada localmente.

```powershell
$CA = Import-Certificate -FilePath (Resolve-Path ".tls-local/pki/ca.pem").Path -CertStoreLocation Cert:/CurrentUser/Root
$CA.Thumbprint
```

Abrir https://localhost:8443 y comprobar el catálogo,
inicio de sesión y solicitudes de API.

Retirar la confianza al terminar:

```powershell
Remove-Item "Cert:/CurrentUser/Root/$($CA.Thumbprint)"
```

No importar claves privadas ni deshabilitar la
validación de certificados.

## Recuperación

Si se recrea Gateway o Frontend y Nginx conserva
direcciones internas anteriores:

```powershell
docker compose @C restart nginx
```

Detener conservando los volúmenes:

```powershell
docker compose @C down
```

Volver al modo HTTP histórico:

```powershell
docker compose @C down
docker compose up -d --build
```

No utilizar down -v en la instalación principal.

Los scripts históricos que utilizan 8000 y 8080
deben ejecutarse en el modo HTTP.

## Vigencia de certificados

La CA tiene una vigencia de 365 días.
Los certificados de servicio tienen 30 días.

Antes de la expiración, detener el perfil TLS,
resguardar privadamente la PKI anterior fuera de
su ubicación activa, generar una nueva y recrear
los servicios. Actualizar la confianza del navegador
y retirar la CA anterior si fue importada.

## Alcance

TLS se validó sobre la instalación principal.
No se acredita una instalación TLS independiente
desde cero ni la repetición de todas las pruebas
visuales, de carga y recuperación históricas.
