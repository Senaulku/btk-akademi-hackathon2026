# gemini_rapor.py — LangChain + Gemini (fallback: kural tabanlı tavsiye)
import os
from typing import Any

from dotenv import load_dotenv

load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")


def _api_key() -> str | None:
    return os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")


def gemini_kullanilabilir() -> bool:
    return bool(_api_key())


def _fallback_rapor(
    startup: dict,
    leaderboard: dict,
    tavsiyeler: dict,
    eslesen_yatirimcilar: list[dict],
) -> dict[str, Any]:
    ad = startup.get("basicInfo", {}).get("startupName", "Girişim")
    yatirimci_satir = (
        ", ".join(
            f"{y['fullName']} ({y['sector']}, eşleşme %{y['matchScore']})"
            for y in eslesen_yatirimcilar[:3]
        )
        or "Uygun yatırımcı profili aranıyor."
    )
    return {
        "source": "fallback",
        "investorBriefing": tavsiyeler.get("investorExplanation", ""),
        "mentorSummary": (
            f"{tavsiyeler.get('mentorAdvice', '')}\n\n"
            f"Finansal not: {tavsiyeler.get('financialAdvice', '')}"
        ),
        "pitchActions": tavsiyeler.get("pitchImprovementPlan", ""),
        "recommendedInvestors": eslesen_yatirimcilar[:3],
        "executiveSummary": (
            f"{ad} için genel skor {leaderboard.get('mockStartupScore')}, "
            f"yatırıma hazırlık {leaderboard.get('investmentReadinessScore')}. "
            f"Karar: {leaderboard.get('simulatedDecision')}. "
            f"Önerilen yatırımcılar: {yatirimci_satir}"
        ),
    }


def yatirimci_brifingi_uret(
    startup: dict,
    metrikler: dict,
    leaderboard: dict,
    tavsiyeler: dict,
    eslesen_yatirimcilar: list[dict],
    motivasyon_ozeti: str = "",
) -> dict[str, Any]:
    if not gemini_kullanilabilir():
        return _fallback_rapor(startup, leaderboard, tavsiyeler, eslesen_yatirimcilar)

    try:
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_google_genai import ChatGoogleGenerativeAI

        bi = startup.get("basicInfo", {})
        fin = startup.get("financialInvestment", {}) or {}
        yatirimcilar_metin = "\n".join(
            f"- {y['fullName']}: {y['sector']}, eşleşme %{y['matchScore']}"
            for y in eslesen_yatirimcilar[:3]
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "Sen Türkiye pazarına hakim kıdemli bir melek yatırımcı ve fintech mentorusun. "
                    "Kısa, net, Türkçe yaz. Finansal skorları yorumla; uydurma rakam ekleme. "
                    "Yatırımcı komitesine sunulacak 1 sayfalık brifing üret.",
                ),
                (
                    "human",
                    """Girişim: {startup_name}
Sektör: {sector} | Aşama: {stage}
Yatırım ihtiyacı: {funding_need} TRY | Aylık gelir: {monthly_revenue} TRY | Burn: {burn_rate} TRY

Skorlar (0-100):
- Genel startup: {mock_score}
- Yatırıma hazırlık: {readiness}
- Finansal sürdürülebilirlik: {fin_sustain}
- Takım sinerjisi: {team}
- Finansal risk: {risk}
- Karar: {decision}

Kural tabanlı özet:
- Finans: {financial_advice}
- Mentor: {mentor_advice}
- Pitch: {pitch_plan}

Önerilen yatırımcı eşleşmeleri:
{investors}

Girişimci motivasyon özeti:
{motivation}

Şu başlıklarla yanıt ver (Markdown):
## Yönetici Özeti
## Yatırımcı İçin Fırsat
## Finansal Risk ve Runway
## Pitch / Due Diligence Eksikleri
## Önerilen Yatırımcı Görüşme Sırası
""",
                ),
            ]
        )

        llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=_api_key(),
            temperature=0.4,
        )

        chain = prompt | llm
        mesaj = chain.invoke(
            {
                "startup_name": bi.get("startupName", ""),
                "sector": bi.get("sector", ""),
                "stage": bi.get("stage", ""),
                "funding_need": fin.get("fundingNeed", "—"),
                "monthly_revenue": fin.get("monthlyRevenue", "—"),
                "burn_rate": fin.get("burnRate", "—"),
                "mock_score": leaderboard.get("mockStartupScore"),
                "readiness": leaderboard.get("investmentReadinessScore"),
                "fin_sustain": leaderboard.get("financialSustainabilityScore"),
                "team": metrikler.get("teamSynergyScore"),
                "risk": metrikler.get("financialRiskLevel"),
                "decision": leaderboard.get("simulatedDecision"),
                "financial_advice": tavsiyeler.get("financialAdvice", ""),
                "mentor_advice": tavsiyeler.get("mentorAdvice", ""),
                "pitch_plan": tavsiyeler.get("pitchImprovementPlan", ""),
                "investors": yatirimcilar_metin or "—",
                "motivation": motivasyon_ozeti[:800] or "—",
            }
        )

        metin = mesaj.content if hasattr(mesaj, "content") else str(mesaj)

        return {
            "source": "gemini",
            "investorBriefing": metin,
            "mentorSummary": tavsiyeler.get("mentorAdvice", ""),
            "pitchActions": tavsiyeler.get("pitchImprovementPlan", ""),
            "recommendedInvestors": eslesen_yatirimcilar[:3],
            "executiveSummary": metin.split("\n")[0][:300] if metin else "",
        }
    except Exception as exc:
        rapor = _fallback_rapor(startup, leaderboard, tavsiyeler, eslesen_yatirimcilar)
        rapor["source"] = "fallback"
        rapor["error"] = str(exc)
        return rapor
