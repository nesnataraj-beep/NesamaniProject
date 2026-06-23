from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

class LoanDecision(str, Enum):
    APPROVED = "Approved"
    REJECTED = "Rejected"
    MANUAL_REVIEW = "Requires Manual Review"

class LoanApplication(BaseModel):
    applicant_id: str
    age: int
    income: float
    employment_type: str
    credit_score: int
    loan_amount: float
    tenure_months: int
    existing_liabilities: float
    location: str
    application_timestamp: datetime = Field(default_factory=datetime.utcnow)

class ApplicantProfileOutput(BaseModel):
    income_stability_score: float
    employment_risk: str
    credit_history_summary: str
    application_completeness: Dict[str, bool]

class FinancialRiskOutput(BaseModel):
    debt_to_income_ratio: float
    credit_score_risk_level: str
    loan_amount_risk: str
    anomaly_detected: bool
    reasoning: str

class LoanDecisionOutput(BaseModel):
    decision: LoanDecision
    risk_score: float
    confidence_level: float
    key_decision_factors: list[str]
    explanation: str

class ComplianceActionOutput(BaseModel):
    action_taken: str
    notification_sent: bool
    case_id: str
    timestamp: datetime
    summary: str

class LoanEvaluationResponse(BaseModel):
    application_id: str
    decision: LoanDecision
    risk_score: float
    confidence: float
    key_factors: list[str]
    explanation: str
    case_id: str
    timestamp: datetime
    audit_trail: Dict[str, Any]
