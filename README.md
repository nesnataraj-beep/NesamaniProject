# Multi-Agent Agentic AI Loan Approval System

A production-grade, distributed microservices-based AI system for automating loan application analysis and decision-making using multiple specialized agents.

## Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│         Streamlit Chatbot UI (Port 8005)            │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│    FastAPI Microservice (Port 8000)                 │
│         Loan Evaluation Endpoints                   │
└────────────────────┬────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────┐
│    LoanOrchestrator - Workflow Orchestration        │
│    (Coordinates Multi-Agent Collaboration)          │
└──────┬──────────┬──────────┬──────────┬─────────────┘
       │          │          │          │
   ┌───▼────┐ ┌───▼────┐ ┌──▼────┐ ┌──▼─────┐
   │ Agent1 │ │ Agent2 │ │Agent3 │ │ Agent4 │
   │Applicant│ │Financial│ │Decision│ │Compliance│
   │Profile │ │ Risk   │ │Synthesis│ │Orchestrator│
   └───┬────┘ └───┬────┘ └──┬────┘ └──┬─────┘
       │          │          │         │
   ┌───▼────┐ ┌───▼────┐ ┌──▼────┐ ┌─▼──────┐
   │MCP:DB  │ │MCP:Risk│ │Claude │ │MCP:    │
   │Server1 │ │Server2 │ │ LLM   │ │Notif   │
   └────────┘ └────────┘ └───────┘ └────────┘
   Port 8001  Port 8002  API       Port 8004
```

## System Components

### 1. **Presentation Layer**
- **Streamlit UI** (`app.py`): Interactive chatbot interface for loan application submission

### 2. **Microservice Layer**
- **FastAPI Server** (`main.py`): REST API endpoints for application processing
- Health checks and audit trail retrieval

### 3. **Orchestration Layer**
- **LoanOrchestrator** (`orchestrator.py`): Coordinates multi-agent workflow
- Manages state and audit trails
- Handles error recovery

### 4. **Agent Layer**
- **Applicant Profile Agent**: Analyzes applicant profile and employment stability
- **Financial Risk Agent**: Evaluates financial risk indicators and anomalies
- **Loan Decision Agent**: Synthesizes analysis using Claude LLM
- **Compliance Orchestrator Agent**: Executes compliance actions

### 5. **Communication Layer (MCP Servers)**
- **Applicant DB** (Port 8001): Profile and employment data analysis
- **Risk Rules DB** (Port 8002): Financial risk calculations
- **Notification System** (Port 8004): Compliance actions and notifications

## Installation

### Prerequisites
- Python 3.10+
- pip
- An Anthropic API key

### Setup

1. **Clone/Navigate to project directory**
```bash
cd /home/ubuntu/Desktop/Jun\ 22\ Latest\ Project
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

## Running the System

### Option 1: Automated Startup (Recommended)

```bash
# Start all services with a single command
chmod +x start_services.sh
./start_services.sh
```

This will:
1. Start MCP Servers (Applicant DB, Risk Rules DB, Notification System)
2. Start FastAPI Microservice
3. Start Streamlit UI

### Option 2: Manual Startup

**Terminal 1 - Start Applicant DB MCP Server**
```bash
python mcp_servers/applicant_db.py
# Runs on http://localhost:8001
```

**Terminal 2 - Start Risk Rules DB MCP Server**
```bash
python mcp_servers/risk_rules_db.py
# Runs on http://localhost:8002
```

**Terminal 3 - Start Notification System MCP Server**
```bash
python mcp_servers/notification_system.py
# Runs on http://localhost:8004
```

**Terminal 4 - Start FastAPI Microservice**
```bash
python main.py
# Runs on http://localhost:8000
```

**Terminal 5 - Start Streamlit UI**
```bash
streamlit run app.py
# Runs on http://localhost:8501
```

## API Endpoints

### Evaluate Loan Application
```
POST /evaluate-loan
Content-Type: application/json

Request Body:
{
    "applicant_id": "APP-2024-001",
    "age": 35,
    "income": 75000,
    "employment_type": "EMP_STABLE",
    "credit_score": 720,
    "loan_amount": 250000,
    "tenure_months": 60,
    "existing_liabilities": 50000,
    "location": "New York",
    "application_timestamp": "2024-06-22T10:30:00"
}

Response:
{
    "application_id": "app-abc123",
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

## Multi-Agent Workflow

### Step 1: Application Submission
- User submits loan application via Streamlit UI
- Data validated and forwarded to FastAPI microservice

### Step 2: Orchestration Begins
- LoanOrchestrator receives application
- Spawns parallel agent workflows

### Step 3: Profile Analysis (Agent 1)
- Applicant Profile Agent queries MCP: ApplicantDB
- Returns income stability, employment risk, and completeness flags

### Step 4: Financial Risk Analysis (Agent 2)
- Financial Risk Agent queries MCP: RiskRulesDB
- Calculates DTI, credit risk, and detects anomalies

### Step 5: Decision Synthesis (Agent 3)
- Loan Decision Agent invokes Claude LLM
- Returns classification and explanation

### Step 6: Compliance & Action (Agent 4)
- Compliance Orchestrator queries MCP: NotificationSystem
- Executes action and generates audit trail

## Decision Criteria

### Approved
- Credit score ≥ 700
- DTI ratio < 0.45
- Stable employment
- No anomalies
- Risk score < 40

### Rejected
- Credit score < 600
- DTI ratio > 0.65
- High employment risk
- Risk score > 80

### Requires Manual Review
- Credit score 600-700
- DTI ratio 0.45-0.65
- Risk score 40-80

## Project Structure

```
loan-approval-system/
├── app.py                          # Streamlit UI
├── main.py                         # FastAPI server
├── config.py                       # Configuration
├── models.py                       # Pydantic models
├── orchestrator.py                 # Multi-agent orchestrator
├── agents/
│   ├── applicant_profile_agent.py
│   ├── financial_risk_agent.py
│   ├── loan_decision_agent.py
│   └── compliance_orchestrator_agent.py
├── mcp_servers/
│   ├── applicant_db.py
│   ├── risk_rules_db.py
│   └── notification_system.py
├── requirements.txt
├── .env.example
├── README.md
└── start_services.sh
```

## Key Features

✅ **Explainable AI**: Each decision includes detailed reasoning  
✅ **Auditable**: Complete audit trail for compliance  
✅ **Scalable**: Microservices architecture  
✅ **Extensible**: Easy to add new agents  
✅ **Resilient**: Error handling and retry mechanisms  

## Technologies

- **Frontend**: Streamlit
- **Backend**: FastAPI
- **Orchestration**: LangGraph, LangChain
- **LLM**: Claude Sonnet 4.6
- **Communication**: MCP, FastMCP
- **Language**: Python 3.10+
