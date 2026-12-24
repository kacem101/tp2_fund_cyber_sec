import base64
import binascii

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

_OAEP = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
)


def generate_key_pair(key_size: int = 2048) -> dict[str, str]:
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=key_size)
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    ).decode("utf-8")
    public_pem = (
        private_key.public_key()
        .public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        .decode("utf-8")
    )
    return {"public_key_pem": public_pem, "private_key_pem": private_pem}


def max_plaintext_bytes(key_size: int) -> int:
    return key_size // 8 - 2 * hashes.SHA256.digest_size - 2


def encrypt_with_public_key(public_key_pem: str, plaintext: str) -> str:
    try:
        public_key = serialization.load_pem_public_key(public_key_pem.encode("utf-8"))
    except ValueError as exc:
        raise ValueError("Invalid PEM public key") from exc
    key_size = public_key.key_size
    if len(plaintext.encode("utf-8")) > max_plaintext_bytes(key_size):
        raise ValueError(
            f"Plaintext too long for a {key_size}-bit RSA key with OAEP-SHA256: "
            f"maximum is {max_plaintext_bytes(key_size)} bytes. "
            "For longer messages, use the hybrid AES + RSA scheme."
        )
    ciphertext = public_key.encrypt(plaintext.encode("utf-8"), _OAEP)
    return base64.b64encode(ciphertext).decode("ascii")


def decrypt_with_private_key(private_key_pem: str, ciphertext_b64: str) -> str:
    try:
        private_key = serialization.load_pem_private_key(
            private_key_pem.encode("utf-8"), password=None
        )
    except ValueError as exc:
        raise ValueError("Invalid PEM private key") from exc
    try:
        ciphertext = base64.b64decode(ciphertext_b64, validate=True)
    except binascii.Error as exc:
        raise ValueError("Ciphertext is not valid Base64") from exc
    try:
        return private_key.decrypt(ciphertext, _OAEP).decode("utf-8")
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError(
            "Decryption failed: wrong private key or corrupted ciphertext"
        ) from exc
