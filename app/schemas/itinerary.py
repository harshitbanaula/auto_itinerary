from pydantic import BaseModel
from typing import Optional


class ItineraryRequest(BaseModel):
    booking_date: str
    pickup_address: str
    activity_address: str
    activity_open: str
    activity_close: str
    activity_duration_hr: float
    preferred_pickup_time: Optional[str] = None


class ItineraryResponse(BaseModel):
    pickup_time: str
    activity_start_time: str
    activity_end_time: str
    buffer_minutes: int
    auto_adjusted: bool
