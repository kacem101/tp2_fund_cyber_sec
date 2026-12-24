from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_caesar_encrypt_endpoint():
    response = client.post(
        "/api/v1/ciphers/caesar",
        json={"text": "ATTACK", "key": 3, "action": "encrypt"},
    )
    assert response.status_code == 200
    assert response.json()["result"] == "DWWDFN"


def test_caesar_rejects_empty_text():
    response = client.post(
        "/api/v1/ciphers/caesar", json={"text": "", "key": 3}
    )
    assert response.status_code == 422


def test_caesar_crack_endpoint():
    plaintext = "the quick brown fox jumps over the lazy dog"
    ciphertext = client.post(
        "/api/v1/ciphers/caesar",
        json={"text": plaintext, "key": 11, "action": "encrypt"},
    ).json()["result"]
    response = client.post(
        "/api/v1/ciphers/caesar/crack",
        json={"ciphertext": ciphertext, "limit": 3},
    )
    assert response.status_code == 200
    candidates = response.json()["candidates"]
    assert len(candidates) == 3
    assert candidates[0]["text"] == plaintext
    assert candidates[0]["key"] == 11


def test_affine_invalid_key_returns_422():
    response = client.post(
        "/api/v1/ciphers/affine",
        json={"text": "hello", "a": 2, "b": 3},
    )
    assert response.status_code == 422
    assert "coprime" in response.json()["detail"]


def test_hill_non_invertible_matrix_returns_422():
    response = client.post(
        "/api/v1/ciphers/hill",
        json={"text": "hello", "matrix": [1, 2, 2, 4]},
    )
    assert response.status_code == 422
    assert "not invertible" in response.json()["detail"]


def test_hill_roundtrip_through_api():
    key = [3, 3, 2, 5]
    encrypted = client.post(
        "/api/v1/ciphers/hill",
        json={"text": "help", "matrix": key, "action": "encrypt"},
    ).json()["result"]
    decrypted = client.post(
        "/api/v1/ciphers/hill",
        json={"text": encrypted, "matrix": key, "action": "decrypt"},
    ).json()["result"]
    assert decrypted == "help"


def test_digest_sha256_known_vector():
    response = client.post(
        "/api/v1/utilities/digest", json={"text": "abc", "algorithm": "sha256"}
    )
    assert response.status_code == 200
    assert response.json()["digest"] == (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )


def test_digest_md5_returns_warning():
    response = client.post(
        "/api/v1/utilities/digest", json={"text": "abc", "algorithm": "md5"}
    )
    assert response.status_code == 200
    assert response.json()["note"] is not None


def test_base64_roundtrip():
    encoded = client.post(
        "/api/v1/utilities/base64", json={"data": "hello", "action": "encode"}
    ).json()["result"]
    assert encoded == "aGVsbG8="
    decoded = client.post(
        "/api/v1/utilities/base64", json={"data": encoded, "action": "decode"}
    ).json()["result"]
    assert decoded == "hello"


def test_base64_invalid_input_returns_422():
    response = client.post(
        "/api/v1/utilities/base64", json={"data": "%%%", "action": "decode"}
    )
    assert response.status_code == 422


def test_rsa_full_flow_through_api():
    keys = client.post("/api/v1/rsa/generate", json={}).json()
    assert "PRIVATE KEY" in keys["private_key_pem"]
    assert "PUBLIC KEY" in keys["public_key_pem"]
    assert keys["warning"]

    encrypted = client.post(
        "/api/v1/rsa/encrypt",
        json={"public_key_pem": keys["public_key_pem"], "plaintext": "hello rsa"},
    )
    assert encrypted.status_code == 200
    ciphertext = encrypted.json()["ciphertext_b64"]

    decrypted = client.post(
        "/api/v1/rsa/decrypt",
        json={"private_key_pem": keys["private_key_pem"], "ciphertext_b64": ciphertext},
    )
    assert decrypted.status_code == 200
    assert decrypted.json()["plaintext"] == "hello rsa"


def test_rsa_encrypt_rejects_invalid_public_key():
    response = client.post(
        "/api/v1/rsa/encrypt",
        json={"public_key_pem": "bad pem", "plaintext": "hello"},
    )
    assert response.status_code == 422
