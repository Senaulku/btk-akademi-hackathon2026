import type { InvestorStartupCard, StartupAnalysisResponse } from "@/lib/types";

export const mockStartupAnalysis: StartupAnalysisResponse = {
  startupId: "ST-001",

  basicInfo: {
    startupName: "AI Health Assistant",
    sector: "HealthTech",
    stage: "Tohum",
  },

  scores: {
    mockStartupScore: 84,
    investmentReadinessScore: 78,
    financialSustainabilityScore: 72,
    financialConsistencyScore: 80,
    tractionScore: 76,
    marketScore: 82,
    teamSynergyScore: 88,
    founderResilienceScore: 81,
    pitchQualityScore: 75,
    dataConsistencyScore: 79,
    projectRealismScore: 83,
  },

  risk: {
    financialRiskLevel: "Orta",
  },

  decision: {
    simulatedDecision: "Revizyon Şart",
    decisionExplanation:
      "Girişim yatırım yapılabilir seviyeye yakındır; ancak finansal sürdürülebilirlik ve pitch deck kalitesi geliştirilmelidir.",
  },

  aiFeedback: {
    financialAdvice:
      "Yatırım ihtiyacı ve aylık giderler daha detaylı bir bütçe planı ile desteklenmelidir.",
    mentorAdvice:
      "Takım güçlü görünmektedir. Büyüme planı daha ölçülebilir hedeflerle desteklenmelidir.",
    pitchImprovementPlan:
      "Pitch deck içinde finansal projeksiyon, rakip analizi ve yatırım kullanım planı daha açık verilmelidir.",
    emotionalTone: "Kararlı",
  },

  pitchDocument: {
    fileName: "pitch_deck.pdf",
    documentSectionsDetected: ["Problem", "Çözüm", "Pazar", "Takım"],
    missingSections: ["Finansal Projeksiyon", "Rakip Analizi", "Yatırım Talebi"],
  },
};

export const mockInvestorMatches: InvestorStartupCard[] = [
  {
    startupId: "ST-001",
    startupName: "AI Health Assistant",
    sector: "HealthTech",
    stage: "Tohum",
    matchScore: 88,
    mockStartupScore: 84,
    investmentReadinessScore: 78,
    financialRiskLevel: "Orta",
    pitchQualityScore: 75,
  },
  {
    startupId: "ST-002",
    startupName: "CyberShield AI",
    sector: "Cybersecurity",
    stage: "Seri A",
    matchScore: 91,
    mockStartupScore: 87,
    investmentReadinessScore: 85,
    financialRiskLevel: "Düşük",
    pitchQualityScore: 90,
  },
  {
    startupId: "ST-003",
    startupName: "Green Logistics SaaS",
    sector: "SaaS",
    stage: "Tohum Öncesi",
    matchScore: 76,
    mockStartupScore: 71,
    investmentReadinessScore: 68,
    financialRiskLevel: "Yüksek",
    pitchQualityScore: 70,
  },
];