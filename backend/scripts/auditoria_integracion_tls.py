from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import subprocess
import urllib.request
import urllib.error
import ssl
import secrets
import hashlib
import json
import uuid
import time

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://localhost:8443/api"

RUN = datetime.now().strftime("%Y%m%d_%H%M%S")
OUT = ROOT / "docs/evaluacion/evidencias/TLS" / RUN
OUT.mkdir(parents=True, exist_ok=False)

COMPOSE = [
    "docker", "compose",
    "-f", "compose.yaml",
    "-f", "compose.override.yaml",
    "-f", "compose.tls.yaml"
]

PYTHON = ROOT / ".tls-local/venv/Scripts/python.exe"

CA = ROOT / ".tls-local/pki/ca.pem"
CTX = ssl.create_default_context(cafile=str(CA))
CTX.minimum_version = ssl.TLSVersion.TLSv1_2

OPENER = urllib.request.build_opener(
    urllib.request.ProxyHandler({}),
    urllib.request.HTTPSHandler(context=CTX)
)

RESULTADOS = []
CICLOS = []
TOKENS = []
CICLO = 0

def ejecutar(args, entrada=None):
    p = subprocess.run(
        [str(x) for x in args],
        input=entrada,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=ROOT,
        timeout=180
    )
    if p.returncode:
        raise RuntimeError(
            "Subproceso fallido: codigo " + str(p.returncode)
        )
    return p.stdout

def guardar(nombre, datos):
    (OUT / nombre).write_text(
        json.dumps(datos, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

def control(id_, descripcion, ok, detalle=None):
    resultado = {
        "ciclo": CICLO,
        "id": id_,
        "descripcion": descripcion,
        "estado": "APROBADA" if ok else "FALLIDA",
        "detalle": detalle
    }
    RESULTADOS.append(resultado)

    print(
        "[" + resultado["estado"] + "]",
        CICLO, id_, descripcion,
        flush=True
    )

    if not ok:
        raise RuntimeError(id_)

def llamada(id_, metodo, ruta, esperado,
            token=None, datos=None, validar=None):

    op = str(uuid.uuid4())

    headers = {
        "X-Operacion": op,
        "Accept": "application/json"
    }

    if token:
        headers["Authorization"] = "Bearer " + token

    cuerpo = None

    if datos is not None:
        cuerpo = json.dumps(datos).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(
        BASE + ruta,
        data=cuerpo,
        headers=headers,
        method=metodo
    )

    try:
        respuesta = OPENER.open(req, timeout=35)
    except urllib.error.HTTPError as error:
        respuesta = error

    with respuesta:
        status = respuesta.status
        correlacion = respuesta.headers.get("X-Operacion")
        contenido = respuesta.read()

    try:
        data = json.loads(contenido)
    except ValueError:
        data = {}

    esperado = (
        esperado if isinstance(esperado, tuple)
        else (esperado,)
    )

    try:
        identificador = uuid.UUID(correlacion)
        correlacion_valida = (
            identificador.version == 4
            and str(identificador) == correlacion
            and correlacion != op
        )
    except (ValueError, TypeError, AttributeError):
        correlacion_valida = False

    ok = status in esperado and correlacion_valida

    print(
        "HTTP:", status,
        "Esperado:", esperado,
        "Gateway ID valido:", correlacion_valida,
        flush=True
    )

    if ok and validar:
        ok = bool(validar(data))

    control(
        id_, metodo + " " + ruta, ok,
        {
            "http": status,
            "esperado": esperado,
            "operacion_solicitada": op,
            "operacion_id": correlacion,
            "identificador_gateway_valido": correlacion_valida,
            "campos_respuesta": sorted(data.keys()) if isinstance(data, dict) else []
        }
    )

    return data

def perfil_nuevo():
    sufijo = secrets.token_hex(4)

    return {
        "username": "demo" + sufijo,
        "password": secrets.token_urlsafe(18),
        "run": "RUN-FICTICIO-" + sufijo,
        "nombre": "Cliente Ficticio " + sufijo,
        "direccion": "Calle Ficticia 100",
        "comuna": "Maipu",
        "provincia": "Santiago",
        "region": "Metropolitana",
        "fecha_nacimiento": "1995-01-01",
        "sexo": "X",
        "correo": "prueba" + sufijo + "@example.test",
        "telefono": "000000000"
    }

MONGO_CODE = """
import os,sys,json,time
from pymongo import MongoClient

p=json.load(sys.stdin)

db=MongoClient(
    os.environ['MONGO_URL'],
    serverSelectionTimeoutMS=5000
)['tokyo_noodles_eval2']

col=db[p['collection']]

for intento in range(15):
    cantidad=col.count_documents(p['query'])

    if cantidad==p['expected']:
        break

    if not p.get('wait'):
        break

    time.sleep(2)

print(json.dumps({'count':cantidad}))
"""

def mongo(servicio, coleccion, consulta, esperar=False):
    datos = {
        "collection": coleccion,
        "query": consulta,
        "expected": 1,
        "wait": esperar
    }

    salida = ejecutar(
        COMPOSE + [
            "exec", "-T", servicio,
            "python", "-c", MONGO_CODE
        ],
        json.dumps(datos)
    )

    return json.loads(salida)["count"]

def ciclo(numero, admin_password):
    global CICLO

    CICLO = numero

    print("\n=== CICLO TLS", numero, "===", flush=True)

    perfil = perfil_nuevo()

    reg = llamada(
        "F01", "POST", "/auth/register", 201,
        datos=perfil,
        validar=lambda x: (
            x.get("perfil_registrado") is True
            and bool(x.get("user_id"))
        )
    )

    uid = reg["user_id"]

    login = llamada(
        "F02", "POST", "/auth/login", 200,
        datos={
            "username": perfil["username"],
            "password": perfil["password"]
        },
        validar=lambda x: bool(x.get("access_token"))
    )

    perfil["password"] = ""
    token = login["access_token"]
    TOKENS.append(token)

    llamada(
        "F03", "GET", "/auth/me", 200, token,
        validar=lambda x: (
            x.get("user_id") == uid
            and "user" in x.get("roles", [])
            and "admin" not in x.get("roles", [])
        )
    )

    llamada(
        "F04", "GET", "/clients/" + uid, 200, token,
        validar=lambda x: x.get("id") == uid
    )

    catalogo = llamada(
        "F05", "GET", "/public/products", 200,
        validar=lambda x: bool(x.get("products"))
    )

    productos = [
        x for x in catalogo["products"]
        if x.get("available") is True
    ]

    if not productos:
        raise RuntimeError("Catalogo sin productos disponibles")

    producto = str(productos[0]["id"])

    llamada("F06", "GET", "/orders", 401)

    llamada(
        "F07", "POST", "/products", 403,
        token, datos={}
    )

    compra = {
        "codigo_compra": str(uuid.uuid4()),
        "modalidad": "retiro",
        "items": [
            {"product_id": producto, "quantity": 1}
        ]
    }

    pedido = llamada(
        "F08", "POST", "/orders", 201,
        token, compra,
        validar=lambda x: bool(x.get("id"))
    )

    oid = pedido["id"]

    llamada(
        "F09", "POST", "/orders", 200,
        token, compra,
        validar=lambda x: x.get("id") == oid
    )

    pago = llamada(
        "F10", "POST", "/payments", 201,
        token, {"order_id": oid},
        validar=lambda x: bool(x.get("id"))
    )

    pid = pago["id"]

    llamada(
        "F11", "POST", "/payments", (200, 201),
        token, {"order_id": oid},
        validar=lambda x: x.get("id") == pid
    )

    llamada(
        "F12", "POST",
        "/payments/" + pid + "/test-confirm",
        403, token, {}
    )

    admin_login = llamada(
        "F13", "POST", "/auth/login", 200,
        datos={
            "username": "ernesto",
            "password": admin_password
        },
        validar=lambda x: bool(x.get("access_token"))
    )

    admin = admin_login["access_token"]
    TOKENS.append(admin)

    llamada(
        "F14", "GET", "/auth/me", 200, admin,
        validar=lambda x: "admin" in x.get("roles", [])
    )

    llamada(
        "F15", "POST",
        "/payments/" + pid + "/test-confirm",
        200, admin, {},
        validar=lambda x: x.get("estado") == "pagado"
    )

    rest = llamada(
        "F16", "GET", "/orders/" + oid, 200, token,
        validar=lambda x: (
            x.get("estado") == "pagado"
            and x.get("referencia_pago") == pid
        )
    )

    catalogo_actual = llamada(
        "F17", "GET", "/products", 200, token,
        validar=lambda x: bool(x.get("products"))
    )

    disponibilidad = {
        str(x["id"]): x["available"]
        for x in catalogo_actual["products"]
    }

    query = """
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

    esperado = {
        "id": rest["id"],
        "estado": rest["estado"],
        "total": rest["total"],
        "modalidad": rest["modalidad"],
        "items": [
            {
                "productId": str(x["product_id"]),
                "nombre": x["nombre"],
                "cantidad": x["cantidad"],
                "precioUnitario": x["precio_unitario"],
                "subtotal": x["subtotal"],
                "disponibleActual": disponibilidad[
                    str(x["product_id"])
                ]
            }
            for x in rest["items"]
        ],
        "advertencias": []
    }

    gql = llamada(
        "F18", "POST", "/graphql", 200,
        token,
        {"query": query, "variables": {"id": oid}},
        validar=lambda x: (
            not x.get("errors")
            and x.get("data", {}).get(
                "resumenPedido"
            ) == esperado
        )
    )

    guardar(
        "graphql_comparacion_ciclo_" + str(numero) + ".json",
        {
            "esperado_desde_rest": esperado,
            "observado_graphql": gql["data"]["resumenPedido"],
            "coincidencia": True
        }
    )

    llamada(
        "F19", "GET",
        "/orders/" + oid + "/comprobante",
        200, token,
        validar=lambda x: (
            x.get("pedido_id") == oid
            and x.get("referencia_pago") == pid
            and x.get("total_clp") == rest["total"]
            and x.get("tipo") ==
                "COMPROBANTE_COMERCIAL_NO_TRIBUTARIO"
        )
    )

    llamada(
        "F20", "POST", "/graphql", 401,
        datos={
            "query": query,
            "variables": {"id": oid}
        }
    )

    consultas = [
        (
            "auth", "auth_users",
            {"user_id": uid}, False
        ),
        (
            "clients", "clients",
            {"id": uid}, False
        ),
        (
            "orders", "orders",
            {
                "id": oid,
                "client_id": uid,
                "estado": "pagado",
                "referencia_pago": pid
            }, False
        ),
        (
            "payments", "payments",
            {
                "id": pid,
                "order_id": oid,
                "estado": "pagado"
            }, False
        ),
        (
            "orders", "orders",
            {
                "client_id": uid,
                "codigo_compra": compra["codigo_compra"]
            }, False
        ),
        (
            "payments", "payments",
            {"order_id": oid}, False
        ),
        (
            "events-consumer", "events_consumed",
            {
                "order_id": oid,
                "event_type": "order.paid"
            }, True
        )
    ]

    with ThreadPoolExecutor(max_workers=4) as pool:
        futuros = [
            pool.submit(mongo, *x)
            for x in consultas
        ]
        conteos = [f.result() for f in futuros]

    for i, (consulta, cantidad) in enumerate(
        zip(consultas, conteos), 1
    ):
        control(
            "DB" + str(i).zfill(2),
            consulta[0] + " / " + consulta[1],
            cantidad == 1,
            {"documentos": cantidad, "esperado": 1}
        )

    llamada(
        "F21", "POST", "/auth/logout", 200,
        token, {}
    )

    llamada(
        "F22", "GET", "/auth/me", 401, token
    )

    llamada(
        "F23", "POST", "/auth/logout", 200,
        admin, {}
    )

    CICLOS.append({
        "ciclo": numero,
        "cliente": uid,
        "pedido": oid,
        "pago": pid,
        "total": rest["total"]
    })

error = None

try:
    print("=== CONFIGURACION EFECTIVA ===", flush=True)

    cfg = json.loads(
        ejecutar(COMPOSE + ["config", "--format", "json"])
    )["services"]

    destinos = {
        "AUTH_SERVICE_URL": "https://auth:9003",
        "INVENTORY_URL": "https://inventory:9001",
        "ORDERS_URL": "https://orders:9002",
        "CLIENTS_URL": "https://clients:9004",
        "PAYMENTS_URL": "https://payments:9005",
        "GRAPHQL_URL": "https://graphql:8090"
    }

    for variable, valor in destinos.items():
        control(
            "CFG-" + variable,
            "Gateway: " + variable,
            cfg["gateway"]["environment"].get(variable) == valor,
            {"destino": valor}
        )

    enlaces = [
        ("orders", "INVENTORY_URL", destinos["INVENTORY_URL"]),
        ("orders", "CLIENTS_URL", destinos["CLIENTS_URL"]),
        ("payments", "ORDERS_URL", destinos["ORDERS_URL"]),
        ("graphql", "ORDERS_URL", destinos["ORDERS_URL"]),
        ("graphql", "INVENTORY_URL", destinos["INVENTORY_URL"])
    ]

    for servicio, variable, valor in enlaces:
        control(
            "CFG-" + servicio + "-" + variable,
            servicio + ": " + variable,
            cfg[servicio]["environment"].get(variable) == valor,
            {"destino": valor}
        )

    privados = [
        "gateway", "frontend", "auth", "clients",
        "inventory", "orders", "payments", "graphql"
    ]

    control(
        "CFG-PRIVADOS",
        "Servicios sin puertos publicados directamente",
        all(not cfg[x].get("ports") for x in privados)
    )

    for servicio in ("clients", "payments"):
        env = cfg[servicio]["environment"]

        control(
            "CFG-DEMO-" + servicio,
            "Correo externo deshabilitado",
            not env.get("EMAIL_API_URL")
            and not env.get("EMAIL_API_KEY")
            and env.get("EMAIL_DEMO_MODE") == "1"
        )

    control(
        "CFG-PAGO-DEMO",
        "Pago exclusivamente simulado",
        cfg["payments"]["environment"].get(
            "PAYMENT_TEST_MODE"
        ) == "1"
    )

    admin_password = cfg["auth"]["environment"][
        "AUTH_PASSWORD_ERNESTO"
    ]

    del cfg

    print("\n=== EVIDENCIAS DE TRANSPORTE ===", flush=True)

    perimetral = ejecutar([
        PYTHON,
        ROOT / "backend/scripts/verificar_https.py"
    ])

    (OUT / "transporte_perimetral.txt").write_text(
        perimetral, encoding="utf-8"
    )

    control(
        "TLS-PERIMETRAL",
        "Suite HTTPS perimetral",
        "OK: HTTPS PERIMETRAL VERIFICADO" in perimetral
    )

    interno = ejecutar(
        COMPOSE + ["exec", "-T", "gateway", "python", "-"],
        (ROOT / "backend/scripts/verificar_tls_interno.py")
            .read_text(encoding="utf-8")
    )

    (OUT / "transporte_interno.txt").write_text(
        interno, encoding="utf-8"
    )

    control(
        "TLS-INTERNO",
        "Suite TLS interna 7 servicios",
        "OK: TLS INTERNO VERIFICADO 7/7" in interno
        and interno.count("ca_no_confiable") == 7
        and interno.count("nombre_incorrecto") == 7
        and interno.count("HTTP SIN TLS RECHAZADO:") == 7
    )

    ciclo(1, admin_password)
    ciclo(2, admin_password)

    admin_password = ""

    CICLO = 0

    print("\n=== TRAZABILIDAD ENTRE MICROSERVICIOS ===", flush=True)

    logs = ejecutar(
        COMPOSE + [
            "logs", "--since", "20m", "--no-color",
            "gateway", "auth", "clients", "inventory",
            "orders", "payments", "graphql"
        ]
    ).splitlines()

    requeridos = {
        "F01": {
            "api-gateway", "auth-service", "clients"
        },
        "F08": {
            "api-gateway", "auth-service", "orders",
            "clients", "inventory"
        },
        "F15": {
            "api-gateway", "auth-service",
            "payments", "orders"
        },
        "F18": {
            "api-gateway", "auth-service",
            "graphql-gateway", "orders", "inventory"
        }
    }

    trazas = []

    for resultado in list(RESULTADOS):
        if resultado["id"] not in requeridos:
            continue

        operacion = resultado["detalle"]["operacion_id"]

        coincidencias = [
            linea for linea in logs
            if "operacion_id=" + operacion + " " in linea
            and "service=" in linea
            and "method=" in linea
            and "status=" in linea
        ]

        servicios = sorted({
            linea.split("service=", 1)[1].split()[0]
            for linea in coincidencias
        })

        esperado = requeridos[resultado["id"]]
        ok = esperado.issubset(set(servicios))

        traza = {
            "ciclo": resultado["ciclo"],
            "prueba": resultado["id"],
            "operacion_id": operacion,
            "servicios_esperados": sorted(esperado),
            "servicios_observados": servicios,
            "completo": ok,
            "logs": coincidencias
        }

        trazas.append(traza)

        guardar("trazabilidad_tls.json", trazas)

        control(
            "TRAZA-" + str(resultado["ciclo"]) + "-" + resultado["id"],
            "Propagacion real del identificador",
            ok,
            {
                "operacion_id": operacion,
                "servicios": servicios
            }
        )

    control(
        "TRAZAS-COMPLETAS",
        "Cuatro recorridos trazados por cada ciclo",
        len(trazas) == 8
    )

    control(
        "REPETICION",
        "Clientes, pedidos y pagos independientes",
        len(CICLOS) == 2
        and all(
            CICLOS[0][k] != CICLOS[1][k]
            for k in ("cliente", "pedido", "pago")
        )
    )

except Exception as exc:
    error = type(exc).__name__
    print("EJECUCION INTERRUMPIDA:", error, flush=True)
    if isinstance(exc, KeyError):
        print("Campo esperado ausente:", str(exc), flush=True)

finally:
    for token in TOKENS:
        try:
            req = urllib.request.Request(
                BASE + "/auth/logout",
                data=b"{}",
                method="POST",
                headers={
                    "Authorization": "Bearer " + token,
                    "Content-Type": "application/json"
                }
            )
            with OPENER.open(req, timeout=5):
                pass
        except Exception:
            pass

    TOKENS.clear()

    archivos = [
        "compose.tls.yaml",
        "infra/tls/nginx.conf",
        "backend/graphql-gateway/server.js",
        "frontend/api.js",
        "backend/scripts/generar_certificados_tls.py",
        "backend/scripts/verificar_https.py",
        "backend/scripts/verificar_tls_interno.py",
        "backend/scripts/auditoria_integracion_tls.py"
    ]

    aprobadas = sum(
        x["estado"] == "APROBADA"
        for x in RESULTADOS
    )

    fallidas = sum(
        x["estado"] == "FALLIDA"
        for x in RESULTADOS
    )

    completo = (
        error is None
        and len(CICLOS) == 2
        and fallidas == 0
        and all(
            sum(x["ciclo"] == i and x["id"] != "REPETICION"
                for x in RESULTADOS) == 30
            for i in (1, 2)
        )
    )

    guardar("resultado_integracion_tls.json", {
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "run_id": RUN,
        "api": BASE,
        "base_git": ejecutar(["git", "rev-parse", "HEAD"]).strip(),
        "sha256_archivos_tls": {
            x: hashlib.sha256(
                (ROOT / x).read_bytes()
            ).hexdigest()
            for x in archivos
        },
        "ciclos": CICLOS,
        "resultados": RESULTADOS,
        "aprobadas": aprobadas,
        "fallidas": fallidas,
        "interrupcion": error,
        "completo": completo,
        "alcance": (
            "HTTPS local con CA privada. "
            "Datos ficticios. Pago y correo DEMO. "
            "No acredita TLS en MongoDB, Vault ni ActiveMQ."
        )
    })

    print("\n=== RESUMEN TLS ===")
    print("Ciclos completos:", len(CICLOS))
    print("Controles aprobados:", aprobadas)
    print("Controles fallidos:", fallidas)
    print("Evidencias:", OUT.relative_to(ROOT))
    print("Completo:", completo)

raise SystemExit(0 if completo else 1)
