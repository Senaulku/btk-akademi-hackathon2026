import json
import random
import requests
from tqdm import tqdm

# ==========================================
# 1. KISITLAMALAR VE HAVUZLAR
# ==========================================
YatirimciTipleri = ["Melek Yatırımcı", "VC (Girişim Sermayesi)", "Kurumsal VC", "Yatırım Ağı Temsilcisi"]

SecilebilirSektorler = [
    "Finans Teknolojileri (FinTech)", "Sağlık Teknolojileri", "Eğitim Teknolojileri", 
    "E-ticaret ve Pazaryeri", "SaaS (Hizmet olarak Yazılım)", "Yapay Zeka", 
    "Web3 & Blockchain", "Temiz Enerji ve İklim", "Tarım Teknolojileri", 
    "Derin Teknoloji (DeepTech)", "Oyun", "Gayrimenkul Teknolojileri", 
    "Ulaşım ve Lojistik", "Siber Güvenlik"
]

Isimler = ["Ayşe", "Ahmet", "Mehmet", "Can", "Zeynep", "Merve", "Murat", "Burak", "Selin", "Deniz", "Volkan", "Hakan", "Elif", "Emre", "Gizem", "Öykü", "Tolga", "Ece", "Furkan", "Seda"]
Soyisimler = ["Demir", "Yılmaz", "Kaya", "Öztürk", "Arslan", "Çetin", "Aydın", "Şahin", "Koç", "Çelik", "Aksoy", "Erdem", "Özdemir", "Polat", "Yıldırım", "Kılıç", "Doğan", "Güneş"]

# ==========================================
# 2. OLLAMA BAĞLANTI FONKSİYONU
# ==========================================
def lokal_ai_uret(prompt_metni):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "gemma2:9b",
        "prompt": prompt_metni,
        "stream": False
    }
    try:
        response = requests.post(url, json=payload, timeout=25)
        return response.json()['response'].strip()
    except Exception:
        return "Gelecek vadeden teknoloji girişimlerine sermaye ve stratejik mentörlük desteği sağlayan dengeli melek yatırımcı."

# ==========================================
# 3. NOKTA ATIŞI 14 SEKTÖR / 14 YATIRIMCI DÖNGÜSÜ
# ==========================================
TOPLAM_YATIRIMCI = len(SecilebilirSektorler) # Tam olarak 14 adet dönecek
tum_yatirimcilar = []

print(f"🚀 RTX 5070 Devrede! Her Sektörden Tam 1 Tane Olacak Şekilde 14 Adet Garantici Yatırımcı Üretiliyor...")

for i in tqdm(range(TOPLAM_YATIRIMCI)):
    id_numarasi = i + 1
    
    fullname = f"{random.choice(Isimler)} {random.choice(Soyisimler)}"
    investor_type = random.choice(YatirimciTipleri)
    exp_years = random.randint(6, 12)
    
    # Her iterasyonda listedeki 14 sektör sırayla çekilir (Her sektörden tam 1 adet çıkar)
    ana_sektor = SecilebilirSektorler[i]
    
    # Dışlanan sektörü güvenli ve basit bir şekilde seçiyoruz
    kalan_sektorler = [s for s in SecilebilirSektorler if s != ana_sektor]
    ex_sector = random.choice(kalan_sektorler)

    # %100 Ayşe Demir Çizgisinde Sabitlenen Garantici / Dengeli Parametreler
    risk_appetite = "Orta"
    style = "Balanced"
    speed = "2-4 hafta"
    
    avg_ticket = random.randint(100000, 200000)
    min_inv = 50000
    max_inv = 250000
    
    min_pitch_score = random.randint(70, 75)
    min_readiness = random.randint(75, 80)
    max_risk_allowed = "Orta"
    
    req_mvp = True       # Garantici Şartı 1: Çalışan ürün (MVP) kesinlikle olacak
    req_revenue = False  # Dengeli Şartı 2: Fatura kesmesi şart değil
    
    intent_score = random.randint(80, 88)
    strat_fit = random.randint(75, 85)

    # --- LOKAL YAPAY ZEKAYA ÖZGÜN BİYO VE MOTİVASYON ÜRETTİRME ---
    bio_prompt = f"""Sen bir melek yatırım ağı liderisin. İsmi {fullname} olan, tecrübeli, dengeli/garantici bir yatırım tarzına sahip ve risk iştahı 'Orta' olan bir {investor_type} için profil dökümanı yazıyorsun. Bu yatırımcının ana odak dikey sektörü {ana_sektor}'dur.
    Bana aralarında gümrük işareti ya da tire olmadan SADECE şu 2 satırı dön:
    Satır 1: Bu yatırımcının finansal tecrübesini ve {ana_sektor} odağını anlatan 1 cümlelik Türkçe biyografi (bio).
    Satır 2: Bu yatırımcının ölçeklenebilir işlere erken aşamada destek olma vizyonunu anlatan 1 cümlelik Türkçe yatırım motivasyonu."""
    
    llm_ciktisi = lokal_ai_uret(bio_prompt).split("\n")
    investor_bio = llm_ciktisi[0].replace("Satır 1:", "").strip() if len(llm_ciktisi) > 0 else f"{ana_sektor} dikeyindeki erken aşama teknoloji girişimlerine dengeli stratejilerle destek olan yatırımcı."
    investor_mot = llm_ciktisi[1].replace("Satır 2:", "").strip() if len(llm_ciktisi) > 1 else "Sürdürülebilir büyüme potansiyeline sahip inovatif iş modellerini finansal disiplinle ekosisteme kazandırmak."

    # Gönderdiğin JSON Şablonuyla %100 Kelimesi Kelimesine Uyumlu Obje
    investor_obj = {
        "investorId": f"INV-{id_numarasi:03d}",
        "basicInfo": {
            "fullName": fullname,
            "investorType": investor_type
        },
        "investorProfile": {
            "bio": investor_bio,
            "professionalBackground": [ana_sektor, "Finansal Denetim", "B2B Satış Yönetimi"],
            "experienceYears": exp_years,
            "investmentMotivation": investor_mot,
            "mentorshipAvailable": True
        },
        "investmentPreferences": {
            "preferredSectors": [ana_sektor],
            "excludedSectors": [ex_sector],
            "preferredStages": ["Tohum Öncesi", "Tohum"],
            "preferredBusinessModels": ["B2B SaaS", "Abonelik", "Pazaryeri"],
            "preferredCustomerSegments": ["B2B", "B2B2C"]
        },
        "financialCapacity": {
            "minInvestment": min_inv,
            "maxInvestment": max_inv,
            "currency": "TRY",
            "preferredEquityRange": "5-15%",
            "followOnInvestmentPotential": True,
            "averageTicketSize": avg_ticket
        },
        "riskStrategyProfile": {
            "riskAppetite": risk_appetite,
            "investmentStyle": style,
            "decisionSpeed": speed,
            "preferredReturnHorizon": "3-5 yıl",
            "requiresTraction": True,
            "requiresRevenue": req_revenue
        },
        "portfolioExperience": {
            "hasPreviousInvestments": True,
            "previousInvestmentCount": random.randint(4, 8),
            "portfolioSectors": [ana_sektor],
            "hasExitExperience": random.choice([True, False]),
            "averageHoldingPeriod": "3-5 yıl"
        },
        "matchingRules": {
            "minimumPitchQualityScore": min_pitch_score,
            "minimumInvestmentReadinessScore": min_readiness,
            "maximumRiskLevel": max_risk_allowed,
            "requiresBudgetPlan": True,
            "requiresMVP": req_mvp,
            "requiresRevenue": req_revenue
        },
        "aiInvestorAnalysis": {
            "investorIntentScore": intent_score,
            "strategicFitScore": strat_fit,
            "riskCompatibilityScore": random.randint(75, 85),
            "reliabilityScore": random.randint(85, 95),
            "profileCompletenessScore": random.randint(90, 100),
            "activityScore": random.randint(70, 85),
            "responseRateScore": random.randint(80, 92)
        },
        "metadata": {
            "createdAt": "2026-05-17",
            "lastUpdatedAt": "2026-05-17",
            "dataSource": "user_input",
            "isActive": True
        }
    }
    investor_obj["investmentPreferences"]["preferredSectors"] = [ana_sektor]
    tum_yatirimcilar.append(investor_obj)

# ==========================================
# 4. JSON DOSYASINA KAYDETME
# ==========================================
with open("yatırımcı_dataset_tr.json", "w", encoding="utf-8") as f:
    json.dump({"investors": tum_yatirimcilar}, f, ensure_ascii=False, indent=4)

print(f"✅ MUHTEŞEM! 14 farklı sektör için tam 14 adet dengeli yatırımcı 'yatırımcı_dataset_tr.json' dosyasına kaydedildi!")