import json
import os
import runpy
import uuid
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

import httpx

ROOT = Path(__file__).resolve().parents[2]
PRUEBAS = ROOT / "backend" / "pruebas"
EVIDENCIAS = ROOT / "docs" / "evaluacion" / "evidencias"

os.environ["TOKYO_API_BASE_URL"] = "http://127.0.0.1:8000/api"
BASE = os.environ["TOKYO_API_BASE_URL"]

print("\n========== CREANDO CLIENTE FICTICIO ==========")

ampliada = runpy.run_path(
    str(PRUEBAS / "pruebas_ampliadas_e3.py")
)

perfil = ampliada["unique_profile"]()
ampliada["client"].close()

operacion = str(uuid.uuid4())

with httpx.Client(timeout=20) as cliente:
    respuesta = cliente.post(
        BASE + "/auth/register",
        json=perfil,
        headers={"X-Operacion": operacion}
    )

print("Registro HTTP:", respuesta.status_code)
print("Usuario:", perfil["username"])

EVIDENCIAS.mkdir(parents=True, exist_ok=True)

archivo = EVIDENCIAS / (
    "precondicion_integracion_" + operacion + ".json"
)

registro = {
    "fecha_utc": datetime.now(timezone.utc).isoformat(),
    "usuario_ficticio": perfil["username"],
    "http_status": respuesta.status_code,
    "operacion_id": respuesta.headers.get("X-Operacion"),
    "esperado": 201
}

archivo.write_text(
    json.dumps(registro, indent=2),
    encoding="utf-8"
)

if respuesta.status_code != 201:
    raise SystemExit("Registro fallido. Suite no ejecutada.")

print("[OK] Cliente creado correctamente.")

print("\n========== SUITE P01-P14 ==========")

integracion = runpy.run_path(
    str(PRUEBAS / "pruebas_integracion_e3.py")
)

try:
    with patch("builtins.input", return_value=perfil["username"]):
        with patch("getpass.getpass", return_value=perfil["password"]):
            resultado = integracion["ejecutar"]()
finally:
    perfil["password"] = ""

print("\nCodigo de salida:", resultado)

raise SystemExit(resultado)
