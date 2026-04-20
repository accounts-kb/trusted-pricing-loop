def get_pricing_recommendation(data):
    current = data.current_labor_rate
    proposed = data.proposed_labor_rate

    increase_pct = (proposed - current) / current

    if increase_pct > 0.10:
        return {
            "recommended_rate": round(current * 1.05, 2),
            "governance": {
                "status": "escalate",
                "reason": "Proposed increase exceeds 10% threshold"
            },
            "reasoning": [
                "Proposed increase exceeds safe threshold",
                "System recommends a controlled adjustment instead"
            ],
            "expected_effect": "Improved margin with controlled customer impact",
            "confidence": "medium"
        }

    return {
        "recommended_rate": proposed,
        "governance": {
            "status": "approved",
            "reason": "Within acceptable range"
        },
        "reasoning": [
            "Increase within safe threshold"
        ],
        "expected_effect": "Margin improvement with low risk",
        "confidence": "high"
    }