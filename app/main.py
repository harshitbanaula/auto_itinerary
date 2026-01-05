from fastapi import FastAPI
from app.api.itinerary import router as itinerary_router

app = FastAPI(
    title="Auto Itinerary Time Engine",
    version="1.0.0"
)

app.include_router(itinerary_router)
