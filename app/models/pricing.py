from pydantic import BaseModel

class PricingRequest(BaseModel):
    user_id: str
    role: str
    site_id: str
    current_labor_rate: float
    proposed_labor_rate: float
    technician_utilization: float
    avg_wait_time_minutes: float
    gross_margin_pct: float