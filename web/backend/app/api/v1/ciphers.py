from fastapi import APIRouter, HTTPException

from app.schemas.ciphers import (
    AffineRequest,
    AffineResult,
    CaesarCrackRequest,
    CaesarCrackResult,
    CaesarRequest,
    CaesarResult,
    HillRequest,
    HillResult,
)
from app.services.affine import affine_decrypt, affine_encrypt
from app.services.caesar import caesar_crack, caesar_decrypt, caesar_encrypt
from app.services.hill import hill_decrypt, hill_encrypt

router = APIRouter(prefix="/ciphers", tags=["ciphers"])


@router.post("/caesar", response_model=CaesarResult)
def caesar(request: CaesarRequest) -> CaesarResult:
    if request.action == "encrypt":
        result = caesar_encrypt(request.text, request.key)
    else:
        result = caesar_decrypt(request.text, request.key)
    return CaesarResult(result=result, key=request.key)


@router.post("/caesar/crack", response_model=CaesarCrackResult)
def caesar_crack_endpoint(request: CaesarCrackRequest) -> CaesarCrackResult:
    return CaesarCrackResult(candidates=caesar_crack(request.ciphertext, request.limit))


@router.post("/affine", response_model=AffineResult)
def affine(request: AffineRequest) -> AffineResult:
    try:
        if request.action == "encrypt":
            result = affine_encrypt(request.text, request.a, request.b)
        else:
            result = affine_decrypt(request.text, request.a, request.b)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return AffineResult(result=result)


@router.post("/hill", response_model=HillResult)
def hill(request: HillRequest) -> HillResult:
    matrix = [request.matrix[0:2], request.matrix[2:4]]
    try:
        if request.action == "encrypt":
            result = hill_encrypt(request.text, matrix)
        else:
            result = hill_decrypt(request.text, matrix)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return HillResult(result=result)
