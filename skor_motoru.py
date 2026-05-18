# skor_motoru.py
import math

STARTUP_DATASET = "final_girişim_dataset_tr.json"


def sinirla(skor):
    return max(0, min(skor, 100))


def _finansal_alanlar(s):
    fin = s.get("financialInvestment", {}) or {}
    mid = (fin.get("scenarios") or {}).get("midCase") or {}
    burn_rate = mid.get("burnRate") or fin.get("burnRate", 1)
    monthly_revenue = mid.get("monthlyRevenue") or fin.get("monthlyRevenue", 0)
    runway_months = fin.get("runwayMonths") or mid.get("runwayMonths", 12)
    funding_need = fin.get("fundingNeed", 100000)
    return burn_rate, monthly_revenue, runway_months, funding_need


def _pazar_buyuklugu_skoru(metin):
    if not metin:
        return 55
    t = str(metin).lower()
    if "çok büyük" in t or "global" in t:
        return 95
    if "büyük" in t:
        return 80
    if "orta" in t:
        return 55
    if "küçük" in t or "daralan" in t or "riskli" in t:
        return 30
    return 55


def raw_startup_to_metrics(s):
    burn_rate, monthly_revenue, runway_months, funding_need = _finansal_alanlar(s)

    product_status_map = {
        "Fikir": 15,
        "Fikir Aşaması": 15,
        "Fikir Aşamasında / Sorunlu Prototip": 12,
        "Prototip": 35,
        "MVP": 60,
        "MVP Canlıda / Aktif Test": 70,
        "MVP Canlıda (Aktif Test Sürümleri)": 68,
        "MVP Canlıda": 70,
        "Canlıda": 80,
        "Canlıda (Hızlı Büyüme ve Ölçeklenme Süratinde)": 88,
        "Aktif Satışta": 90,
        "Ölçeklenme Aşaması": 95,
    }

    ts = s.get("founderTeam", {}).get("teamSize", 2)
    if ts == 1:
        ts_score = 35
    elif 2 <= ts <= 3:
        ts_score = 60
    elif 4 <= ts <= 7:
        ts_score = 85
    elif 8 <= ts <= 15:
        ts_score = 80
    else:
        ts_score = 70

    expected_funding_need = burn_rate * runway_months
    funding_consistency_ratio = funding_need / expected_funding_need if expected_funding_need > 0 else 1
    financial_consistency_score = max(0, min(100, 100 - abs(1 - funding_consistency_ratio) * 100))

    revenue_coverage_score = min(monthly_revenue / burn_rate, 1) * 100 if burn_rate > 0 else 100
    runway_score = min(runway_months / 18, 1) * 100

    active_users = s.get("productTraction", {}).get("activeUsers", 0)
    active_user_score = min(math.log10(active_users + 1) / 4, 1) * 100 if active_users > 0 else 0

    af = s.get("auditorFeedback", {}) or {}
    pf = s.get("psychologistFeedback", {}) or {}
    product_status = s.get("productTraction", {}).get("productStatus", "MVP")

    return {
        "revenueCoverageScore": revenue_coverage_score,
        "runwayScore": runway_score,
        "financialConsistencyScore": financial_consistency_score,
        "productStatusScore": product_status_map.get(product_status, 60),
        "activeUserScore": active_user_score,
        "milestoneScore": 75,
        "marketSizeScore": _pazar_buyuklugu_skoru(s.get("marketCustomer", {}).get("marketSize")),
        "targetCustomerClarityScore": 85,
        "growthPlanScore": 75,
        "technicalSkillScore": 85,
        "businessSkillScore": 75,
        "industryExperienceScore": min(s.get("founderTeam", {}).get("industryExperienceYears", 0) / 10, 1) * 100,
        "teamSizeScore": ts_score,
        "backgroundDiversityScore": min(len(s.get("founderTeam", {}).get("teamBackground", [])) * 25, 100),
        "problemOwnershipScore": 80,
        "commitmentScore": 90 if s.get("motivationResponses", {}).get("commitmentLevel") == "Yüksek" else 60,
        "visionClarityScore": 85,
        "resilienceSignalScore": 80,
        "impactClarityScore": 85,
        "problemClarityScore": 85,
        "solutionClarityScore": 85,
        "valuePropositionScore": 80,
        "competitorDifferentiationScore": 75,
        "pitchQualityScore": af.get("projectRealismScore", 80),
        "financialRiskLevel": af.get("financialRiskLevel", "Orta"),
        "teamSynergyScore": pf.get("teamSynergyScore", 75),
        "founderResilienceScore": pf.get("founderResilienceScore", 75),
        "dataConsistencyScore": af.get("dataConsistencyScore", 80),
        "projectRealismScore": af.get("projectRealismScore", 80),
    }


def _alt_skorlar(metrikler):
    finansal_surdurulebilirlik = (
        metrikler.get("revenueCoverageScore", 0) * 0.50
        + metrikler.get("runwayScore", 0) * 0.30
        + metrikler.get("financialConsistencyScore", 0) * 0.20
    )
    traction_skoru = (
        metrikler.get("productStatusScore", 0) * 0.40
        + metrikler.get("activeUserScore", 0) * 0.40
        + metrikler.get("milestoneScore", 0) * 0.20
    )
    pazar_skoru = (
        metrikler.get("marketSizeScore", 0) * 0.40
        + metrikler.get("targetCustomerClarityScore", 0) * 0.30
        + metrikler.get("growthPlanScore", 0) * 0.30
    )
    takim_sinerjisi = (
        metrikler.get("technicalSkillScore", 0) * 0.25
        + metrikler.get("businessSkillScore", 0) * 0.25
        + metrikler.get("industryExperienceScore", 0) * 0.20
        + metrikler.get("teamSizeScore", 0) * 0.15
        + metrikler.get("backgroundDiversityScore", 0) * 0.15
    )
    kurucu_direnci = (
        metrikler.get("problemOwnershipScore", 0) * 0.30
        + metrikler.get("commitmentScore", 0) * 0.25
        + metrikler.get("visionClarityScore", 0) * 0.20
        + metrikler.get("resilienceSignalScore", 0) * 0.15
        + metrikler.get("impactClarityScore", 0) * 0.10
    )
    problem_cozum = (
        metrikler.get("problemClarityScore", 0) * 0.35
        + metrikler.get("solutionClarityScore", 0) * 0.35
        + metrikler.get("valuePropositionScore", 0) * 0.20
        + metrikler.get("competitorDifferentiationScore", 0) * 0.10
    )
    return {
        "financialSustainabilityScore": round(finansal_surdurulebilirlik, 1),
        "tractionScore": round(traction_skoru, 1),
        "marketScore": round(pazar_skoru, 1),
        "teamSynergyScore": round(takim_sinerjisi, 1),
        "founderResilienceScore": round(kurucu_direnci, 1),
    }


def hesapla_leaderboard_skorlari(metrikler):
    alt = _alt_skorlar(metrikler)

    mock_startup_score = sinirla(
        alt["teamSynergyScore"] * 0.20
        + (metrikler.get("problemClarityScore", 0) * 0.35 + metrikler.get("solutionClarityScore", 0) * 0.35) * 0.20
        + alt["marketScore"] * 0.15
        + alt["tractionScore"] * 0.15
        + alt["financialSustainabilityScore"] * 0.15
        + alt["founderResilienceScore"] * 0.10
        + metrikler.get("pitchQualityScore", 0) * 0.05
    )
    investment_readiness = sinirla(
        metrikler.get("pitchQualityScore", 0) * 0.25
        + metrikler.get("financialConsistencyScore", 0) * 0.25
        + alt["tractionScore"] * 0.20
        + metrikler.get("growthPlanScore", 0) * 0.15
        + metrikler.get("competitorDifferentiationScore", 0) * 0.15
    )

    risk_seviyesi = metrikler.get("financialRiskLevel", "Orta")
    if mock_startup_score >= 85 and investment_readiness >= 80 and risk_seviyesi in ["Düşük", "Orta"]:
        karar = "Çok Cazip / Hemen Görüş"
    elif mock_startup_score >= 60 or investment_readiness >= 60:
        karar = "Revizyon Şart"
    else:
        karar = "Yatırıma Uygun Değil / Yüksek Risk"

    return {
        "mockStartupScore": round(mock_startup_score, 1),
        "investmentReadinessScore": round(investment_readiness, 1),
        "simulatedDecision": karar,
        **alt,
    }
