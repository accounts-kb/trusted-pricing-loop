def get_recommendation(data):
    base_rate = data.proposed_labor_rate
    adjusted_rate = base_rate
    reasoning = []

    if data.technician_utilization > 0.9:
        adjusted_rate *= 0.97
        reasoning.append("High technician utilization suggests moderating increase")

    if data.avg_wait_time_minutes > 45:
        adjusted_rate *= 0.95
        reasoning.append("Elevated wait time suggests limiting price increase")

    if data.gross_margin_pct < 0.6:
        reasoning.append("Margin below target supports upward adjustment")

    if not reasoning:
        reasoning.append("No significant constraints detected")

    adjusted_rate = round(adjusted_rate, 2)

    return {
        "recommended_rate": adjusted_rate,
        "reasoning": reasoning,
        "expected_effect": "Improved margin with controlled customer impact",
        "confidence": "medium"
    }