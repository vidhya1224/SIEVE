/**
 * Thin fetch wrapper for the Sieve API.
 * Endpoints match docs/api-contract.md.
 */

const BASE = "/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!response.ok) {
    throw new Error(`API error ${response.status}: ${response.statusText}`);
  }
  return response.json();
}

export const api = {
  health: () => request<{ status: string }>("/health"),
  uploadJD: (body: { jd_text: string; recruiter_id: string }) =>
    request("/jd", { method: "POST", body: JSON.stringify(body) }),
  // TODO: add the rest of the endpoints from docs/api-contract.md
};
