export type CipherAction = "encrypt" | "decrypt";

export interface CaesarResult {
  result: string;
  key: number;
}

export interface CaesarCandidate {
  key: number;
  text: string;
  score: number;
}

export interface SimpleResult {
  result: string;
}

export interface RsaKeyPair {
  public_key_pem: string;
  private_key_pem: string;
  key_size: number;
  warning: string;
}

export interface RsaCiphertext {
  ciphertext_b64: string;
}

export interface RsaPlaintext {
  plaintext: string;
}

export interface DigestResponse {
  algorithm: string;
  digest: string;
  note: string | null;
}
