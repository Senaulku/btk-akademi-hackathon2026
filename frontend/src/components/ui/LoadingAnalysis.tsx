export function LoadingAnalysis() {
  return (
    <div className="flex min-h-[400px] flex-col items-center justify-center rounded-3xl bg-white p-10 shadow-sm">
      <div className="h-14 w-14 animate-spin rounded-full border-4 border-slate-200 border-t-cyan-500" />

      <h2 className="mt-6 text-2xl font-bold text-slate-900">
        AI analizi hazırlanıyor...
      </h2>

      <div className="mt-4 space-y-2 text-center text-sm text-slate-500">
        <p>Form cevapları analiz ediliyor...</p>
        <p>Pitch deck bölümleri kontrol ediliyor...</p>
        <p>Skorlar ve yatırımcıya uygunluk sonucu hazırlanıyor...</p>
      </div>
    </div>
  );
}