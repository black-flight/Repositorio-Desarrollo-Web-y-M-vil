from pathlib import Path
import secrets
import sys


ROOT = Path(__file__).resolve().parents[2]
ENV = ROOT / ".env"
TEMPLATE = ROOT / ".env.example"

INTEGRATION_KEYS = {
    "VAULT_DEV_ROOT_TOKEN_ID",
    "INTERNAL_GATEWAY_SECRET",
    "AUTH_INTROSPECTION_SECRET",
    "GRAPHQL_GATEWAY_SECRET",
    "PAYMENTS_TO_ORDERS_SECRET",
    "PAYMENT_TEST_SECRET"
}


def save_config(lines):
    temporary = ENV.with_suffix(".env.tmp")

    temporary.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )

    try:
        temporary.chmod(0o600)
    except OSError:
        pass

    temporary.replace(ENV)


def create_config():
    if not TEMPLATE.exists():
        raise SystemExit("No se encontro .env.example")

    result = []

    for line in TEMPLATE.read_text(
        encoding="utf-8-sig"
    ).splitlines():

        if line.startswith("#") or "=" not in line:
            result.append(line)
            continue

        key, value = line.split("=", 1)

        if key == "VAULT_TOKEN":
            continue

        if value == "GENERAR_LOCAL":
            value = secrets.token_urlsafe(32)

        result.append(key + "=" + value)

    save_config(result)

    print("Configuracion local generada correctamente")
    print("Las credenciales deben permanecer fuera del repositorio")


def rotate_integration():
    lines = ENV.read_text(
        encoding="utf-8-sig"
    ).splitlines()

    existing = {
        line.split("=", 1)[0]
        for line in lines
        if "=" in line and not line.startswith("#")
    }

    missing = INTEGRATION_KEYS - existing

    if missing:
        raise SystemExit(
            "Faltan variables de integracion: "
            + ", ".join(sorted(missing))
        )

    result = []

    for line in lines:

        if "=" not in line or line.startswith("#"):
            result.append(line)
            continue

        key, value = line.split("=", 1)

        if key == "VAULT_TOKEN":
            continue

        if key in INTEGRATION_KEYS:
            value = secrets.token_urlsafe(32)

        result.append(key + "=" + value)

    save_config(result)

    print("Secretos internos renovados")
    print("Credenciales de usuarios y MongoDB conservadas")
    print("Credenciales de ActiveMQ conservadas")
    print("Token de Gateway delegado a Vault")


def main():
    if not ENV.exists():
        create_config()
        return

    if "--rotar-integracion" in sys.argv:
        rotate_integration()
        return

    print("Ya existe .env. Se conserva su configuracion")


if __name__ == "__main__":
    main()