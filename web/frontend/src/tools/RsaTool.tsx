import { useState } from "react";

import { FormError, SelectField, TextAreaField } from "../components/fields";
import { ResultPanel } from "../components/ResultPanel";
import { ToolShell } from "../components/ToolShell";
import { usePost } from "../lib/usePost";
import type { RsaCiphertext, RsaKeyPair, RsaPlaintext } from "../lib/types";

export function RsaTool() {
  const [keySize, setKeySize] = useState("2048");
  const [publicKey, setPublicKey] = useState("");
  const [privateKey, setPrivateKey] = useState("");
  const [plaintext, setPlaintext] = useState("");
  const [ciphertext, setCiphertext] = useState("");
  const [decrypted, setDecrypted] = useState("");

  const generate = usePost<RsaKeyPair, object>();
  const encrypt = usePost<RsaCiphertext, object>();
  const decrypt = usePost<RsaPlaintext, object>();

  async function generateKeys() {
    const keys = await generate.run("/rsa/generate", { key_size: Number(keySize) });
    if (keys) {
      setPublicKey(keys.public_key_pem);
      setPrivateKey(keys.private_key_pem);
      setCiphertext("");
      setDecrypted("");
    }
  }

  async function encryptText() {
    const response = await encrypt.run("/rsa/encrypt", {
      public_key_pem: publicKey,
      plaintext,
    });
    if (response) {
      setCiphertext(response.ciphertext_b64);
      setDecrypted("");
    }
  }

  async function decryptText() {
    const response = await decrypt.run("/rsa/decrypt", {
      private_key_pem: privateKey,
      ciphertext_b64: ciphertext,
    });
    if (response) {
      setDecrypted(response.plaintext);
    }
  }

  return (
    <ToolShell
      title="RSA (OAEP-SHA256)"
      description="Generate an RSA key pair, encrypt a short message with the public key, and decrypt it with the private key. The API is stateless: private keys are never stored."
    >
      <div className="card">
        <h3>1. Generate a key pair</h3>
        <div className="field-row">
          <SelectField
            id="rsa-key-size"
            label="Key size"
            value={keySize}
            onChange={setKeySize}
            options={[
              { value: "2048", label: "2048 bits" },
              { value: "3072", label: "3072 bits" },
              { value: "4096", label: "4096 bits" },
            ]}
          />
        </div>
        <FormError message={generate.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={generate.busy}
            onClick={generateKeys}
          >
            {generate.busy ? "Generating…" : "Generate key pair"}
          </button>
        </div>
        {generate.data && (
          <p className="warning-note">{generate.data.warning}</p>
        )}
      </div>

      <div className="card">
        <h3>2. Keys</h3>
        <TextAreaField
          id="rsa-public-key"
          label="Public key (PEM)"
          value={publicKey}
          onChange={setPublicKey}
          rows={6}
          placeholder="Generate a key pair first, or paste a PEM public key"
        />
        <TextAreaField
          id="rsa-private-key"
          label="Private key (PEM)"
          value={privateKey}
          onChange={setPrivateKey}
          rows={6}
          placeholder="Private key — never commit it to a repository"
        />
      </div>

      <div className="card">
        <h3>3. Encrypt with the public key</h3>
        <TextAreaField
          id="rsa-plaintext"
          label="Plaintext (max 190 bytes at 2048 bits)"
          value={plaintext}
          onChange={setPlaintext}
          placeholder="Top secret message"
        />
        <FormError message={encrypt.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={encrypt.busy || !publicKey || !plaintext}
            onClick={encryptText}
          >
            {encrypt.busy ? "Encrypting…" : "Encrypt"}
          </button>
        </div>
        {ciphertext && <ResultPanel label="Ciphertext (Base64)" value={ciphertext} />}
      </div>

      <div className="card">
        <h3>4. Decrypt with the private key</h3>
        <TextAreaField
          id="rsa-ciphertext"
          label="Ciphertext (Base64)"
          value={ciphertext}
          onChange={setCiphertext}
          rows={3}
          placeholder="Paste a Base64 ciphertext"
        />
        <FormError message={decrypt.error} />
        <div className="actions">
          <button
            type="button"
            className="button"
            disabled={decrypt.busy || !privateKey || !ciphertext}
            onClick={decryptText}
          >
            {decrypt.busy ? "Decrypting…" : "Decrypt"}
          </button>
        </div>
        {decrypted && <ResultPanel label="Recovered plaintext" value={decrypted} />}
      </div>
    </ToolShell>
  );
}
