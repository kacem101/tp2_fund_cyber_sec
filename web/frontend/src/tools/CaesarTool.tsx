import { useState } from "react";

import { FormError, NumberField, SelectField, TextAreaField } from "../components/fields";
import { ResultPanel } from "../components/ResultPanel";
import { ToolShell } from "../components/ToolShell";
import { usePost } from "../lib/usePost";
import type { CaesarCandidate, CaesarResult, CipherAction } from "../lib/types";

interface CrackResponse {
  candidates: CaesarCandidate[];
}

export function CaesarTool() {
  const [text, setText] = useState("");
  const [key, setKey] = useState(3);
  const [action, setAction] = useState<CipherAction>("encrypt");
  const cipher = usePost<CaesarResult, object>();

  const [crackInput, setCrackInput] = useState("");
  const crack = usePost<CrackResponse, object>();

  async function runCipher() {
    const response = await cipher.run("/ciphers/caesar", { text, key, action });
    if (response && action === "encrypt") {
      setCrackInput(response.result);
    }
  }

  return (
    <ToolShell
      title="Caesar Cipher"
      description="Shift each letter by a fixed key. Non-alphabetic characters are left unchanged. The cracker tries all 26 shifts and ranks them by chi-squared distance to English letter frequencies."
    >
      <div className="card">
        <h3>Encrypt / decrypt</h3>
        <div className="field-row">
          <NumberField
            id="caesar-key"
            label="Key (0–25)"
            value={key}
            onChange={setKey}
            min={0}
            max={25}
          />
          <SelectField
            id="caesar-action"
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
          id="caesar-text"
          label="Text"
          value={text}
          onChange={setText}
          placeholder="ATTACK AT DAWN"
        />
        <FormError message={cipher.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={cipher.busy || !text}
            onClick={runCipher}
          >
            {cipher.busy ? "Working…" : action === "encrypt" ? "Encrypt" : "Decrypt"}
          </button>
        </div>
        {cipher.data && <ResultPanel label="Result" value={cipher.data.result} />}
      </div>

      <div className="card">
        <h3>Brute-force crack</h3>
        <TextAreaField
          id="caesar-crack"
          label="Ciphertext"
          value={crackInput}
          onChange={setCrackInput}
          placeholder="Paste a ciphertext to analyze"
        />
        <FormError message={crack.error} />
        <div className="actions">
          <button
            type="button"
            className="button"
            disabled={crack.busy || !crackInput}
            onClick={() => crack.run("/ciphers/caesar/crack", { ciphertext: crackInput, limit: 5 })}
          >
            {crack.busy ? "Cracking…" : "Try all 26 keys"}
          </button>
        </div>
        {crack.data && (
          <table className="candidate-table">
            <thead>
              <tr>
                <th>Key</th>
                <th>Chi² score</th>
                <th>Candidate plaintext</th>
              </tr>
            </thead>
            <tbody>
              {crack.data.candidates.map((candidate) => (
                <tr key={candidate.key}>
                  <td>{candidate.key}</td>
                  <td>{candidate.score.toFixed(2)}</td>
                  <td className="mono">{candidate.text}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </ToolShell>
  );
}
