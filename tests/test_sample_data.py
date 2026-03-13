from __future__ import annotations

from sample_data import (
    AUTOMATION_OPPORTUNITIES,
    DEVICE_LIFECYCLE,
    KPI_SUMMARY,
    OFFBOARDING_CHECKS,
    SAAS_ADMIN,
)


def test_kpi_summary_matches_source_tables() -> None:
    assert KPI_SUMMARY["open_admin_requests"] == sum(item["pending_actions"] for item in SAAS_ADMIN)
    assert KPI_SUMMARY["devices_due_refresh"] == sum(
        1 for item in DEVICE_LIFECYCLE if item["status"] in {"Refresh Due", "Pending Rebuild"}
    )
    assert KPI_SUMMARY["offboarding_risks"] == sum(
        1 for item in OFFBOARDING_CHECKS if item["status"] == "At Risk"
    )
    assert KPI_SUMMARY["automation_candidates"] == len(AUTOMATION_OPPORTUNITIES)


def test_saas_admin_rows_include_required_fields() -> None:
    expected = {"platform", "pending_actions", "license_risk", "notes"}
    for row in SAAS_ADMIN:
        assert expected.issubset(row)
        assert isinstance(row["pending_actions"], int)
        assert row["license_risk"] in {"Low", "Medium", "High"}


def test_offboarding_rows_flag_only_incomplete_records() -> None:
    at_risk_rows = [row for row in OFFBOARDING_CHECKS if row["status"] == "At Risk"]
    assert at_risk_rows
    for row in at_risk_rows:
        assert not all([row["device_returned"], row["accounts_revoked"], row["manager_signoff"]])
