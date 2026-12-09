"""R09: validacion GraphQL con servicios reales y fallos controlados."""

import json
import os
import time
import uuid
import subprocess
from getpass import getpass
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager

import httpx

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO"
OUT.mkdir(parents=True, exist_ok=True)

ARCHIVO = OUT / (
    "run_graphql_real_" +
    datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
)

COMPOSE = ["docker", "compose", "-p", "tokyo-noodles-e3"]
BASE = "http://127.0.0.1:8000/api"

PEDIDO = "ORD-DA56FCE46D13"
PEDIDO_AJENO = "ORD-087457C9D2D5"

QUERY = """
query Resumen($id: ID!) {
    resumenPedido(id: $id) {
        id estado total modalidad
        items {
            productId nombre cantidad
            precioUnitario subtotal disponibleActual
        }
        advertencias
    }
}
"""

reporte = {
    "fecha": datetime.now().astimezone().isoformat(),
    "entorno": "Docker Compose local, servicios reales",
    "pedido": PEDIDO,
    "planificadas": 14,
    "resultados": [],
    "incidentes": [],
    "recuperaciones": []
}

def guardar():
    ARCHIVO.write_text(
        json.dumps(reporte, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

def docker(*args):
    r = subprocess.run(
        COMPOSE + list(args),
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=120
    )
    if r.returncode:
        raise RuntimeError("Docker: " + " ".join(args[:3]))
    return r.stdout.strip()

def esperar(servicio):
    variable = servicio.upper() + "_URL"

    codigo = (
        "import os,httpx;"
        f"r=httpx.get(os.environ['{variable}']+'/health',timeout=5);"
        "raise SystemExit(0 if r.status_code==200 else 1)"
    )

    for intento in range(1, 13):
        try:
            docker("exec", "-T", "gateway", "python", "-c", codigo)
            return intento
        except RuntimeError:
            time.sleep(5)

    raise RuntimeError(servicio + " no recuperado")

@contextmanager
def indisponibilidad(servicio):
    print("\nDeteniendo temporalmente:", servicio, flush=True)

    try:
        docker("stop", "-t", "10", servicio)
        yield
    finally:
        print("Restaurando:", servicio, flush=True)
        docker("start", servicio)

        intentos = esperar(servicio)

        reporte["recuperaciones"].append({
            "servicio": servicio,
            "intentos": intentos,
            "restaurado": True
        })
        guardar()

def verificar(nombre, condicion, r=None, **datos):
    fila = {
        "prueba": nombre,
        "aprobado": bool(condicion),
        "http": r.status_code if r is not None else None,
        "operacion_id": (
            r.headers.get("X-Operacion")
            if r is not None else None
        ),
        **datos
    }

    reporte["resultados"].append(fila)
    guardar()

    estado = "OK" if condicion else "FALLO"
    print(estado, nombre, "HTTP:", fila["http"], flush=True)

    return bool(condicion)

def datos_graphql(r):
    try:
        return r.json()
    except ValueError:
        return {}

def resumen(r):
    return (datos_graphql(r).get("data") or {}).get("resumenPedido")

def errores(r):
    return datos_graphql(r).get("errors") or []

def consulta_campos(n):
    campos = " ".join(f"a{i}: id" for i in range(n))
    return (
        '{ resumenPedido(id: "' + PEDIDO + '") { '
        + campos + " } }"
    )

def main():
    activos = set(docker(
        "ps", "--status", "running", "--services"
    ).splitlines())

    requeridos = {
        "gateway", "auth", "graphql", "orders", "inventory"
    }

    if not requeridos.issubset(activos):
        raise RuntimeError("Faltan servicios activos")

    esperar("orders")
    esperar("inventory")

    with httpx.Client(timeout=30, trust_env=False) as cliente:

        password = getpass("Contrasena de ana: ")

        login = cliente.post(
            BASE + "/auth/login",
            json={"username": "ana", "password": password}
        )

        del password

        if login.status_code != 200:
            raise RuntimeError(
                f"Login HTTP {login.status_code}"
            )

        token = login.json()["access_token"]
        headers = {"Authorization": "Bearer " + token}

        def gql(query=QUERY, pedido=PEDIDO, auth=True, extra=None):
            h = dict(headers) if auth else {}
            h["X-Operacion"] = str(uuid.uuid4())

            cuerpo = {
                "query": query,
                "variables": {"id": pedido}
            }

            if extra:
                cuerpo.update(extra)

            return cliente.post(
                BASE + "/graphql",
                headers=h,
                json=cuerpo
            )

        try:
            pedido_rest = cliente.get(
                BASE + "/orders/" + PEDIDO,
                headers=headers
            )

            catalogo_rest = cliente.get(
                BASE + "/public/products"
            )

            if (
                pedido_rest.status_code != 200
                or catalogo_rest.status_code != 200
            ):
                raise RuntimeError("Precondiciones REST incorrectas")

            pedido = pedido_rest.json()

            productos = {
                str(p["id"]): p["available"]
                for p in catalogo_rest.json()["products"]
            }

            items_esperados = [
                {
                    "productId": str(i["product_id"]),
                    "nombre": i["nombre"],
                    "cantidad": i["cantidad"],
                    "precioUnitario": i["precio_unitario"],
                    "subtotal": i["subtotal"],
                    "disponibleActual": productos.get(
                        str(i["product_id"])
                    )
                }
                for i in pedido["items"]
            ]

            esperado = {
                "id": pedido["id"],
                "estado": pedido["estado"],
                "total": pedido["total"],
                "modalidad": pedido["modalidad"],
                "items": items_esperados,
                "advertencias": []
            }

            r = gql()

            if not verificar(
                "R09-01 Agregacion real Orders e Inventory",
                r.status_code == 200
                and not errores(r)
                and resumen(r) == esperado,
                r,
                resumen=resumen(r)
            ):
                raise RuntimeError("Agregacion inicial incorrecta")

            r = gql(auth=False)

            verificar(
                "R09-02 Consulta sin sesion rechazada",
                r.status_code == 401,
                r
            )

            r = gql(pedido=PEDIDO_AJENO)

            verificar(
                "R09-03 Pedido ajeno protegido",
                r.status_code == 200
                and resumen(r) is None
                and any(
                    e.get("extensions", {}).get("code") == "FORBIDDEN"
                    for e in errores(r)
                ),
                r,
                pedido_consultado=PEDIDO_AJENO
            )

            r = gql(pedido="ORD-" + uuid.uuid4().hex[:12].upper())

            verificar(
                "R09-04 Pedido inexistente",
                r.status_code == 200
                and resumen(r) is None
                and not errores(r),
                r
            )

            r = gql(query=consulta_campos(24))

            verificar(
                "R09-05 Limite de 25 campos permitido",
                r.status_code == 200
                and not errores(r)
                and resumen(r) == {
                    f"a{i}": PEDIDO for i in range(24)
                },
                r
            )

            r = gql(query=consulta_campos(25))

            verificar(
                "R09-06 Exceso de 26 campos rechazado",
                r.status_code == 400,
                r
            )

            r = gql(query="{ __schema { queryType { name } } }")

            verificar(
                "R09-07 Introspeccion rechazada",
                r.status_code == 400,
                r
            )

            r = gql(query=(
                '{ resumenPedido(id:"' + PEDIDO + '") '
                '{ items { a { b { c { d } } } } } }'
            ))

            verificar(
                "R09-08 Profundidad excesiva rechazada",
                r.status_code == 400,
                r
            )

            r = gql(query=QUERY + " " * 2100)

            verificar(
                "R09-09 Consulta mayor a 2000 caracteres",
                r.status_code == 400,
                r
            )

            r = gql(extra={"relleno": "x" * 9000})

            verificar(
                "R09-10 Cuerpo mayor a 8192 bytes",
                r.status_code == 413,
                r
            )

            with indisponibilidad("inventory"):
                r = gql()

                parcial = resumen(r)

                esperado_parcial = {
                    **esperado,
                    "items": [
                        {**i, "disponibleActual": None}
                        for i in items_esperados
                    ],
                    "advertencias": [
                        "No se pudo consultar la disponibilidad actual"
                    ]
                }

                verificar(
                    "R09-11 Fallo Inventory con respuesta parcial",
                    r.status_code == 200
                    and not errores(r)
                    and parcial == esperado_parcial,
                    r,
                    resumen=parcial
                )

            r = gql()

            verificar(
                "R09-12 Recuperacion de Inventory",
                r.status_code == 200
                and not errores(r)
                and resumen(r) == esperado,
                r,
                resumen=resumen(r)
            )

            with indisponibilidad("orders"):
                r = gql()

                verificar(
                    "R09-13 Fallo Orders controlado",
                    r.status_code == 200
                    and resumen(r) is None
                    and any(
                        e.get("message") == "Orders no disponible"
                        for e in errores(r)
                    ),
                    r,
                    mensajes=[
                        e.get("message") for e in errores(r)
                    ]
                )

            r = gql()

            verificar(
                "R09-14 Recuperacion completa de GraphQL",
                r.status_code == 200
                and not errores(r)
                and resumen(r) == esperado,
                r,
                resumen=resumen(r)
            )

            operaciones = {
                x["operacion_id"]
                for x in reporte["resultados"]
                if x["operacion_id"]
            }

            logs = docker(
                "logs", "--since", "20m", "--no-color",
                "gateway", "graphql", "orders", "inventory"
            )

            reporte["trazas"] = [
                linea for linea in logs.splitlines()
                if "service=" in linea
                and any(op in linea for op in operaciones)
            ]

        finally:
            r = cliente.post(
                BASE + "/auth/logout",
                headers=headers
            )
            reporte["logout_http"] = r.status_code
            guardar()

try:
    main()
except Exception as exc:
    reporte["incidentes"].append({
        "tipo": type(exc).__name__
    })
    print("Ejecucion interrumpida:", type(exc).__name__)
    if isinstance(exc, RuntimeError):
        print(str(exc))
finally:
    reporte["ejecutadas"] = len(reporte["resultados"])
    reporte["aprobadas"] = sum(
        x["aprobado"] for x in reporte["resultados"]
    )
    guardar()

print("\n=== RESULTADO R09 ===")
print("Planificadas:", reporte["planificadas"])
print("Ejecutadas:", reporte["ejecutadas"])
print("Aprobadas:", reporte["aprobadas"])
print("Evidencia:", ARCHIVO)

raise SystemExit(
    0 if reporte["aprobadas"] == 14
    and not reporte["incidentes"]
    and reporte.get("logout_http") == 200
    else 1
)
