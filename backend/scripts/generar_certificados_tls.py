from pathlib import Path
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
import os
import shutil

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID

ROOT = Path(__file__).resolve().parents[2]
PKI = ROOT / ".tls-local" / "pki"
TEMP = ROOT / ".tls-local" / "pki.tmp"

SERVICIOS = (
    "nginx", "gateway", "auth", "inventory",
    "orders", "clients", "payments", "graphql"
)

AHORA = datetime.now(timezone.utc)


def nombre(cn):
    return x509.Name([
        x509.NameAttribute(
            NameOID.ORGANIZATION_NAME, "Tokyo Noodles"
        ),
        x509.NameAttribute(NameOID.COMMON_NAME, cn)
    ])


def clave(bits=2048):
    return rsa.generate_private_key(
        public_exponent=65537,
        key_size=bits
    )


def guardar_clave(ruta, key):
    ruta.write_bytes(key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()
    ))
    os.chmod(ruta, 0o600)


def guardar_cert(ruta, cert):
    ruta.write_bytes(
        cert.public_bytes(serialization.Encoding.PEM)
    )


def construir():
    if TEMP.exists():
        shutil.rmtree(TEMP)

    TEMP.mkdir(parents=True)

    ca_key = clave(3072)
    ca_name = nombre("Tokyo Noodles Local Root CA")

    ca_cert = (
        x509.CertificateBuilder()
        .subject_name(ca_name)
        .issuer_name(ca_name)
        .public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(AHORA - timedelta(minutes=5))
        .not_valid_after(AHORA + timedelta(days=365))
        .add_extension(
            x509.BasicConstraints(ca=True, path_length=0),
            critical=True
        )
        .add_extension(
            x509.KeyUsage(
                digital_signature=True,
                content_commitment=False,
                key_encipherment=False,
                data_encipherment=False,
                key_agreement=False,
                key_cert_sign=True,
                crl_sign=True,
                encipher_only=False,
                decipher_only=False
            ),
            critical=True
        )
        .add_extension(
            x509.SubjectKeyIdentifier.from_public_key(
                ca_key.public_key()
            ),
            critical=False
        )
        .sign(ca_key, hashes.SHA256())
    )

    guardar_clave(TEMP / "ca.key", ca_key)
    guardar_cert(TEMP / "ca.pem", ca_cert)

    for servicio in SERVICIOS:
        carpeta = TEMP / servicio
        carpeta.mkdir()

        key = clave()

        nombres = [x509.DNSName(servicio)]

        if servicio == "nginx":
            nombres.extend([
                x509.DNSName("localhost"),
                x509.IPAddress(ip_address("127.0.0.1"))
            ])

        cert = (
            x509.CertificateBuilder()
            .subject_name(nombre(servicio))
            .issuer_name(ca_name)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(AHORA - timedelta(minutes=5))
            .not_valid_after(AHORA + timedelta(days=30))
            .add_extension(
                x509.BasicConstraints(
                    ca=False, path_length=None
                ),
                critical=True
            )
            .add_extension(
                x509.SubjectAlternativeName(nombres),
                critical=False
            )
            .add_extension(
                x509.ExtendedKeyUsage([
                    ExtendedKeyUsageOID.SERVER_AUTH
                ]),
                critical=False
            )
            .add_extension(
                x509.KeyUsage(
                    digital_signature=True,
                    content_commitment=False,
                    key_encipherment=True,
                    data_encipherment=False,
                    key_agreement=False,
                    key_cert_sign=False,
                    crl_sign=False,
                    encipher_only=False,
                    decipher_only=False
                ),
                critical=True
            )
            .add_extension(
                x509.AuthorityKeyIdentifier.from_issuer_public_key(
                    ca_key.public_key()
                ),
                critical=False
            )
            .sign(ca_key, hashes.SHA256())
        )

        guardar_clave(carpeta / "server.key", key)
        guardar_cert(carpeta / "server.pem", cert)
        guardar_cert(carpeta / "ca.pem", ca_cert)

    TEMP.rename(PKI)


if not PKI.exists():
    construir()

ca = x509.load_pem_x509_certificate(
    (PKI / "ca.pem").read_bytes()
)

assert ca.not_valid_after_utc > AHORA

for servicio in SERVICIOS:
    carpeta = PKI / servicio

    cert = x509.load_pem_x509_certificate(
        (carpeta / "server.pem").read_bytes()
    )

    key = serialization.load_pem_private_key(
        (carpeta / "server.key").read_bytes(),
        password=None
    )

    cert.verify_directly_issued_by(ca)

    assert cert.public_key().public_numbers() == (
        key.public_key().public_numbers()
    )

    assert cert.not_valid_after_utc > AHORA

    san = cert.extensions.get_extension_for_class(
        x509.SubjectAlternativeName
    ).value

    assert servicio in san.get_values_for_type(x509.DNSName)

    if servicio == "nginx":
        assert "localhost" in san.get_values_for_type(
            x509.DNSName
        )
        assert ip_address("127.0.0.1") in san.get_values_for_type(
            x509.IPAddress
        )

    assert (carpeta / "ca.pem").read_bytes() == (
        PKI / "ca.pem"
    ).read_bytes()

    print("CERTIFICADO VERIFICADO:", servicio)

print("Autoridad certificadora: 1")
print("Certificados de servicio:", len(SERVICIOS))
print("OK: PKI LOCAL VERIFICADA")
