import httpx
from config import settings
from models import LoanApplication, FinancialRiskOutput

class FinancialRiskAgent:
    """Analyzes financial risk indicators and anomalies."""

    async def analyze(self, application: LoanApplication) -> FinancialRiskOutput:
        """Analyze financial risk using MCP server."""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{settings.RISK_RULES_DB_URL}/analyze",
                    json={
                        "credit_score": application.credit_score,
                        "income": application.income,
                        "loan_amount": application.loan_amount,
                        "existing_liabilities": application.existing_liabilities,
                        "age": application.age
                    },
                    timeout=settings.AGENT_TIMEOUT
                )
                response.raise_for_status()
                data = response.json()
                return FinancialRiskOutput(**data)
            except httpx.HTTPError as e:
                raise Exception(f"Financial Risk Agent error: {str(e)}")
