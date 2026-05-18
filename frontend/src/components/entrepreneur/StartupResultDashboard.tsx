"use client";

import { useEffect, useState } from "react";
import {
  Bar,
  BarChart,
  PolarAngleAxis,
  PolarGrid,
  Radar,
  RadarChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { ScoreBox } from "@/components/ui/ScoreBox";
import type { StartupAnalysisResponse } from "@/lib/types";

export function StartupResultDashboard() {
  const [data, setData] = useState<StartupAnalysisResponse | null>(null);

  useEffect(() => {
    const stored = localStorage.getItem("startupAnalysisResult");

    if (stored) {
      setData(JSON.parse(stored));
    }
  }, []);

  if (!data) {
    return (
      <div className="rounded-2xl bg-white p-8 shadow-sm">
        <h1 className="text-2xl font-bold text-slate-900">
          Analiz sonucu bulunamadı
        </h1>
        <p className="mt-2 text-slate-600">
          Önce girişimci formunu tamamlamalısınız.
        </p>
      </div>
    );
  }

  const radarData = [
    { category: "Takım", score: data.scores.teamSynergyScore },
    { category: "Pazar", score: data.scores.marketScore },
    { category: "Traction", score: data.scores.tractionScore },
    { category: "Finans", score: data.scores.financialSustainabilityScore },
    { category: "Motivasyon", score: data.scores.founderResilienceScore },
    { category: "Pitch", score: data.scores.pitchQualityScore },
  ];

  const barData = [
    { name: "Startup", score: data.scores.mockStartupScore },
    { name: "Readiness", score: data.scores.investmentReadinessScore },
    { name: "Realism", score: data.scores.projectRealismScore },
    { name: "Consistency", score: data.scores.dataConsistencyScore },
  ];

  return (
    <div className="mx-auto max-w-6xl">
      <div>
        <p className="text-sm font-semibold uppercase tracking-wide text-cyan-700">
          Startup Analysis Result
        </p>

        <h1 className="mt-2 text-4xl font-bold text-slate-900">
          {data.basicInfo.startupName}
        </h1>

        <p className="mt-2 text-slate-600">
          {data.basicInfo.sector} · {data.basicInfo.stage}
        </p>
      </div>

      <div className="mt-8 grid gap-5 md:grid-cols-4">
        <ScoreBox
          title="Genel Startup Skoru"
          value={data.scores.mockStartupScore}
        />
        <ScoreBox
          title="Yatırıma Hazırlık"
          value={data.scores.investmentReadinessScore}
        />
        <ScoreBox
          title="Finansal Risk"
          value={data.risk.financialRiskLevel}
        />
        <ScoreBox title="Karar" value={data.decision.simulatedDecision} />
      </div>

      <div className="mt-8 grid gap-6 lg:grid-cols-2">
        <div className="rounded-2xl bg-white p-6 shadow-sm">
          <h2 className="text-lg font-bold text-slate-900">
            Kategori Skorları
          </h2>

          <div className="mt-4 h-80">
            <ResponsiveContainer width="100%" height="100%">
              <RadarChart data={radarData}>
                <PolarGrid />
                <PolarAngleAxis dataKey="category" />
                <Radar dataKey="score" fillOpacity={0.4} />
                <Tooltip />
              </RadarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="rounded-2xl bg-white p-6 shadow-sm">
          <h2 className="text-lg font-bold text-slate-900">Ana Skorlar</h2>

          <div className="mt-4 h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={barData}>
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Bar dataKey="score" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {data.geminiBriefing && (
        <div className="mt-8 rounded-2xl border border-cyan-100 bg-gradient-to-br from-cyan-50 to-white p-6 shadow-sm">
          <h2 className="text-lg font-bold text-slate-900">
            AI Yatırımcı Brifingi
            {data.geminiBriefing.source === "gemini" ? " (Gemini)" : " (Lokal özet)"}
          </h2>
          <pre className="mt-4 max-h-96 overflow-y-auto whitespace-pre-wrap font-sans text-sm leading-7 text-slate-700">
            {data.geminiBriefing.investorBriefing}
          </pre>
          {data.geminiBriefing.recommendedInvestors.length > 0 && (
            <div className="mt-6">
              <h3 className="font-semibold text-slate-900">Önerilen yatırımcılar</h3>
              <ul className="mt-2 space-y-2">
                {data.geminiBriefing.recommendedInvestors.map((inv) => (
                  <li
                    key={inv.investorId ?? inv.fullName}
                    className="rounded-xl bg-white px-4 py-3 text-sm text-slate-600 shadow-sm"
                  >
                    <strong className="text-slate-900">{inv.fullName}</strong> · {inv.sector}{" "}
                    — Eşleşme: %{inv.matchScore}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}

      <div className="mt-8 grid gap-5 lg:grid-cols-2">
        <InfoBox
          title="Karar Açıklaması"
          text={data.decision.decisionExplanation}
        />
        <InfoBox title="Finansal Öneri" text={data.aiFeedback.financialAdvice} />
        <InfoBox title="Mentor Yorumu" text={data.aiFeedback.mentorAdvice} />
        <InfoBox
          title="Pitch İyileştirme Planı"
          text={data.aiFeedback.pitchImprovementPlan}
        />
      </div>

      <div className="mt-8 rounded-2xl bg-white p-6 shadow-sm">
        <h2 className="text-lg font-bold text-slate-900">Pitch Deck Analizi</h2>

        <p className="mt-3 text-slate-600">
          Dosya: <strong>{data.pitchDocument.fileName}</strong>
        </p>

        <div className="mt-5 grid gap-5 md:grid-cols-2">
          <div>
            <h3 className="font-semibold text-slate-900">
              Tespit Edilen Bölümler
            </h3>
            <ul className="mt-2 list-disc pl-5 text-slate-600">
              {data.pitchDocument.documentSectionsDetected.map((section) => (
                <li key={section}>{section}</li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="font-semibold text-slate-900">Eksik Bölümler</h3>
            <ul className="mt-2 list-disc pl-5 text-slate-600">
              {data.pitchDocument.missingSections.map((section) => (
                <li key={section}>{section}</li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

function InfoBox({ title, text }: { title: string; text: string }) {
  return (
    <div className="rounded-2xl bg-white p-6 shadow-sm">
      <h2 className="text-lg font-bold text-slate-900">{title}</h2>
      <p className="mt-3 leading-7 text-slate-600">{text}</p>
    </div>
  );
}