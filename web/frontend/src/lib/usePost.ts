import { useState } from "react";

import { post } from "./api";

interface UsePostResult<TResponse, TBody> {
  data: TResponse | null;
  error: string;
  busy: boolean;
  run: (path: string, body: TBody) => Promise<TResponse | null>;
}

export function usePost<TResponse, TBody>(): UsePostResult<TResponse, TBody> {
  const [data, setData] = useState<TResponse | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function run(
    path: string,
    body: TBody,
  ): Promise<TResponse | null> {
    setBusy(true);
    setError("");
    try {
      const response = await post<TResponse, TBody>(path, body);
      setData(response);
      return response;
    } catch (err) {
      setData(null);
      setError(err instanceof Error ? err.message : "Request failed");
      return null;
    } finally {
      setBusy(false);
    }
  }

  return { data, error, busy, run };
}
