import { useState } from "react";

import { FormError, NumberField, SelectField, TextAreaField } from "../components/fields";
import { ResultPanel } from "../components/ResultPanel";
import { ToolShell } from "../components/ToolShell";
import { usePost } from "../lib/usePost";
import type { CipherAction, SimpleResult } from "../lib/types";

export function HillTool() {
  const [text, setText] = useState("");
  const [matrix, setMatrix] = useState([3, 3, 2, 5]);
  const [action, setAction] = useState<CipherAction>("encrypt");
  const request = usePost<SimpleResult, object>();

  function setElement(index: number, value: number) {
    setMatrix((current) =>
      current.map((element, position) => (position === index ? value : element)),
    );
  }

  async function run() {
    await request.run("/ciphers/hill", { text, matrix, action });
  }

  return (
    <ToolShell
      title="Hill Cipher"
      description="2×2 matrix multiplication over mod 26. Only letters are used (lowercased, odd length padded with 'x'). The key matrix must have a determinant coprime with 26 to be invertible."
    >
      <div className="card">
        <div className="hill-layout">
          <div>
            <span className="field-label">Key matrix</span>
            <div className="matrix-grid">
              {[0, 1, 2, 3].map((index) => (
                <NumberField
                  key={index}
                  id={`hill-m-${index}`}
                  label={`m${index}`}
                  value={matrix[index]}
                  onChange={(value) => setElement(index, value)}
                  min={0}
                  max={25}
                />
              ))}
            </div>
            <SelectField
              id="hill-action"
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
            id="hill-text"
            label="Text"
            value={text}
            onChange={setText}
            placeholder="HELP"
          />
        </div>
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
