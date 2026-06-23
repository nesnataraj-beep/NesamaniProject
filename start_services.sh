#!/bin/bash

set -e

echo "🚀 Starting Multi-Agent Loan Approval System..."
echo ""

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1 ; then
        return 1
    else
        return 0
    fi
}

wait_for_service() {
    local url=$1
    local max_attempts=30
    local attempt=0

    echo -ne "Waiting for $url..."
    while [ $attempt -lt $max_attempts ]; do
        if curl -s "$url" > /dev/null 2>&1; then
            echo -e " ${GREEN}✓${NC}"
            return 0
        fi
        echo -ne "."
        sleep 1
        ((attempt++))
    done
    echo -e " ${YELLOW}⚠ Timeout${NC}"
    return 1
}

python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo -e "${BLUE}Python Version:${NC} $python_version"

if [ -d "venv" ]; then
    echo -e "${BLUE}Activating virtual environment...${NC}"
    source venv/bin/activate
fi

echo -e "${BLUE}Checking dependencies...${NC}"
python3 -c "import streamlit, fastapi, anthropic" 2>/dev/null || {
    echo -e "${YELLOW}Installing dependencies...${NC}"
    pip install -r requirements.txt
}

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}Starting MCP Servers${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

if check_port 8001; then
    echo -e "${GREEN}[1/3]${NC} Starting Applicant DB Server (Port 8001)..."
    python3 mcp_servers/applicant_db.py > logs/applicant_db.log 2>&1 &
    APPLICANT_PID=$!
    wait_for_service "http://localhost:8001/health"
else
    echo -e "${YELLOW}[1/3] Port 8001 already in use, skipping...${NC}"
fi

if check_port 8002; then
    echo -e "${GREEN}[2/3]${NC} Starting Risk Rules DB Server (Port 8002)..."
    python3 mcp_servers/risk_rules_db.py > logs/risk_rules_db.log 2>&1 &
    RISK_PID=$!
    wait_for_service "http://localhost:8002/health"
else
    echo -e "${YELLOW}[2/3] Port 8002 already in use, skipping...${NC}"
fi

if check_port 8004; then
    echo -e "${GREEN}[3/3]${NC} Starting Notification System Server (Port 8004)..."
    python3 mcp_servers/notification_system.py > logs/notification_system.log 2>&1 &
    NOTIF_PID=$!
    wait_for_service "http://localhost:8004/health"
else
    echo -e "${YELLOW}[3/3] Port 8004 already in use, skipping...${NC}"
fi

sleep 2

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}Starting FastAPI Microservice${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

if check_port 8000; then
    echo -e "${GREEN}Starting FastAPI Server (Port 8000)...${NC}"
    python3 main.py > logs/fastapi.log 2>&1 &
    FASTAPI_PID=$!
    wait_for_service "http://localhost:8000/health"
else
    echo -e "${YELLOW}Port 8000 already in use, skipping...${NC}"
fi

sleep 2

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}Starting Streamlit UI${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

if check_port 8501; then
    echo -e "${GREEN}Starting Streamlit UI (Port 8501)...${NC}"
    streamlit run app.py --server.port=8501 > logs/streamlit.log 2>&1 &
    STREAMLIT_PID=$!
else
    echo -e "${YELLOW}Port 8501 already in use, skipping...${NC}"
fi

sleep 2

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}✓ System Started Successfully!${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${BLUE}Services Running:${NC}"
echo -e "  📊 Applicant DB MCP Server    → ${GREEN}http://localhost:8001${NC}"
echo -e "  📈 Risk Rules DB MCP Server   → ${GREEN}http://localhost:8002${NC}"
echo -e "  📬 Notification System        → ${GREEN}http://localhost:8004${NC}"
echo -e "  🔌 FastAPI Microservice       → ${GREEN}http://localhost:8000${NC}"
echo -e "  💬 Streamlit Chatbot UI       → ${GREEN}http://localhost:8501${NC}"
echo ""
echo -e "${YELLOW}Access the application at:${NC}"
echo -e "  🌐 ${GREEN}http://localhost:8501${NC}"
echo ""
echo -e "${YELLOW}Logs:${NC}"
echo -e "  📄 ./logs/applicant_db.log"
echo -e "  📄 ./logs/risk_rules_db.log"
echo -e "  📄 ./logs/notification_system.log"
echo -e "  📄 ./logs/fastapi.log"
echo -e "  📄 ./logs/streamlit.log"
echo ""

cleanup() {
    echo ""
    echo -e "${YELLOW}Shutting down services...${NC}"
    kill $APPLICANT_PID 2>/dev/null || true
    kill $RISK_PID 2>/dev/null || true
    kill $NOTIF_PID 2>/dev/null || true
    kill $FASTAPI_PID 2>/dev/null || true
    kill $STREAMLIT_PID 2>/dev/null || true
    wait $APPLICANT_PID 2>/dev/null || true
    wait $RISK_PID 2>/dev/null || true
    wait $NOTIF_PID 2>/dev/null || true
    wait $FASTAPI_PID 2>/dev/null || true
    wait $STREAMLIT_PID 2>/dev/null || true
    echo -e "${GREEN}✓ All services stopped${NC}"
}

trap cleanup EXIT INT TERM

wait
