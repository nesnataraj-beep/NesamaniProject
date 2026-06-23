from anthropic import Anthropic
from config import settings
from models import (
    LoanApplication,
    ApplicantProfileOutput,
    FinancialRiskOutput,
    LoanDecisionOutput,
    LoanDecision
)

class LoanDecisionAgent:
    """Makes loan decisions based on analysis from other agents."""

    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    def analyze(
        self,
        application: LoanApplication,
        profile: ApplicantProfileOutput,
        risk: FinancialRiskOutput
    ) -> LoanDecisionOutput:
        """Synthesize analysis and make loan decision using Claude."""

        prompt = f"""You are a loan decision expert. Analyze the following application and provide a decision.

APPLICANT INFORMATION:
- Applicant ID: {application.applicant_id}
- Age: {application.age}
- Income: ${application.income:,.2f}
- Employment Type: {application.employment_type}
- Credit Score: {application.credit_score}
- Loan Amount Requested: ${application.loan_amount:,.2f}
- Tenure: {application.tenure_months} months
- Existing Liabilities: ${application.existing_liabilities:,.2f}
- Location: {application.location}

PROFILE ANALYSIS:
- Income Stability Score: {profile.income_stability_score}
- Employment Risk: {profile.employment_risk}
- Credit History: {profile.credit_history_summary}
- Application Complete: {all(profile.application_completeness.values())}

FINANCIAL RISK ANALYSIS:
- Debt-to-Income Ratio: {risk.debt_to_income_ratio}
- Credit Score Risk Level: {risk.credit_score_risk_level}
- Loan Amount Risk: {risk.loan_amount_risk}
- Anomalies Detected: {risk.anomaly_detected}
- Additional Analysis: {risk.reasoning}

Based on this analysis, provide:
1. A DECISION: "Approved", "Rejected", or "Requires Manual Review"
2. A RISK SCORE (0-100)
3. CONFIDENCE LEVEL (0-1)
4. KEY DECISION FACTORS (list)
5. EXPLANATION (2-3 sentences)

Respond in JSON format:
{{
    "decision": "<decision>",
    "risk_score": <number>,
    "confidence": <number>,
    "key_factors": [<factors>],
    "explanation": "<explanation>"
}}"""

        message = self.client.messages.create(
            model=settings.MODEL,
            max_tokens=500,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        response_text = message.content[0].text

        import json
        try:
            decision_data = json.loads(response_text)
        except json.JSONDecodeError:
            decision_data = {
                "decision": LoanDecision.MANUAL_REVIEW,
                "risk_score": 75,
                "confidence": 0.5,
                "key_factors": ["Unable to parse decision"],
                "explanation": response_text
            }

        decision = LoanDecision(decision_data.get("decision", LoanDecision.MANUAL_REVIEW))

        return LoanDecisionOutput(
            decision=decision,
            risk_score=float(decision_data.get("risk_score", 50)),
            confidence_level=float(decision_data.get("confidence", 0.5)),
            key_decision_factors=decision_data.get("key_factors", []),
            explanation=decision_data.get("explanation", "")
        )
