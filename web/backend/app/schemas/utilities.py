from typing import Literal

from pydantic import BaseModel, Field


class DigestRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    algorithm: Literal["md5", "sha256", "sha512"] = "sha256"


class DigestResponse(BaseModel):
    algorithm: str
    digest: str
    note: str | None = None


class Base64Request(BaseModel):
    data: str = Field(min_length=1, max_length=5000)
    action: Literal["encode", "decode"]


class Base64Response(BaseModel):
    result: str
