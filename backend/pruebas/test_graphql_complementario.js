"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const crypto = require("node:crypto");
const { once } = require("node:events");

const source = fs.readFileSync("/app/server.js", "utf8");

const sha256 = crypto
    .createHash("sha256")
    .update(source)
    .digest("hex");

const config = {
    GRAPHQL_GATEWAY_SECRET: "graphql-test-only",
    INTERNAL_GATEWAY_SECRET: "internal-test-only",
    ORDERS_URL: "http://orders.test",
    INVENTORY_URL: "http://inventory.test"
};

const identity = "USR-FICTICIO-01";
const operation = "graphql-complementario-001";

const order = {
    id: "ORD-FICTICIO-01",
    estado: "pendiente_pago",
    modalidad: "retiro",
    total: 27600,
    items: [{
        product_id: "1",
        nombre: "Shio Ramen",
        cantidad: 2,
        precio_unitario: 13800,
        subtotal: 27600
    }]
};

const catalog = {
    products: [{
        id: "1",
        nombre: "Shio Ramen",
        precio: 15000,
        available: false
    }]
};

let mode = "normal";
let calls = [];
const results = [];

async function fakeFetch(url, options) {

    const target = new URL(url);
    const headers = options.headers;

    assert.equal(
        headers["X-Gateway-Secret"],
        config.INTERNAL_GATEWAY_SECRET
    );

    assert.equal(
        headers["X-Authenticated-Client"],
        identity
    );

    assert.equal(
        headers["X-Authenticated-Roles"],
        "user"
    );

    assert.equal(headers["X-Operacion"], operation);

    calls.push({
        service: target.hostname,
        path: target.pathname,
        operation: headers["X-Operacion"]
    });

    function response(status, data) {
        return {
            status,
            ok: status >= 200 && status < 300,
            json: async () => structuredClone(data)
        };
    }

    if (target.hostname === "orders.test") {

        assert.equal(
            target.pathname,
            "/orders/ORD-FICTICIO-01"
        );

        if (mode === "orders_denied") {
            return response(403, {});
        }

        if (mode === "orders_missing") {
            return response(404, {});
        }

        if (mode === "orders_error") {
            throw new Error("Simulated transport error");
        }

        return response(200, order);
    }

    if (target.hostname === "inventory.test") {

        assert.equal(target.pathname, "/products");

        if (mode === "inventory_error") {
            return response(503, {});
        }

        return response(200, catalog);
    }

    throw new Error("Unexpected dependency");
}

const listen = "app.listen(8090, '0.0.0.0',";
const startup = /iniciar\(\);\s*$/;

assert.ok(source.includes(listen));
assert.ok(startup.test(source));

/*
 * Adaptaciones exclusivamente para esta instancia de prueba:
 * puerto efimero y retorno del servidor HTTP.
 * No se modifican resolvers, middleware ni validaciones.
 */

const isolatedSource = source
    .replace(
        listen,
        "return app.listen(0, '127.0.0.1',"
    )
    .replace(startup, "return iniciar();");

const quietConsole = {
    log() {},
    warn() {},
    error() {}
};

const startServer = new Function(
    "require",
    "process",
    "fetch",
    "console",
    isolatedSource
);

const query = `
query {
    resumenPedido(id: "ORD-FICTICIO-01") {
        id
        estado
        total
        modalidad
        advertencias
        items {
            productId
            nombre
            cantidad
            precioUnitario
            subtotal
            disponibleActual
        }
    }
}`;

async function main() {

    const server = await startServer(
        require,
        { env: config },
        fakeFetch,
        quietConsole
    );

    if (!server.listening) {
        await once(server, "listening");
    }

    const base = "http://127.0.0.1:" +
        server.address().port;

    async function request(q, options = {}) {

        const headers = {
            "Content-Type": "application/json",
            "X-Graphql-Secret": config.GRAPHQL_GATEWAY_SECRET,
            "X-Authenticated-Client": identity,
            "X-Authenticated-Roles": "user",
            "X-Operacion": operation,
            ...(options.headers || {})
        };

        for (const key of options.remove || []) {
            delete headers[key];
        }

        const method = options.method || "POST";

        const response = await fetch(base + "/graphql", {
            method,
            headers,
            body: method === "POST"
                ? JSON.stringify({ query: q })
                : undefined,
            signal: AbortSignal.timeout(10000)
        });

        const text = await response.text();

        let body = null;

        try {
            body = JSON.parse(text);
        } catch {}

        return {
            status: response.status,
            operation: response.headers.get("X-Operacion"),
            body
        };
    }

    async function test(id, description, fn) {

        calls = [];
        mode = "normal";

        const row = {
            id,
            descripcion: description,
            estado: "APROBADA"
        };

        try {

            await fn(row);

        } catch (error) {

            row.estado = "FALLIDA";
            row.error = error.name;
            row.motivo = error.message;
        }

        row.dependencias = structuredClone(calls);
        results.push(row);
    }

    function checkStatus(r, status, row) {

        row.http = r.status;
        row.http_esperado = status;

        assert.equal(r.status, status);
        assert.equal(r.operation, operation);
    }

    function assertNoDependencies() {
        assert.equal(calls.length, 0);
    }

    function checkAggregated(r, row) {

        checkStatus(r, 200, row);

        assert.ok(!r.body.errors);

        const data = r.body.data.resumenPedido;

        assert.equal(data.id, order.id);
        assert.equal(data.total, 27600);
        assert.equal(data.estado, order.estado);
        assert.equal(data.modalidad, "retiro");

        assert.equal(data.items.length, 1);

        assert.deepEqual(data.items[0], {
            productId: "1",
            nombre: "Shio Ramen",
            cantidad: 2,
            precioUnitario: 13800,
            subtotal: 27600,
            disponibleActual: false
        });

        assert.deepEqual(data.advertencias, []);

        assert.deepEqual(
            calls.map(x => x.service),
            ["orders.test", "inventory.test"]
        );

        row.respuesta = data;
    }

    function countQuery(fields) {

        return `{
            resumenPedido(id: "ORD-FICTICIO-01") {
                ${Array.from(
                    { length: fields },
                    (_, i) => "a" + i + ": id"
                ).join(" ")}
            }
        }`;
    }

    async function limitTest(id, description, q) {

        await test(id, description, async row => {

            const r = await request(q);

            checkStatus(r, 400, row);

            assert.equal(
                r.body.error,
                "Consulta GraphQL fuera de los limites permitidos"
            );

            assertNoDependencies();
        });
    }

    try {

        await test(
            "CP-R09-01",
            "Agregacion Orders e Inventory",
            async row => {
                checkAggregated(await request(query), row);
            }
        );

        await test(
            "CP-R09-02",
            "Orders rechaza acceso a pedido ajeno",
            async row => {

                mode = "orders_denied";

                const r = await request(query);

                checkStatus(r, 200, row);

                assert.equal(r.body.data.resumenPedido, null);

                assert.equal(
                    r.body.errors[0].extensions.code,
                    "FORBIDDEN"
                );

                assert.equal(calls.length, 1);

                row.error_graphql = "FORBIDDEN";
            }
        );

        await test(
            "CP-R09-03",
            "Pedido inexistente",
            async row => {

                mode = "orders_missing";

                const r = await request(query);

                checkStatus(r, 200, row);

                assert.equal(r.body.data.resumenPedido, null);
                assert.ok(!r.body.errors);
                assert.equal(calls.length, 1);
            }
        );

        await test(
            "CP-R09-04",
            "Fallo de transporte hacia Orders",
            async row => {

                mode = "orders_error";

                const r = await request(query);

                checkStatus(r, 200, row);

                assert.equal(r.body.data.resumenPedido, null);

                assert.equal(
                    r.body.errors[0].message,
                    "Orders no disponible"
                );

                assert.equal(calls.length, 1);

                row.error_graphql = r.body.errors[0].message;
            }
        );

        await test(
            "CP-R09-05",
            "Inventory no disponible: respuesta parcial",
            async row => {

                mode = "inventory_error";

                const r = await request(query);

                checkStatus(r, 200, row);

                assert.ok(!r.body.errors);

                const data = r.body.data.resumenPedido;

                assert.equal(data.id, order.id);
                assert.equal(data.total, order.total);

                assert.equal(
                    data.items[0].precioUnitario,
                    13800
                );

                assert.equal(
                    data.items[0].disponibleActual,
                    null
                );

                assert.deepEqual(data.advertencias, [
                    "No se pudo consultar la disponibilidad actual"
                ]);

                assert.equal(calls.length, 2);

                row.respuesta = data;
            }
        );

        await test(
            "CP-R09-06",
            "Recuperacion posterior de Inventory",
            async row => {
                checkAggregated(await request(query), row);
            }
        );

        await test(
            "CP-R09-07",
            "Secreto GraphQL ausente",
            async row => {

                const r = await request(query, {
                    remove: ["X-Graphql-Secret"]
                });

                checkStatus(r, 403, row);
                assertNoDependencies();
            }
        );

        await test(
            "CP-R09-08",
            "Secreto GraphQL incorrecto",
            async row => {

                const r = await request(query, {
                    headers: {
                        "X-Graphql-Secret": "invalid-test"
                    }
                });

                checkStatus(r, 403, row);
                assertNoDependencies();
            }
        );

        await test(
            "CP-R09-09",
            "Identidad ausente",
            async row => {

                const r = await request(query, {
                    remove: ["X-Authenticated-Client"]
                });

                checkStatus(r, 401, row);
                assertNoDependencies();
            }
        );

        await limitTest(
            "CP-R09-10",
            "Introspeccion rechazada",
            "{ __schema { types { name } } }"
        );

        await limitTest(
            "CP-R09-11",
            "Mutacion rechazada",
            'mutation { resumenPedido(id:"1") { id } }'
        );

        await limitTest(
            "CP-R09-12",
            "Fragmento rechazado",
            `{
                resumenPedido(id:"1") {
                    ... on ResumenPedido { id }
                }
            }`
        );

        await limitTest(
            "CP-R09-13",
            "Operaciones multiples rechazadas",
            query + " " + query
        );

        await test(
            "CP-R09-14",
            "Limite permitido de 25 campos",
            async row => {

                const r = await request(countQuery(24));

                checkStatus(r, 200, row);

                assert.ok(!r.body.errors);

                const data = r.body.data.resumenPedido;

                assert.equal(Object.keys(data).length, 24);

                assert.ok(
                    Object.values(data).every(
                        value => value === order.id
                    )
                );

                assert.equal(calls.length, 2);
            }
        );

        await limitTest(
            "CP-R09-15",
            "Rechazo de 26 campos",
            countQuery(25)
        );

        await limitTest(
            "CP-R09-16",
            "Longitud superior a 2000 caracteres",
            query + "\n#" + "x".repeat(2001)
        );

        await limitTest(
            "CP-R09-17",
            "Profundidad sintactica superior a 5",
            "{ a { b { c { d { e { f } } } } } }"
        );

        await test(
            "CP-R09-18",
            "Cuerpo HTTP superior a 8 KiB",
            async row => {

                const r = await request(
                    query + "\n#" + "x".repeat(9000)
                );

                checkStatus(r, 413, row);
                assertNoDependencies();
            }
        );

        await test(
            "CP-R09-19",
            "Metodo GET no permitido",
            async row => {

                const r = await request(query, {
                    method: "GET"
                });

                checkStatus(r, 405, row);
                assertNoDependencies();
            }
        );

    } finally {

        await new Promise(resolve => {
            server.close(resolve);
        });
    }
}

main().then(() => {

    const approved = results.filter(
        row => row.estado === "APROBADA"
    ).length;

    const report = {
        fecha: new Date().toISOString(),
        sha256_server: sha256,
        entorno: "GraphQL real con dependencias REST simuladas",
        planificadas: 19,
        ejecutadas: results.length,
        aprobadas: approved,
        fallidas: results.length - approved,
        no_ejecutadas: 19 - results.length,
        resultados: results
    };

    process.stdout.write(
        JSON.stringify(report) + "\n",
        () => process.exit(
            approved === 19 && results.length === 19 ? 0 : 1
        )
    );

}).catch(error => {

    process.stderr.write(error.name + "\n");
    process.exit(2);
});
