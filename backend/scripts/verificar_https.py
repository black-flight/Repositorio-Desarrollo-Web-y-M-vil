from pathlib import Path
import http.client
import ssl
import time
import urllib.request
import urllib.error

ROOT = Path(__file__).resolve().parents[2]
CA = ROOT / ".tls-local" / "pki" / "ca.pem"

contexto = ssl.create_default_context(cafile=str(CA))
contexto.minimum_version = ssl.TLSVersion.TLSv1_2

BASE = "https://localhost:8443"

for intento in range(30):
    try:
        with urllib.request.urlopen(
            BASE + "/api/public/products",
            context=contexto,
            timeout=5
        ) as respuesta:
            assert respuesta.status == 200
        break
    except (OSError, urllib.error.URLError):
        if intento == 29:
            raise
        time.sleep(2)

for ruta in ("/", "/registro.php", "/api/public/products"):
    with urllib.request.urlopen(
        BASE + ruta,
        context=contexto,
        timeout=10
    ) as respuesta:
        assert respuesta.status == 200
        print("HTTPS 200:", ruta)

for version in (
    ssl.TLSVersion.TLSv1_2,
    ssl.TLSVersion.TLSv1_3
):
    ctx = ssl.create_default_context(cafile=str(CA))
    ctx.minimum_version = version
    ctx.maximum_version = version

    conexion = http.client.HTTPSConnection(
        "localhost", 8443, context=ctx, timeout=5
    )

    conexion.connect()
    print("PROTOCOLO NEGOCIADO:", conexion.sock.version())
    conexion.close()

conexion = http.client.HTTPConnection(
    "localhost", 8081, timeout=5
)
conexion.request("GET", "/api/public/products")
respuesta = conexion.getresponse()

assert respuesta.status == 308
assert respuesta.getheader("Location") == (
    BASE + "/api/public/products"
)
conexion.close()

print("REDIRECCION HTTP: 308")

try:
    urllib.request.urlopen(
        BASE + "/api/public/products",
        context=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT),
        timeout=5
    )
except urllib.error.URLError as error:
    assert isinstance(
        error.reason, ssl.SSLCertVerificationError
    )
    print("CERTIFICADO SIN CA CONFIABLE: RECHAZADO")
else:
    raise AssertionError(
        "La CA local ya es confiable o la prueba negativa no aplica"
    )

try:
    urllib.request.urlopen(
        BASE + "/api/orders",
        context=contexto,
        timeout=10
    )
except urllib.error.HTTPError as error:
    assert error.code == 401
    print("PEDIDOS SIN AUTENTICACION: RECHAZADO 401")
else:
    raise AssertionError("Acceso sin autenticacion permitido")

print("OK: HTTPS PERIMETRAL VERIFICADO")
