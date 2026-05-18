from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import docx
import io
import pickle
import json
import numpy as np
from transformers import pipeline

from skor_motoru import (
    STARTUP_DATASET,
    raw_startup_to_metrics,
    hesapla_leaderboard_skorlari,
)
from tavsiye_motoru import dinamik_tavsiye_uret
from eslesme_motoru import hesapla_eslesme_skoru
from gemini_rapor import gemini_kullanilabilir, yatirimci_brifingi_uret

INVESTOR_DATASET = "yatırımcı_dataset_tr.json"
MODEL_PATH = "yatirim_modeli.pkl"

print("Veritabanı ve modeller yükleniyor...")

try:
    with open(STARTUP_DATASET, "r", encoding="utf-8") as f:
        db_data = json.load(f)
        startup_listesi = db_data.get("startups", [])
        print(f"{len(startup_listesi)} girişim yüklendi ({STARTUP_DATASET}).")
except Exception as e:
    print(f"Girişim veri seti yüklenemedi: {e}")
    startup_listesi = []

try:
    with open(INVESTOR_DATASET, "r", encoding="utf-8") as f:
        yatirimci_listesi = json.load(f).get("investors", [])
        print(f"{len(yatirimci_listesi)} yatırımcı yüklendi ({INVESTOR_DATASET}).")
except Exception as e:
    print(f"Yatırımcı veri seti yüklenemedi: {e}")
    yatirimci_listesi = []

duygu_analizoru = pipeline("sentiment-analysis", model="savasy/bert-base-turkish-sentiment-cased")

bas_yatirimci_modeli = None
try:
    with open(MODEL_PATH, "rb") as dosya:
        bas_yatirimci_modeli = pickle.load(dosya)
        print(f"ML modeli yüklendi ({MODEL_PATH}).")
except FileNotFoundError:
    print(f"{MODEL_PATH} bulunamadı. Önce: python model_egitimi.py")

app = FastAPI(title="Lokal AI Yatırım Eşleştirme Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def docx_metnini_cikar(dosya_byte_verisi):
    try:
        doc = docx.Document(io.BytesIO(dosya_byte_verisi))
        return " ".join([p.text.strip() for p in doc.paragraphs if p.text.strip()])
    except Exception:
        raise HTTPException(status_code=400, detail="DOCX dosyası okunamadı.")


def dosyadan_metin_cikar(dosya_byte_verisi, filename: str, fallback: str = ""):
    name = (filename or "").lower()
    if name.endswith(".docx"):
        return docx_metnini_cikar(dosya_byte_verisi)
    if name.endswith(".txt"):
        return dosya_byte_verisi.decode("utf-8", errors="ignore")
    return fallback or "Pitch deck metni henüz çıkarılamadı."


def startup_bul(arama_metni: str, startup_name: str | None):
    if startup_name:
        for s in startup_listesi:
            if s.get("basicInfo", {}).get("startupName", "").lower() == startup_name.lower():
                return s
    arama = arama_metni.lower()
    for s in startup_listesi:
        s_name = s.get("basicInfo", {}).get("startupName", "").lower()
        if s_name and s_name in arama:
            return s
    return startup_listesi[0] if startup_listesi else None


def en_iyi_yatirimciler(startup, metrikler, leaderboard, limit: int = 3):
    adaylar = []
    for inv in yatirimci_listesi:
        skor = hesapla_eslesme_skoru(startup, inv, leaderboard, metrikler)
        if skor <= 0:
            continue
        adaylar.append(
            {
                "investorId": inv.get("investorId"),
                "fullName": inv.get("basicInfo", {}).get("fullName"),
                "sector": (inv.get("investmentPreferences", {}).get("preferredSectors") or ["—"])[0],
                "matchScore": skor,
            }
        )
    adaylar.sort(key=lambda x: x["matchScore"], reverse=True)
    return adaylar[:limit]


def frontend_analiz_yaniti(
    startup, metrikler, leaderboard, tavsiyeler, dosya_adi: str, gemini_rapor: dict | None = None
):
    pitch = startup.get("pitchDocument", {}) or {}
    pf = startup.get("psychologistFeedback", {}) or {}
    sim = startup.get("investmentSimulator", {}) or {}

    return {
        "startupId": startup.get("startupId", ""),
        "basicInfo": {
            "startupName": startup.get("basicInfo", {}).get("startupName", ""),
            "sector": startup.get("basicInfo", {}).get("sector", ""),
            "stage": startup.get("basicInfo", {}).get("stage", ""),
        },
        "scores": {
            "mockStartupScore": leaderboard["mockStartupScore"],
            "investmentReadinessScore": leaderboard["investmentReadinessScore"],
            "financialSustainabilityScore": leaderboard["financialSustainabilityScore"],
            "financialConsistencyScore": round(metrikler["financialConsistencyScore"], 1),
            "tractionScore": leaderboard["tractionScore"],
            "marketScore": leaderboard["marketScore"],
            "teamSynergyScore": metrikler["teamSynergyScore"],
            "founderResilienceScore": metrikler["founderResilienceScore"],
            "pitchQualityScore": metrikler["pitchQualityScore"],
            "dataConsistencyScore": metrikler["dataConsistencyScore"],
            "projectRealismScore": metrikler["projectRealismScore"],
        },
        "risk": {"financialRiskLevel": metrikler["financialRiskLevel"]},
        "decision": {
            "simulatedDecision": leaderboard["simulatedDecision"],
            "decisionExplanation": tavsiyeler.get("decisionRationale", ""),
        },
        "aiFeedback": {
            "financialAdvice": tavsiyeler.get("financialAdvice", ""),
            "mentorAdvice": tavsiyeler.get("mentorAdvice", ""),
            "pitchImprovementPlan": sim.get("pitchImprovementPlan")
            or tavsiyeler.get("pitchImprovementPlan", ""),
            "emotionalTone": pf.get("emotionalTone", "Dengeli"),
        },
        "pitchDocument": {
            "fileName": dosya_adi or pitch.get("fileName", "pitch_deck"),
            "documentSectionsDetected": pitch.get("documentSectionsDetected", []),
            "missingSections": pitch.get("missingSections", []),
        },
        "geminiBriefing": gemini_rapor,
    }


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "startups": len(startup_listesi),
        "investors": len(yatirimci_listesi),
        "model_loaded": bas_yatirimci_modeli is not None,
        "gemini_available": gemini_kullanilabilir(),
    }


@app.get("/api/leaderboard")
async def get_leaderboard():
    leaderboard = []
    for s in startup_listesi:
        m = raw_startup_to_metrics(s)
        skorlar = hesapla_leaderboard_skorlari(m)
        leaderboard.append(
            {
                "startupId": s.get("startupId"),
                "startupName": s.get("basicInfo", {}).get("startupName"),
                "sector": s.get("basicInfo", {}).get("sector"),
                "stage": s.get("basicInfo", {}).get("stage"),
                "mockStartupScore": skorlar["mockStartupScore"],
                "investmentReadinessScore": skorlar["investmentReadinessScore"],
                "simulatedDecision": skorlar["simulatedDecision"],
                "financialRiskLevel": m.get("financialRiskLevel"),
                "pitchQualityScore": m.get("pitchQualityScore"),
            }
        )
    leaderboard.sort(key=lambda x: x["mockStartupScore"], reverse=True)
    return {"leaderboard": leaderboard}


@app.get("/api/investors")
async def get_investors():
    return {
        "investors": [
            {
                "investorId": i.get("investorId"),
                "fullName": i.get("basicInfo", {}).get("fullName"),
                "investorType": i.get("basicInfo", {}).get("investorType"),
                "preferredSectors": i.get("investmentPreferences", {}).get("preferredSectors", []),
            }
            for i in yatirimci_listesi
        ]
    }


@app.get("/api/investor/matches")
async def get_investor_matches(investor_id: str | None = None):
    investors = yatirimci_listesi
    if investor_id:
        investors = [i for i in yatirimci_listesi if i.get("investorId") == investor_id]
        if not investors:
            raise HTTPException(status_code=404, detail="Yatırımcı bulunamadı.")

    matches = []
    for s in startup_listesi:
        m = raw_startup_to_metrics(s)
        lb = hesapla_leaderboard_skorlari(m)
        best_match = 0.0
        for inv in investors:
            skor = hesapla_eslesme_skoru(s, inv, lb, m)
            best_match = max(best_match, skor)
        matches.append(
            {
                "startupId": s.get("startupId"),
                "startupName": s.get("basicInfo", {}).get("startupName"),
                "sector": s.get("basicInfo", {}).get("sector"),
                "stage": s.get("basicInfo", {}).get("stage"),
                "matchScore": best_match,
                "mockStartupScore": lb["mockStartupScore"],
                "investmentReadinessScore": lb["investmentReadinessScore"],
                "financialRiskLevel": m.get("financialRiskLevel"),
                "pitchQualityScore": m.get("pitchQualityScore"),
            }
        )

    matches.sort(key=lambda x: x["matchScore"], reverse=True)
    return {"matches": matches}


@app.post("/api/girisim-analiz-lokal")
async def analiz_et(
    motivasyon_metni: str = Form(...),
    butce_durumu_var_mi: int = Form(...),
    dosya: UploadFile = File(...),
    startup_name: str = Form(None),
    sector: str = Form(None),
):
    if bas_yatirimci_modeli is None:
        raise HTTPException(
            status_code=503,
            detail="ML modeli yüklü değil. Önce python model_egitimi.py çalıştırın.",
        )

    dosya_icerigi = await dosya.read()
    arama = f"{startup_name or ''} {sector or ''} {dosya.filename} {motivasyon_metni}"
    hedef_startup = startup_bul(arama, startup_name)
    if not hedef_startup:
        raise HTTPException(status_code=404, detail="Girişim veri setinde bulunamadı.")

    fallback = (hedef_startup.get("pitchDocument") or {}).get("extractedText", "")
    is_plani_metni = dosyadan_metin_cikar(dosya_icerigi, dosya.filename or "", fallback)

    duygu_sonucu = duygu_analizoru(motivasyon_metni)[0]
    duygu_skoru = (
        int(duygu_sonucu["score"] * 100)
        if duygu_sonucu["label"] in ["positive", "LABEL_1"]
        else int((1 - duygu_sonucu["score"]) * 100)
    )

    kelime_sayisi = len(is_plani_metni.split())
    tutarlilik_skoru = min(100, max(10, int((kelime_sayisi / 500) * 100)))

    alt_metrikler = raw_startup_to_metrics(hedef_startup)
    alt_metrikler["financialConsistencyScore"] = duygu_skoru
    alt_metrikler["pitchQualityScore"] = tutarlilik_skoru

    girdiler = np.array([[duygu_skoru, tutarlilik_skoru, butce_durumu_var_mi]])
    yatirim_karari = int(bas_yatirimci_modeli.predict(girdiler)[0])

    leaderboard_verisi = hesapla_leaderboard_skorlari(alt_metrikler)
    ai_tavsiyeleri = dinamik_tavsiye_uret(
        leaderboard_sonuclari=leaderboard_verisi,
        alt_skorlar=alt_metrikler,
    )

    eslesen = en_iyi_yatirimciler(hedef_startup, alt_metrikler, leaderboard_verisi)
    gemini_rapor = yatirimci_brifingi_uret(
        startup=hedef_startup,
        metrikler=alt_metrikler,
        leaderboard=leaderboard_verisi,
        tavsiyeler=ai_tavsiyeleri,
        eslesen_yatirimcilar=eslesen,
        motivasyon_ozeti=motivasyon_metni,
    )

    frontend_yanit = frontend_analiz_yaniti(
        hedef_startup,
        alt_metrikler,
        leaderboard_verisi,
        ai_tavsiyeleri,
        dosya.filename,
        gemini_rapor,
    )

    durum = (
        "Lokal analiz + Gemini brifing tamamlandı"
        if gemini_rapor.get("source") == "gemini"
        else "Lokal analiz tamamlandı (Gemini API key yok — kural tabanlı özet)"
    )

    return {
        "analysis": frontend_yanit,
        "islem_durumu": durum,
        "secilen_girişim": hedef_startup.get("basicInfo", {}).get("startupName"),
        "ajan_1_duygu": {"skor": duygu_skoru, "etiket": duygu_sonucu["label"]},
        "ajan_2_tutarlilik": {"skor": tutarlilik_skoru},
        "ajan_3_karar_motoru": {"yatirim_alir_mi": bool(yatirim_karari)},
        "llm_tavsiye_raporu": ai_tavsiyeleri,
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
