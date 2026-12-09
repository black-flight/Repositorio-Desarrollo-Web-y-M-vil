import ssl
import socket
import http.client
import time
import json

servicios = {
    "gateway": 8000,
    "auth": 9003,
    "inventory": 9001,
    "orders": 9002,
    "clients": 9004,
    "payments": 9005,
    "graphql": 8090
}

contexto = ssl.create_default_context(
    cafile="/tls/ca.pem"
)

contexto.minimum_version = ssl.TLSVersion.TLSv1_2

resultados = []

for nombre, puerto in servicios.items():

    for intento in range(15):
        conexion = http.client.HTTPSConnection(
            nombre, puerto,
            context=contexto,
            timeout=5
        )

        try:
            conexion.connect()

            protocolo = conexion.sock.version()
            cifrado = conexion.sock.cipher()[0]

            conexion.request("GET", "/health")
            respuesta = conexion.getresponse()
            cuerpo = json.loads(respuesta.read())

            assert respuesta.status == 200
            assert cuerpo["status"] == "OK"

            resultados.append({
                "servicio": nombre,
                "puerto": puerto,
                "tls": protocolo,
                "cifrado": cifrado,
                "http": respuesta.status
            })

            print(
                "OK:", nombre,
                protocolo, cifrado, "HTTP 200",
                flush=True
            )
            break

        except (OSError, http.client.HTTPException):
            if intento == 14:
                raise
            time.sleep(2)

        finally:
            conexion.close()

    for tipo in ("ca_no_confiable", "nombre_incorrecto"):

        if tipo == "ca_no_confiable":
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            identidad = nombre
        else:
            ctx = contexto
            identidad = "servicio-incorrecto.invalid"

        try:
            with socket.create_connection(
                (nombre, puerto), timeout=5
            ) as sock:

                with ctx.wrap_socket(
                    sock, server_hostname=identidad
                ):
                    raise AssertionError(
                        "Certificado invalido aceptado: " + nombre
                    )

        except ssl.SSLCertVerificationError:
            print("RECHAZADO:", nombre, tipo, flush=True)

    conexion = http.client.HTTPConnection(
        nombre, puerto, timeout=5
    )

    try:
        conexion.request("GET", "/health")
        respuesta = conexion.getresponse()

        raise AssertionError(
            "Servicio respondio por HTTP sin TLS: "
            + nombre
        )

    except (OSError, http.client.HTTPException):
        print("HTTP SIN TLS RECHAZADO:", nombre, flush=True)

    finally:
        conexion.close()

print(json.dumps(resultados, indent=2))
print("OK: TLS INTERNO VERIFICADO 7/7")
