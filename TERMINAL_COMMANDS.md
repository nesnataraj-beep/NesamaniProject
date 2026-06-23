# 🖥️ Exact Terminal Commands to Run the System

## Copy & Paste These Commands in Order

---

## Step 1: Navigate to Project Directory
```bash
cd /home/ubuntu/Desktop/"Jun 22 Latest Project"
```

---

## Step 2: Create Virtual Environment
```bash
python3 -m venv venv
```

---

## Step 3: Activate Virtual Environment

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

---

## Step 4: Install All Dependencies
```bash
pip install -r requirements.txt
```

**⏱️ This takes 3-5 minutes. Wait for it to complete.**

---

## Step 5: Set Up Environment Configuration
```bash
cp .env.example .env
```

---

## Step 6: Edit .env File to Add Your API Key
```bash
nano .env
```

**Then:**
1. Find the line: `ANTHROPIC_API_KEY=sk-aBt0nFTnyW6iWWarrUQLAQ`
2. Replace with your actual key from https://console.anthropic.com/
3. Save: Press `Ctrl+X`, then `Y`, then `Enter`

**Alternative editors if nano doesn't work:**
```bash
vi .env
# or
code .env
# or
gedit .env
```

---

## Step 7: Create Logs Directory
```bash
mkdir -p logs
```

---

## Step 8: Make Startup Script Executable
```bash
chmod +x start_services.sh
```

---

## Step 9: START ALL SERVICES (This is the Main Command!)
```bash
./start_services.sh
```

**⏱️ This takes 3-5 minutes to start all services. Wait for the output to show all services are running.**

**Expected output:**
```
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

## Step 10: Open Browser and Access the UI

**Open a NEW terminal/browser window and visit:**
```
http://localhost:8501
```

---

## 🎯 What You'll See in the Browser

### The Web Form Will Load:
```
💰 AI-Powered Loan Approval System

📋 Enter Loan Application Details

Applicant ID: [text box]
Age: [number box]
Annual Income: [number box]
Employment Type: [dropdown]
Credit Score: [number box]
Loan Amount Requested: [number box]
Tenure (Months): [number box]
Existing Liabilities: [number box]
Location: [dropdown]

[🚀 Submit Application] Button
```

---

## Step 11: Fill in Sample Data & Submit

**Fill the form with this sample data:**

| Field | Value |
|-------|-------|
| Applicant ID | APP-2024-001 |
| Age | 35 |
| Annual Income | 75000 |
| Employment Type | EMP_STABLE |
| Credit Score | 720 |
| Loan Amount Requested | 250000 |
| Tenure (Months) | 60 |
| Existing Liabilities | 50000 |
| Location | New York |

**Then click:** 🚀 Submit Application

---

## Step 12: Wait for Processing (5-10 seconds)

You'll see:
```
⏳ Processing loan application...
✅ Application processed successfully!
```

---

## Step 13: View the Final Output

You'll see a complete decision card:

```
✅ APPROVED
Risk Score: 35.5/100
Confidence: 92%

💭 Decision Explanation:
Application approved based on strong financial profile with 
stable employment, good credit score, and reasonable debt-to-income ratio.

📋 Key Decision Factors (Click to expand):
1. Stable employment with low risk
2. Good credit score (720)
3. DTI ratio within acceptable range (0.43)

🔍 Audit Trail (Click to expand):
   • Application Received: 2024-06-22T10:30:00Z
   • Applicant Profile Analyzed: 2024-06-22T10:30:02Z
   • Financial Risk Analyzed: 2024-06-22T10:30:04Z
   • Decision Made: 2024-06-22T10:30:06Z
   • Compliance Action Executed: 2024-06-22T10:30:08Z

📄 Case Information (Click to expand):
   Case ID: case-abc123xyz
   Processed At: 2024-06-22T10:30:08Z
```

---

## 🧪 (OPTIONAL) Test via API Instead of UI

**In another terminal, run:**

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

**You'll get JSON response:**
```json
{
  "application_id": "abc123",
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

## ✅ Summary: All Commands at Once (Copy & Paste)

```bash
cd /home/ubuntu/Desktop/"Jun 22 Latest Project"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
nano .env
mkdir -p logs
chmod +x start_services.sh
./start_services.sh
```

Then open: **http://localhost:8501**

---

## 🛑 Stopping the System

When you're done, stop all services:

**In the terminal where you ran `./start_services.sh`:**
```bash
Ctrl+C
```

The script will clean up and stop all services automatically.

---

## ⚡ Quick Reference

| Task | Command |
|------|---------|
| Navigate to project | `cd /home/ubuntu/Desktop/"Jun 22 Latest Project"` |
| Create venv | `python3 -m venv venv` |
| Activate venv | `source venv/bin/activate` |
| Install packages | `pip install -r requirements.txt` |
| Configure API key | `nano .env` |
| Create logs folder | `mkdir -p logs` |
| Make script executable | `chmod +x start_services.sh` |
| **START EVERYTHING** | `./start_services.sh` |
| Open UI in browser | `http://localhost:8501` |
| View API docs | `http://localhost:8000/docs` |
| Stop services | `Ctrl+C` in the terminal |

---

## 📊 Expected Timeline

- Read this file: **2 minutes**
- Run commands 1-8: **20-30 minutes total**
- First system start: **3-5 minutes**
- Submit first loan: **2 minutes**
- See first decision: **5-10 seconds**

**Total: 30-50 minutes from start to first decision ✅**

---

## 🎉 You're Ready!

Copy the commands above and start in your terminal now!

The system will automatically start all services and give you a working AI loan approval system.

**Questions? Check:**
- `RUNBOOK_COMPLETE_SETUP.md` - Detailed troubleshooting
- `HOW_TO_RUN_SUMMARY.md` - Complete overview
- `QUICK_REFERENCE_CARD.txt` - Quick commands
