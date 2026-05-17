import Link from "next/link";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-slate-950 px-6 py-16 text-white">
      <section className="mx-auto max-w-5xl">
        <div className="rounded-3xl border border-white/10 bg-white/5 p-10 shadow-2xl">
          <p className="text-sm font-semibold uppercase tracking-wide text-cyan-300">
            AI Investment Matching Platform
          </p>

          <h1 className="mt-4 text-4xl font-bold tracking-tight md:text-6xl">
            Girişimci ve yatırımcı eşleştirme platformu
          </h1>

          <p className="mt-6 max-w-3xl text-lg text-slate-300">
            Girişimciler form doldurur ve pitch deck yükler. Backend analiz
            sonucunu üretir. Frontend bu sonucu kartlar ve grafiklerle gösterir.
          </p>

          <div className="mt-10 grid gap-5 md:grid-cols-2">
            <Link
              href="/entrepreneur/onboarding"
              className="rounded-2xl bg-cyan-400 p-6 text-slate-950 transition hover:bg-cyan-300"
            >
              <h2 className="text-2xl font-bold">Girişimci Olarak Devam Et</h2>
              <p className="mt-2 text-sm">
                Formu doldur, pitch deck yükle ve analiz sonucunu gör.
              </p>
            </Link>

            <Link
              href="/investor/dashboard"
              className="rounded-2xl bg-white p-6 text-slate-950 transition hover:bg-slate-100"
            >
              <h2 className="text-2xl font-bold">Yatırımcı Olarak Devam Et</h2>
              <p className="mt-2 text-sm">
                Uygun girişimleri skor ve risk seviyesine göre incele.
              </p>
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}