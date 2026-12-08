"""R02: compensacion real de registro en entorno local de pruebas."""

import json
import secrets
import subprocess
import time
import uuid
from pathlib import Path
from datetime import datetime

import httpx

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/evaluacion/evidencias/CIERRE_COMPLEMENTARIO"
OUT.mkdir(parents=True, exist_ok=True)

ARCHIVO = OUT / (
    "run_registro_compensacion_real_" +
    datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
)

COMPOSE = ["docker", "compose", "-p", "tokyo-noodles-e3"]
BASE = "http://127.0.0.1:8000/api"

suffix = secrets.token_hex(4)

perfil = {
    "username": "rollback" + suffix,
    "password": secrets.token_urlsafe(20),
    "run": "RUN-FICTICIO-" + suffix,
    "nombre": "Cliente Ficticio " + suffix,
    "direccion": "Calle Ficticia 100",
    "comuna": "Maipu",
    "provincia": "Santiago",
    "region": "Metropolitana",
    "fecha_nacimiento": "1995-01-01",
    "sexo": "X",
    "correo": "rollback" + suffix + "@example.test",
    "telefono": "000000000"
}

reporte = {
    "fecha": datetime.now().astimezone().isoformat(),
    "entorno": "Docker Compose local con datos ficticios",
    "usuario": perfil["username"],
    "resultados": [],
    "incidentes": []
}

def docker(*args, data=None):
    r = subprocess.run(
        COMPOSE + list(args),
        cwd=ROOT,
        input=data,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=120
    )
    if r.returncode != 0:
        raise RuntimeError("Docker: " + " ".join(args[:3]))
    return r.stdout.strip()

def guardar():
    ARCHIVO.write_text(
        json.dumps(reporte, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

def verificar(nombre, condicion, **datos):
    fila = {
        "prueba": nombre,
        "aprobado": bool(condicion),
        **datos
    }
    reporte["resultados"].append(fila)
    guardar()
    print(json.dumps(fila, ensure_ascii=False), flush=True)

    if not condicion:
        raise RuntimeError(nombre)

def llamada(cliente, metodo, ruta, **kwargs):
    op = str(uuid.uuid4())
    headers = kwargs.pop("headers", {})
    headers["X-Operacion"] = op

    r = cliente.request(
        metodo, BASE + ruta,
        headers=headers, **kwargs
    )

    print(metodo, ruta, "HTTP", r.status_code, flush=True)
    return r

def snapshot():
    codigo = """
import os, json, sys
from pymongo import MongoClient

p = json.load(sys.stdin)

with MongoClient(
    os.environ["MONGO_URL"],
    serverSelectionTimeoutMS=5000
) as mongo:
    db = mongo["tokyo_noodles_eval2"]

    cuentas = list(db.auth_users.find(
        {"username": p["username"]},
        {"_id": 0, "user_id": 1}
    ))

    perfiles = list(db.clients.find(
        {"correo": p["correo"]},
        {"_id": 0, "id": 1}
    ))

    print(json.dumps({
        "cuentas": len(cuentas),
        "perfiles": len(perfiles),
        "auth_ids": [x["user_id"] for x in cuentas],
        "clients_ids": [x["id"] for x in perfiles]
    }))
"""
    return json.loads(docker(
        "exec", "-T", "mongo-audit",
        "python", "-c", codigo,
        data=json.dumps({
            "username": perfil["username"],
            "correo": perfil["correo"]
        })
    ))

def esperar_clients():
    codigo = """
import httpx
r = httpx.get("http://clients:9004/health", timeout=5)
raise SystemExit(0 if r.status_code == 200 else 1)
"""
    for intento in range(1, 13):
        try:
            docker("exec", "-T", "gateway", "python", "-c", codigo)
            return intento
        except RuntimeError:
            time.sleep(5)

    raise RuntimeError("Clients no recuperado")

def main():
    modelo = json.loads(docker("config", "--format", "json"))

    if modelo.get("name") != "tokyo-noodles-e3":
        raise RuntimeError("Proyecto Docker incorrecto")

    env = modelo["services"]["clients"]["environment"]

    if (
        env.get("EMAIL_API_URL")
        or env.get("EMAIL_API_KEY")
        or str(env.get("EMAIL_DEMO_MODE", "1")) != "1"
    ):
        raise RuntimeError("Se requiere correo exclusivamente DEMO")

    del modelo, env

    docker(
        "--profile", "auditoria",
        "up", "-d", "--no-deps", "mongo-audit"
    )

    try:
        with httpx.Client(timeout=40, trust_env=False) as cliente:

            esperar_clients()

            inicial = snapshot()

            verificar(
                "R02-01 Identidad inicialmente inexistente",
                inicial["cuentas"] == inicial["perfiles"] == 0,
                persistencia=inicial
            )

            try:
                print("\n=== DETENCION CONTROLADA DE CLIENTS ===")
                docker("stop", "-t", "10", "clients")

                r = llamada(
                    cliente, "POST", "/auth/register",
                    json=perfil
                )

                op = r.headers.get("X-Operacion")

                detalle = str(r.json().get("detail", ""))

                verificar(
                    "R02-02 Fallo controlado del registro",
                    r.status_code == 503
                    and "cuenta revertida" in detalle,
                    http=r.status_code,
                    operacion_id=op,
                    detalle=detalle
                )

                estado = snapshot()

                verificar(
                    "R02-03 Compensacion persistente",
                    estado["cuentas"] == estado["perfiles"] == 0,
                    persistencia=estado
                )

                r = llamada(
                    cliente, "POST", "/auth/login",
                    json={
                        "username": perfil["username"],
                        "password": perfil["password"]
                    }
                )

                verificar(
                    "R02-04 Cuenta revertida no puede iniciar sesion",
                    r.status_code == 401,
                    http=r.status_code,
                    operacion_id=r.headers.get("X-Operacion")
                )

                if op:
                    logs = docker(
                        "logs", "--since", "15m",
                        "--no-color", "gateway", "auth"
                    )

                    trazas = [
                        linea for linea in logs.splitlines()
                        if op in linea
                    ]

                    reporte["trazas_compensacion"] = trazas
                    guardar()

            finally:
                print("\n=== RESTAURANDO CLIENTS ===")
                docker("start", "clients")
                intentos = esperar_clients()
                reporte["intentos_recuperacion"] = intentos
                guardar()

            r = llamada(
                cliente, "POST", "/auth/register",
                json=perfil
            )

            verificar(
                "R02-05 Reintento del mismo registro",
                r.status_code == 201,
                http=r.status_code,
                operacion_id=r.headers.get("X-Operacion")
            )

            uid = r.json()["user_id"]
            final = snapshot()

            verificar(
                "R02-06 Cuenta y perfil consistentes",
                final["cuentas"] == final["perfiles"] == 1
                and final["auth_ids"] == final["clients_ids"] == [uid],
                persistencia=final
            )

            r = llamada(
                cliente, "POST", "/auth/login",
                json={
                    "username": perfil["username"],
                    "password": perfil["password"]
                }
            )

            verificar(
                "R02-07 Inicio de sesion recuperado",
                r.status_code == 200,
                http=r.status_code,
                operacion_id=r.headers.get("X-Operacion")
            )

            token = r.json()["access_token"]
            headers = {"Authorization": "Bearer " + token}

            try:
                r = llamada(
                    cliente, "GET", "/clients/" + uid,
                    headers=headers
                )

                verificar(
                    "R02-08 Consulta del perfil propio",
                    r.status_code == 200
                    and r.json().get("id") == uid,
                    http=r.status_code,
                    operacion_id=r.headers.get("X-Operacion")
                )
            finally:
                r = llamada(
                    cliente, "POST", "/auth/logout",
                    headers=headers
                )
                reporte["logout_http"] = r.status_code
                guardar()

    finally:
        docker(
            "--profile", "auditoria",
            "rm", "--stop", "--force", "mongo-audit"
        )

try:
    main()
except Exception as exc:
    reporte["incidentes"].append({
        "tipo": type(exc).__name__
    })
    print("Prueba interrumpida:", type(exc).__name__)
finally:
    perfil["password"] = ""
    reporte["planificadas"] = 8
    reporte["ejecutadas"] = len(reporte["resultados"])
    reporte["aprobadas"] = sum(
        x["aprobado"] for x in reporte["resultados"]
    )
    guardar()

print("\n=== RESULTADO R02 ===")
print("Aprobadas:", reporte["aprobadas"], "/ 8")
print("Evidencia:", ARCHIVO)

raise SystemExit(
    0 if reporte["aprobadas"] == 8
    and not reporte["incidentes"]
    and reporte.get("logout_http") == 200
    else 1
)
