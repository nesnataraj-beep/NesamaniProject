from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import uvicorn

app = FastAPI(title="Risk Rules DB MCP Server")

class RiskAnalysisQuery(BaseModel):
    credit_score: int
    income: float
    loan_amount: float
    existing_liabilities: float
    age: int

class RiskAnalysisResult(BaseModel):
    debt_to_income_ratio: float
    credit_score_risk_level: str
    loan_amount_risk: str
    anomaly_detected: bool
    reasoning: str

def categorize_credit_risk(score: int) -> str:
    """Categorize credit score into risk levels."""
    if score >= 750:
        return "Low"
    elif score >= 650:
        return "Medium"
    else:
        return "High"

def categorize_loan_risk(loan_amount: float, income: float) -> str:
    """Categorize loan amount risk based on income."""
    ratio = loan_amount / income
    if ratio <= 3:
        return "Low"
    elif ratio <= 5:
        return "Medium"
    else:
        return "High"

def detect_anomalies(credit_score: int, age: int, dti: float) -> bool:
    """Detect application anomalies."""
    # Anomaly flags
    young_high_debt = age < 25 and dti > 0.5
    very_high_dti = dti > 0.7
    low_score_high_loan = credit_score < 600

    return young_high_debt or very_high_dti or low_score_high_loan

@app.post("/analyze", response_model=RiskAnalysisResult)
async def analyze_risk(query: RiskAnalysisQuery) -> RiskAnalysisResult:
    """Analyze financial risk based on applicant data."""
    total_debt = query.existing_liabilities + query.loan_amount
    dti_ratio = total_debt / query.income if query.income > 0 else 1.0

    credit_risk = categorize_credit_risk(query.credit_score)
    loan_risk = categorize_loan_risk(query.loan_amount, query.income)
    anomaly = detect_anomalies(query.credit_score, query.age, dti_ratio)

    reasoning_parts = [
        f"Debt-to-Income Ratio: {dti_ratio:.2f}",
        f"Credit Score Risk: {credit_risk}",
        f"Loan Amount Risk: {loan_risk}",
    ]
    if anomaly:
        reasoning_parts.append("Anomalies detected in application")

    return RiskAnalysisResult(
        debt_to_income_ratio=round(dti_ratio, 3),
        credit_score_risk_level=credit_risk,
        loan_amount_risk=loan_risk,
        anomaly_detected=anomaly,
        reasoning=" | ".join(reasoning_parts)
    )

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
