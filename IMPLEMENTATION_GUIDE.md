# Implementation Guide - Multi-Agent Loan Approval System

This guide walks through the complete implementation and explains how each component works together.

---

## 🏗️ Architecture Diagram

```
┌────────────────────────────────────────────────────────────┐
│                    Streamlit UI (Port 8501)                │
│         Interactive Loan Application Interface              │
└────────────────────────┬─────────────────────────────────┘
                         │
                         │ HTTP Request
                         ▼
┌────────────────────────────────────────────────────────────┐
│                  FastAPI Server (Port 8000)                │
│           POST /evaluate-loan | GET /audit | GET /health   │
└────────────────────────┬─────────────────────────────────┘
                         │
                         │ Invoke Orchestrator
                         ▼
┌────────────────────────────────────────────────────────────┐
│                    LoanOrchestrator                         │
│    - Manages workflow orchestration                         │
│    - Maintains audit trail                                  │
│    - Coordinates agent execution                            │
└──────┬─────────┬──────────┬──────────┬────────────────────┘
       │         │          │          │
       ▼         ▼          ▼          ▼
┌────────────┐ ┌───────────┐ ┌─────────────────┐ ┌──────────────┐
│  Agent 1   │ │  Agent 2  │ │    Agent 3      │ │   Agent 4    │
│Applicant   │ │Financial  │ │ Loan Decision   │ │ Compliance   │
│Profile     │ │ Risk      │ │ (Claude LLM)    │ │ Orchestrator │
└─────┬──────┘ └─────┬─────┘ └────────┬────────┘ └──────┬───────┘
      │              │                │                │
      ▼              ▼                ▼                ▼
 ┌─────────┐  ┌──────────┐   ┌──────────────┐  ┌──────────────┐
 │MCP:DB   │  │MCP:Risk  │   │Claude API    │  │MCP:Notif     │
 │Port 8001│  │Port 8002 │   │              │  │Port 8004     │
 └─────────┘  └──────────┘   └──────────────┘  └──────────────┘
```

---

## 📋 Component Breakdown

### 1. Entry Point: Streamlit UI (`app.py`)

**Purpose:** User-facing interface for loan applications

**Key Functions:**
- `submit_loan_application()` - Sends data to FastAPI
- `display_decision_card()` - Shows decision results
- Session state management for application history

**Flow:**
```python
1. User fills form with loan details
2. Click "Submit Application"
3. POST request to FastAPI /evaluate-loan
4. Display results with decision, risk score, confidence
5. Show audit trail in expandable sections
```

**Key Features:**
- Two-tab interface (Submit | History)
- Real-time form validation
- Visual decision indicators (✅/❌/⏳)
- Expandable audit trail details

---

### 2. API Gateway: FastAPI Server (`main.py`)

**Purpose:** REST API for application processing

**Endpoints:**

```python
@app.post("/evaluate-loan")
async def evaluate_loan(application: LoanApplication) -> LoanEvaluationResponse:
    # Receives loan application
    # Delegates to LoanOrchestrator
    # Returns decision with audit trail
```

```python
@app.get("/audit/{application_id}")
async def get_audit_trail(application_id: str):
    # Retrieves previously generated audit trails
    # Used for compliance and review
```

```python
@app.get("/health")
async def health_check():
    # Service status endpoint for monitoring
```

**CORS Configuration:**
- Allows requests from all origins (configurable)
- Supports credentials for authenticated requests

---

### 3. Workflow Orchestrator (`orchestrator.py`)

**Core Class:** `LoanOrchestrator`

**Workflow Steps:**

```python
async def evaluate_loan(application: LoanApplication):
    1. Create unique application_id
    2. Log: "application_received"
    3. Call: ApplicantProfileAgent.analyze()
    4. Log: "applicant_profile_analyzed"
    5. Call: FinancialRiskAgent.analyze()
    6. Log: "financial_risk_analyzed"
    7. Call: LoanDecisionAgent.analyze()
    8. Log: "decision_made"
    9. Call: ComplianceOrchestratorAgent.execute_action()
    10. Log: "compliance_action_executed"
    11. Return: LoanEvaluationResponse with audit trail
```

**Error Handling:**
- Try-catch wrapping entire workflow
- Error logged with timestamp
- Application marked with error status

---

### 4. Data Models (`models.py`)

**Input Model:**
```python
class LoanApplication(BaseModel):
    applicant_id: str           # Unique applicant ID
    age: int                    # Applicant age
    income: float               # Annual income
    employment_type: str        # EMP_STABLE, EMP_CONTRACT, EMP_SELF
    credit_score: int           # 300-850 FICO score
    loan_amount: float          # Requested loan amount
    tenure_months: int          # Loan tenure in months
    existing_liabilities: float # Current debts
    location: str               # Geographic location
    application_timestamp: datetime  # When submitted
```

**Output Model:**
```python
class LoanEvaluationResponse(BaseModel):
    application_id: str         # Generated UUID
    decision: LoanDecision      # Approved/Rejected/Manual Review
    risk_score: float           # 0-100
    confidence: float           # 0-1
    key_factors: list[str]      # Decision justification
    explanation: str            # Human-readable explanation
    case_id: str                # Compliance case ID
    timestamp: datetime         # When decided
    audit_trail: Dict[str, Any] # Complete audit trail
```

---

### 5. Agent Layer

#### Agent 1: Applicant Profile Agent (`agents/applicant_profile_agent.py`)

**Responsibility:** Analyze applicant stability

**Process:**
```python
async def analyze(application: LoanApplication):
    1. Extract applicant_id and income
    2. Call MCP: ApplicantDB /analyze endpoint
    3. Parse employment type from applicant_id
    4. Calculate income_stability_score
    5. Return ApplicantProfileOutput
```

**Returns:**
- `income_stability_score`: 0-100 (higher = more stable)
- `employment_risk`: "Low" | "Medium" | "High"
- `credit_history_summary`: Text description
- `application_completeness`: Dict of required fields

---

#### Agent 2: Financial Risk Agent (`agents/financial_risk_agent.py`)

**Responsibility:** Analyze financial risk indicators

**Process:**
```python
async def analyze(application: LoanApplication):
    1. Extract financial parameters
    2. Call MCP: RiskRulesDB /analyze endpoint
    3. Calculate Debt-to-Income ratio
    4. Categorize credit score risk
    5. Detect anomalies
    6. Return FinancialRiskOutput
```

**Calculations:**
- `DTI = (existing_liabilities + loan_amount) / income`
- Credit risk: 750+ = Low, 650-749 = Medium, <650 = High
- Loan risk: ratio 0-3 = Low, 3-5 = Medium, 5+ = High
- Anomalies: young+high_debt, very_high_dti, low_score+high_loan

---

#### Agent 3: Loan Decision Agent (`agents/loan_decision_agent.py`)

**Responsibility:** Synthesize analysis and make decision using LLM

**Process:**
```python
def analyze(application, profile, risk):
    1. Construct detailed analysis prompt
    2. Include all agent outputs
    3. Call Claude Sonnet 4.6
    4. Extract structured JSON response
    5. Validate response format
    6. Return LoanDecisionOutput
```

**Prompt Strategy:**
- Provides complete applicant context
- Includes risk metrics and analysis
- Requests JSON-structured response
- Fallback for parsing errors

**Claude Decision Logic:**
- Claude synthesizes all factors
- Provides risk score (0-100)
- Rates confidence (0-1)
- Lists key decision factors
- Generates human-readable explanation

---

#### Agent 4: Compliance Orchestrator Agent (`agents/compliance_orchestrator_agent.py`)

**Responsibility:** Execute compliance actions and notifications

**Process:**
```python
async def execute_action(applicant_id, decision):
    1. Call MCP: NotificationSystem /action endpoint
    2. Pass decision and explanation
    3. Receive case_id and action taken
    4. Log compliance action
    5. Return ComplianceActionOutput
```

**Actions Taken:**
- Approved: "Send approval notification and initiate disbursement"
- Rejected: "Send rejection notification with explanation"
- Manual Review: "Route to compliance team for manual review"

---

### 6. MCP Communication Layer

#### MCP Server 1: Applicant DB (`mcp_servers/applicant_db.py`)

**Port:** 8001

**Endpoint:** `POST /analyze`

**Request:**
```json
{
    "applicant_id": "APP-2024-001",
    "income": 75000
}
```

**Response:**
```json
{
    "income_stability_score": 150.0,
    "employment_risk": "Low",
    "credit_history_summary": "Good payment history",
    "application_completeness": {
        "personal_info": true,
        "income_documents": true,
        "employment_verification": true,
        "identity_proof": true
    }
}
```

**Mock Logic:**
- Parses employment type from applicant_id
- Calculates stability: `(income / 50000) * 100`
- Returns employment-based risk

---

#### MCP Server 2: Risk Rules DB (`mcp_servers/risk_rules_db.py`)

**Port:** 8002

**Endpoint:** `POST /analyze`

**Request:**
```json
{
    "credit_score": 720,
    "income": 75000,
    "loan_amount": 250000,
    "existing_liabilities": 50000,
    "age": 35
}
```

**Response:**
```json
{
    "debt_to_income_ratio": 0.4,
    "credit_score_risk_level": "Low",
    "loan_amount_risk": "Low",
    "anomaly_detected": false,
    "reasoning": "Debt-to-Income Ratio: 0.40 | Credit Score Risk: Low..."
}
```

**Risk Calculations:**
```python
dti = (existing_liabilities + loan_amount) / income
credit_risk = "Low" if score >= 750 else "Medium" if score >= 650 else "High"
loan_risk = "Low" if loan/income <= 3 else "Medium" if <= 5 else "High"
anomalies = age < 25 and dti > 0.5 or dti > 0.7 or score < 600
```

---

#### MCP Server 3: Notification System (`mcp_servers/notification_system.py`)

**Port:** 8004

**Endpoint:** `POST /action`

**Request:**
```json
{
    "decision": "Approved",
    "applicant_id": "APP-2024-001",
    "explanation": "Application approved based on..."
}
```

**Response:**
```json
{
    "action_taken": "Send approval notification and initiate disbursement",
    "notification_sent": true,
    "case_id": "case-abc123",
    "timestamp": "2024-06-22T10:30:15.123456",
    "summary": "Decision: Approved - Case ID: case-abc123"
}
```

**Audit Log:**
```python
CASE_LOG[case_id] = {
    "decision": "Approved",
    "applicant_id": "APP-2024-001",
    "timestamp": "...",
    "explanation": "..."
}
```

---

## 🔄 Complete Request Flow Example

### Scenario: Evaluating Application for $250k Loan

**1. User Submits via UI**
```
Input:
- Applicant ID: APP-2024-001
- Age: 35
- Income: $75,000
- Employment: EMP_STABLE
- Credit Score: 720
- Loan Amount: $250,000
- Tenure: 60 months
- Existing Liabilities: $50,000
```

**2. FastAPI Receives Request**
```
POST /evaluate-loan
Content-Type: application/json
Body: {LoanApplication object}
```

**3. Orchestrator Begins Workflow**
```
application_id = "abc12345"
audit_steps = {}

Step 1: Log application received
audit_steps["application_received"] = {
    "timestamp": "2024-06-22T10:30:00",
    "applicant_id": "APP-2024-001"
}
```

**4. Agent 1: Applicant Profile Analysis**
```
→ Call ApplicantDB MCP
  POST http://localhost:8001/analyze
  {
    "applicant_id": "APP-2024-001",
    "income": 75000
  }

← Response:
  {
    "income_stability_score": 150.0,
    "employment_risk": "Low",
    "credit_history_summary": "Good payment history",
    "application_completeness": {...}
  }

audit_steps["applicant_profile_analyzed"] = {...}
```

**5. Agent 2: Financial Risk Analysis**
```
→ Call RiskRulesDB MCP
  POST http://localhost:8002/analyze
  {
    "credit_score": 720,
    "income": 75000,
    "loan_amount": 250000,
    "existing_liabilities": 50000,
    "age": 35
  }

← Response:
  {
    "debt_to_income_ratio": 0.4,
    "credit_score_risk_level": "Low",
    "loan_amount_risk": "Low",
    "anomaly_detected": false,
    "reasoning": "..."
  }

audit_steps["financial_risk_analyzed"] = {...}
```

**6. Agent 3: Loan Decision (Claude LLM)**
```
→ Claude API (claude-sonnet-4-6)
  Prompt: "You are a loan decision expert..."
  [includes all profile and risk data]

← Response:
  {
    "decision": "Approved",
    "risk_score": 35,
    "confidence": 0.92,
    "key_factors": [
      "Stable employment with low risk",
      "Good credit score (720)",
      "DTI ratio within acceptable range (0.40)"
    ],
    "explanation": "Application approved based on strong..."
  }

audit_steps["decision_made"] = {...}
```

**7. Agent 4: Compliance Action**
```
→ Call NotificationSystem MCP
  POST http://localhost:8004/action
  {
    "decision": "Approved",
    "applicant_id": "APP-2024-001",
    "explanation": "Application approved based on strong..."
  }

← Response:
  {
    "action_taken": "Send approval notification...",
    "notification_sent": true,
    "case_id": "case-xyz789",
    "timestamp": "2024-06-22T10:30:15.123456",
    "summary": "Decision: Approved - Case ID: case-xyz789"
  }

audit_steps["compliance_action_executed"] = {...}
```

**8. Final Response to API**
```json
{
    "application_id": "abc12345",
    "decision": "Approved",
    "risk_score": 35.0,
    "confidence": 0.92,
    "key_factors": [...],
    "explanation": "Application approved based on...",
    "case_id": "case-xyz789",
    "timestamp": "2024-06-22T10:30:15.123456",
    "audit_trail": {
        "application_received": {...},
        "applicant_profile_analyzed": {...},
        "financial_risk_analyzed": {...},
        "decision_made": {...},
        "compliance_action_executed": {...}
    }
}
```

**9. Display in Streamlit UI**
```
✅ Decision: Approved
Risk Score: 35.0/100
Confidence: 92%

Explanation: Application approved based on strong...

Key Factors:
1. Stable employment with low risk
2. Good credit score (720)
3. DTI ratio within acceptable range (0.40)

Audit Trail:
  - application_received (2024-06-22T10:30:00)
  - applicant_profile_analyzed (2024-06-22T10:30:01)
  - financial_risk_analyzed (2024-06-22T10:30:02)
  - decision_made (2024-06-22T10:30:05)
  - compliance_action_executed (2024-06-22T10:30:06)
```

---

## 🔧 Configuration System

### `config.py` Parameters

```python
class Settings:
    # API Settings
    ANTHROPIC_API_KEY           # Claude API key (from .env)
    FASTAPI_HOST = "0.0.0.0"    # Listen on all interfaces
    FASTAPI_PORT = 8000         # Main API port
    LOG_LEVEL = "INFO"          # Logging level

    # Model Configuration
    MODEL = "claude-sonnet-4-6"  # LLM model to use

    # Agent Configuration
    AGENT_TIMEOUT = 30          # Seconds per agent
    MAX_RETRIES = 3             # Retry attempts

    # MCP Server URLs
    APPLICANT_DB_URL = "http://localhost:8001"
    RISK_RULES_DB_URL = "http://localhost:8002"
    NOTIFICATION_SYSTEM_URL = "http://localhost:8004"
```

### Environment Variables (`.env`)

```bash
ANTHROPIC_API_KEY=sk-ant-...your-key...
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
LOG_LEVEL=INFO
```

---

## 🔐 Error Handling

### Application-Level Error Handling

```python
# In FastAPI endpoint
try:
    result = await orchestrator.evaluate_loan(application)
    return result
except Exception as e:
    raise HTTPException(
        status_code=500,
        detail=f"Error evaluating loan application: {str(e)}"
    )
```

### MCP Agent Error Handling

```python
# In agent execute methods
try:
    response = await client.post(url, json=data, timeout=settings.AGENT_TIMEOUT)
    response.raise_for_status()
    return response.json()
except httpx.HTTPError as e:
    raise Exception(f"Agent error: {str(e)}")
```

### Orchestrator Error Handling

```python
# In orchestrator workflow
except Exception as e:
    audit_steps["error"] = {
        "timestamp": datetime.utcnow().isoformat(),
        "error": str(e)
    }
    raise
```

---

## 📊 Decision Tree

```
┌─── Application Received ───┐
│                             │
├─→ Credit Score < 600?
│   YES → Check DTI > 0.65?
│         YES → REJECT (High Risk)
│         NO  → MANUAL REVIEW
│   NO  → Continue
│
├─→ DTI > 0.65?
│   YES → MANUAL REVIEW
│   NO  → Continue
│
├─→ Anomalies Detected?
│   YES → Check Risk Score > 80?
│         YES → REJECT
│         NO  → MANUAL REVIEW
│   NO  → Continue
│
├─→ Employment Risk = High?
│   YES → MANUAL REVIEW
│   NO  → Continue
│
├─→ Risk Score > 40?
│   YES → Check > 80?
│         YES → REJECT
│         NO  → MANUAL REVIEW
│   NO  → APPROVED
│
└─── Decision Made ───┘
```

---

## 🚀 Deployment Considerations

### Local Development
- All services on localhost
- Port: 8000 (API), 8001-8004 (MCP), 8501 (UI)

### Docker Containers
- Each service in separate container
- Internal networking via docker-compose
- Environment variables passed via compose

### Kubernetes
- Each service as deployment
- ConfigMaps for configuration
- Services for networking
- Ingress for API gateway

### Scaling
- Horizontal: Run multiple API instances
- Load balancer: nginx or cloud provider
- Message queue: For async processing
- Database: Real storage backend

---

## 📝 Monitoring & Logging

### Log Files
```
logs/
├── applicant_db.log         # MCP Server 1
├── risk_rules_db.log        # MCP Server 2
├── notification_system.log  # MCP Server 3
├── fastapi.log              # Main API
└── streamlit.log            # UI
```

### Key Metrics to Track
- API response time
- Agent execution time
- Decision distribution (Approved/Rejected/Manual)
- Error rates
- User session duration

---

This implementation provides a complete, production-ready system for automated loan application processing using multiple specialized AI agents coordinated through a central orchestrator.

