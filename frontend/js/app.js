const API_BASE = "https://climate-risk-prediction-2.onrender.com";

// ---------- Districts ----------
async function fetchDistricts() {
  const res = await fetch(`${API_BASE}/api/districts`);
  return res.json();
}

// ---------- District Stats ----------
async function fetchDistrictStats(name) {
  const res = await fetch(`${API_BASE}/api/district/${encodeURIComponent(name)}`);
  if (!res.ok) return null;
  return res.json();
}

// ---------- All Predictions ----------
async function fetchAllPredictions() {
  const res = await fetch(`${API_BASE}/api/predictions`);
  return res.json();
}

// ---------- Predict Risk ----------
async function predictRisk(payload) {
  const res = await fetch(`${API_BASE}/api/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return res.json();
}

// ---------- Summary Counts ----------
function summarize(predictions) {
  const counts = { High: 0, Medium: 0, Low: 0 };
  predictions.forEach(p => { counts[p.risk_category] = (counts[p.risk_category] || 0) + 1; });
  return counts;
}

// ---------- Colors ----------
function riskColor(cat) {
  return cat === "High" ? "#ef4444" : cat === "Medium" ? "#f59e0b" : "#22c55e";
}

// ---------- All Climate Stats ----------
async function fetchAllClimateStats() {
  const res = await fetch(`${API_BASE}/api/climate-stats`);
  return res.json();
}
