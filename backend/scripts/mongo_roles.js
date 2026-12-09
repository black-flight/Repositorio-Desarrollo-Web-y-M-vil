const databaseName = "tokyo_noodles_eval2";

const rootPassword = process.env.MONGO_ROOT_PASSWORD;

const uri =
    "mongodb://tokyo_admin:" +
    encodeURIComponent(rootPassword) +
    "@mongo:27017/admin?authSource=admin";

let connection = null;

for (let attempt = 0; attempt < 60; attempt++) {
    try {
        const candidate = new Mongo(uri);

        const admin = candidate.getDB("admin");

        if (admin.getUser("tokyo_admin")) {
            connection = candidate;
            break;
        }
    } catch (error) {
        sleep(1000);
    }
}

if (!connection) {
    print("ERROR: MongoDB no disponible o autenticacion incorrecta");
    quit(1);
}

const database = connection.getDB(databaseName);

const actions = [
    "find",
    "insert",
    "update",
    "remove",
    "createCollection",
    "createIndex",
    "listIndexes"
];

function privilege(collection, allowedActions = actions) {
    return {
        resource: {
            db: databaseName,
            collection: collection
        },
        actions: allowedActions
    };
}

function configureRole(name, privileges, inheritedRoles = []) {
    const definition = {
        privileges: privileges,
        roles: inheritedRoles
    };

    if (database.getRole(name)) {
        database.updateRole(name, definition);
    } else {
        database.createRole({
            role: name,
            ...definition
        });
    }
}

function configureUser(name, passwordVariable, role) {
    const password = process.env[passwordVariable];

    if (!password || password.length < 24) {
        throw new Error("Credencial ausente o insuficiente");
    }

    const definition = {
        pwd: password,
        roles: [
            {
                role: role,
                db: databaseName
            }
        ]
    };

    if (database.getUser(name)) {
        database.updateUser(name, definition);
    } else {
        database.createUser({
            user: name,
            ...definition
        });
    }

    print("OK | Usuario y permisos: " + name);
}

try {
    configureRole("tokyo_auth_role", [
        privilege("auth_users"),
        privilege("auth_sessions")
    ]);

    configureRole("tokyo_inventory_role", [
        privilege("products")
    ]);

    configureRole("tokyo_clients_role", [
        privilege("clients"),
        privilege("email_verifications"),
        privilege("notifications", ["insert"])
    ]);

    configureRole("tokyo_orders_role", [
        privilege("orders")
    ]);

    configureRole("tokyo_payments_role", [
        privilege("payments"),
        privilege("notifications", ["insert"])
    ]);

    configureRole("tokyo_events_role", [
        privilege("events_consumed")
    ]);

    configureRole(
        "tokyo_audit_role",
        [
            privilege("auth_sessions", ["update"])
        ],
        [
            {
                role: "read",
                db: databaseName
            }
        ]
    );

    configureUser(
        "tokyo_auth",
        "MONGO_AUTH_PASSWORD",
        "tokyo_auth_role"
    );

    configureUser(
        "tokyo_inventory",
        "MONGO_INVENTORY_PASSWORD",
        "tokyo_inventory_role"
    );

    configureUser(
        "tokyo_clients",
        "MONGO_CLIENTS_PASSWORD",
        "tokyo_clients_role"
    );

    configureUser(
        "tokyo_orders",
        "MONGO_ORDERS_PASSWORD",
        "tokyo_orders_role"
    );

    configureUser(
        "tokyo_payments",
        "MONGO_PAYMENTS_PASSWORD",
        "tokyo_payments_role"
    );

    configureUser(
        "tokyo_events",
        "MONGO_EVENTS_PASSWORD",
        "tokyo_events_role"
    );

    configureUser(
        "tokyo_audit",
        "MONGO_AUDIT_PASSWORD",
        "tokyo_audit_role"
    );

    print("MongoDB inicializado correctamente");
    print("Permisos por servicio configurados");

} catch (error) {
    print("ERROR: No se pudieron configurar los permisos");
    print("Tipo: " + error.name);
    quit(1);
}

quit(0);