from fastapi import APIRouter
from app.models.decision import DecisionRecord
import json
import os
from datetime import datetime, UTC

router = APIRouter()

LOG_FILE = "app/logs/decisions.log"

@router.post("/decision/record")
def record_decision(decision: DecisionRecord):
    os.makedirs("app/logs", exist_ok=True)

    entry = {
        "timestamp": datetime.now(UTC).isoformat(),
        "user_id": decision.user_id,
        "role": decision.role,
        "site_id": decision.site_id,
        "proposed_rate": decision.proposed_rate,
        "recommended_rate": decision.recommended_rate,
        "decision": decision.decision
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

    return {"status": "logged"}