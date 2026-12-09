"""Validacion aislada R01 y R02.

Gateway ASGI real con Vault, Auth, Clients e Inventory simulados.
No utiliza credenciales ni bases de datos reales.
"""

import asyncio
import importlib.util
import os
import sys
import json
import hashlib
import uuid

from pathlib import Path
from datetime import datetime
from types import SimpleNamespace

import httpx


ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT))

SOURCE = ROOT / "backend/api-gateway/gateway.py"

os.environ.pop("VAULT_TOKEN_FILE", None)
os.environ["VAULT_TOKEN"] = "test-vault-only"

for key, host in {
    "VAULT_ADDR": "vault",
    "AUTH_SERVICE_URL": "auth",
    "CLIENTS_URL": "clients",
    "INVENTORY_URL": "inventory"
}.items():

    os.environ[key] = "http://" + host + ".test"

spec = importlib.util.spec_from_file_location(
    "gateway_test",
    SOURCE
)

gw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gw)

SECRETS = {
    "backend_shared_secret": "test-backend",
    "auth_introspection_secret": "test-auth"
}

PROFILE = {
    "username": "cliente_test",
    "password": "clave-ficticia-123",
    "run": "12345678-5",
    "nombre": "Cliente Ficticio",
    "direccion": "Calle ficticia 100",
    "comuna": "Maipu",
    "provincia": "Santiago",
    "region": "Metropolitana",
    "fecha_nacimiento": "1990-01-01",
    "sexo": "X",
    "correo": "cliente@example.test",
    "telefono": "999999999"
}

UID = "USR-123456789"

PRODUCTS = [{
    "id": "1",
    "nombre": "Ramen",
    "precio": 13800,
    "available": True
}]


class Sim:

    def __init__(self):

        self.mode = "normal"
        self.auth = set()
        self.profiles = set()
        self.calls = []

    def handle(self, req):

        host = req.url.host.split(".")[0]
        path = req.url.path
        op = req.headers.get("X-Operacion")

        if host == "vault":

            assert req.headers["X-Vault-Token"] == "test-vault-only"

            label = "vault"

            status = (
                503 if self.mode == "vault_error" else 200
            )

            data = {"data": {"data": SECRETS}}

        elif host == "inventory":

            assert (
                req.headers["X-Gateway-Secret"]
                == SECRETS["backend_shared_secret"]
            )

            label = "inventory"

            status = (
                503 if self.mode == "inventory_http" else 200
            )

            data = {
                "products": (
                    [] if self.mode == "empty" else PRODUCTS
                )
            }

        elif (
            host == "auth"
            and req.method == "POST"
            and path == "/register"
        ):

            assert (
                req.headers["X-Gateway-Auth-Secret"]
                == SECRETS["auth_introspection_secret"]
            )

            body = json.loads(req.content)

            assert body == {
                k: PROFILE[k]
                for k in ("username", "password")
            }

            label = "auth_create"

            status = (
                409
                if self.mode == "auth_conflict"
                or body["username"] in self.auth
                else 201
            )

            if status == 201:
                self.auth.add(body["username"])

            data = (
                {"user_id": UID}
                if status == 201
                else {"detail": "conflicto simulado"}
            )

        elif host == "auth" and req.method == "DELETE":

            assert (
                req.headers["X-Gateway-Auth-Secret"]
                == SECRETS["auth_introspection_secret"]
            )

            assert path.endswith("/" + UID)

            label = "auth_rollback"

            status = (
                503 if self.mode == "rollback_error" else 200
            )

            if status == 200:
                self.auth.discard(PROFILE["username"])

            data = {"ok": status == 200}

        elif host == "clients":

            assert (
                req.headers["X-Gateway-Secret"]
                == SECRETS["backend_shared_secret"]
            )

            assert req.headers["X-Authenticated-Client"] == UID

            assert req.headers["X-Authenticated-Roles"] == "user"

            if path == "/clients":

                body = json.loads(req.content)

                expected = {
                    k: v
                    for k, v in PROFILE.items()
                    if k not in ("username", "password")
                }

                expected["id"] = UID

                assert body == expected

                label = "clients_create"

                status = (
                    409
                    if self.mode in (
                        "clients_conflict",
                        "rollback_error"
                    )
                    else 201
                )

                if (
                    status == 201
                    and self.mode != "clients_transport"
                ):
                    self.profiles.add(UID)

                data = {"id": UID}

            elif path == f"/clients/{UID}/email/send-code":

                label = "email"

                status = (
                    503 if self.mode == "email_error" else 200
                )

                data = {"estado": "demo"}

            else:
                raise AssertionError("Ruta Clients inesperada")

        else:
            raise AssertionError("Dependencia inesperada")

        self.calls.append({
            "paso": label,
            "operacion": op
        })

        if (
            label == "inventory"
            and self.mode == "inventory_transport"
        ) or (
            label == "clients_create"
            and self.mode == "clients_transport"
        ):

            raise httpx.ReadTimeout(
                "Fallo simulado antes de persistir",
                request=req
            )

        return httpx.Response(status, json=data)


CREATE = [
    "vault",
    "auth_create",
    "clients_create"
]

ROLLBACK = CREATE + ["auth_rollback"]
SUCCESS = CREATE + ["email"]

PLAN = [
    (
        "CP-R01-01", "normal", 200,
        ["vault", "inventory"], 0, 0
    ),
    (
        "CP-R01-02", "empty", 200,
        ["vault", "inventory"], 0, 0
    ),
    (
        "CP-R01-03", "inventory_http", 503,
        ["vault", "inventory"], 0, 0
    ),
    (
        "CP-R01-04", "inventory_transport", 502,
        ["vault", "inventory"], 0, 0
    ),
    (
        "CP-R01-05", "vault_error", 503,
        ["vault"], 0, 0
    ),
    (
        "CP-R02-01", "invalid", 422,
        [], 0, 0
    ),
    (
        "CP-R02-02", "normal", 201,
        SUCCESS, 1, 1
    ),
    (
        "CP-R02-03", "auth_conflict", 409,
        ["vault", "auth_create"], 0, 0
    ),
    (
        "CP-R02-04", "clients_conflict", 409,
        ROLLBACK, 0, 0
    ),
    (
        "CP-R02-05", "clients_transport", 503,
        ROLLBACK, 0, 0
    ),
    (
        "CP-R02-06", "retry", 201,
        SUCCESS, 1, 1
    ),
    (
        "CP-R02-07", "rollback_error", 503,
        ROLLBACK, 1, 0
    ),
    (
        "CP-R02-08", "email_error", 201,
        SUCCESS, 1, 1
    )
]


async def main():

    results = []

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=gw.app),
        base_url="http://gateway.test"
    ) as client:

        for ident, mode, status, steps, na, np in PLAN:

            sim = Sim()
            sim.mode = mode

            gw.httpx = SimpleNamespace(
                AsyncClient=lambda **kw: httpx.AsyncClient(
                    transport=httpx.MockTransport(sim.handle),
                    trust_env=False,
                    **kw
                ),
                RequestError=httpx.RequestError
            )

            row = {
                "id": ident,
                "modo": mode,
                "http_esperado": status,
                "estado": "FALLIDA"
            }

            try:

                if mode == "retry":

                    sim.mode = "clients_conflict"

                    first = await client.post(
                        "/api/auth/register",
                        json=PROFILE
                    )

                    assert first.status_code == 409
                    assert not sim.auth
                    assert not sim.profiles

                    assert [
                        c["paso"] for c in sim.calls
                    ] == ROLLBACK

                    assert all(
                        c["operacion"]
                        == first.headers["X-Operacion"]
                        for c in sim.calls
                    )

                    row["primer_intento"] = {
                        "http": first.status_code,
                        "llamadas": sim.calls.copy()
                    }

                    sim.calls.clear()
                    sim.mode = "normal"

                if ident.startswith("CP-R01"):

                    response = await client.get(
                        "/api/public/products"
                    )

                else:

                    body = dict(PROFILE)

                    if mode == "invalid":
                        body["password"] = "x"

                    response = await client.post(
                        "/api/auth/register",
                        json=body
                    )

                row["http_observado"] = response.status_code

                row["operacion"] = response.headers.get(
                    "X-Operacion"
                )

                row["respuesta"] = response.json()

                assert response.status_code == status

                assert [
                    c["paso"] for c in sim.calls
                ] == steps

                assert row["operacion"]

                assert all(
                    c["operacion"] == row["operacion"]
                    for c in sim.calls
                )

                assert (
                    len(sim.auth), len(sim.profiles)
                ) == (na, np)

                if ident.startswith("CP-R01") and status == 200:

                    assert response.json()["products"] == (
                        [] if mode == "empty" else PRODUCTS
                    )

                if status == 201:

                    assert response.json()["user_id"] == UID

                    assert (
                        response.json()["perfil_registrado"]
                        is True
                    )

                    assert (
                        response.json()["verificacion_correo"]["estado"]
                        == (
                            "fallido"
                            if mode == "email_error"
                            else "demo"
                        )
                    )

                if mode == "rollback_error":

                    assert (
                        "conciliaci" in response.json()["detail"]
                    )

                row["estado"] = "APROBADA"

            except Exception as exc:

                row["error"] = type(exc).__name__

            row.update(
                llamadas=sim.calls,
                cuentas_simuladas=len(sim.auth),
                perfiles_simulados=len(sim.profiles)
            )

            results.append(row)

            print(
                "[" + row["estado"] + "]",
                ident,
                mode,
                "| HTTP:", row.get("http_observado"),
                "| Auth:", len(sim.auth),
                "| Clients:", len(sim.profiles),
                "|", row.get("error", ""),
                flush=True
            )

    return results


if __name__ == "__main__":

    print("ENTORNO AISLADO CON DEPENDENCIAS SIMULADAS")

    results = asyncio.run(main())

    approved = sum(
        row["estado"] == "APROBADA"
        for row in results
    )

    folder = (
        ROOT /
        "docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO"
    )

    folder.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    target = folder / (
        "run_catalogo_registro_aislado_" + stamp + ".json"
    )

    hashes = {}

    for path in [
        SOURCE,
        ROOT / "backend/common/tracing.py",
        Path(__file__).resolve()
    ]:

        hashes[str(path.relative_to(ROOT))] = hashlib.sha256(
            path.read_bytes()
        ).hexdigest()

    report = {
        "run_id": str(uuid.uuid4()),
        "fecha": datetime.now().astimezone().isoformat(),
        "entorno": "Gateway ASGI con dependencias simuladas",
        "sha256": hashes,
        "planificadas": len(PLAN),
        "ejecutadas": len(results),
        "aprobadas": approved,
        "fallidas": len(results) - approved,
        "resultados": results,
        "alcance": (
            "Valida orquestacion y compensacion del Gateway. "
            "No acredita persistencia real, interfaz visual "
            "ni perdida de respuesta posterior a una escritura."
        )
    }

    target.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2
        ) + "\n",
        encoding="utf-8"
    )

    print("\n=== RESULTADO FINAL ===")
    print("Planificadas:", len(PLAN))
    print("Ejecutadas:", len(results))
    print("Aprobadas:", approved)
    print("Fallidas:", len(results) - approved)
    print("Evidencia:", target.relative_to(ROOT))

    complete = approved == len(PLAN) == len(results)

    print(
        "Resultado:",
        "APROBADO" if complete else "REVISAR"
    )

    raise SystemExit(0 if complete else 1)
