import streamlit as st
import requests
from datetime import datetime, UTC

API_URL = "http://127.0.0.1:8001"

st.title("Trusted Pricing Decision")

# --- API Health Check ---
try:
    requests.get(f"{API_URL}/docs", timeout=2)
    st.success("API connected")
except:
    st.error("API not reachable. Start FastAPI on port 8001.")
    st.stop()

# --- Inputs ---
current_rate = st.number_input("Current Labor Rate", value=145)
proposed_rate = st.number_input("Proposed Labor Rate", value=160)
util = st.slider("Technician Utilization", 0.0, 1.0, 0.9, 0.01)
wait = st.number_input("Wait Time (minutes)", value=45)

# --- Recommendation ---
if st.button("Check Recommendation"):
    try:
        response = requests.post(
            f"{API_URL}/pricing/request",
            json={
                "user_id": "mgr_1",
                "role": "service_manager",
                "site_id": "store_1",
                "current_labor_rate": current_rate,
                "proposed_labor_rate": proposed_rate,
                "technician_utilization": util,
                "avg_wait_time_minutes": wait,
                "gross_margin_pct": 0.6
            },
            timeout=5
        )

        st.caption(f"Status: {response.status_code}")

        if response.status_code == 200:
            st.session_state["result"] = response.json()
            st.success("Recommendation received")
        else:
            st.error(response.text)

    except Exception as e:
        st.error(str(e))

# --- Display Result ---
if "result" in st.session_state:
    data = st.session_state["result"]

    st.subheader("Recommended Rate")
    st.write(f"${data.get('recommended_rate', 'N/A')}")

    status = data.get("governance", {}).get("status")

    if status == "approved":
        st.success("Approved")
    elif status == "escalate":
        st.error("Escalation Required")

    st.write(data.get("governance", {}).get("reason", ""))

    st.subheader("Why")
    for r in data.get("reasoning", []):
        st.write(f"- {r}")

    st.subheader("Expected Effect")
    st.write(data.get("expected_effect", ""))

    st.subheader("Confidence")
    st.write(data.get("confidence", ""))

    # --- Decision ---
    st.subheader("Operator Action")

    action = st.radio(
        "What will you do?",
        ["Follow Recommendation", "Override"]
    )

    if st.button("Confirm Decision", key="confirm_btn"):
        try:
            payload = {
                "user_id": "mgr_1",
                "role": "service_manager",
                "site_id": "store_1",
                "proposed_rate": proposed_rate,
                "recommended_rate": data.get("recommended_rate"),
                "decision": "followed" if action == "Follow Recommendation" else "overridden",
                "timestamp": datetime.now(UTC).isoformat()
            }

            res = requests.post(
                f"{API_URL}/decision/record",
                json=payload,
                timeout=5
            )

            if res.status_code == 200:
                st.success("Decision recorded")
            else:
                st.error(res.text)

        except Exception as e:
            st.error(str(e))