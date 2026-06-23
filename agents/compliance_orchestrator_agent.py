import httpx
from config import settings
from models import LoanDecisionOutput, ComplianceActionOutput

class ComplianceOrchestratorAgent:
    """Executes compliance actions based on loan decisions."""

    async def execute_action(
        self,
        applicant_id: str,
        decision: LoanDecisionOutput
    ) -> ComplianceActionOutput:
        """Execute compliance action using Notification System MCP server."""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{settings.NOTIFICATION_SYSTEM_URL}/action",
                    json={
                        "decision": decision.decision.value,
                        "applicant_id": applicant_id,
                        "explanation": decision.explanation
                    },
                    timeout=settings.AGENT_TIMEOUT
                )
                response.raise_for_status()
                data = response.json()

                from models import ComplianceActionOutput
                from datetime import datetime

                return ComplianceActionOutput(
                    action_taken=data["action_taken"],
                    notification_sent=data["notification_sent"],
                    case_id=data["case_id"],
                    timestamp=datetime.fromisoformat(data["timestamp"]),
                    summary=data["summary"]
                )
            except httpx.HTTPError as e:
                raise Exception(f"Compliance Orchestrator Agent error: {str(e)}")
