const API = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

export async function getExecutive() {
  const res = await fetch(`${API}/dashboard/executive`, { cache: "no-store" });
  return res.json();
}

export async function getRecommendations() {
  const res = await fetch(`${API}/recommendations?limit=20`, { cache: "no-store" });
  return res.json();
}

export async function getHeatmaps() {
  const res = await fetch(`${API}/dashboard/heatmaps`, { cache: "no-store" });
  return res.json();
}

export async function getCompany(name: string) {
  const res = await fetch(`${API}/companies/${name}`, { cache: "no-store" });
  return res.json();
}

export async function getCompanies(search = "", limit = 200) {
  const q = new URLSearchParams({ search, limit: String(limit) });
  const res = await fetch(`${API}/companies?${q.toString()}`, { cache: "no-store" });
  return res.json();
}

export async function getVolunteerAnalytics() {
  const res = await fetch(`${API}/volunteers/analytics`, { cache: "no-store" });
  return res.json();
}

export async function getVolunteers() {
  const res = await fetch(`${API}/volunteers`, { cache: "no-store" });
  return res.json();
}
