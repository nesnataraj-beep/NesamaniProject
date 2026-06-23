# Quick Start Guide - Multi-Agent Loan Approval System

Get the system up and running in 5 minutes.

## Prerequisites
- Python 3.10+
- Anthropic API Key

## 1. Setup Environment (2 minutes)

```bash
# Navigate to project
cd /home/ubuntu/Desktop/"Jun 22 Latest Project"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure API key
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

## 2. Start All Services (1 minute)

```bash
# Make startup script executable (if not already)
chmod +x start_services.sh

# Start all services
./start_services.sh
```

The script will:
- ✅ Start Applicant DB MCP Server on port 8001
- ✅ Start Risk Rules DB MCP Server on port 8002  
- ✅ Start Notification System on port 8004
- ✅ Start FastAPI microservice on port 8000
- ✅ Start Streamlit UI on port 8501

## 3. Access the Application

**Streamlit UI:** http://localhost:8501
**API Docs:** http://localhost:8000/docs

## 4. Test with Sample Application

### Option A: Via Streamlit UI
1. Open http://localhost:8501 in browser
2. Fill in loan application details
3. Click "🚀 Submit Application"
4. View decision and audit trail

### Option B: Via cURL
```bash
curl -X POST http://localhost:8000/evaluate-loan \
  -H "Content-Type: application/json" \
  -d '{
    "applicant_id": "TEST-001",
    "age": 35,
    "income": 75000,
    "employment_type": "EMP_STABLE",
    "credit_score": 720,
    "loan_amount": 250000,
    "tenure_months": 60,
    "existing_liabilities": 50000,
    "location": "New York",
    "application_timestamp": "2024-06-22T10:30:00"
  }'
```

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Kill it if needed
kill -9 <PID>
```

### API Key Error
- Verify `ANTHROPIC_API_KEY` is set in `.env`
- Ensure key is valid and has credits

### MCP Server Connection Errors
- Check all MCP servers are running: `curl http://localhost:8001/health`
- Increase `AGENT_TIMEOUT` in `config.py` if needed

## System Architecture

```
User Interface (Streamlit)
         ↓
FastAPI Microservice (/evaluate-loan)
         ↓
LoanOrchestrator
         ↓
    ┌────┬────┬────┬──────┐
    ↓    ↓    ↓    ↓      ↓
  Agent1 Agent2 Agent3 Agent4
    ↓    ↓    ↓    ↓
   MCP1 MCP2 Claude MCP3
```

## Key Files

| File | Purpose |
|------|---------|
| `app.py` | Streamlit chatbot UI |
| `main.py` | FastAPI REST API |
| `orchestrator.py` | Multi-agent workflow coordinator |
| `agents/` | Individual agent implementations |
| `mcp_servers/` | MCP server implementations |
| `config.py` | Configuration and settings |
| `models.py` | Pydantic data models |

## Next Steps

1. **Customize MCP Servers**: Add real database connections
2. **Add More Decision Rules**: Extend `loan_decision_agent.py`
3. **Deploy to Production**: Containerize with Docker
4. **Monitor Decisions**: Implement logging and dashboards

## Support

- Check `README.md` for detailed documentation
- Review logs in `logs/` directory
- API documentation at `http://localhost:8000/docs`

---

**Status:** All systems operational  
**Last Updated:** 2024-06-22
