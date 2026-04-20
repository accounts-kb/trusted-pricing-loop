from pydantic import BaseModel

class DecisionRecord(BaseModel):
    user_id: str
    role: str
    site_id: str
    proposed_rate: float
    recommended_rate: float
    decision: str
    timestamp: str