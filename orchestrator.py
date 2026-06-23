import asyncio
import uuid
from datetime import datetime
from models import LoanApplication, LoanEvaluationResponse
from agents.applicant_profile_agent import ApplicantProfileAgent
from agents.financial_risk_agent import FinancialRiskAgent
from agents.loan_decision_agent import LoanDecisionAgent
from agents.compliance_orchestrator_agent import ComplianceOrchestratorAgent

class LoanOrchestrator:
    """Orchestrates multi-agent workflow for loan evaluation."""

    def __init__(self):
        self.applicant_agent = ApplicantProfileAgent()
        self.risk_agent = FinancialRiskAgent()
        self.decision_agent = LoanDecisionAgent()
        self.compliance_agent = ComplianceOrchestratorAgent()
        self.audit_trail = {}

    async def evaluate_loan(
        self,
        application: LoanApplication
    ) -> LoanEvaluationResponse:
        """Run complete loan evaluation workflow."""
        application_id = str(uuid.uuid4())[:12]
        audit_steps = {}

        try:
            audit_steps["application_received"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "applicant_id": application.applicant_id
            }

            profile = await self.applicant_agent.analyze(application)
            audit_steps["applicant_profile_analyzed"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "income_stability_score": profile.income_stability_score,
                "employment_risk": profile.employment_risk
            }

            risk = await self.risk_agent.analyze(application)
            audit_steps["financial_risk_analyzed"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "debt_to_income_ratio": risk.debt_to_income_ratio,
                "credit_score_risk_level": risk.credit_score_risk_level,
                "anomaly_detected": risk.anomaly_detected
            }

            decision = self.decision_agent.analyze(application, profile, risk)
            audit_steps["decision_made"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "decision": decision.decision.value,
                "risk_score": decision.risk_score,
                "confidence": decision.confidence_level
            }

            compliance = await self.compliance_agent.execute_action(
                application.applicant_id,
                decision
            )
            audit_steps["compliance_action_executed"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "case_id": compliance.case_id,
                "action_taken": compliance.action_taken
            }

            response = LoanEvaluationResponse(
                application_id=application_id,
                decision=decision.decision,
                risk_score=decision.risk_score,
                confidence=decision.confidence_level,
                key_factors=decision.key_decision_factors,
                explanation=decision.explanation,
                case_id=compliance.case_id,
                timestamp=datetime.utcnow(),
                audit_trail=audit_steps
            )

            self.audit_trail[application_id] = audit_steps

            return response

        except Exception as e:
            audit_steps["error"] = {
                "timestamp": datetime.utcnow().isoformat(),
                "error": str(e)
            }
            raise

    def get_audit_trail(self, application_id: str):
        """Retrieve audit trail for an application."""
        return self.audit_trail.get(application_id, {})
