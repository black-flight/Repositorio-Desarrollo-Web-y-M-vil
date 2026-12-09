from pathlib import Path
import json
import secrets
import subprocess


ROOT = Path(__file__).resolve().parents[2]

ENV = ROOT / ".env"
TEMPLATE = ROOT / ".env.example"

VARIABLES = [
    "MONGO_ROOT_PASSWORD",
    "MONGO_AUTH_PASSWORD",
    "MONGO_INVENTORY_PASSWORD",
    "MONGO_CLIENTS_PASSWORD",
    "MONGO_ORDERS_PASSWORD",
    "MONGO_PAYMENTS_PASSWORD",
    "MONGO_EVENTS_PASSWORD",
    "MONGO_AUDIT_PASSWORD",
    "ACTIVEMQ_WEB_PASSWORD"
]


def read_config(path):
    lines = path.read_text(
        encoding="utf-8-sig"
    ).splitlines()

    values = {}

    for line in lines:
        if line.strip() and not line.startswith("#"):
            if "=" in line:
                key, value = line.split("=", 1)
                values[key] = value

    return lines, values


def update_config(path, changes):
    lines, values = read_config(path)

    result = []
    written = set()

    for line in lines:
        if "=" in line and not line.startswith("#"):
            key = line.split("=", 1)[0]

            if key in changes:
                if key not in written:
                    result.append(
                        key + "=" + changes[key]
                    )
                    written.add(key)
                continue

        result.append(line)

    missing = [
        key for key in changes
        if key not in written
    ]

    if missing:
        result.append("")
        result.append("# Seguridad de infraestructura")

        for key in missing:
            result.append(
                key + "=" + changes[key]
            )

    path.write_text(
        "\n".join(result) + "\n",
        encoding="utf-8"
    )


def prepare_credentials():
    if not ENV.exists():
        raise SystemExit("No existe la configuracion local")

    if not TEMPLATE.exists():
        raise SystemExit("No existe la plantilla de configuracion")

    _, values = read_config(ENV)

    updates = {}

    first_migration = not values.get(
        "MONGO_ROOT_PASSWORD"
    )

    for key in VARIABLES:
        value = values.get(key, "")

        if (
            not value
            or value == "GENERAR_LOCAL"
        ):
            updates[key] = secrets.token_urlsafe(32)

    if first_migration:
        updates["ACTIVEMQ_PASSWORD"] = (
            secrets.token_urlsafe(32)
        )

    if updates:
        update_config(ENV, updates)

    _, template_values = read_config(TEMPLATE)

    template_updates = {
        key: "GENERAR_LOCAL"
        for key in VARIABLES
        if key not in template_values
    }

    if template_updates:
        update_config(
            TEMPLATE,
            template_updates
        )

    print("Configuracion privada preparada")
    print("Plantilla de configuracion actualizada")


def migrate_root():
    _, values = read_config(ENV)

    password = json.dumps(
        values["MONGO_ROOT_PASSWORD"]
    )

    script = """
const admin = db.getSiblingDB("admin");

try {
    const password = PASSWORD_VALUE;

    if (!admin.getUser("tokyo_admin")) {
        admin.createUser({
            user: "tokyo_admin",
            pwd: password,
            roles: [
                {
                    role: "root",
                    db: "admin"
                }
            ]
        });
    }

    const result = admin.auth(
        "tokyo_admin",
        password
    );

    if (
        result !== 1
        && result.ok !== 1
    ) {
        quit(1);
    }

    print("Administrador MongoDB verificado");

} catch (error) {
    quit(1);
}

quit(0);
"""

    script = script.replace(
        "PASSWORD_VALUE",
        password
    )

    command = [
        "docker",
        "compose",
        "-f",
        "compose.yaml",
        "exec",
        "-T",
        "mongo",
        "mongosh",
        "--quiet",
        "--file",
        "/dev/stdin"
    ]

    result = subprocess.run(
        command,
        input=script,
        text=True,
        capture_output=True,
        cwd=ROOT
    )

    if result.returncode != 0:
        raise SystemExit(
            "No se pudo preparar el administrador MongoDB. "
            "No iniciar la nueva configuracion."
        )

    print("Administrador MongoDB preparado")
    print("Credenciales verificadas sin exponer sus valores")


def main():
    prepare_credentials()
    migrate_root()


if __name__ == "__main__":
    main()