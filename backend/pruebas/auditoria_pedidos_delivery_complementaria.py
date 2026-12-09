"""Auditoria complementaria R04 y R07 con servicios reales.

Solo para el entorno independiente local y datos ficticios.
No modifica productos, credenciales ni configuracion.
"""

import argparse
import copy
import hashlib
import json
import subprocess
import time
import uuid

from datetime import datetime
from pathlib import Path

import httpx
import pruebas_ampliadas_e3 as helpers


ROOT = Path(__file__).resolve().parents[2]

parser = argparse.ArgumentParser()
parser.add_argument("--entorno", required=True)
args = parser.parse_args()

ENVIRONMENT = Path(args.entorno).resolve()

OUT = ROOT / "docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO"
OUT.mkdir(parents=True, exist_ok=True)

RUN = str(uuid.uuid4())

COMPOSE = [
    "docker", "compose",
    "-p", "tokyo-noodles-limpio"
]

API = "http://127.0.0.1:8000/api"

RESULTS = []
CONTEXT = {}
TOKEN = None
UID = None
ERROR = None
LOGOUT_OK = None

PLAN = [
    "INT-R04-01",
    "INT-R04-02",
    "INT-R04-03",
    "INT-R04-04",
    "INT-R07-01",
    "INT-R07-02",
    "INT-R07-03",
    "INT-R07-04"
]

helpers.client.close()


def docker(args, data=None):

    result = subprocess.run(
        args,
        cwd=ENVIRONMENT,
        input=data,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=90
    )

    if result.returncode != 0:
        raise RuntimeError("Consulta Docker fallida")

    return result.stdout.strip()


def remote(service, code, data=None):

    output = docker(
        COMPOSE + [
            "exec", "-T", service,
            "python", "-c", code
        ],
        json.dumps(data or {})
    )

    return json.loads(output)


def call(client, method, path, **kwargs):

    operation = str(uuid.uuid4())
    headers = {"X-Operacion": operation}

    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN

    start = time.monotonic()

    response = client.request(
        method,
        API + path,
        headers=headers,
        **kwargs
    )

    print(
        method, path,
        "| HTTP:", response.status_code,
        "| ms:", round((time.monotonic() - start) * 1000, 1),
        flush=True
    )

    return response


def require(response, status, label):

    if response.status_code != status:
        raise RuntimeError(
            label + ": HTTP " + str(response.status_code)
        )

    return response.json()


MONGO = """
import os
import sys
import json

from pymongo import MongoClient

p = json.load(sys.stdin)

with MongoClient(
    os.environ["MONGO_URL"],
    serverSelectionTimeoutMS=5000
) as mongo:

    db = mongo["tokyo_noodles_eval2"]

    rows = list(db.orders.find(
        {"client_id": p["uid"]},
        {
            "_id": 0,
            "id": 1,
            "codigo_compra": 1,
            "items": 1,
            "total": 1,
            "estado": 1,
            "delivery_distance_km": 1
        }
    ).sort("id", 1))

    print(json.dumps(rows))
"""


def snapshot():

    return remote(
        "orders",
        MONGO,
        {"uid": UID}
    )


def selected_items(document):

    return [
        [
            str(item.get("product_id")),
            item.get("cantidad"),
            item.get("precio_unitario"),
            item.get("subtotal")
        ]
        for item in document.get("items", [])
    ]


def main(client):

    global TOKEN, UID

    print("=== PRECONDICIONES ===")

    if not (ENVIRONMENT / "compose.yaml").is_file():
        raise RuntimeError("Entorno independiente no encontrado")

    model = json.loads(docker([
        "docker", "compose",
        "config", "--format", "json"
    ]))

    if model.get("name") != "tokyo-noodles-limpio":
        raise RuntimeError("Proyecto independiente incorrecto")

    del model

    active = docker([
        "docker", "ps",
        "--filter",
        "label=com.docker.compose.project=tokyo-noodles-e3",
        "--format", "{{.Names}}"
    ])

    if active:
        raise RuntimeError("Instalacion principal activa")

    print("OK | Instalacion principal detenida")

    demo = remote(
        "clients",
        """
import os,json
print(json.dumps(
    not os.getenv("EMAIL_API_URL","").strip()
    and not os.getenv("EMAIL_API_KEY","").strip()
    and os.getenv("EMAIL_DEMO_MODE","1") == "1"
))
"""
    )

    if demo is not True:
        raise RuntimeError("Se requiere correo DEMO")

    print("OK | Correo DEMO confirmado")

    cfg = remote(
        "orders",
        """
import os,json
print(json.dumps({
    "lat": float(os.environ["DELIVERY_STORE_LAT"]),
    "lon": float(os.environ["DELIVERY_STORE_LON"]),
    "radio": float(os.getenv("DELIVERY_RADIUS_KM","3")),
    "email_requerido": os.getenv("EMAIL_REQUIRE_VERIFIED","0")
}))
"""
    )

    if cfg["radio"] != 3:
        raise RuntimeError("Radio configurado distinto de 3 km")

    if cfg["email_requerido"] == "1":
        raise RuntimeError("Se requiere verificacion externa de correo")

    deployed = remote(
        "orders",
        """
import hashlib,json
from pathlib import Path
print(json.dumps(hashlib.sha256(
    Path("/app/backend/orders/backend_api.py").read_bytes()
).hexdigest()))
"""
    )

    local = hashlib.sha256(
        (ROOT / "backend/orders/backend_api.py").read_bytes()
    ).hexdigest()

    if deployed != local:
        raise RuntimeError("Orders desplegado no coincide")

    CONTEXT["orders_sha256"] = deployed

    print("OK | SHA256 Orders coincide")

    print("\n=== CATALOGO REAL ===")

    catalog = require(
        call(client, "GET", "/public/products"),
        200,
        "catalogo"
    )

    products = [
        p for p in catalog["products"]
        if p.get("available") is True
        and isinstance(p.get("precio"), int)
        and p["precio"] > 0
    ]

    if len(products) < 2:
        raise RuntimeError("Se requieren dos productos disponibles")

    p1, p2 = products[:2]

    items = [
        {"product_id": str(p1["id"]), "quantity": 2},
        {"product_id": str(p2["id"]), "quantity": 3}
    ]

    expected_items = [
        [str(p1["id"]), 2, p1["precio"], 2 * p1["precio"]],
        [str(p2["id"]), 3, p2["precio"], 3 * p2["precio"]]
    ]

    expected_total = sum(x[3] for x in expected_items)

    CONTEXT["productos_catalogo"] = expected_items
    CONTEXT["total_esperado"] = expected_total

    print("Total esperado:", expected_total, "CLP")

    print("\n=== CREAR CLIENTE FICTICIO ===")

    profile = helpers.unique_profile()

    registration = require(
        call(
            client, "POST", "/auth/register",
            json=profile
        ),
        201,
        "registro"
    )

    UID = registration["user_id"]
    CONTEXT["cliente_id"] = UID

    login = require(
        call(
            client, "POST", "/auth/login",
            json={
                "username": profile["username"],
                "password": profile["password"]
            }
        ),
        200,
        "login"
    )

    TOKEN = login["access_token"]

    profile["password"] = ""

    initial = snapshot()

    CONTEXT["pedidos_iniciales"] = len(initial)

    if initial:
        raise RuntimeError("Cliente nuevo con pedidos previos")

    def order():

        return {
            "codigo_compra": str(uuid.uuid4()),
            "modalidad": "retiro",
            "items": copy.deepcopy(items)
        }

    def delivery(distance):

        direction = 1 if cfg["lat"] <= 0 else -1

        return {
            **order(),
            "modalidad": "delivery",
            "direccion": "Domicilio ficticio de prueba",
            "latitude": cfg["lat"] + direction * distance / 111.2,
            "longitude": cfg["lon"]
        }

    def test(identifier, body, expected, distance=None):

        row = {
            "id": identifier,
            "codigo_compra": body["codigo_compra"],
            "http_esperado": expected,
            "http_observado": None,
            "estado": "BLOQUEADA",
            "distancia_objetivo_km": distance
        }

        RESULTS.append(row)

        print("\nEjecutando:", identifier, flush=True)

        response = call(
            client, "POST", "/orders",
            json=body
        )

        row["http_observado"] = response.status_code
        row["operacion_id"] = response.headers.get("X-Operacion")

        if response.status_code == 201:

            data = response.json()

            row["respuesta"] = {
                "id": data.get("id"),
                "total": data.get("total"),
                "estado": data.get("estado"),
                "items": selected_items(data),
                "delivery_distance_km": data.get(
                    "delivery_distance_km"
                )
            }

        row["estado"] = "PENDIENTE_MONGO"

        if response.status_code >= 500:
            raise RuntimeError(
                "Servicio no disponible durante " + identifier
            )

    print("\n=== R04: PRECIOS REALES ===")

    test("INT-R04-01", order(), 201)

    body = order()
    body["total"] = 1
    test("INT-R04-02", body, 422)

    body = order()
    body["items"][0]["precio_unitario"] = 1
    test("INT-R04-03", body, 422)

    body = order()
    body["items"][0]["subtotal"] = 1
    test("INT-R04-04", body, 422)

    print("\n=== R07: DELIVERY REAL ===")

    test("INT-R07-01", delivery(2.999), 201, 2.999)

    test("INT-R07-02", delivery(3.001), 422, 3.001)

    body = delivery(1)
    body["latitude"] = 90.01
    test("INT-R07-03", body, 422)

    body = delivery(1)
    body["longitude"] = 180.01
    test("INT-R07-04", body, 422)


with httpx.Client(timeout=25, trust_env=False) as client:

    try:

        main(client)

    except Exception as exc:

        ERROR = type(exc).__name__

        print("Ejecucion interrumpida:", ERROR)

    finally:

        if UID:

            print("\n=== CONTRASTE INDEPENDIENTE MONGODB ===")

            try:

                rows = snapshot()

                CONTEXT["pedidos_finales"] = len(rows)

                expected_items = CONTEXT.get(
                    "productos_catalogo", []
                )

                expected_total = CONTEXT.get(
                    "total_esperado"
                )

                for row in RESULTS:

                    matched = [
                        x for x in rows
                        if x["codigo_compra"] == row["codigo_compra"]
                    ]

                    row["documentos_mongo"] = len(matched)
                    row["mongo"] = matched

                    if row["http_observado"] is None:
                        continue

                    approved = (
                        row["http_observado"]
                        == row["http_esperado"]
                    )

                    if row["http_esperado"] == 201:

                        data = row.get("respuesta", {})
                        stored = matched[0] if len(matched) == 1 else {}

                        approved = (
                            approved
                            and len(matched) == 1
                            and data.get("id") == stored.get("id")
                            and data.get("total") == expected_total
                            and stored.get("total") == expected_total
                            and data.get("items") == expected_items
                            and selected_items(stored) == expected_items
                            and data.get("estado") == "pendiente_pago"
                            and stored.get("estado") == "pendiente_pago"
                        )

                        if row["distancia_objetivo_km"] is not None:

                            distance = stored.get("delivery_distance_km")

                            approved = (
                                approved
                                and isinstance(distance, (int, float))
                                and abs(
                                    distance -
                                    row["distancia_objetivo_km"]
                                ) < 0.001
                            )

                    else:

                        approved = approved and not matched

                    row["estado"] = (
                        "APROBADA" if approved else "FALLIDA"
                    )

            except Exception as exc:

                CONTEXT["error_mongo"] = type(exc).__name__

                for row in RESULTS:

                    if row["estado"] == "PENDIENTE_MONGO":
                        row["estado"] = "BLOQUEADA"

        if TOKEN:

            try:

                logout = call(
                    client, "POST", "/auth/logout",
                    json={}
                )

                LOGOUT_OK = logout.status_code == 200

            except Exception:

                LOGOUT_OK = False


for identifier in PLAN:

    if not any(x["id"] == identifier for x in RESULTS):

        RESULTS.append({
            "id": identifier,
            "estado": "BLOQUEADA",
            "http_observado": None,
            "motivo": "Precondicion o ejecucion interrumpida"
        })

for row in RESULTS:

    print(
        "[" + row["estado"] + "]",
        row["id"],
        "| HTTP:", row.get("http_observado"),
        "| Mongo:", row.get("documentos_mongo"),
        flush=True
    )

counts = {
    status: sum(x["estado"] == status for x in RESULTS)
    for status in ["APROBADA", "FALLIDA", "BLOQUEADA"]
}

complete = (
    ERROR is None
    and counts["APROBADA"] == 8
    and CONTEXT.get("pedidos_finales") == 2
    and LOGOUT_OK is True
)

report = {
    "run_id": RUN,
    "fecha": datetime.now().astimezone().isoformat(),
    "proyecto": "tokyo-noodles-limpio",
    "alcance": "HTTP real y consulta independiente a MongoDB",
    "contexto": CONTEXT,
    "planificadas": 8,
    "conteos": counts,
    "interrupcion": ERROR,
    "logout_correcto": LOGOUT_OK,
    "resultados": RESULTS
}

target = OUT / ("run_pedidos_delivery_real_" + RUN + ".json")

target.write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8"
)

print("\n=== RESULTADO FINAL ===")
print("Resumen:", counts)
print("Pedidos iniciales:", CONTEXT.get("pedidos_iniciales"))
print("Pedidos finales:", CONTEXT.get("pedidos_finales"))
print("Sesion cerrada:", LOGOUT_OK)
print("Evidencia:", target.relative_to(ROOT))
print("Resultado:", "APROBADO" if complete else "REVISAR")

raise SystemExit(0 if complete else 1)
