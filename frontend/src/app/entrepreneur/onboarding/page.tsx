"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { mockStartupAnalysis } from "@/lib/mockData";
import { LoadingAnalysis } from "@/components/ui/LoadingAnalysis";

export default function EntrepreneurOnboardingPage() {
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(false);
  const [pitchFile, setPitchFile] = useState<File | null>(null);

  function handleSubmit() {
    setIsLoading(true);

    setTimeout(() => {
      localStorage.setItem(
        "startupAnalysisResult",
        JSON.stringify({
          ...mockStartupAnalysis,
          pitchDocument: {
            ...mockStartupAnalysis.pitchDocument,
            fileName: pitchFile?.name || "pitch_deck.pdf",
          },
        })
      );

      router.push("/entrepreneur/result");
    }, 1500);
  }

  if (isLoading) {
    return (
      <main className="min-h-screen bg-slate-50 px-6 py-10">
        <div className="mx-auto max-w-4xl">
          <LoadingAnalysis />
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10">
      <div className="mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold text-slate-900">
          Girişimci Başvuru Formu
        </h1>

        <p className="mt-2 text-slate-600">
          Bu ekran frontend mock sürümüdür. Backend hazır olunca bu form API’ye
          bağlanacaktır.
        </p>

        <div className="mt-8 rounded-3xl bg-white p-6 shadow-sm">
          <div className="grid gap-5">
            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Girişiminizin adı nedir?
              </span>
              <input
                className="rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500"
                placeholder="AI Health Assistant"
              />
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Girişiminiz hangi sektörde?
              </span>
              <select className="rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500">
                <option>HealthTech</option>
                <option>FinTech</option>
                <option>SaaS</option>
                <option>Cybersecurity</option>
                <option>Artificial Intelligence</option>
                <option>CleanTech</option>
              </select>
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Girişiminiz hangi aşamada?
              </span>
              <select className="rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500">
                <option>Fikir Aşaması</option>
                <option>Tohum Öncesi</option>
                <option>Tohum</option>
                <option>Seri A</option>
              </select>
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Hangi problemi çözüyorsunuz?
              </span>
              <textarea
                className="min-h-28 rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500"
                placeholder="Problem açıklaması..."
              />
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Çözümünüz bu problemi nasıl çözüyor?
              </span>
              <textarea
                className="min-h-28 rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500"
                placeholder="Çözüm açıklaması..."
              />
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Ne kadar yatırım arıyorsunuz? TL
              </span>
              <input
                type="number"
                className="rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500"
                placeholder="500000"
              />
            </label>

            <label className="flex flex-col gap-2">
              <span className="text-sm font-medium text-slate-700">
                Pitch deck yükleyiniz
              </span>
              <input
                type="file"
                accept=".pdf,.docx,.pptx"
                className="rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500"
                onChange={(event) => {
                  setPitchFile(event.target.files?.[0] || null);
                }}
              />
            </label>

            <button
              onClick={handleSubmit}
              className="rounded-xl bg-cyan-500 px-5 py-3 font-semibold text-white transition hover:bg-cyan-600"
            >
              Analizi Başlat
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}