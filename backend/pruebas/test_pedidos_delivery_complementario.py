"""Validacion complementaria R04 y R07 mediante Orders ASGI.

Inventory, Clients, MongoDB y STOMP son simulados.
No utiliza contenedores ni bases de datos reales.
"""

import asyncio
import copy
import hashlib
import json
import os
import uuid

from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import httpx
import test_orders_simulado as h


ROOT = Path(__file__).resolve().parents[2]

OUT = (
    ROOT /
    "docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO"
)

RESULTS = []

os.environ["EMAIL_REQUIRE_VERIFIED"] = "0"

h.orders.DELIVERY_STORE_LAT = "-33.51"
h.orders.DELIVERY_STORE_LON = "-70.75"
h.orders.DELIVERY_RADIUS_KM = 3.0


class InventoryControlado(h.FakeHTTP):

    async def get(self, url, headers):

        if "/clients/" in url:
            return h.HTTPResponse(200, {
                "activo": True,
                "correo_verificado": True
            })

        if "/products/" not in url:
            raise AssertionError("Ruta simulada inesperada")

        product_id = url.rsplit("/", 1)[-1]

        products = {
            "1": {
                "id": "1",
                "nombre": "Shio Ramen",
                "precio": 13800,
                "available": True
            },
            "2": {
                "id": "2",
                "nombre": "Producto B",
                "precio": 9400,
                "available": True
            },
            "3": {
                "id": "3",
                "nombre": "Producto no disponible",
                "precio": 1000,
                "available": False
            }
        }

        if product_id == "998":
            return h.HTTPResponse(503, {})

        if product_id not in products:
            return h.HTTPResponse(404, {})

        return h.HTTPResponse(
            200,
            copy.deepcopy(products[product_id])
        )


h.orders.httpx = SimpleNamespace(
    AsyncClient=lambda **kw: InventoryControlado(),
    RequestError=httpx.RequestError
)


def order():

    return {
        "codigo_compra": str(uuid.uuid4()),
        "modalidad": "retiro",
        "items": [
            {"product_id": "1", "quantity": 2},
            {"product_id": "2", "quantity": 3}
        ]
    }


def delivery(distance):

    return {
        **order(),
        "modalidad": "delivery",
        "direccion": "Calle ficticia 100",
        "latitude": -33.51 + distance / 111.2,
        "longitude": -70.75
    }


async def check(
    client,
    identifier,
    description,
    body,
    expected,
    distance=None
):

    before = await h.orders.pedidos_db.count_documents({})

    response = await client.post(
        "/orders",
        headers=h.HEADERS,
        json=body
    )

    after = await h.orders.pedidos_db.count_documents({})

    stored = await h.orders.pedidos_db.find_one({
        "codigo_compra": body["codigo_compra"]
    })

    approved = response.status_code == expected

    details = {
        "id": identifier,
        "descripcion": description,
        "http_esperado": expected,
        "http_observado": response.status_code,
        "documentos_antes": before,
        "documentos_despues": after,
        "documento_encontrado": bool(stored),
        "solicitud": body
    }

    if expected == 201:

        data = response.json()

        approved = (
            approved
            and after == before + 1
            and stored is not None
            and data.get("total") == 55800
            and stored.get("total") == 55800
            and data.get("estado") == "pendiente_pago"
        )

        expected_items = [
            ("1", 2, 13800, 27600),
            ("2", 3, 9400, 28200)
        ]

        def item_values(document):

            return [
                (
                    item["product_id"],
                    item["cantidad"],
                    item["precio_unitario"],
                    item["subtotal"]
                )
                for item in document.get("items", [])
            ]

        approved = (
            approved
            and item_values(data) == expected_items
            and item_values(stored or {}) == expected_items
        )

        details["total_respuesta"] = data.get("total")
        details["total_almacenado"] = (
            stored or {}
        ).get("total")

        details["items_almacenados"] = (
            stored or {}
        ).get("items", [])

        if distance is not None:

            observed = (
                stored or {}
            ).get("delivery_distance_km")

            approved = (
                approved
                and isinstance(observed, (int, float))
                and abs(observed - distance) < 0.001
            )

            details["distancia_esperada_km"] = distance
            details["distancia_observada_km"] = observed

    else:

        approved = (
            approved
            and before == after
            and stored is None
        )

        details["respuesta"] = response.json()

    details["estado"] = (
        "APROBADA" if approved else "FALLIDA"
    )

    RESULTS.append(details)

    print(
        "[" + details["estado"] + "]",
        identifier,
        description,
        "| HTTP:", response.status_code,
        "| Delta documentos:", after - before,
        flush=True
    )


async def main():

    await h.orders.inicializar_indices()

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(
            app=h.orders.app
        ),
        base_url="http://orders.test"
    ) as client:

        print("=== R04: PRECIOS E INVENTORY ===")

        await check(
            client, "CP-R04-01",
            "Total y precios obtenidos de Inventory",
            order(), 201
        )

        body = order()
        body["total"] = 1

        await check(
            client, "CP-R04-02",
            "Rechazo de total manipulado",
            body, 422
        )

        body = order()
        body["items"][0]["precio_unitario"] = 1

        await check(
            client, "CP-R04-03",
            "Rechazo de precio unitario manipulado",
            body, 422
        )

        body = order()
        body["items"][0]["subtotal"] = 1

        await check(
            client, "CP-R04-04",
            "Rechazo de subtotal manipulado",
            body, 422
        )

        body = order()
        body["items"][0]["product_id"] = "3"

        await check(
            client, "CP-R04-05",
            "Producto no disponible",
            body, 409
        )

        body = order()
        body["items"][0]["product_id"] = "999"

        await check(
            client, "CP-R04-06",
            "Producto inexistente",
            body, 400
        )

        body = order()
        body["items"][0]["product_id"] = "998"

        await check(
            client, "CP-R04-07",
            "Inventory responde HTTP 503",
            body, 503
        )

        print("\n=== R07: VALIDACION DE DELIVERY ===")

        await check(
            client, "CP-R07-01",
            "Destino a 2.999 km",
            delivery(2.999), 201,
            distance=2.999
        )

        await check(
            client, "CP-R07-02",
            "Destino a 3.001 km",
            delivery(3.001), 422
        )

        invalid = [
            ("CP-R07-03", "latitude", 90.01),
            ("CP-R07-04", "latitude", -90.01),
            ("CP-R07-05", "longitude", 180.01),
            ("CP-R07-06", "longitude", -180.01)
        ]

        for identifier, field, value in invalid:

            body = delivery(1)
            body[field] = value

            await check(
                client,
                identifier,
                field + " fuera de rango: " + str(value),
                body, 422
            )

        body = delivery(1)
        body.pop("latitude")

        await check(
            client, "CP-R07-07",
            "Latitud ausente",
            body, 422
        )

        body = delivery(1)
        body.pop("longitude")

        await check(
            client, "CP-R07-08",
            "Longitud ausente",
            body, 422
        )

        body = delivery(1)
        body["latitude"] = "no-numerica"

        await check(
            client, "CP-R07-09",
            "Coordenada no numerica",
            body, 422
        )


if __name__ == "__main__":

    print("ENTORNO SIMULADO: NO MONGO NI STOMP REALES")

    error = None

    try:
        asyncio.run(main())

    except Exception as exc:

        error = type(exc).__name__
        print("Ejecucion interrumpida:", error)

    approved = sum(
        item["estado"] == "APROBADA"
        for item in RESULTS
    )

    versions = {}

    for name in [
        "backend/orders/backend_api.py",
        "backend/domain/delivery.py",
        "backend/pruebas/test_orders_simulado.py",
        "backend/pruebas/test_pedidos_delivery_complementario.py"
    ]:

        versions[name] = hashlib.sha256(
            (ROOT / name).read_bytes()
        ).hexdigest()

    report = {
        "fecha": datetime.now().astimezone().isoformat(),
        "entorno": "Orders ASGI con dependencias simuladas",
        "run_id": str(uuid.uuid4()),
        "sha256": versions,
        "planificadas": 16,
        "ejecutadas": len(RESULTS),
        "aprobadas": approved,
        "fallidas": len(RESULTS) - approved,
        "no_ejecutadas": 16 - len(RESULTS),
        "interrupcion": error,
        "resultados": RESULTS,
        "alcance": (
            "Valida reglas de Orders con dobles de prueba. "
            "No acredita integracion REST ni MongoDB reales."
        )
    }

    OUT.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    target = OUT / (
        "run_pedidos_delivery_aislado_" + stamp + ".json"
    )

    target.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2
        ) + "\n",
        encoding="utf-8"
    )

    print("\n=== RESULTADO FINAL ===")
    print("Planificadas: 16")
    print("Ejecutadas:", len(RESULTS))
    print("Aprobadas:", approved)
    print("Fallidas:", len(RESULTS) - approved)
    print("No ejecutadas:", 16 - len(RESULTS))
    print("Evidencia:", target.relative_to(ROOT))

    complete = (
        error is None
        and len(RESULTS) == 16
        and approved == 16
    )

    print("Resultado:", "APROBADO" if complete else "REVISAR")

    raise SystemExit(0 if complete else 1)
