from fastapi import FastAPI
from app.routes.pricing import router as pricing_router
from app.routes.decision import router as decision_router

app = FastAPI(title="Trusted Pricing Loop")

app.include_router(pricing_router)
app.include_router(decision_router)