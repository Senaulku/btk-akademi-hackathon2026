# BTK Akademi Hackathon 2026 — AI Girişimci & Yatırımcı Eşleştirme Platformu

> **Finans temalı**, girişimcilerin pitch ve form verilerini analiz eden; yatırımcılara skor, risk ve eşleşme ile uygun girişimleri sunan **lokal + AI destekli** bir hackathon projesidir.

**Ekip:** Selin Su Keçeli, Sena Ülkü, Zeynep Kurt  
**Etkinlik:** BTK Akademi Hackathon 2026 (Google ortaklı finans teması)

---

## İçindekiler

1. [Proje ne yapar?](#proje-ne-yapar)
2. [Mimari](#mimari)
3. [Proje yapısı](#proje-yapısı)
4. [Gereksinimler](#gereksinimler)
5. [Kurulum ve çalıştırma](#kurulum-ve-çalıştırma)
6. [Ortam değişkenleri](#ortam-değişkenleri)
7. [Kullanım (demo akışı)](#kullanım-demo-akışı)
8. [API endpoint’leri](#api-endpointleri)
9. [Veri setleri](#veri-setleri)
10. [GitHub’a yükleme ve linki aktif etme](#githuba-yükleme-ve-linki-aktif-etme)
11. [Sık karşılaşılan sorunlar](#sık-karşılaşılan-sorunlar)

---

## Proje ne yapar?

Platform iki ana kullanıcı tipine hizmet eder: **girişimci** ve **yatırımcı**.

### Girişimci tarafı

1. Web formunu doldurur (girişim adı, sektör, aşama, problem, çözüm, yatırım ihtiyacı).
2. Pitch deck yükler (`.docx` veya `.txt`).
3. Backend şu analizleri **lokal** çalıştırır:
   - **Duygu analizi** — Türkçe BERT (`savasy/bert-base-turkish-sentiment-cased`) ile motivasyon metni
   - **Tutarlılık skoru** — pitch metninin uzunluğu / yapısı
   - **Yatırım kararı** — `final_girişim_dataset` ile eğitilmiş RandomForest modeli
   - **Startup skorları** — finans, traction, pazar, takım, kurucu direnci (ağırlıklı formüller)
   - **Kural tabanlı tavsiyeler** — finans, mentor, pitch iyileştirme
   - **Gemini brifing (opsiyonel)** — LangChain ile 1 sayfalık yatırımcı özeti (API key varsa)
4. Sonuç ekranında grafikler, risk bandı, karar ve önerilen yatırımcılar gösterilir.

### Yatırımcı tarafı

1. Dashboard’da tüm girişimler listelenir.
2. Her girişim için **eşleşme skoru**, startup skoru, yatırıma hazırlık ve finansal risk gösterilir.
3. Eşleşme; sektör tercihi, aşama, minimum skorlar ve risk profiline göre `yatırımcı_dataset_tr.json` kurallarıyla hesaplanır.
4. Risk filtresi (Düşük / Orta / Yüksek / Kritik) ile liste süzülebilir.

### Öne çıkan özellikler

| Özellik | Açıklama |
|--------|----------|
| Tamamen lokal skorlama | Finansal metrikler veri setinden; jüriye açıklanabilir formüller |
| 90 gerçek senaryo girişimi | BEST / MID / WORST dağılımı |
| 14 sektör yatırımcısı | Her biri farklı `preferredSectors` ile |
| Hibrit AI | Hassas skorlar lokal; metin özeti isteğe bağlı Gemini |
| Frontend ↔ Backend | Mock veri kaldırıldı; canlı API entegrasyonu |

---

## Mimari

```
┌─────────────────────────────────────────────────────────────┐
│  Frontend (Next.js 16 + React 19 + Tailwind)  :3000        │
│  /  /entrepreneur/onboarding  /entrepreneur/result           │
│  /investor/dashboard                                         │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP (REST)
┌──────────────────────────▼──────────────────────────────────┐
│  Backend (FastAPI + Uvicorn)  :8000                          │
│  main.py                                                     │
│    ├── skor_motoru.py      → metrik & leaderboard             │
│    ├── tavsiye_motoru.py    → kural tabanlı metinler           │
│    ├── eslesme_motoru.py   → yatırımcı eşleşmesi             │
│    ├── model_egitimi.py    → RandomForest eğitimi             │
│    └── gemini_rapor.py     → LangChain + Gemini brifing       │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
 final_girişim_      yatırımcı_         yatirim_modeli.pkl
 dataset_tr.json     dataset_tr.json    + BERT (cache)
```

---

## Proje yapısı

```
HackathonLokal/
├── main.py                      # FastAPI uygulaması
├── skor_motoru.py               # Skor hesaplama
├── tavsiye_motoru.py            # Metinsel tavsiyeler
├── eslesme_motoru.py            # Yatırımcı–girişim eşleşmesi
├── model_egitimi.py              # ML model eğitimi
├── gemini_rapor.py              # LangChain + Gemini
├── requirements.txt
├── .env.example                 # Gemini API key şablonu
├── yatirim_modeli.pkl           # Eğitilmiş model (eğitim sonrası oluşur)
├── final_girişim_dataset_tr.json
├── yatırımcı_dataset_tr.json
├── README.md
└── frontend/
    ├── src/app/                 # Sayfalar
    ├── src/lib/api.ts           # Backend istemcisi
    ├── .env.local               # NEXT_PUBLIC_API_URL
    └── package.json
```

---

## Gereksinimler

| Yazılım | Minimum sürüm | Not |
|---------|---------------|-----|
| **Python** | 3.10+ | Windows’ta `py` komutu |
| **Node.js** | 18+ | Frontend için |
| **npm** | 9+ | `npm install` |
| **Git** | — | GitHub için |

İlk backend çalıştırmasında Türkçe BERT modeli internetten indirilir (~500 MB cache). İnternet bağlantısı gerekir.

---

## Kurulum ve çalıştırma

### Adım 1 — Depoyu al

```bash
git clone https://github.com/KULLANICI_ADINIZ/btk-akademi-hackathon2026.git
cd btk-akademi-hackathon2026
```

> `KULLANICI_ADINIZ` ve repo adını kendi GitHub linkinizle değiştirin.

### Adım 2 — Backend kurulumu

**Windows (PowerShell):**

```powershell
cd d:\HackathonLokal
py -m pip install -r requirements.txt
py model_egitimi.py
```

`model_egitimi.py` çalışınca kök dizinde `yatirim_modeli.pkl` oluşur. Bu dosya olmadan analiz endpoint’i 503 döner.

### Adım 3 — (Opsiyonel) Gemini API

```powershell
copy .env.example .env
```

`.env` dosyasını açıp ekleyin:

```env
GOOGLE_API_KEY=buraya_google_ai_studio_key
```

Key: [Google AI Studio](https://aistudio.google.com/apikey)

Ek paketler (requirements’ta da var, gerekirse):

```powershell
py -m pip install langchain-google-genai langchain-core python-dotenv
```

### Adım 4 — Backend’i başlat

```powershell
py main.py
```

Konsolda şunları görmelisiniz:

- `90 girişim yüklendi`
- `14 yatırımcı yüklendi`
- `ML modeli yüklendi`

API adresi: **http://localhost:8000**  
Swagger dokümantasyon: **http://localhost:8000/docs**

### Adım 5 — Frontend kurulumu

**Yeni bir terminal** açın:

```powershell
cd d:\HackathonLokal\frontend
npm install
```

`frontend/.env.local` dosyası (yoksa oluşturun):

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Adım 6 — Frontend’i başlat

```powershell
npm run dev
```

Tarayıcı: **http://localhost:3000**

---

## Ortam değişkenleri

### Backend (kök `.env`)

| Değişken | Zorunlu | Açıklama |
|----------|---------|----------|
| `GOOGLE_API_KEY` | Hayır | Gemini brifing için |
| `GEMINI_API_KEY` | Hayır | `GOOGLE_API_KEY` alternatifi |
| `GEMINI_MODEL` | Hayır | Varsayılan: `gemini-2.0-flash` |

### Frontend (`frontend/.env.local`)

| Değişken | Zorunlu | Açıklama |
|----------|---------|----------|
| `NEXT_PUBLIC_API_URL` | Evet | Backend URL, örn. `http://localhost:8000` |

> `.env` ve `.env.local` dosyalarını **asla** GitHub’a commit etmeyin (API key güvenliği).

---

## Kullanım (demo akışı)

### Nereden izlersin?

| Ne | URL |
|----|-----|
| **Ana uygulama** | http://localhost:3000 |
| Girişimci formu | http://localhost:3000/entrepreneur/onboarding |
| Analiz sonucu | http://localhost:3000/entrepreneur/result |
| Yatırımcı paneli | http://localhost:3000/investor/dashboard |
| API test | http://localhost:8000/docs |
| Sağlık kontrolü | http://localhost:8000/api/health |

### Önerilen demo (2 dakika)

1. Backend + frontend’in ikisinin de çalıştığından emin ol.
2. http://localhost:3000 → **Girişimci Olarak Devam Et**
3. Girişim adı: `Aegis` (veri setinde kayıtlı)
4. Sektör: `Finans Teknolojileri (FinTech)`
5. Pitch: `.txt` veya `.docx` dosyası yükle
6. **Analizi Başlat** → skorlar, grafikler, Gemini brifing (key varsa)
7. Ana sayfadan **Yatırımcı Olarak Devam Et** → eşleşme listesi

---

## API endpoint’leri

| Metot | Yol | Açıklama |
|-------|-----|----------|
| `GET` | `/api/health` | Sistem durumu, model & Gemini bilgisi |
| `GET` | `/api/leaderboard` | Girişimler skora göre sıralı |
| `GET` | `/api/investors` | Yatırımcı listesi |
| `GET` | `/api/investor/matches` | Eşleşme skorlu girişimler |
| `POST` | `/api/girisim-analiz-lokal` | Form + dosya → tam analiz |

**Analiz isteği (multipart form):**

- `motivasyon_metni` (string, zorunlu)
- `butce_durumu_var_mi` (0 veya 1)
- `dosya` (`.docx` veya `.txt`)
- `startup_name` (opsiyonel)
- `sector` (opsiyonel)

---

## Veri setleri

| Dosya | Kayıt | İçerik |
|-------|-------|--------|
| `final_girişim_dataset_tr.json` | 90 girişim | Finans, takım, traction, auditor/psychologist feedback, investment simulator |
| `yatırımcı_dataset_tr.json` | 14 yatırımcı | Sektör tercihi, ticket size, risk, matching rules |

ML modeli bu girişim verisinden şu özelliklerle eğitilir:

- Kurucu dayanıklılık skoru (duygu proxy)
- Veri tutarlılık skoru (tutarlılık proxy)
- Bütçe / gelir durumu

Etiket: `investmentSimulator.simulatedDecision` içinde **“Cazip”** geçiyorsa pozitif sınıf.

---

## GitHub’a yükleme ve linki aktif etme

### 1. GitHub’da yeni repo oluştur

1. https://github.com/new adresine git
2. Repository name: örn. `btk-akademi-hackathon2026`
3. **Public** seç (hackathon jürisi görebilsin)
4. README, .gitignore ekleme — projede zaten var
5. **Create repository**

### 2. Projeyi ilk kez push et

Proje klasöründe (PowerShell):

```powershell
cd d:\HackathonLokal

git init
git add .
git commit -m "feat: AI girişimci-yatırımcı eşleştirme platformu (BTK Hackathon 2026)"

git branch -M main
git remote add origin https://github.com/KULLANICI_ADINIZ/btk-akademi-hackathon2026.git
git push -u origin main
```

> `KULLANICI_ADINIZ` ve repo adını kendi hesabınıza göre değiştirin.

GitHub kimlik doğrulama: Personal Access Token veya GitHub CLI (`gh auth login`) kullanın.

### 3. README’de linki gösterme

Repo oluşunca aktif linkiniz şu formatta olur:

```text
https://github.com/KULLANICI_ADINIZ/btk-akademi-hackathon2026
```

Bu linki:

- Hackathon başvuru formuna
- Sunumun son slaytına
- README’nin en üstüne (aşağıdaki gibi) ekleyin

```markdown
🔗 **Canlı repo:** https://github.com/KULLANICI_ADINIZ/btk-akademi-hackathon2026
```

### 4. GitHub Pages / canlı demo (isteğe bağlı)

Bu proje **backend gerektirir**; sadece GitHub Pages ile tam çalışmaz. Canlı demo için:

| Bileşen | Önerilen servis |
|---------|-----------------|
| Frontend | [Vercel](https://vercel.com) — `frontend` klasörünü deploy et |
| Backend | [Railway](https://railway.app), [Render](https://render.com) veya Google Cloud Run |

Vercel’de frontend environment:

```env
NEXT_PUBLIC_API_URL=https://SIZIN-BACKEND-URLINIZ
```

Hackathon için çoğu zaman **GitHub repo linki + yerel demo (localhost:3000)** yeterlidir.

### 5. Repoyu “aktif” göstermek için

- README’yi doldur (bu dosya)
- Son commit tarihini güncel tut
- **About** (sağ panel) → Website: demo video veya Vercel linki
- Topics ekle: `hackathon`, `fintech`, `fastapi`, `nextjs`, `gemini`, `btk-akademi`

```text
git add README.md
git commit -m "docs: detaylı README ve kurulum"
git push
```

---

## Sık karşılaşılan sorunlar

| Sorun | Çözüm |
|-------|--------|
| `python` tanınmıyor | Windows’ta `py` kullanın: `py main.py` |
| `ML modeli yüklü değil` | `py model_egitimi.py` çalıştırın |
| Frontend “API’ye bağlanılamadı” | Backend’in 8000 portunda çalıştığını kontrol edin |
| Gemini brifing yok | `.env` içinde `GOOGLE_API_KEY`; backend’i yeniden başlatın |
| BERT ilk seferde yavaş | Model indiriliyor; sabırlı olun veya cache’i koruyun |
| `&&` PowerShell hatası | Komutları `;` ile ayırın veya ayrı satırda çalıştırın |

---

## Lisans ve notlar

- Hackathon sunumu için geliştirilmiştir.
- Veri setleri sentetik / hackathon amaçlıdır; gerçek yatırım tavsiyesi değildir.
- API anahtarlarını paylaşmayın; `.env` dosyalarını commit etmeyin.

---

**Sorular için:** Repoda Issue açabilir veya ekip ile iletişime geçebilirsiniz.
