from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from models import LoanApplication, LoanEvaluationResponse
from orchestrator import LoanOrchestrator
from config import settings

app = FastAPI(
    title="Loan Approval AI System",
    description="Multi-Agent Agentic AI for Loan Application Analysis"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = LoanOrchestrator()

@app.post("/evaluate-loan", response_model=LoanEvaluationResponse)
async def evaluate_loan(application: LoanApplication) -> LoanEvaluationResponse:
    """
    Evaluate a loan application using multi-agent workflow.

    Returns:
    - Decision: Approved, Rejected, or Requires Manual Review
    - Risk Score: 0-100
    - Confidence Level: 0-1
    - Key Decision Factors
    - Detailed Explanation
    - Audit Trail
    """
    try:
        result = await orchestrator.evaluate_loan(application)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error evaluating loan application: {str(e)}"
        )

@app.get("/audit/{application_id}")
async def get_audit_trail(application_id: str):
    """Retrieve audit trail for a processed application."""
    trail = orchestrator.get_audit_trail(application_id)
    if not trail:
        raise HTTPException(status_code=404, detail="Application not found")
    return {"application_id": application_id, "audit_trail": trail}

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Loan Approval AI System"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.FASTAPI_HOST,
        port=settings.FASTAPI_PORT
    )
