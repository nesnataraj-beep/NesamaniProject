import httpx
from config import settings
from models import LoanApplication, ApplicantProfileOutput

class ApplicantProfileAgent:
    """Analyzes applicant profile and employment details."""

    async def analyze(self, application: LoanApplication) -> ApplicantProfileOutput:
        """Analyze applicant profile using MCP server."""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{settings.APPLICANT_DB_URL}/analyze",
                    json={
                        "applicant_id": application.applicant_id,
                        "income": application.income
                    },
                    timeout=settings.AGENT_TIMEOUT
                )
                response.raise_for_status()
                data = response.json()
                return ApplicantProfileOutput(**data)
            except httpx.HTTPError as e:
                raise Exception(f"Applicant Profile Agent error: {str(e)}")
