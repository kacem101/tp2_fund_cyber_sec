const API_BASE = import.meta.env.VITE_API_URL ?? "/api/v1";

interface ValidationIssue {
  loc: Array<string | number>;
  msg: string;
}

function extractErrorMessage(data: unknown): string | null {
  if (data === null || typeof data !== "object" || !("detail" in data)) {
    return null;
  }
  const detail = (data as { detail: unknown }).detail;
  if (typeof detail === "string") {
    return detail;
  }
  if (Array.isArray(detail)) {
    return detail
      .map((issue: ValidationIssue) => {
        const field = issue.loc.slice(1).join(".");
        return field ? `${field}: ${issue.msg}` : issue.msg;
      })
      .join("; ");
  }
  return null;
}

export async function post<TResponse, TBody>(
  path: string,
  body: TBody,
): Promise<TResponse> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(
      extractErrorMessage(data) ?? `Request failed (HTTP ${response.status})`,
    );
  }
  return data as TResponse;
}
