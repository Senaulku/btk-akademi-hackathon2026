# eslesme_motoru.py
RISK_RANK = {"Düşük": 0, "Orta": 1, "Yüksek": 2, "Kritik": 3}


def _risk_uyumlu(startup_risk, max_risk):
    return RISK_RANK.get(startup_risk, 2) <= RISK_RANK.get(max_risk, 1)


def hesapla_eslesme_skoru(startup, investor, leaderboard, metrikler):
    prefs = investor.get("investmentPreferences", {}) or {}
    rules = investor.get("matchingRules", {}) or {}
    sector = startup.get("basicInfo", {}).get("sector", "")
    stage = startup.get("basicInfo", {}).get("stage", "")
    risk = metrikler.get("financialRiskLevel", "Orta")

    if sector in prefs.get("excludedSectors", []):
        return 0

    score = 0.0
    if sector in prefs.get("preferredSectors", []):
        score += 35
    if any(s in stage for s in prefs.get("preferredStages", [])):
        score += 20

    min_pitch = rules.get("minimumPitchQualityScore", 70)
    min_ready = rules.get("minimumInvestmentReadinessScore", 75)
    pitch = metrikler.get("pitchQualityScore", 0)
    ready = leaderboard.get("investmentReadinessScore", 0)

    if pitch >= min_pitch:
        score += 15
    if ready >= min_ready:
        score += 15
    if _risk_uyumlu(risk, rules.get("maximumRiskLevel", "Orta")):
        score += 10

    score += min(leaderboard.get("mockStartupScore", 0) / 100 * 15, 15)

    ai = investor.get("aiInvestorAnalysis", {}) or {}
    score += min(ai.get("strategicFitScore", 70) / 100 * 10, 10)

    return round(min(score, 100), 1)
