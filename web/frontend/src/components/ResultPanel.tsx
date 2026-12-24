import { useState } from "react";

interface ResultPanelProps {
  label: string;
  value: string;
}

export function ResultPanel({ label, value }: ResultPanelProps) {
  const [copied, setCopied] = useState(false);

  async function copy() {
    await navigator.clipboard.writeText(value);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  return (
    <div className="field">
      <div className="field-label-row">
        <span className="field-label">{label}</span>
        <button
          type="button"
          className="button button-ghost button-small"
          onClick={copy}
        >
          {copied ? "Copied" : "Copy"}
        </button>
      </div>
      <pre className="result-output">{value}</pre>
    </div>
  );
}
