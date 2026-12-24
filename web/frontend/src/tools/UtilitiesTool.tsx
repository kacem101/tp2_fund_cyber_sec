import { useState } from "react";

import { FormError, SelectField, TextAreaField } from "../components/fields";
import { ResultPanel } from "../components/ResultPanel";
import { ToolShell } from "../components/ToolShell";
import { usePost } from "../lib/usePost";
import type { DigestResponse, SimpleResult } from "../lib/types";

export function UtilitiesTool() {
  const [digestText, setDigestText] = useState("");
  const [algorithm, setAlgorithm] = useState("sha256");
  const digest = usePost<DigestResponse, object>();

  const [base64Data, setBase64Data] = useState("");
  const [base64Action, setBase64Action] = useState("encode");
  const base64 = usePost<SimpleResult, object>();

  return (
    <ToolShell
      title="Hashes & Base64"
      description="Compute a hexadecimal message digest, or convert text to and from Base64. Base64 is an encoding, not encryption."
    >
      <div className="card">
        <h3>Message digest</h3>
        <div className="field-row">
          <SelectField
            id="digest-algorithm"
            label="Algorithm"
            value={algorithm}
            onChange={setAlgorithm}
            options={[
              { value: "sha256", label: "SHA-256" },
              { value: "sha512", label: "SHA-512" },
              { value: "md5", label: "MD5 (broken — demonstration only)" },
            ]}
          />
        </div>
        <TextAreaField
          id="digest-text"
          label="Input text"
          value={digestText}
          onChange={setDigestText}
          placeholder="abc"
        />
        <FormError message={digest.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={digest.busy || !digestText}
            onClick={() => digest.run("/utilities/digest", { text: digestText, algorithm })}
          >
            {digest.busy ? "Computing…" : "Compute digest"}
          </button>
        </div>
        {digest.data && (
          <>
            <ResultPanel label={`${digest.data.algorithm.toUpperCase()} (hex)`} value={digest.data.digest} />
            {digest.data.note && <p className="warning-note">{digest.data.note}</p>}
          </>
        )}
      </div>

      <div className="card">
        <h3>Base64</h3>
        <div className="field-row">
          <SelectField
            id="base64-action"
            label="Action"
            value={base64Action}
            onChange={setBase64Action}
            options={[
              { value: "encode", label: "Encode (text → Base64)" },
              { value: "decode", label: "Decode (Base64 → text)" },
            ]}
          />
        </div>
        <TextAreaField
          id="base64-data"
          label="Input"
          value={base64Data}
          onChange={setBase64Data}
          placeholder={base64Action === "encode" ? "hello" : "aGVsbG8="}
        />
        <FormError message={base64.error} />
        <div className="actions">
          <button
            type="button"
            className="button button-primary"
            disabled={base64.busy || !base64Data}
            onClick={() => base64.run("/utilities/base64", { data: base64Data, action: base64Action })}
          >
            {base64.busy ? "Working…" : base64Action === "encode" ? "Encode" : "Decode"}
          </button>
        </div>
        {base64.data && <ResultPanel label="Result" value={base64.data.result} />}
      </div>
    </ToolShell>
  );
}
