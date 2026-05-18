"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { analyzeStartup } from "@/lib/api";
import { LoadingAnalysis } from "@/components/ui/LoadingAnalysis";

const SECTORS = [
  "Finans Teknolojileri (FinTech)",
  "Sağlık Teknolojileri",
  "Eğitim Teknolojileri",
  "E-ticaret ve Pazaryeri",
  "SaaS (Hizmet olarak Yazılım)",
  "Yapay Zeka",
  "Web3 & Blockchain",
  "Temiz Enerji ve İklim",
  "Tarım Teknolojileri",
  "Derin Teknoloji (DeepTech)",
  "Oyun",
  "Gayrimenkul Teknolojileri",
  "Ulaşım ve Lojistik",
  "Siber Güvenlik",
];

export default function EntrepreneurOnboardingPage() {
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [pitchFile, setPitchFile] = useState<File | null>(null);

  const [startupName, setStartupName] = useState("");
  const [sector, setSector] = useState(SECTORS[0]);
  const [stage, setStage] = useState("Tohum (Seed)");
  const [problem, setProblem] = useState("");
  const [solution, setSolution] = useState("");
  const [fundingNeed, setFundingNeed] = useState("");
  const [hasBudget, setHasBudget] = useState(true);

  async function handleSubmit() {
    if (!pitchFile) {
      setError("Lütfen pitch deck dosyası yükleyin (.docx veya .txt).");
      return;
    }

    setError(null);
    setIsLoading(true);

    try {
      const motivasyon = [
        `Girişim: ${startupName}`,
        `Sektör: ${sector}`,
        `Aşama: ${stage}`,
        `Problem: ${problem}`,
        `Çözüm: ${solution}`,
        `Yatırım ihtiyacı: ${fundingNeed} TL`,
      ].join("\n");

      const formData = new FormData();
      formData.append("motivasyon_metni", motivasyon);
      formData.append("butce_durumu_var_mi", hasBudget ? "1" : "0");
      formData.append("dosya", pitchFile);
      if (startupName.trim()) {
        formData.append("startup_name", startupName.trim());
      }
      formData.append("sector", sector);

      const result = await analyzeStartup(formData);

      localStorage.setItem("startupAnalysisResult", JSON.stringify(result));
      router.push("/entrepreneur/result");
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Backend'e bağlanılamadı. API'nin çalıştığından emin olun (port 8000)."
      );
      setIsLoading(false);
    }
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
        <h1 className="text-3xl font-bold text-slate-900">Girişimci Başvuru Formu</h1>

        <p className="mt-2 text-slate-600">
          Form verileri lokal backend&apos;e gönderilir; duygu analizi, skorlama ve
          tavsiyeler üretilir.
        </p>

        {error && (
          <p className="mt-4 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
            {error}
          </p>
        )}

        <div className="mt-8 rounded-3xl bg-white p-6 shadow-sm">
          <div className="grid gap-5">
            <Field label="Girişiminizin adı nedir?">
              <input
                value={startupName}
                onChange={(e) => setStartupName(e.target.value)}
                className={inputClass}
                placeholder="Aegis"
              />
            </Field>

            <Field label="Girişiminiz hangi sektörde?">
              <select
                value={sector}
                onChange={(e) => setSector(e.target.value)}
                className={inputClass}
              >
                {SECTORS.map((s) => (
                  <option key={s} value={s}>
                    {s}
                  </option>
                ))}
              </select>
            </Field>

            <Field label="Girişiminiz hangi aşamada?">
              <select
                value={stage}
                onChange={(e) => setStage(e.target.value)}
                className={inputClass}
              >
                <option>Fikir Aşaması</option>
                <option>Tohum Öncesi (Pre-Seed)</option>
                <option>Tohum (Seed)</option>
                <option>Seri A</option>
              </select>
            </Field>

            <Field label="Hangi problemi çözüyorsunuz?">
              <textarea
                value={problem}
                onChange={(e) => setProblem(e.target.value)}
                className={`${inputClass} min-h-28`}
                placeholder="Problem açıklaması..."
              />
            </Field>

            <Field label="Çözümünüz bu problemi nasıl çözüyor?">
              <textarea
                value={solution}
                onChange={(e) => setSolution(e.target.value)}
                className={`${inputClass} min-h-28`}
                placeholder="Çözüm açıklaması..."
              />
            </Field>

            <Field label="Ne kadar yatırım arıyorsunuz? (TL)">
              <input
                type="number"
                value={fundingNeed}
                onChange={(e) => setFundingNeed(e.target.value)}
                className={inputClass}
                placeholder="500000"
              />
            </Field>

            <label className="flex items-center gap-3 text-sm text-slate-700">
              <input
                type="checkbox"
                checked={hasBudget}
                onChange={(e) => setHasBudget(e.target.checked)}
                className="h-4 w-4 rounded border-slate-300"
              />
              Detaylı bütçe planım mevcut
            </label>

            <Field label="Pitch deck yükleyiniz (.docx veya .txt)">
              <input
                type="file"
                accept=".docx,.txt"
                className={inputClass}
                onChange={(event) => {
                  setPitchFile(event.target.files?.[0] || null);
                }}
              />
            </Field>

            <button
              type="button"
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

const inputClass =
  "rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-cyan-500";

function Field({
  label,
  children,
}: {
  label: string;
  children: React.ReactNode;
}) {
  return (
    <label className="flex flex-col gap-2">
      <span className="text-sm font-medium text-slate-700">{label}</span>
      {children}
    </label>
  );
}
