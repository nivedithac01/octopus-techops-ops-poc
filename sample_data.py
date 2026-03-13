KPI_SUMMARY = {
    "open_admin_requests": 14,
    "provisioning_backlog": 6,
    "devices_due_refresh": 2,
    "offboarding_risks": 2,
    "automation_candidates": 4,
}

SAAS_ADMIN = [
    {"platform": "Google Workspace", "pending_actions": 4, "license_risk": "Medium", "notes": "Joiner setup queue elevated"},
    {"platform": "Slack", "pending_actions": 3, "license_risk": "Low", "notes": "Dormant account review and channel tidy-up"},
    {"platform": "Notion", "pending_actions": 2, "license_risk": "Low", "notes": "Workspace access cleanup pending"},
    {"platform": "Zoom", "pending_actions": 5, "license_risk": "Medium", "notes": "Host ownership and group access review"},
]

DEVICE_LIFECYCLE = [
    {"device_id": "OCT-102", "owner_team": "Ops", "os": "macOS", "status": "Refresh Due", "risk": "High"},
    {"device_id": "OCT-145", "owner_team": "Customer", "os": "Windows", "status": "Compliant", "risk": "Low"},
    {"device_id": "OCT-188", "owner_team": "Product", "os": "macOS", "status": "Pending Rebuild", "risk": "Medium"},
    {"device_id": "OCT-211", "owner_team": "People", "os": "Windows", "status": "Awaiting Assignment", "risk": "Low"},
]

OFFBOARDING_CHECKS = [
    {"employee": "A. Patel", "device_returned": True, "accounts_revoked": True, "manager_signoff": True, "status": "Complete"},
    {"employee": "J. Wu", "device_returned": False, "accounts_revoked": True, "manager_signoff": False, "status": "At Risk"},
    {"employee": "L. Green", "device_returned": True, "accounts_revoked": False, "manager_signoff": False, "status": "At Risk"},
]

AUTOMATION_OPPORTUNITIES = [
    {"workflow": "Joiner checklist sync across Slack and workspace tools", "manual_minutes_per_week": 90, "priority": "High"},
    {"workflow": "Device readiness reminder workflow", "manual_minutes_per_week": 55, "priority": "Medium"},
    {"workflow": "Leaver access audit export", "manual_minutes_per_week": 40, "priority": "High"},
    {"workflow": "Meeting host ownership sync", "manual_minutes_per_week": 25, "priority": "Low"},
]
