import base64
import binascii
import hashlib

DIGEST_ALGORITHMS = {
    "md5": hashlib.md5,
    "sha256": hashlib.sha256,
    "sha512": hashlib.sha512,
}

WEAK_ALGORITHM_NOTES = {
    "md5": "MD5 is cryptographically broken. Do not use it for security purposes.",
}


def hex_digest(text: str, algorithm: str) -> str:
    return DIGEST_ALGORITHMS[algorithm](text.encode("utf-8")).hexdigest()


def base64_encode(text: str) -> str:
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def base64_decode(data: str) -> str:
    try:
        return base64.b64decode(data, validate=True).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError) as exc:
        raise ValueError(
            "Invalid input: expected valid Base64 whose decoded bytes are UTF-8 text"
        ) from exc
