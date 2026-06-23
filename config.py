import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    FASTAPI_HOST = os.getenv("FASTAPI_HOST", "0.0.0.0")
    FASTAPI_PORT = int(os.getenv("FASTAPI_PORT", 8000))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    MODEL = "global.anthropic.claude-sonnet-4-6"

    # Agent configuration
    AGENT_TIMEOUT = 30
    MAX_RETRIES = 3

    # MCP Server URLs
    APPLICANT_DB_URL = "http://localhost:8001"
    RISK_RULES_DB_URL = "http://localhost:8002"
    DECISION_SYNTHESIS_URL = "http://localhost:8003"
    NOTIFICATION_SYSTEM_URL = "http://localhost:8004"

settings = Settings()
