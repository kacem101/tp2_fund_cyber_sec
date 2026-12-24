from typing import Literal

from pydantic import BaseModel, Field, field_validator

Action = Literal["encrypt", "decrypt"]


class CaesarRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    key: int = Field(ge=0, le=25)
    action: Action = "encrypt"


class CaesarResult(BaseModel):
    result: str
    key: int


class CaesarCrackRequest(BaseModel):
    ciphertext: str = Field(min_length=1, max_length=5000)
    limit: int = Field(default=5, ge=1, le=26)


class CaesarCandidate(BaseModel):
    key: int
    text: str
    score: float


class CaesarCrackResult(BaseModel):
    candidates: list[CaesarCandidate]


class AffineRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    a: int = Field(ge=1, le=25)
    b: int = Field(ge=0, le=25)
    action: Action = "encrypt"


class AffineResult(BaseModel):
    result: str


class HillRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    matrix: list[int] = Field(min_length=4, max_length=4)
    action: Action = "encrypt"

    @field_validator("matrix")
    @classmethod
    def matrix_values_in_range(cls, value: list[int]) -> list[int]:
        if any(not 0 <= element <= 25 for element in value):
            raise ValueError("Each matrix element must be between 0 and 25")
        return value


class HillResult(BaseModel):
    result: str
