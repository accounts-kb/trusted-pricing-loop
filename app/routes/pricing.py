from fastapi import APIRouter
from app.models.pricing import PricingRequest
from app.services.pricing_engine import get_pricing_recommendation

router = APIRouter()

@router.post("/pricing/request")
def pricing_request(request: PricingRequest):
    return get_pricing_recommendation(request)