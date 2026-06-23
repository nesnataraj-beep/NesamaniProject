# 🚀 Complete Runbook - How to Run the Entire Loan Approval System

**Total Setup Time: 10-15 minutes**

---

## 📋 Prerequisites Check

Before starting, ensure you have:

- ✅ Python 3.10 or higher
- ✅ Anthropic API Key (get one free at https://console.anthropic.com/)
- ✅ At least 2GB free disk space
- ✅ 5 available ports: 8000, 8001, 8002, 8004, 8501
- ✅ Internet connection for Claude API calls

**Check Python version:**
```bash
python3 --version  # Should be 3.10 or higher
```

---

## 🎯 Step 1: Navigate to Project Directory (30 seconds)

```bash
cd /home/ubuntu/Desktop/"Jun 22 Latest Project"
```

Verify you're in the correct directory:
```bash
ls -la | grep -E "app.py|main.py|orchestrator.py|requirements.txt"
```

Expected output should show:
- `app.py` (Streamlit UI)
- `main.py` (FastAPI backend)
- `orchestrator.py` (Multi-agent coordinator)
- `requirements.txt` (Dependencies)

---

## 🐍 Step 2: Create Virtual Environment (1 minute)

**Create the virtual environment:**
```bash
python3 -m venv venv
```

**Activate it:**

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```bash
venv\Scripts\activate.bat
```

**Verify activation** - Your terminal prompt should show `(venv)` prefix:
```bash
which python  # Should show path inside venv
```

---

## 📦 Step 3: Install Dependencies (3-5 minutes)

```bash
pip install -r requirements.txt
```

**This installs:**
- streamlit (1.40.1) - Web UI framework
- fastapi (0.115.0) - REST API framework
- uvicorn (0.30.0) - ASGI server
- pydantic (2.10.3) - Data validation
- anthropic (0.42.0) - Claude API client
- langgraph (0.2.52) - Orchestration
- langchain (0.3.3) - LLM framework
- fastmcp (0.10.2) - MCP servers
- httpx (0.28.0) - Async HTTP client

**Verify installation:**
```bash
pip list | grep -E "streamlit|fastapi|anthropic|langgraph"
```

---

## 🔑 Step 4: Configure API Key (2 minutes)

**Copy the environment template:**
```bash
cp .env.example .env
```

**Edit the .env file:**
```bash
nano .env
# or
vi .env
# or use your preferred editor
```

**Add your Anthropic API Key:**

Replace the placeholder with your actual API key:
```
ANTHROPIC_API_KEY=sk-YOUR_ACTUAL_API_KEY_HERE
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
LOG_LEVEL=INFO
```

**Save the file** (if using nano: Ctrl+X, then Y, then Enter)

**Verify the key is set:**
```bash
cat .env | grep ANTHROPIC_API_KEY
```

---

## 📁 Step 5: Create Logs Directory (10 seconds)

The startup script needs a logs directory:

```bash
mkdir -p logs
```

---

## 🚀 Step 6: Start All Services (3-5 minutes)

**Make the startup script executable:**
```bash
chmod +x start_services.sh
```

**Run the startup script:**
```bash
./start_services.sh
```

**What this script does:**
1. ✅ Starts Applicant DB MCP Server (Port 8001)
2. ✅ Starts Risk Rules DB MCP Server (Port 8002)
3. ✅ Starts Notification System (Port 8004)
4. ✅ Starts FastAPI Microservice (Port 8000)
5. ✅ Starts Streamlit UI (Port 8501)

**Expected output:**
```
🚀 Starting Multi-Agent Loan Approval System...

[1/3] Starting Applicant DB Server (Port 8001)...
Waiting for http://localhost:8001/health... ✓

[2/3] Starting Risk Rules DB Server (Port 8002)...
Waiting for http://localhost:8002/health... ✓

[3/3] Starting Notification System Server (Port 8004)...
Waiting for http://localhost:8004/health... ✓

Starting FastAPI Server (Port 8000)...
Waiting for http://localhost:8000/health... ✓

Starting Streamlit UI (Port 8501)...

✓ System Started Successfully!

Services Running:
  📊 Applicant DB MCP Server    → http://localhost:8001
  📈 Risk Rules DB MCP Server   → http://localhost:8002
  📬 Notification System        → http://localhost:8004
  🔌 FastAPI Microservice       → http://localhost:8000
  💬 Streamlit Chatbot UI       → http://localhost:8501

Access the application at:
  🌐 http://localhost:8501
```

---

## 🌐 Step 7: Access the Streamlit UI (Open in Browser)

**Open this URL in your web browser:**
```
http://localhost:8501
```

**You should see:**
- 💰 AI-Powered Loan Approval System heading
- Two tabs: "Submit Application" and "Application History"
- Loan application form with fields for:
  - Applicant ID
  - Age
  - Annual Income
  - Employment Type
  - Credit Score
  - Loan Amount
  - Tenure (months)
  - Existing Liabilities
  - Location

---

## ✍️ Step 8: Submit a Loan Application

**Fill in the form with sample data:**

| Field | Sample Value |
|-------|---------|
| Applicant ID | APP-2024-001 |
| Age | 35 |
| Annual Income | 75000 |
| Employment Type | EMP_STABLE |
| Credit Score | 720 |
| Loan Amount | 250000 |
| Tenure (months) | 60 |
| Existing Liabilities | 50000 |
| Location | New York |

**Click "🚀 Submit Application" button**

**Wait for processing** (typically 3-10 seconds)

---

## 📊 Step 9: View the Decision Output

You'll see:

### Decision Card
- **Decision:** Approved / Rejected / Requires Manual Review
- **Risk Score:** 0-100 numeric value
- **Confidence:** 0-100% confidence level

### Example Output
```
Decision: Approved
Risk Score: 35.5/100
Confidence: 92%

✅ Decision Explanation:
Application approved based on strong financial profile...

📋 Key Decision Factors:
1. Stable employment with low risk
2. Good credit score (720)
3. DTI ratio within acceptable range (0.43)

🔍 Audit Trail:
{
  "application_received": {...},
  "applicant_profile_analyzed": {...},
  "financial_risk_analyzed": {...},
  "decision_made": {...},
  "compliance_action_executed": {...}
}

📄 Case Information:
Case ID: case-abc123
Processed At: 2024-06-22T10:30:15
```

### Expandable Sections
- **📋 Key Decision Factors** - Click to see detailed factors
- **🔍 Audit Trail** - Click to see complete workflow steps
- **📄 Case Information** - Click to see case ID and timestamp

---

## 🧪 Step 10 (Optional): Test with cURL

If you want to test the API directly without the UI:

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
    "location": "New York"
  }'
```

**Expected Response:**
```json
{
  "application_id": "abc12345",
  "decision": "Approved",
  "risk_score": 35.5,
  "confidence": 0.92,
  "key_factors": [
    "Stable employment with low risk",
    "Good credit score (720)",
    "DTI ratio within acceptable range (0.43)"
  ],
  "explanation": "Application approved based on strong financial profile...",
  "case_id": "case-xyz789",
  "timestamp": "2024-06-22T10:30:15",
  "audit_trail": {
    "application_received": {...},
    "applicant_profile_analyzed": {...},
    "financial_risk_analyzed": {...},
    "decision_made": {...},
    "compliance_action_executed": {...}
  }
}
```

---

## 🔍 Step 11: Access API Documentation

**FastAPI Swagger UI:**
```
http://localhost:8000/docs
```

Here you can:
- View all API endpoints
- See request/response schemas
- Test API calls directly from the browser
- View detailed error responses

---

## 📊 System Architecture Diagram

```
┌─────────────────────────────────────────┐
│      Streamlit Chatbot UI               │
│      (http://localhost:8501)            │
└────────────────────┬────────────────────┘
                     │ HTTP Request
                     ↓
┌─────────────────────────────────────────┐
│   FastAPI Microservice                  │
│   (http://localhost:8000/evaluate-loan) │
└────────────────────┬────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────┐
│   LoanOrchestrator (Workflow Manager)   │
└──────┬──────────┬──────────┬────────────┘
       │          │          │
   ┌───▼────┐ ┌───▼────┐ ┌──▼────┐ ┌───────┐
   │ Agent1 │ │ Agent2 │ │Agent3 │ │Agent4 │
   │Profile │ │ Risk   │ │Decision│ │Compli.│
   └───┬────┘ └───┬────┘ └──┬────┘ └───┬───┘
       │          │         │          │
   ┌───▼────┐ ┌───▼────┐    │      ┌───▼────┐
   │MCP:DB  │ │MCP:Risk│ Claude  │MCP:    │
   │:8001   │ │:8002   │ LLM API │Notif:  │
   └────────┘ └────────┘         │8004    │
                              └────────┘
```

---

## 🔧 Troubleshooting Guide

### Issue 1: "Port Already in Use"
```bash
# Find which process is using the port
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or kill all Python processes
pkill -f python
```

### Issue 2: "ANTHROPIC_API_KEY not found"
```bash
# Verify .env file exists and has the key
cat .env

# Make sure the key is valid (starts with sk-)
grep ANTHROPIC_API_KEY .env
```

### Issue 3: "ModuleNotFoundError: No module named..."
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Verify installation
pip list | grep streamlit
```

### Issue 4: "Connection refused" when accessing UI
```bash
# Check if all services are running
curl http://localhost:8501/health
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8004/health

# Check logs for errors
tail -f logs/streamlit.log
tail -f logs/fastapi.log
tail -f logs/risk_rules_db.log
```

### Issue 5: "Timeout waiting for service"
```bash
# Increase timeout in start_services.sh
# Edit the max_attempts variable from 30 to 60

# Or start services individually
python3 mcp_servers/risk_rules_db.py &
python3 mcp_servers/notification_system.py &
python3 main.py &
streamlit run app.py --server.port=8501 &
```

### Issue 6: "Claude API Error"
```bash
# Check your API key is valid and has credits
# Visit: https://console.anthropic.com/

# Try a simple test
curl -X POST https://api.anthropic.com/v1/messages \
  -H "x-api-key: sk-YOUR_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model": "claude-opus-4-1", "max_tokens": 100, "messages": [{"role": "user", "content": "Hi"}]}'
```

---

## 📊 Testing Sample Scenarios

### Scenario 1: Likely Approval
```json
{
  "applicant_id": "APPROVED-001",
  "age": 40,
  "income": 100000,
  "employment_type": "EMP_STABLE",
  "credit_score": 780,
  "loan_amount": 200000,
  "tenure_months": 60,
  "existing_liabilities": 30000,
  "location": "New York"
}
```

### Scenario 2: Likely Rejection
```json
{
  "applicant_id": "REJECTED-001",
  "age": 28,
  "income": 30000,
  "employment_type": "EMP_CONTRACT",
  "credit_score": 550,
  "loan_amount": 500000,
  "tenure_months": 120,
  "existing_liabilities": 100000,
  "location": "California"
}
```

### Scenario 3: Requires Manual Review
```json
{
  "applicant_id": "REVIEW-001",
  "age": 35,
  "income": 60000,
  "employment_type": "EMP_SELF",
  "credit_score": 680,
  "loan_amount": 300000,
  "tenure_months": 84,
  "existing_liabilities": 80000,
  "location": "Texas"
}
```

---

## 🛑 Stopping All Services

When you're done, stop all services gracefully:

```bash
# The script will catch Ctrl+C and clean up
# In the terminal running ./start_services.sh:
Ctrl+C

# Or manually kill all services:
pkill -f "python3.*app.py"
pkill -f "streamlit"
pkill -f "fastapi"
```

---

## 📋 Quick Reference - All Endpoints

| Endpoint | Method | URL | Purpose |
|----------|--------|-----|---------|
| Submit Loan | POST | http://localhost:8000/evaluate-loan | Evaluate loan application |
| Get Audit Trail | GET | http://localhost:8000/audit/{app_id} | Retrieve decision audit trail |
| Health Check | GET | http://localhost:8000/health | API health status |
| Streamlit UI | - | http://localhost:8501 | Web interface |
| API Docs | - | http://localhost:8000/docs | Interactive API documentation |
| Applicant DB | GET | http://localhost:8001/health | MCP server 1 status |
| Risk Rules DB | GET | http://localhost:8002/health | MCP server 2 status |
| Notification | GET | http://localhost:8004/health | MCP server 3 status |

---

## 📝 Log Files Location

```
logs/
├── applicant_db.log          # Applicant DB server logs
├── risk_rules_db.log         # Risk Rules DB server logs
├── notification_system.log   # Notification system logs
├── fastapi.log               # FastAPI server logs
└── streamlit.log             # Streamlit UI logs
```

**View logs in real-time:**
```bash
tail -f logs/fastapi.log
tail -f logs/streamlit.log
```

---

## ✅ Success Checklist

- [ ] Python 3.10+ installed
- [ ] Anthropic API key obtained
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] .env file configured with API key
- [ ] logs directory created
- [ ] start_services.sh executed successfully
- [ ] All 5 services started (check terminal output)
- [ ] http://localhost:8501 accessible in browser
- [ ] Loan application form visible
- [ ] Sample application submitted successfully
- [ ] Decision displayed with risk score and factors
- [ ] Audit trail visible in expandable section

---

## 🎓 Next Steps After Running

1. **Test Different Scenarios** - Try the three test cases above
2. **Review Audit Trails** - Check the detailed workflow steps
3. **Access API Docs** - Visit http://localhost:8000/docs
4. **Customize Decision Rules** - Edit `agents/loan_decision_agent.py`
5. **Connect Real Databases** - Replace MCP servers with real data sources
6. **Deploy to Production** - Use Docker or cloud platforms

---

## 📞 Support Resources

- **README.md** - Comprehensive technical documentation
- **IMPLEMENTATION_GUIDE.md** - Deep dive into architecture
- **PROJECT_SUMMARY.md** - Project overview and features
- **API Docs** - http://localhost:8000/docs
- **Log Files** - Check `logs/` directory for troubleshooting

---

**Last Updated:** 2026-06-22  
**Status:** Complete and Ready to Run ✅

