import { useState } from "react";

import { FormError, NumberField, SelectField, TextAreaField } from "../components/fields";
import { ResultPanel } from "../components/ResultPanel";
import { ToolShell } from "../components/ToolShell";
import { usePost } from "../lib/usePost";
import type { CipherAction, SimpleResult } from "../lib/types";

export function AffineTool() {
  const [text, setText] = useState("");
  const [a, setA] = useState(5);
  const [b, setB] = useState(8);
  const [action, setAction] = useState<CipherAction>("encrypt");
  const request = usePost<SimpleResult, object>();

  async function run() {
    await request.run("/ciphers/affine", { text, a, b, action });
  }

  return (
    <ToolShell
      title="Affine Cipher"
      description="Each letter x is mapped to (a·x + b) mod 26. The key is valid only when a is coprime with 26, so decryption can use the modular inverse of a."
    >
      <div className="card">
        <div className="field-row field-row-three">
          <NumberField id="affine-a" label="a (coprime to 26)" value={a} onChange={setA} min={1} max={25} />
          <NumberField id="affine-b" label="b (0–25)" value={b} onChange={setB} min={0} max={25} />
          <SelectField
            id="affine-action"
            label="Action"
            value={action}
            onChange={(value) => setAction(value as CipherAction)}
            options={[
              { value: "encrypt", label: "Encrypt" },
              { value: "decrypt", label: "Decrypt" },
            ]}
          />
        </div>
        <TextAreaField
          id="affine-text"
          label="Text"
          value={text}
          onChange={setText}
          placeholder="AFFINE CIPHER"
        />
        <FormError message={request.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={request.busy || !text}
            onClick={run}
          >
            {request.busy ? "Working…" : action === "encrypt" ? "Encrypt" : "Decrypt"}
          </button>
        </div>
        {request.data && <ResultPanel label="Result" value={request.data.result} />}
      </div>
    </ToolShell>
  );
}
