from fastapi import APIRouter

from app.api.v1 import ciphers, rsa, utilities

router = APIRouter(prefix="/v1")
router.include_router(ciphers.router)
router.include_router(rsa.router)
router.include_router(utilities.router)
