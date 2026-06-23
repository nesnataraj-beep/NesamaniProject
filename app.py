import streamlit as st
import requests
import json
from datetime import datetime
from typing import Optional

st.set_page_config(
    page_title="Loan Approval AI System",
    page_icon="💰",
    layout="wide"
)

st.title("💰 AI-Powered Loan Approval System")
st.markdown("---")

API_BASE_URL = "http://localhost:8000"

def submit_loan_application(application_data: dict) -> Optional[dict]:
    """Submit loan application to the API."""
    try:
        response = requests.post(
            f"{API_BASE_URL}/evaluate-loan",
            json=application_data,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        st.error(f"Error submitting application: {str(e)}")
        return None

def display_decision_card(result: dict):
    """Display the loan decision in a styled card."""
    decision = result["decision"]

    if decision == "Approved":
        color = "green"
        emoji = "✅"
    elif decision == "Rejected":
        color = "red"
        emoji = "❌"
    else:
        color = "orange"
        emoji = "⏳"

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Decision", decision, delta=emoji)
    with col2:
        st.metric("Risk Score", f"{result['risk_score']:.1f}/100")
    with col3:
        st.metric("Confidence", f"{result['confidence']:.1%}")

    st.markdown(f"### {emoji} Decision Explanation")
    st.info(result["explanation"])

    with st.expander("📋 Key Decision Factors"):
        for i, factor in enumerate(result["key_factors"], 1):
            st.write(f"{i}. {factor}")

    with st.expander("🔍 Audit Trail"):
        st.json(result["audit_trail"])

    with st.expander("📄 Case Information"):
        st.write(f"**Case ID:** {result['case_id']}")
        st.write(f"**Processed At:** {result['timestamp']}")

def main():
    tab1, tab2 = st.tabs(["Submit Application", "Application History"])

    with tab1:
        st.markdown("### Enter Loan Application Details")

        col1, col2 = st.columns(2)

        with col1:
            applicant_id = st.text_input("Applicant ID", "APP-2024-001")
            age = st.number_input("Age", min_value=18, max_value=100, value=35)
            income = st.number_input("Annual Income ($)", min_value=0, value=75000)
            employment_type = st.selectbox(
                "Employment Type",
                ["EMP_STABLE", "EMP_CONTRACT", "EMP_SELF"]
            )

        with col2:
            credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=720)
            loan_amount = st.number_input("Loan Amount Requested ($)", min_value=0, value=250000)
            tenure_months = st.number_input("Tenure (Months)", min_value=6, max_value=360, value=60)
            existing_liabilities = st.number_input("Existing Liabilities ($)", min_value=0, value=50000)

        location = st.selectbox(
            "Location",
            ["New York", "California", "Texas", "Florida", "Illinois"]
        )

        if st.button("🚀 Submit Application", key="submit_btn", use_container_width=True):
            with st.spinner("Processing loan application..."):
                application_data = {
                    "applicant_id": applicant_id,
                    "age": age,
                    "income": income,
                    "employment_type": employment_type,
                    "credit_score": credit_score,
                    "loan_amount": loan_amount,
                    "tenure_months": tenure_months,
                    "existing_liabilities": existing_liabilities,
                    "location": location,
                    "application_timestamp": datetime.utcnow().isoformat()
                }

                result = submit_loan_application(application_data)

                if result:
                    st.success("✅ Application processed successfully!")
                    st.session_state.last_result = result
                    st.session_state.last_application = application_data
                    display_decision_card(result)
                else:
                    st.error("❌ Failed to process application. Please ensure the API is running on port 8000.")

        if st.session_state.get("last_result"):
            st.markdown("---")
            st.markdown("### Last Application Result")
            display_decision_card(st.session_state.last_result)

    with tab2:
        st.markdown("### Application History")
        st.info("Application history will be displayed here. Results are stored in the backend audit trail.")

        if st.session_state.get("last_result"):
            st.markdown("### Recently Processed Application")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"**Applicant ID:** {st.session_state.last_application.get('applicant_id')}")
            with col2:
                st.write(f"**Decision:** {st.session_state.last_result['decision']}")
            with col3:
                st.write(f"**Risk Score:** {st.session_state.last_result['risk_score']:.1f}")

if __name__ == "__main__":
    st.session_state.setdefault("last_result", None)
    st.session_state.setdefault("last_application", None)
    main()
