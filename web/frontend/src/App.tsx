import { useState } from "react";

import { AffineTool } from "./tools/AffineTool";
import { CaesarTool } from "./tools/CaesarTool";
import { HillTool } from "./tools/HillTool";
import { RsaTool } from "./tools/RsaTool";
import { UtilitiesTool } from "./tools/UtilitiesTool";

const tools = [
  { id: "caesar", label: "Caesar Cipher", element: <CaesarTool /> },
  { id: "affine", label: "Affine Cipher", element: <AffineTool /> },
  { id: "hill", label: "Hill Cipher", element: <HillTool /> },
  { id: "rsa", label: "RSA Keys", element: <RsaTool /> },
  { id: "utilities", label: "Hash & Base64", element: <UtilitiesTool /> },
] as const;

type ToolId = (typeof tools)[number]["id"];

export default function App() {
  const [activeId, setActiveId] = useState<ToolId>("caesar");
  const active = tools.find((tool) => tool.id === activeId) ?? tools[0];

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-mark">CL</span>
          <div>
            <h1>CryptoLab</h1>
            <p>TP2 cryptography workbench</p>
          </div>
        </div>
        <nav className="nav" aria-label="Tools">
          {tools.map((tool) => (
            <button
              key={tool.id}
              type="button"
              className={tool.id === activeId ? "nav-button active" : "nav-button"}
              onClick={() => setActiveId(tool.id)}
            >
              {tool.label}
            </button>
          ))}
        </nav>
        <p className="sidebar-note">
          Classical ciphers are broken by design. Educational use only — never
          protect real data with them.
        </p>
      </aside>
      <main className="content">{active.element}</main>
    </div>
  );
}
