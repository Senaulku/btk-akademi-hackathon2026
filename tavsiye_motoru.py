# tavsiye_motoru.py
# [Doküman Madde 13] uyarınca skorlara göre metinsel yorum ve tavsiyeler üreten modül

def dinamik_tavsiye_uret(leaderboard_sonuclari, alt_skorlar):
    """
    Sistemin hesapladığı skorları analiz ederek yatırımcı ve mentorların 
    görmek isteyeceği tüm metinsel açıklamaları ve tavsiye planlarını üretir.
    """
    
    # Skorları değişkenlere atayalım
    mock_startup_score = leaderboard_sonuclari.get("mockStartupScore", 0)
    investment_readiness = leaderboard_sonuclari.get("investmentReadinessScore", 0)
    decision = leaderboard_sonuclari.get("simulatedDecision", "")
    
    fin_consistency = alt_skorlar.get("financialConsistencyScore", 0)
    fin_sustainability = alt_skorlar.get("financialSustainabilityScore", 0)
    team_synergy = alt_skorlar.get("teamSynergyScore", 0)
    founder_resilience = alt_skorlar.get("founderResilienceScore", 0)
    data_consistency = alt_skorlar.get("dataConsistencyScore", 0)
    project_realism = alt_skorlar.get("projectRealismScore", 0)
    pitch_quality = alt_skorlar.get("pitchQualityScore", 0)
    risk_level = alt_skorlar.get("financialRiskLevel", "Orta")

    # 1. financialAdvice (Mali Tavsiye)
    if fin_consistency < 60:
        financial_advice = "Mevcut finansal projeksiyonlar ile bütçe planı arasında ciddi uyumsuzluklar saptandı. Nakit akışı tablosunu acilen revize edin."
    elif risk_level == "Kritik" or risk_level == "Yüksek":
        financial_advice = "Aylık nakit tüketim hızınız (Burn Rate) gelir dengenize göre çok yüksek. Finansal sürdürülebilirlik için acil ek sermaye veya kemer sıkma politikası gerekiyor."
    else:
        financial_advice = "Finansal yapınız ve sermaye kullanım planınız dengeli görünüyor. Mevcut pist uzunluğunu (Runway) koruyarak büyüme odaklı ilerleyin."

    # 2. mentorAdvice (Mentor Tavsiyesi)
    if project_realism < 60:
        mentor_advice = "Ürün aşaması ile hedef pazar büyüklüğü arasındaki korelasyon zayıf. MVP testlerinizi genişletmeden pazar ölçekleme aşamasına geçmeyin."
    elif team_synergy < 60:
        mentor_advice = "Takımdaki teknik veya iş geliştirme rollerinde kritik eksikler bulunuyor. Kurucu ekibe acilen eksik yetkinlikleri tamamlayacak co-founder veya lider mühendis dahil edin."
    else:
        mentor_advice = "Operasyonel süreçler ve ürün geliştirme takvimi uyumlu. Mevcut traction'ı koruyarak kurumsal müşteri edinme süreçlerine odaklanın."

    # 3. Takım Açıklama Metni
    if team_synergy >= 80:
        team_explanation = "Teknik ve ticari yetkinlik dağılımı mükemmel seviyede. Sektörel deneyim, projenin execution riskini minimuma indiriyor."
    elif team_synergy >= 50:
        team_explanation = "Çirkin yetkinlik dengesi mevcut ancak ticari/satış rollerinin biraz daha güçlendirilmesi operasyon hızını artıracaktır."
    else:
        team_explanation = "Tek kişilik veya kritik rollerin boş olduğu bir yapı hakim. Ekip büyüklüğü ve background çeşitliliği yetersiz."

    # 4. Ton / Kurucu Direnci Yorumu (founderResilienceScore kaynaklı)
    if founder_resilience >= 80:
        tone_interpretation = "Kurucunun problem sahiplenme gücü ve uzun vadeli vizyon tonu son derece kararlı ve krizlere karşı dayanıklı bir profil çiziyor."
    else:
        tone_interpretation = "Motivasyon ve uzun vadeli bağlılık sinyalleri standart seviyede. Kriz anlarındaki operasyonel direncin artırılması gerekebilir."

    # 5. Pitch Önerileri (dataConsistencyScore kaynaklı)
    if data_consistency < 70:
        pitch_suggestions = "Formda verdiğiniz yanıtlar ile Pitch Deck dokümanınızdaki veriler (sektör, iş modeli veya yatırım tutarı) çelişiyor. Sunumunuzu resmi verilerle eşitleyin."
    else:
        pitch_suggestions = "Doküman verileri ile form beyanları tutarlı. Sunumun görsel kalitesini artırmaya odaklanabilirsiniz."

    # 6. Revizyon Planı (projectRealismScore kaynaklı)
    if project_realism < 70:
        revision_plan = "Aşama 1: Ürün durumunu ve aktif kullanıcı metriklerini doğrulayın. Aşama 2: Maliyet yönetimini optimize ederek finansal sürdürülebilirlik skorunu yukarı çekin."
    else:
        revision_plan = "Stratejik bir revizyona ihtiyaç yok. Mevcut yol haritası üzerinden milestone takibine devam edilmelidir."

    # 7. Yatırımcıya Yönelik Açıklama (mockStartupScore kaynaklı)
    if mock_startup_score >= 80:
        investor_explanation = f"Bu girişim, {mock_startup_score} genel skoru ile pazar potansiyeli yüksek ve execution riski düşük, radara alınması gereken bir erken aşama yatırımıdır."
    elif mock_startup_score >= 60:
        investor_explanation = "Yatırım yapılabilir bir yapı barındırıyor ancak finansal veya operasyonel bazı açıkların kapatılması şart."
    else:
        investor_explanation = "Mevcut metrikler ve risk seviyesi nedeniyle yatırım portföyü için yüksek risk barındırmaktadır."

    # 8. pitchImprovementPlan (investmentReadinessScore kaynaklı)
    if investment_readiness < 80:
        pitch_improvement_plan = "Eksik sunum bölümlerini (özellikle Rakip Analizi ve Finansal Projeksiyon) tamamlayın. Yatırım talebi kısmını daha şeffaf hale getirin."
    else:
        pitch_improvement_plan = "Yatırım sunumu ve hazır bulunuşluk seviyesi yatırımcı komitesine çıkmak için tamamen yeterli."

    # 9. Kararın Gerekçesi (simulatedDecision kaynaklı)
    if "Cazip" in decision:
        decision_rationale = f"Girişimin genel startup skorunun ({mock_startup_score}) yüksek olması ve finansal risk seviyesinin düşük/orta bantta yer alması nedeniyle 'Hemen Görüşme' kararı verilmiştir."
    elif "Revizyon" in decision:
        decision_rationale = "Girişim potansiyel vaat etmekle birlikte, yatırıma hazırlık süreçlerinde ve finansal sürdürülebilirlik kalemlerinde kritik eksiklikler barındırmaktadır."
    else:
        decision_rationale = "Finansal risk düzeyinin kritik olması veya genel startup olgunluk skorunun eşik değerin altında kalması sebebiyle olumsuz değerlendirilmiştir."

    # Tüm metinsel çıktıları tek bir pakette birleştiriyoruz
    return {
        "financialAdvice": financial_advice,
        "mentorAdvice": mentor_advice,
        "teamExplanation": team_explanation,
        "toneInterpretation": tone_interpretation,
        "pitchSuggestions": pitch_suggestions,
        "revisionPlan": revision_plan,
        "investorExplanation": investor_explanation,
        "pitchImprovementPlan": pitch_improvement_plan,
        "decisionRationale": decision_rationale
    }
