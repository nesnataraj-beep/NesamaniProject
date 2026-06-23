#!/usr/bin/env python3
"""Test script for Loan Approval API"""

import requests
import json
from datetime import datetime

API_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint."""
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"✓ Health check: {response.json()}")
        return True
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return False

def test_loan_evaluation():
    """Test loan evaluation endpoint."""
    print("\nTesting loan evaluation endpoint...")
    
    application = {
        "applicant_id": "TEST-2024-001",
        "age": 35,
        "income": 75000,
        "employment_type": "EMP_STABLE",
        "credit_score": 720,
        "loan_amount": 250000,
        "tenure_months": 60,
        "existing_liabilities": 50000,
        "location": "New York",
        "application_timestamp": datetime.utcnow().isoformat()
    }
    
    try:
        response = requests.post(
            f"{API_URL}/evaluate-loan",
            json=application,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        
        print(f"✓ Application evaluated successfully")
        print(f"\n  Decision: {result['decision']}")
        print(f"  Risk Score: {result['risk_score']}/100")
        print(f"  Confidence: {result['confidence']:.1%}")
        print(f"  Application ID: {result['application_id']}")
        print(f"  Case ID: {result['case_id']}")
        print(f"\n  Explanation: {result['explanation']}")
        print(f"\n  Key Factors:")
        for factor in result['key_factors']:
            print(f"    - {factor}")
        
        return result['application_id']
    except Exception as e:
        print(f"✗ Loan evaluation failed: {e}")
        return None

def test_audit_trail(application_id):
    """Test audit trail retrieval."""
    if not application_id:
        print("Skipping audit trail test (no application ID)")
        return
    
    print(f"\nTesting audit trail retrieval...")
    try:
        response = requests.get(f"{API_URL}/audit/{application_id}")
        response.raise_for_status()
        result = response.json()
        
        print(f"✓ Audit trail retrieved")
        print(f"\n  Steps:")
        for step, details in result['audit_trail'].items():
            print(f"    - {step}: {details}")
    except Exception as e:
        print(f"✗ Audit trail retrieval failed: {e}")

def test_mcp_servers():
    """Test MCP server connectivity."""
    print("\nTesting MCP server connectivity...")
    
    servers = [
        ("Applicant DB", "http://localhost:8001/health"),
        ("Risk Rules DB", "http://localhost:8002/health"),
        ("Notification System", "http://localhost:8004/health"),
    ]
    
    for name, url in servers:
        try:
            response = requests.get(url, timeout=5)
            print(f"✓ {name}: {response.json()['status']}")
        except Exception as e:
            print(f"✗ {name}: {e}")

def main():
    print("=" * 60)
    print("Multi-Agent Loan Approval System - API Test Suite")
    print("=" * 60)
    
    test_mcp_servers()
    
    if test_health():
        app_id = test_loan_evaluation()
        test_audit_trail(app_id)
    
    print("\n" + "=" * 60)
    print("Test suite completed")
    print("=" * 60)

if __name__ == "__main__":
    main()
