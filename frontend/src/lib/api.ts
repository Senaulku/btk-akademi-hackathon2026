import type { InvestorStartupCard, StartupAnalysisResponse } from "@/lib/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

type AnalysisApiResponse = {
  analysis: StartupAnalysisResponse;
};

type MatchesApiResponse = {
  matches: InvestorStartupCard[];
};

export async function analyzeStartup(formData: FormData): Promise<StartupAnalysisResponse> {
  const response = await fetch(`${API_BASE}/api/girisim-analiz-lokal`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || "Analiz isteği başarısız oldu.");
  }

  const data = (await response.json()) as AnalysisApiResponse;
  return data.analysis;
}

export async function fetchInvestorMatches(): Promise<InvestorStartupCard[]> {
  const response = await fetch(`${API_BASE}/api/investor/matches`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error("Yatırımcı eşleşmeleri yüklenemedi.");
  }

  const data = (await response.json()) as MatchesApiResponse;
  return data.matches;
}

export async function fetchLeaderboard() {
  const response = await fetch(`${API_BASE}/api/leaderboard`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Leaderboard yüklenemedi.");
  }
  return response.json();
}
