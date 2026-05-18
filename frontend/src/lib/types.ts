export type StartupAnalysisResponse = {
  startupId: string;

  basicInfo: {
    startupName: string;
    sector: string;
    stage: string;
  };

  scores: {
    mockStartupScore: number;
    investmentReadinessScore: number;
    financialSustainabilityScore: number;
    financialConsistencyScore: number;
    tractionScore: number;
    marketScore: number;
    teamSynergyScore: number;
    founderResilienceScore: number;
    pitchQualityScore: number;
    dataConsistencyScore: number;
    projectRealismScore: number;
  };

  risk: {
    financialRiskLevel: "Düşük" | "Orta" | "Yüksek" | "Kritik";
  };

  decision: {
    simulatedDecision: string;
    decisionExplanation: string;
  };

  aiFeedback: {
    financialAdvice: string;
    mentorAdvice: string;
    pitchImprovementPlan: string;
    emotionalTone: string;
  };

  pitchDocument: {
    fileName: string;
    documentSectionsDetected: string[];
    missingSections: string[];
  };

  geminiBriefing?: {
    source: "gemini" | "fallback";
    investorBriefing: string;
    mentorSummary: string;
    pitchActions: string;
    executiveSummary?: string;
    error?: string;
    recommendedInvestors: {
      investorId?: string;
      fullName: string;
      sector: string;
      matchScore: number;
    }[];
  };
};

export type InvestorStartupCard = {
  startupId: string;
  startupName: string;
  sector: string;
  stage: string;
  matchScore: number;
  mockStartupScore: number;
  investmentReadinessScore: number;
  financialRiskLevel: "Düşük" | "Orta" | "Yüksek" | "Kritik";
  pitchQualityScore: number;
};