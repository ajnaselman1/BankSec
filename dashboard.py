
import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="BankSec SOC Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ BankSec")
st.caption("Banking Security Operations Platform")
st.divider()

# Fetch data from API
try:
    stats_response = requests.get(
        f"{API_URL}/api/v1/dashboard/stats",
        timeout=5
    )

    incidents_response = requests.get(
        f"{API_URL}/api/v1/incidents",
        timeout=5
    )

    audit_response = requests.get(
        f"{API_URL}/api/v1/audit",
        timeout=5
    )

    stats_response.raise_for_status()
    incidents_response.raise_for_status()
    audit_response.raise_for_status()

    stats = stats_response.json()
    incidents = incidents_response.json()
    audit_logs = audit_response.json()

except requests.RequestException as error:
    st.error(f"API nije dostupan: {error}")
    st.info("Pokreni FastAPI server u drugom terminalu.")
    st.stop()

# Security Overview
st.subheader("Security Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Incidents", stats["total_incidents"])
col2.metric("Open Incidents", stats["open_incidents"])
col3.metric("Critical", stats["critical_incidents"])
col4.metric("High Risk", stats["high_incidents"])
col5.metric("Average Risk", stats["average_risk_score"])

st.divider()
# Incident Management with filters

# Incident Management with filters and status updates
st.subheader("Incident Management")

if incidents:
    df = pd.DataFrame(incidents)

    col1, col2 = st.columns(2)

    with col1:
        severity_filter = st.multiselect(
            "Filter by Severity",
            options=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
            default=["CRITICAL", "HIGH", "MEDIUM", "LOW"]
        )

    with col2:
        status_options = sorted(
            df["status"].dropna().unique().tolist()
        )

        status_filter = st.multiselect(
            "Filter by Status",
            options=status_options,
            default=status_options
        )

    filtered_df = df[
        df["severity"].isin(severity_filter)
        & df["status"].isin(status_filter)
    ]

    st.caption(
        f"Prikazano incidenata: {len(filtered_df)} / {len(df)}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Update Incident Status")

    incident_options = {
        f"Incident #{row.id} - {row.username} ({row.severity})": row.id
        for row in df.itertuples()
    }

    selected_incident = st.selectbox(
        "Select Incident",
        options=list(incident_options.keys())
    )

    new_status = st.selectbox(
        "New Status",
        options=["OPEN", "IN_PROGRESS", "RESOLVED"]
    )

    if st.button("Update Incident Status"):
        try:
            response = requests.patch(
                f"{API_URL}/api/v1/incidents/{incident_options[selected_incident]}/status",
                params={"status": new_status},
                timeout=10
            )

            if response.ok:
                st.success("Status incidenta je uspješno promijenjen.")
                st.rerun()
            else:
                st.error(f"Greška API-ja: {response.text}")

        except requests.RequestException as error:
            st.error(f"Greška pri povezivanju: {error}")

else:
    st.info("Trenutno nema evidentiranih incidenata.")



st.divider()

# Login Analysis
st.subheader("Analyze Login Activity")

with st.form("login_analysis_form"):
    username = st.text_input(
        "Username",
        value="test_user"
    )

    source_ip = st.text_input(
        "Source IP",
        value="192.168.1.100"
    )

    failed_attempts = st.number_input(
        "Failed Login Attempts",
        min_value=0,
        max_value=100,
        value=7
    )

    submitted = st.form_submit_button("Analyze Login")

    if submitted:
        try:
            response = requests.post(
                f"{API_URL}/api/v1/analyze-login",
                json={
                    "username": username,
                    "source_ip": source_ip,
                    "failed_attempts": failed_attempts
                },
                timeout=10
            )

            if response.ok:
                result = response.json()
                st.success("Analiza je uspješno završena.")
                st.json(result)
            else:
                st.error(f"Greška API-ja: {response.text}")

        except requests.RequestException as error:
            st.error(f"Greška pri povezivanju: {error}")

st.divider()

# Audit Log
st.subheader("Audit Log")

if audit_logs:
    audit_df = pd.DataFrame(audit_logs)

    st.dataframe(
        audit_df,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("Audit Log je trenutno prazan.")

st.divider()

# Incident Severity Distribution
st.subheader("Incident Severity Distribution")

if incidents:
    incident_df = pd.DataFrame(incidents)

    severity_counts = (
        incident_df["severity"]
        .value_counts()
        .reindex(
            ["CRITICAL", "HIGH", "MEDIUM", "LOW"],
            fill_value=0
        )
    )

    st.bar_chart(severity_counts)

    # Risk Score Analysis
    st.subheader("Risk Score Analysis")

    risk_data = incident_df[
        ["username", "risk_score"]
    ]

    st.bar_chart(
        risk_data.set_index("username")
    )

else:
    st.info("Nema podataka za prikaz grafikona.")

st.divider()

st.caption(
    "BankSec | Educational SOC Simulation | Synthetic Data"
)
