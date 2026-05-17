import json
import random
import requests
from tqdm import tqdm

# ==========================================
# 1. KISITLAMALAR VE DEV ÇEŞİTLİLİK HAVUZLARI
# ==========================================
SecilebilirSektorler = [
    "Finans Teknolojileri (FinTech)", "Sağlık Teknolojileri", "Eğitim Teknolojileri", 
    "E-ticaret ve Pazaryeri", "SaaS (Hizmet olarak Yazılım)", "Yapay Zeka", 
    "Web3 & Blockchain", "Temiz Enerji ve İklim", "Tarım Teknolojileri", 
    "Derin Teknoloji (DeepTech)", "Oyun", "Gayrimenkul Teknolojileri", 
    "Ulaşım ve Lojistik", "Siber Güvenlik"
]

SecilebilirAsamalar = ["Fikir Aşaması", "Tohum Öncesi (Pre-Seed)", "Tohum (Seed)", "Seri A"]
SecilebilirMusteriSegmenti = ["B2B", "B2C", "B2B2C", "B2G"]

Isimler = ["Merve", "Caner", "Elif", "Ahmet", "Burak", "Selin", "Murat", "Aslı", "Deniz", "Volkan", "Zeynep", "Emre", "Gizem", "Öykü", "Hakan", "Buse", "Tolga", "Ece", "Gökhan", "İrem"]
Soyisimler = ["Aksoy", "Yılmaz", "Demirci", "Kaya", "Öztürk", "Yıldırım", "Arslan", "Çetin", "Aydın", "Şahin", "Koç", "Özdemir", "Çelik", "Yavuz", "Erdem", "Kılıç", "Doğan", "Polat"]

# --- JÜRİNİN AKLINI ALACAK DEV ÇEŞİTLİLİK SEBEPLERİ HAVUZU ---
BestSebepleri = [
    "Uluslararası regülasyon uyumluluk sertifikasını rakiplerinden 1 yıl önce alarak pazarı tek başına domine etmesi",
    "Müşteri edinim maliyetlerini (CAC) viral büyüme döngüleri sayesinde sıfıra yakın bir seviyeye indirmeyi başarması",
    "Sektörün global devlerinden biriyle münhasırlık içeren devasa bir B2B entegrasyon ve dağıtım anlaşması imzalaması",
    "Geliştirdiği tescilli derin teknoloji mimarisinin, operasyonel bulut ve sunucu maliyetlerinde %70 tasarruf sağlaması",
    "Pazardaki çok kritik ve niş bir yasal zorunluluğu (KVKK/GDPR/Mica) ilk çözen 'Tak-Çalıştır' yazılım altyapısı olması"
]

MidSebepleri = [
    "Ürünün teknik olarak stabil çalışmasına rağmen, satış ve pazarlama operasyonlarının hantal kalması",
    "Mevcut pazar dikeyinde tutarlı bir organik büyüme yakalamış olsa da küresel ölçeklenme bariyerlerine takılması",
    "Sözleşme yenileme oranlarının (Retention) iyi gitmesi ancak yeni müşteri bulma süreçlerinin yüksek maliyetli olması",
    "Ürünün temel özelliklerinin çok güçlü olması fakat ileri düzey kurumsal entegrasyon modüllerinin henüz yazılmamış olması",
    "Sektörel olarak net bir pazar ihtiyacını çözmesi fakat rakiplerin agresif fiyat kırma politikalarıyla karşılaşması"
]

WorstSebepleri = [
    "BDDK, KVKK veya uluslararası yasal regülasyonların değişmesi sonucu mevcut iş modelinin tamamen yasa dışı veya hantal duruma düşmesi",
    "Müşteri edinim maliyetlerinin (CAC) ürünün ömür boyu değerini (LTV) aşması ve şirketin her yeni müşteride daha çok zarar etmesi",
    "Yazılım altyapısında yaşanan kritik bir veri sızıntısı ve siber saldırı sonucu büyük kurumsal müşterilerin ve güvenin tamamen kaybedilmesi",
    "Büyük teknoloji devlerinin (Apple/Google/Microsoft) aynı özelliği ücretsiz bir güncelleme olarak ekosistemlerine dahil etmesi",
    "Fiyatlandırma stratejisinin yanlış kurgulanması yüzünden yüksek operasyonel maliyetlerin (sunucu/altyapı) ciroyla sübvanse edilememesi"
]

Tontonlar = ["Analitik", "Vizyoner", "Kararlı", "Agresif", "Odaklanmış", "Dengeli", "Disiplinli"]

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
        return "Yapay zeka bu alan için varsayılan bir sektörel optimizasyon ve büyüme planı kurguladı."

# ==========================================
# 3. SENARYO POTANSİYELLİ ANA DÖNGÜ (30 BEST + 30 MID + 30 WORST = 90)
# ==========================================
tum_startuplar = []

print(f"🤖 RTX 5070 ve Gemma 2 Devrede! 30 Havalı Lider, 30 Dengeli ve 30 Derin Krizde Girişim Türetiliyor...")

for i in tqdm(range(90)):
    id_numarasi = i + 1
    
    sektor_adi = random.choice(SecilebilirSektorler)
    kurucu_adi = f"{random.choice(Isimler)} {random.choice(Soyisimler)}"
    
    # === [BLOK 1] BEST CASE GİRİŞİMLER (30 ADET) ===
    if i < 30:
        senaryo_modu = "BEST"
        odak_gerekce = random.choice(BestSebepleri)
        durum_tanimi = f"Muazzam bir hyper-growth büyüme yakalamış, pazarın en tepesine oynayan efsane bir başarı öyküsü. Bu başarının temel kök sebebi: {odak_gerekce}."
        
        burn_rate = random.randint(10, 22) * 10000
        runway_months = random.randint(15, 24)
        funding_need = burn_rate * runway_months
        monthly_revenue = random.randint(35, 60) * 10000
        
        resilience = random.randint(88, 98)
        synergy = random.randint(86, 97)
        consistency = random.randint(90, 98)
        realism = random.randint(88, 96)
        
        risk = "Düşük"
        karar = "Çok Cazip (Hemen Görüş)"
        psikolog_tonu = "Vizyoner"
        ürün_durumu = "Canlıda (Hızlı Büyüme ve Ölçeklenme Süratinde)"
        milestone_ek = f"Başarı gerekçemiz olan durum sayesinde yıllık ciro hedefleri ilk 5 ayda aşıldı, küresel pazar payı tescillendi."
        commitment = "Yüksek"
        
    # === [BLOK 2] MID CASE GİRİŞİMLER (30 ADET) ===
    elif i < 60:
        senaryo_modu = "MID"
        odak_gerekce = random.choice(MidSebepleri)
        durum_tanimi = f"Stabil çizgide ilerleyen, ne batma riski olan ne de çok büyük patlama yapabilen, dengeli bir erken aşama girişimi. Şirketin mevcut büyüme bariyerinin kök sebebi: {odak_gerekce}."
        
        burn_rate = random.randint(23, 38) * 10000
        runway_months = random.randint(11, 14)
        funding_need = burn_rate * runway_months
        monthly_revenue = random.randint(8, 22) * 10000
        
        resilience = random.randint(75, 87)
        synergy = random.randint(72, 85)
        consistency = random.randint(78, 89)
        realism = random.randint(74, 85)
        
        risk = "Orta"
        karar = "Revizyon Şart"
        psikolog_tonu = "Dengeli"
        ürün_durumu = "MVP Canlıda (Aktif Test Sürümleri)"
        milestone_ek = f"Mevcut durumumuz gereği pilot kullanıcı entegrasyonları tamamlandı, optimizasyon süreci devam ediyor."
        commitment = "Yüksek"
        
    # === [BLOK 3] WORST CASE GİRİŞİMLER (30 ADET - DERİN KAMPÜS KRİZLERİ) ===
    else:
        senaryo_modu = "WORST"
        odak_gerekce = random.choice(WorstSebepleri)
        durum_tanimi = f"Çok büyük bir operasyonel darboğaz ve finansal kriz yaşayan, batma ve kepenk indirme eşiğine gelmiş yüksek riskli bir kriz projesi. Bu krizin ve çöküşün asıl kök sebebi: {odak_gerekce}."
        
        burn_rate = random.randint(40, 60) * 10000
        runway_months = random.randint(4, 9)
        funding_need = burn_rate * runway_months
        monthly_revenue = random.randint(0, 3) * 10000
        
        resilience = random.randint(48, 65)
        synergy = random.randint(40, 60)
        consistency = random.randint(52, 70)
        realism = random.randint(45, 65)
        
        risk = "Kritik"
        karar = "Yatırıma Uygun Değil (Yüksek Risk)"
        psikolog_tonu = "Agresif"
        ürün_durumu = "Fikir Aşamasında / Sorunlu Prototip"
        milestone_ek = f"Yaşanılan kriz faktörü sebebiyle ürün teslim tarihleri ve pazar doğrulama testleri süresiz olarak askıya alındı."
        commitment = "Düşük"

    startup_score = int((resilience + synergy + consistency + realism) / 4)
    readiness = int(startup_score * 0.94)

    # Finansal Grafik Matematikleri
    burn_rate_best = int(burn_rate * 0.75)
    monthly_revenue_best = int(monthly_revenue * 1.5)
    burn_rate_worst = int(burn_rate * 1.35)
    monthly_revenue_worst = int(monthly_revenue * 0.4)

    # --- 1. PROMPT: KÖK GEÇEREKLİLİĞE GÖRE FİKİR VE AD ---
    fikir_prompt = f"""Sen bir kıdemli girişim mentörüsün. Bana '{sektor_adi}' sektöründe faaliyet gösteren Türkçe bir teknoloji girişimi fikri türet. 
    Kritik Şart: Bu girişim şu an tam olarak '{durum_tanimi}' durumundadır. Cümleleri, problemi, çözümü ve fikrin kalitesini tamamen bu makro gerekçeye göre uyarla.
    Bana aralarında gümrük işareti ya da tire olmadan SADECE şu 4 bilgiyi, her bilgi yeni bir satırda olacak şekilde dön:
    Satır 1: Girişimin Türkçe/İngilizce havalı tek kelimelik adı
    Satır 2: Sektördeki mikro alt kırılım dikey adı
    Satır 3: Bu girişimin çözmeye çalıştığı (ya da kriz gerekçesi yüzünden takıldığı) 1 cümlelik Türkçe problem açıklaması.
    Satır 4: Bu girişimin sunduğu 1 cümlelik Türkçe teknolojik çözüm açıklaması."""
    
    llm_fikir_ciktisi = lokal_ai_uret(fikir_prompt).split("\n")
    
    girişim_adi = llm_fikir_ciktisi[0].replace("Satır 1:", "").strip() if len(llm_fikir_ciktisi) > 0 else f"{random.choice(Soyisimler)}Tech"
    alt_sektor = llm_fikir_ciktisi[1].replace("Satır 2:", "").strip() if len(llm_fikir_ciktisi) > 1 else "Yapay Zeka Tabanlı Yazılım"
    problem = llm_fikir_ciktisi[2].replace("Satır 3:", "").strip() if len(llm_fikir_ciktisi) > 2 else "Sektörel operasyonel darboğazlar."
    cozum = llm_fikir_ciktisi[3].replace("Satır 4:", "").strip() if len(llm_fikir_ciktisi) > 3 else "Süreci optimize eden entegre bulut mimarisi."

    # --- 2. PROMPT: GEREKÇEYE GÖRE DEĞER ÖNERİSİ VE İŞ MODELİ ---
    model_prompt = f"Girişim adı: {girişim_adi} | Sektör: {sektor_adi} | Durum Analizi: {durum_tanimi}. Bu girişim için pazar durumuna cuk oturacak 1 cümlelik Türkçe değer önerisi ve 1 cümlelik gelir modeli yaz. Aralarına '|' koyarak tek satırda dön."
    llm_model_ciktisi = lokal_ai_uret(model_prompt).split("|")
    value_prop = llm_model_ciktisi[0].strip() if len(llm_model_ciktisi) > 0 else "Operasyonel maliyet avantajı sağlayan sektörel yazılım."
    biz_model = llm_model_ciktisi[1].strip() if len(llm_model_ciktisi) > 1 else "Aylık SaaS abonelik modeli."

    # --- 3. PROMPT: GEREKÇEYE GÖRE MOTİVASYON VE VİZYON CÜMLELERİ ---
    prompt_motivasyon = f"""Kurucu {kurucu_adi}, {sektor_adi} sektöründe {girişim_adi} adında bir iş kurdu. Bu işin kök durum profili '{durum_tanimi}' şeklindedir.
    Bana bu kurucu ve ekibinin şu anki durumuna, başarısına veya çaresizliğine tam oturan Türkçe 3 satır bilgi dön (satır başlarına numara veya işaret koyma):
    Satır 1: Kurucunun bu işe başlama veya şu anki finansal/operasyonel motivasyonu (1 cümle)
    Satır 2: Ekibi bu sorunu çözmeye iten (veya kriz gerekçesi nedeniyle çıkmaza giren) vizyon/misyon (1 cümle)
    Satır 3: Şirketin bu durumuna göre önümüzdeki 5 yıl içindeki gerçekçi hedefi veya hayatta kalma/toparlanma planı (1 cümle)"""
    
    llm_motivasyon_ciktisi = lokal_ai_uret(prompt_motivasyon).split("\n")
    founder_mot = llm_motivasyon_ciktisi[0].strip() if len(llm_motivasyon_ciktisi) > 0 else "Sektörel açığı kapatmak."
    problem_mot = llm_motivasyon_ciktisi[1].strip() if len(llm_motivasyon_ciktisi) > 1 else "Teknolojiyle verimlilik sağlamak."
    lt_vision = llm_motivasyon_ciktisi[2].strip() if len(llm_motivasyon_ciktisi) > 2 else "Pazar payını korumak."

    # --- 4. PROMPT: GEREKÇEYE GÖRE AJAN ANALİZLERİ (DİNAMİK) ---
    prompt_psikolog = f"Sen bir girişim psikoloğusun. Kurucu {kurucu_adi}, {girişim_adi} adında bir iş yönetiyor. Şirketin durum analizi ve kriz/başarı kök nedeni tam olarak şudur: '{durum_tanimi}'. Kurucuya ve ekibine bu spesifik gerekçeye tam uygun (best ise rehavete kapılmama uyarısı, worst ise siber kriz/regülasyon şoku altında ezilmeme stratejisi içeren) 3 cümlelik derin bir Türkçe mentorluk tavsiyesi yaz."
    mentor_advice = lokal_ai_uret(prompt_psikolog)
    
    prompt_denetci = f"Sen acımasız bir finansal denetçisin. Girişimin bütçe ve finansal gerçeklik profili tam olarak şudur: '{durum_tanimi}'. Aylık gideri {burn_rate} TL ve geliri {monthly_revenue} TL'dir. Bu rakamları ve harcama disiplinini, şirketin bahsi geçen başarı veya çöküş nedenini (CAC, Regülasyon, Siber Saldırı vb.) doğrudan metne dahil ederek eleştiren 3 cümlelik özgün Türkçe bir finansal eleştiri yaz."
    financial_advice = lokal_ai_uret(prompt_denetci)

    # Şemayla %100 Birebir Eşitlenmiş Obje
    startup_obj = {
        "startupId": f"ST-{id_numarasi:03d}",
        "basicInfo": {
            "startupName": girişim_adi,
            "sector": sektor_adi,
            "subSector": alt_sektor,
            "stage": random.choice(SecilebilirAsamalar)
        },
        "founderTeam": {
            "founderName": kurucu_adi,
            "teamSize": random.randint(2, 5),
            "teamBackground": [f"{alt_sektor} Alan Uzmanlığı", "Yazılım Mühendisliği", "Ürün Yönetimi"],
            "industryExperienceYears": random.randint(3, 12)
        },
        "businessDescription": {
            "problem": problem,
            "solution": cozum,
            "valueProposition": value_prop,
            "businessModel": biz_model
        },
        "marketCustomer": {
            "targetMarket": f"Türkiye, Doğu Avrupa ve MENA bölgesindeki saptanan hedef kurumsal işletmeler.",
            "customerSegment": random.choice(SecilebilirMusteriSegmenti),
            "marketSize": "Büyük ölçekli ve yüksek büyüme potansiyelli pazar dikeyidir." if senaryo_modu != "WORST" else "Regülatif bariyerleri yüksek veya daralan riskli pazar dikeyidir."
        },
        "productTraction": {
            "productStatus": ürün_durumu,
            "activeUsers": random.randint(100, 3000) if senaryo_modu != "WORST" else random.randint(0, 30),
            "currentMilestone": milestone_ek,
            "nextMilestone": "Bölgesel satış kanallarını genişletmek ve seriyi büyütmek." if senaryo_modu != "WORST" else "Acilen operasyonel/yasal krizi atlatacak bir pivot modeli kurmak."
        },
        "financialInvestment": {
            "fundingNeed": funding_need,
            "currency": "TRY",
            "burnRate": burn_rate,
            "runwayMonths": runway_months,
            "plannedUseOfFunds": ["Ar-Ge ve Bulut Altyapısı", "Pazarlama ve Satış Kanalları"] if senaryo_modu != "WORST" else ["Acil Regülasyon Entegrasyonu", "Siber Altyapı İyileştirme", "Kriz Yönetimi Ops"],
            "revenueModel": biz_model,
            "monthlyRevenue": monthly_revenue,
            "scenarios": {
                "bestCase": {"burnRate": burn_rate_best, "monthlyRevenue": monthly_revenue_best},
                "midCase": {"burnRate": burn_rate, "monthlyRevenue": monthly_revenue},
                "worstCase": {"burnRate": burn_rate_worst, "monthlyRevenue": monthly_revenue_worst}
            }
        },
        "questionnaireResponses": {
            "problemAnswer": f"{problem} Bu durum hedef kitlemiz için her geçen gün büyüyen bir darboğaza dönüşüyor.",
            "solutionAnswer": f"{cozum} Süreci tamamen dijitalleştirerek insan hatasını ve maliyetleri minimuma indiriyoruz.",
            "targetCustomerAnswer": "Problemi en operasyonel seviyede yaşayan ve bütçe ayırmaya hazır karar vericiler.",
            "businessModelAnswer": f"Doğrudan {biz_model} stratejisi üzerinden nakit akışı kurguluyoruz.",
            "competitorAnswer": "Rakipler çok hantal kalıyor." if senaryo_modu != "WORST" else f"Rakipler pazar avantajını elimizden aldı, {odak_gerekce} yüzünden baskı altındayız.",
            "growthPlanAnswer": "Mevcut referansları kaldıraç olarak kullanıp büyüyeceğiz." if senaryo_modu != "WORST" else "Büyümeden ziyade mevcut krizi ve operasyonel nakit sızıntısını dondurmaya odaklanacağız."
        },
        "motivationResponses": {
            "founderMotivation": founder_mot,
            "problemMotivation": problem_mot,
            "longTermVision": lt_vision,
            "commitmentLevel": commitment,
            "impactGoal": "Sektörel dijitalleşmeyi hızlandırarak kaynakların daha akıllı kullanılmasına öncülük etmek.",
            "motivationKeywords": ["İnovasyon", "Verimlilik", "Güvenlik"] if senaryo_modu != "WORST" else ["Kriz Yönetimi", "Yasal Uyum", "Yeniden Yapılanma"]
        },
        "pitchDocument": {
            "fileName": f"{girişim_adi}_Yatirim_Sunumu.pdf",
            "fileType": "pdf",
            "extractedText": f"{girişim_adi}, {sektor_adi} dikeyinde {alt_sektor} çözümü üzerine kuruludur. Mevcut finansal periyot için {funding_need:,} TL yatırım talep edilmektedir.",
            "documentSectionsDetected": ["Problem ve Çözüm", "Pazar Analizi", "Yatırım Talebi"],
            "missingSections": ["Global Rakiplerle Karşılaştırma Matrisi", "Gelecek 3 Yıllık Detaylı Nakit Akış Planı"]
        },
        "psychologistFeedback": {
            "emotionalTone": psikolog_tonu,
            "founderResilienceScore": resilience,
            "teamSynergyScore": synergy,
            "mentorAdvice": mentor_advice
        },
        "auditorFeedback": {
            "financialRiskLevel": risk,
            "dataConsistencyScore": consistency,
            "projectRealismScore": realism,
            "financialAdvice": financial_advice
        },
        "investmentSimulator": {
            "mockStartupScore": startup_score,
            "investmentReadinessScore": readiness,
            "simulatedDecision": karar,
            "pitchImprovementPlan": f"Girişiminiz şu an tam olarak {senaryo_modu} durum eğrisindedir. Yatırım komitesinin kararını lehine çevirebilmek adına acilen sunumunuza rakiplerle aranızı koparan teknik bir tablo eklemeli ve { 'yaşanılan makro krizi bertaraf edecek net bir B planı sunmalısınız' if senaryo_modu == 'WORST' else 'büyümeyi destekleyecek 3 yıllık finansal projeksiyonları detaylandırmalısınız'}."
        },
        "metadata": {
            "createdAt": "2026-05-17",
            "lastUpdatedAt": "2026-05-17",
            "dataSource": "synthetic",
            "isActive": True
        }
    }
    tum_startuplar.append(startup_obj)

# ==========================================
# 4. JSON DOSYASINA KAYDETME
# ==========================================
with open("hackathon_dataset1_tr.json", "w", encoding="utf-8") as f:
    json.dump({"startups": tum_startuplar}, f, ensure_ascii=False, indent=4)

print(f"✅ MÜKEMMEL ÇEŞİTLİLİK! Makro gerekçeli 30 Best, 30 Mid ve 30 Worst potansiyeldeki 90 veri 'hackathon_dataset_tr.json' dosyasına yazıldı!")