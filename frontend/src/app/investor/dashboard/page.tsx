"use client";

import { useEffect, useState } from "react";
import { fetchInvestorMatches } from "@/lib/api";
import type { InvestorStartupCard } from "@/lib/types";

export default function InvestorDashboardPage() {
  const [selectedRisk, setSelectedRisk] = useState("Tümü");
  const [startups, setStartups] = useState<InvestorStartupCard[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchInvestorMatches()
      .then(setStartups)
      .catch(() =>
        setError("Backend'e bağlanılamadı. API'nin çalıştığından emin olun (port 8000).")
      )
      .finally(() => setLoading(false));
  }, []);

  const filtered =
    selectedRisk === "Tümü"
      ? startups
      : startups.filter((startup) => startup.financialRiskLevel === selectedRisk);

  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10">
      <div className="mx-auto max-w-6xl">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wide text-cyan-700">
            Investor Dashboard
          </p>
          <h1 className="mt-2 text-4xl font-bold text-slate-900">Size Uygun Girişimler</h1>
          <p className="mt-2 text-slate-600">
            Girişimler eşleşme skoru, yatırım hazırlığı ve finansal risk seviyesine göre
            listelenir.
          </p>
        </div>

        {error && (
          <p className="mt-4 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
            {error}
          </p>
        )}

        <div className="mt-8 rounded-2xl bg-white p-5 shadow-sm">
          <select
            value={selectedRisk}
            onChange={(event) => setSelectedRisk(event.target.value)}
            className="rounded-xl border border-slate-300 px-4 py-3"
          >
            <option value="Tümü">Tüm Risk Seviyeleri</option>
            <option value="Düşük">Düşük</option>
            <option value="Orta">Orta</option>
            <option value="Yüksek">Yüksek</option>
            <option value="Kritik">Kritik</option>
          </select>
        </div>

        {loading ? (
          <p className="mt-8 text-slate-600">Girişimler yükleniyor...</p>
        ) : (
          <div className="mt-8 grid gap-5">
            {filtered.map((startup) => (
              <StartupMatchCard key={startup.startupId} startup={startup} />
            ))}
          </div>
        )}
      </div>
    </main>
  );
}

function StartupMatchCard({ startup }: { startup: InvestorStartupCard }) {
  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="flex flex-col gap-4 md:flex-row md:items-start md:justify-between">
        <div>
          <h2 className="text-2xl font-bold text-slate-900">{startup.startupName}</h2>
          <p className="mt-1 text-slate-500">
            {startup.sector} · {startup.stage}
          </p>
        </div>
        <RiskBadge risk={startup.financialRiskLevel} />
      </div>

      <div className="mt-6 grid gap-4 md:grid-cols-4">
        <Metric label="Match Score" value={startup.matchScore} />
        <Metric label="Startup Score" value={startup.mockStartupScore} />
        <Metric label="Investment Readiness" value={startup.investmentReadinessScore} />
        <Metric label="Pitch Quality" value={startup.pitchQualityScore} />
      </div>

      <button className="mt-6 rounded-xl bg-cyan-500 px-5 py-3 font-semibold text-white transition hover:bg-cyan-600">
        Detay Gör
      </button>
    </div>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-xl bg-slate-50 p-4">
      <p className="text-sm text-slate-500">{label}</p>
      <p className="mt-1 text-2xl font-bold text-slate-900">{value}</p>
    </div>
  );
}

function RiskBadge({ risk }: { risk: string }) {
  const className =
    risk === "Düşük"
      ? "bg-emerald-100 text-emerald-700"
      : risk === "Orta"
        ? "bg-yellow-100 text-yellow-700"
        : risk === "Yüksek"
          ? "bg-orange-100 text-orange-700"
          : "bg-red-100 text-red-700";

  return (
    <span className={`rounded-full px-4 py-2 text-sm font-semibold ${className}`}>
      {risk} Risk
    </span>
  );
}
