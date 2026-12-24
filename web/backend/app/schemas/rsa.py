from pydantic import BaseModel, Field


class RsaGenerateRequest(BaseModel):
    key_size: int = Field(default=2048, ge=2048, le=4096)


class RsaKeyPairResponse(BaseModel):
    public_key_pem: str
    private_key_pem: str
    key_size: int
    warning: str


class RsaEncryptRequest(BaseModel):
    public_key_pem: str = Field(min_length=1)
    plaintext: str = Field(min_length=1, max_length=1000)


class RsaEncryptResponse(BaseModel):
    ciphertext_b64: str


class RsaDecryptRequest(BaseModel):
    private_key_pem: str = Field(min_length=1)
    ciphertext_b64: str = Field(min_length=1)


class RsaDecryptResponse(BaseModel):
    plaintext: str
