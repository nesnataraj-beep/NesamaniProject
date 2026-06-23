# 🚀 How to Run the Loan Approval System - Executive Summary

## 📌 Overview

You have a **complete, production-ready AI system** for automated loan approvals. This document explains exactly how to run it and see results in the web UI.

**Total Time: 10-15 minutes from start to first loan decision**

---

## 🎯 What You'll Get

After following this guide, you'll have:

✅ **A working AI system** analyzing loan applications  
✅ **A web interface** at http://localhost:8501  
✅ **API endpoints** for programmatic access  
✅ **Complete audit trails** for every decision  
✅ **Explainable decisions** with risk scores and reasoning  

---

## 🏃 Express Setup (8 Steps)

### **Step 1: Open Terminal & Navigate**
```bash
cd /home/ubuntu/Desktop/"Jun 22 Latest Project"
```

### **Step 2: Create Virtual Environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```
**Takes 3-5 minutes. Go grab coffee ☕**

### **Step 4: Configure API Key**
```bash
cp .env.example .env
nano .env  # Add your Anthropic API key
```

**Important:** Get a free key at https://console.anthropic.com/

### **Step 5: Create Logs Directory**
```bash
mkdir -p logs
```

### **Step 6: Make Startup Script Executable**
```bash
chmod +x start_services.sh
```

### **Step 7: Start All Services**
```bash
./start_services.sh
```

**Wait for output showing all services started** ✓

### **Step 8: Open Web UI**

Open your browser to:
```
http://localhost:8501
```

You should see the loan application form!

---

## 💰 Submit a Loan Application

Once the UI loads:

1. **Fill in the form** with sample data:
   - Applicant ID: `APP-2024-001`
   - Age: `35`
   - Annual Income: `$75,000`
   - Employment Type: `EMP_STABLE`
   - Credit Score: `720`
   - Loan Amount: `$250,000`
   - Tenure: `60` months
   - Existing Liabilities: `$50,000`
   - Location: `New York`

2. **Click "🚀 Submit Application"**

3. **Wait 5-10 seconds** for processing

---

## 📊 View the Decision

You'll see a complete decision card with:

### Decision Summary
```
✅ APPROVED
Risk Score: 35.5 / 100
Confidence: 92%
```

### Why It Was Approved
```
Application approved based on strong financial profile with 
stable employment, good credit score, and reasonable debt-to-income ratio.
```

### Key Factors (Click to expand)
- Stable employment with low risk
- Good credit score (720)
- DTI ratio within acceptable range (0.43)

### Audit Trail (Click to expand)
Complete workflow showing:
- Application received
- Profile analyzed
- Risk analyzed
- Decision made
- Compliance action executed

### Case Information (Click to expand)
- Case ID: `case-abc123`
- Processed At: `2024-06-22T10:30:15`

---

## 🔍 View via API (Alternative)

Instead of the web UI, test via command line:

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

Response:
```json
{
  "application_id": "abc123",
  "decision": "Approved",
  "risk_score": 35.5,
  "confidence": 0.92,
  "key_factors": ["Stable employment", "Good credit", "Low DTI"],
  "explanation": "Application approved...",
  "case_id": "case-xyz",
  "timestamp": "2024-06-22T10:30:15",
  "audit_trail": {...}
}
```

---

## 🌐 All Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **Web UI** | http://localhost:8501 | Main application - submit loans |
| **API Docs** | http://localhost:8000/docs | Interactive API testing |
| **API Base** | http://localhost:8000 | REST API endpoint |
| **MCP Servers** | 8001, 8002, 8004 | Agent communication |

---

## 🧪 Test Different Scenarios

### Scenario 1: High Approval Chance
```json
{
  "applicant_id": "HIGHSCORE",
  "age": 40,
  "income": 120000,
  "employment_type": "EMP_STABLE",
  "credit_score": 800,
  "loan_amount": 200000,
  "tenure_months": 60,
  "existing_liabilities": 20000,
  "location": "California"
}
```
**Expected:** Approved with 90%+ confidence

### Scenario 2: Likely Rejection
```json
{
  "applicant_id": "LOWSCORE",
  "age": 22,
  "income": 25000,
  "employment_type": "EMP_CONTRACT",
  "credit_score": 550,
  "loan_amount": 500000,
  "tenure_months": 120,
  "existing_liabilities": 100000,
  "location": "Texas"
}
```
**Expected:** Rejected

### Scenario 3: Manual Review Required
```json
{
  "applicant_id": "BORDERLINE",
  "age": 35,
  "income": 65000,
  "employment_type": "EMP_SELF",
  "credit_score": 680,
  "loan_amount": 350000,
  "tenure_months": 84,
  "existing_liabilities": 90000,
  "location": "Florida"
}
```
**Expected:** Requires Manual Review

---

## ❌ Common Issues & Fixes

### Port Already in Use
```bash
# Kill existing processes
pkill -f python
# Then restart
./start_services.sh
```

### API Key Not Found
```bash
# Check the file
cat .env

# Should show something like:
# ANTHROPIC_API_KEY=sk-aBt0nFTnyW6iWWarrUQLAQ
```

### Services Won't Start
```bash
# Check if ports are available
lsof -i :8000
lsof -i :8501

# If ports taken, kill them
kill -9 <PID>
```

### Can't Access http://localhost:8501
```bash
# Check if service is running
curl http://localhost:8501

# Check logs
tail -f logs/streamlit.log
```

### Claude API Error
```bash
# Verify your API key is valid and has credits
# Visit: https://console.anthropic.com/
```

---

## 📂 Project Structure

```
Jun 22 Latest Project/
├── app.py                         ← Streamlit UI
├── main.py                        ← FastAPI backend
├── orchestrator.py                ← Coordinates agents
├── agents/                        ← 4 specialized agents
│   ├── applicant_profile_agent.py
│   ├── financial_risk_agent.py
│   ├── loan_decision_agent.py
│   └── compliance_orchestrator_agent.py
├── mcp_servers/                   ← MCP servers
│   ├── applicant_db.py
│   ├── risk_rules_db.py
│   └── notification_system.py
├── models.py                      ← Data models
├── config.py                      ← Configuration
├── requirements.txt               ← Dependencies
├── .env.example                   ← Environment template
├── start_services.sh              ← Startup script
├── logs/                          ← Log files
└── [documentation files]
```

---

## 🔄 How It Works (Behind the Scenes)

```
1. You submit a loan application via the web form
                    ↓
2. FastAPI receives the request
                    ↓
3. LoanOrchestrator orchestrates the workflow:
                    ↓
   ┌─────────────────┼─────────────────┐
   ↓                 ↓                 ↓
 Agent 1         Agent 2           Agent 3
 Profile         Risk              Decision
 Analysis        Analysis          (Claude LLM)
   ↓                 ↓                 ↓
 MCP:DB          MCP:Risk          Synthesizes
 (8001)          (8002)            analysis
                                      ↓
                                   Agent 4
                                 Compliance
                                      ↓
                                   MCP:Notify
                                    (8004)
                                      ↓
4. Decision returned to web UI
                    ↓
5. You see: Decision + Risk Score + Confidence + Factors + Audit Trail
```

---

## 📊 Decision Output Example

```
✅ DECISION: Approved

📊 METRICS:
   Risk Score: 35.5 / 100
   Confidence: 92%

💭 REASONING:
   Application approved based on strong financial profile 
   and stable employment history with manageable debt levels.

🔑 KEY FACTORS:
   1. Stable employment with low risk (EMP_STABLE)
   2. Good credit score (720 - above 700 threshold)
   3. DTI ratio 0.43 (below 0.45 acceptable range)
   4. No anomalies detected in application

📋 AUDIT TRAIL:
   [application_received]
   [applicant_profile_analyzed]
   [financial_risk_analyzed]
   [decision_made]
   [compliance_action_executed]

📄 CASE INFO:
   Case ID: case-xyz789
   Timestamp: 2024-06-22T10:30:15Z
```

---

## ✅ Verification Checklist

After running, verify:

- [ ] Virtual environment activated (should see `(venv)` in terminal)
- [ ] All 5 services started (check terminal output)
- [ ] Browser opens to http://localhost:8501 without errors
- [ ] Loan form is visible with all input fields
- [ ] Can submit a loan application
- [ ] Decision appears within 5-10 seconds
- [ ] Decision shows: type, risk score, confidence, factors
- [ ] Audit trail is expandable and shows workflow steps
- [ ] Case ID and timestamp are present
- [ ] API docs load at http://localhost:8000/docs

---

## 🎓 Next Steps

1. **Test multiple scenarios** - Try the 3 test cases above
2. **Review the code** - Look at `agents/` and `orchestrator.py`
3. **Check API docs** - Visit http://localhost:8000/docs
4. **Read full documentation** - See README.md and IMPLEMENTATION_GUIDE.md
5. **Customize rules** - Edit `agents/loan_decision_agent.py` to change logic
6. **Connect real data** - Replace MCP servers with real databases
7. **Deploy to production** - Use Docker or cloud platforms

---

## 📞 Help & Support

| Need | File |
|------|------|
| Quick 5-min setup | QUICK_START.md |
| Detailed runbook | RUNBOOK_COMPLETE_SETUP.md |
| Complete docs | README.md |
| Technical deep dive | IMPLEMENTATION_GUIDE.md |
| Project overview | PROJECT_SUMMARY.md |
| Quick reference | QUICK_REFERENCE_CARD.txt |
| Evaluation report | EVALUATION_REPORT_NESAMANI_NATARAJ.md |

---

## 🎉 Summary

**8 simple commands get you from zero to a working AI loan approval system.**

The system automatically:
- ✅ Analyzes applicant profiles
- ✅ Calculates financial risk
- ✅ Makes intelligent decisions using Claude AI
- ✅ Executes compliance actions
- ✅ Maintains complete audit trails

**All output is visible in the web UI at http://localhost:8501**

---

**Ready? Start with Step 1 above!**

*Last Updated: 2026-06-22*
