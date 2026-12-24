from fastapi import APIRouter, HTTPException

from app.schemas.rsa import (
    RsaDecryptRequest,
    RsaDecryptResponse,
    RsaEncryptRequest,
    RsaEncryptResponse,
    RsaGenerateRequest,
    RsaKeyPairResponse,
)
from app.services import rsa_service

router = APIRouter(prefix="/rsa", tags=["rsa"])

_PRIVATE_KEY_WARNING = (
    "This API is stateless: the private key is not stored and cannot be "
    "recovered later. Save it immediately and never commit it to a repository."
)


@router.post("/generate", response_model=RsaKeyPairResponse)
def generate_key_pair(request: RsaGenerateRequest) -> RsaKeyPairResponse:
    keys = rsa_service.generate_key_pair(request.key_size)
    return RsaKeyPairResponse(
        **keys, key_size=request.key_size, warning=_PRIVATE_KEY_WARNING
    )


@router.post("/encrypt", response_model=RsaEncryptResponse)
def encrypt(request: RsaEncryptRequest) -> RsaEncryptResponse:
    try:
        ciphertext = rsa_service.encrypt_with_public_key(
            request.public_key_pem, request.plaintext
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return RsaEncryptResponse(ciphertext_b64=ciphertext)


@router.post("/decrypt", response_model=RsaDecryptResponse)
def decrypt(request: RsaDecryptRequest) -> RsaDecryptResponse:
    try:
        plaintext = rsa_service.decrypt_with_private_key(
            request.private_key_pem, request.ciphertext_b64
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return RsaDecryptResponse(plaintext=plaintext)
