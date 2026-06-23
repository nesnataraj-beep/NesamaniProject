from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import random
import uvicorn

app = FastAPI(title="Applicant DB MCP Server")

class ApplicantQuery(BaseModel):
    applicant_id: str
    income: float

class ApplicantData(BaseModel):
    income_stability_score: float
    employment_risk: str
    credit_history_summary: str
    application_completeness: Dict[str, bool]

# Mock database
APPLICANT_DB = {
    "EMP_STABLE": {"risk": "Low", "history": "Good payment history"},
    "EMP_CONTRACT": {"risk": "Medium", "history": "Variable income"},
    "EMP_SELF": {"risk": "High", "history": "Self-employed, recent 2-year history"},
}

@app.post("/analyze", response_model=ApplicantData)
async def analyze_applicant(query: ApplicantQuery) -> ApplicantData:
    """Analyze applicant profile and return stability metrics."""
    employment_type = query.applicant_id.split("_")[0] if "_" in query.applicant_id else "UNKNOWN"

    employment_data = APPLICANT_DB.get(employment_type, APPLICANT_DB["EMP_CONTRACT"])

    income_stability = max(0, min(100, (query.income / 50000) * 100))

    return ApplicantData(
        income_stability_score=round(income_stability, 2),
        employment_risk=employment_data["risk"],
        credit_history_summary=employment_data["history"],
        application_completeness={
            "personal_info": True,
            "income_documents": True,
            "employment_verification": True,
            "identity_proof": True,
        }
    )

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
