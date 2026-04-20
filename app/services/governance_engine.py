def check_governance(data):
    increase_pct = (
        data.proposed_labor_rate - data.current_labor_rate
    ) / data.current_labor_rate

    if data.role != "service_manager":
        return {
            "status": "denied",
            "reason": "Invalid role",
            "risk_level": "high",
            "requires_escalation": True
        }

    if increase_pct > 0.10:
        return {
            "status": "escalate",
            "reason": "Proposed increase exceeds 10% threshold",
            "risk_level": "high",
            "requires_escalation": True
        }

    if data.technician_utilization > 0.9 and data.avg_wait_time_minutes > 45:
        return {
            "status": "approved_with_caution",
            "reason": "High utilization and wait time suggest caution",
            "risk_level": "medium",
            "requires_escalation": False
        }

    return {
        "status": "approved",
        "reason": "Within acceptable limits",
        "risk_level": "low",
        "requires_escalation": False
    }