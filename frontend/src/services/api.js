const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000"; // Added for pre-deployment, should change after

export async function apiFetch(path, options = {}) {
  // JWT tokens and headers setted
  const token = localStorage.getItem("token");
  const headers = { ...options.headers };

  // Check for URLSearchParams and Content-Type. If it is not set headers key-value pair as "Content-Type": "application/json"
  if (!(options.body instanceof URLSearchParams) && !headers["Content-Type"]) {
    headers["Content-Type"] = "application/json";
  }

  // If there is a valid JWT token in local, load
  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  // Endpoint response fetched (headers and bodies), null safeguard added
  const response = await fetch(`${BASE_URL}${path}`, { ...options, headers });
  const data = await response.json().catch(() => null);

  // 2-layered HTTP error code handled (if FastAPI fail to send it check itself)
  if (!response.ok) {
    throw new Error(data?.detail || `HTTP ${response.status}`);
  }

  return data;
}

export function registerUser(payload) {
  return apiFetch("/auth/register", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
