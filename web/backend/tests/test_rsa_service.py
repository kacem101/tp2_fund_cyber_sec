import pytest

from app.services import rsa_service


@pytest.fixture(scope="module")
def key_pair():
    return rsa_service.generate_key_pair(2048)


def test_encrypt_decrypt_roundtrip(key_pair):
    ciphertext = rsa_service.encrypt_with_public_key(
        key_pair["public_key_pem"], "Top secret message"
    )
    assert rsa_service.decrypt_with_private_key(
        key_pair["private_key_pem"], ciphertext
    ) == "Top secret message"


def test_decrypt_with_wrong_key_fails(key_pair):
    other_pair = rsa_service.generate_key_pair(2048)
    ciphertext = rsa_service.encrypt_with_public_key(
        key_pair["public_key_pem"], "secret"
    )
    with pytest.raises(ValueError, match="Decryption failed"):
        rsa_service.decrypt_with_private_key(other_pair["private_key_pem"], ciphertext)


def test_plaintext_too_long_is_rejected(key_pair):
    with pytest.raises(ValueError, match="too long"):
        rsa_service.encrypt_with_public_key(
            key_pair["public_key_pem"], "x" * 500
        )


def test_invalid_pem_is_rejected():
    with pytest.raises(ValueError, match="Invalid PEM public key"):
        rsa_service.encrypt_with_public_key("not-a-pem", "hello")


def test_invalid_base64_ciphertext_is_rejected(key_pair):
    with pytest.raises(ValueError, match="not valid Base64"):
        rsa_service.decrypt_with_private_key(
            key_pair["private_key_pem"], "!!!not-base64!!!"
        )
