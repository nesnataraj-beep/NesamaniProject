from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uuid
import uvicorn

app = FastAPI(title="Notification System MCP Server")

class ComplianceAction(BaseModel):
    decision: str
    applicant_id: str
    explanation: str

class ComplianceResponse(BaseModel):
    action_taken: str
    notification_sent: bool
    case_id: str
    timestamp: str
    summary: str

# Store for audit trail
CASE_LOG = {}

@app.post("/action", response_model=ComplianceResponse)
async def take_action(action: ComplianceAction) -> ComplianceResponse:
    """Execute compliance action and send notifications."""
    case_id = str(uuid.uuid4())[:12]
    timestamp = datetime.utcnow().isoformat()

    action_map = {
        "Approved": "Send approval notification and initiate disbursement process",
        "Rejected": "Send rejection notification with explanation",
        "Requires Manual Review": "Route to compliance team for manual review"
    }

    action_taken = action_map.get(action.decision, "Unknown action")

    CASE_LOG[case_id] = {
        "decision": action.decision,
        "applicant_id": action.applicant_id,
        "timestamp": timestamp,
        "explanation": action.explanation
    }

    return ComplianceResponse(
        action_taken=action_taken,
        notification_sent=True,
        case_id=case_id,
        timestamp=timestamp,
        summary=f"Decision: {action.decision} - Case ID: {case_id}"
    )

@app.get("/audit/{case_id}")
async def get_audit_trail(case_id: str):
    """Retrieve audit trail for a case."""
    if case_id not in CASE_LOG:
        return {"error": "Case not found"}
    return CASE_LOG[case_id]

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8004)
