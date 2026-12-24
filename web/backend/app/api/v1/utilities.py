from fastapi import APIRouter, HTTPException

from app.schemas.utilities import (
    Base64Request,
    Base64Response,
    DigestRequest,
    DigestResponse,
)
from app.services.encoding import (
    WEAK_ALGORITHM_NOTES,
    base64_decode,
    base64_encode,
    hex_digest,
)

router = APIRouter(prefix="/utilities", tags=["utilities"])


@router.post("/digest", response_model=DigestResponse)
def digest(request: DigestRequest) -> DigestResponse:
    return DigestResponse(
        algorithm=request.algorithm,
        digest=hex_digest(request.text, request.algorithm),
        note=WEAK_ALGORITHM_NOTES.get(request.algorithm),
    )


@router.post("/base64", response_model=Base64Response)
def base64_endpoint(request: Base64Request) -> Base64Response:
    try:
        if request.action == "encode":
            result = base64_encode(request.data)
        else:
            result = base64_decode(request.data)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return Base64Response(result=result)
