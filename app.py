import pandas as pd
import streamlit as st

from sample_data import (
    AUTOMATION_OPPORTUNITIES,
    DEVICE_LIFECYCLE,
    KPI_SUMMARY,
    OFFBOARDING_CHECKS,
    SAAS_ADMIN,
)


st.set_page_config(page_title="Octopus TechOps Ops POC", layout="wide")

st.title("Octopus TechOps Ops POC")
st.caption(
    "Operational visibility for TechOps support, joiner and leaver readiness, SaaS administration, and automation opportunities."
)

cols = st.columns(5)
cols[0].metric("Open TechOps Requests", KPI_SUMMARY["open_admin_requests"])
cols[1].metric("Onboarding Backlog", KPI_SUMMARY["provisioning_backlog"])
cols[2].metric("Devices Needing Action", KPI_SUMMARY["devices_due_refresh"])
cols[3].metric("Offboarding Risks", KPI_SUMMARY["offboarding_risks"])
cols[4].metric("Automation Candidates", KPI_SUMMARY["automation_candidates"])

left, right = st.columns(2)

with left:
    st.subheader("SaaS Administration")
    st.dataframe(pd.DataFrame(SAAS_ADMIN), use_container_width=True, hide_index=True)

    st.subheader("Automation Opportunities")
    st.dataframe(
        pd.DataFrame(AUTOMATION_OPPORTUNITIES),
        use_container_width=True,
        hide_index=True,
    )

with right:
    st.subheader("Device Lifecycle")
    st.dataframe(pd.DataFrame(DEVICE_LIFECYCLE), use_container_width=True, hide_index=True)

    st.subheader("Offboarding Controls")
    st.dataframe(pd.DataFrame(OFFBOARDING_CHECKS), use_container_width=True, hide_index=True)
