from fastapi import APIRouter, HTTPException
from app.schemas.itinerary import ItineraryRequest, ItineraryResponse
from app.services.geocoding import geocode_address
from app.services.travel_time import get_travel_time_minutes
from app.services.itinerary_engine import auto_schedule_itinerary

router = APIRouter(prefix="/itinerary", tags=["Itinerary"])


@router.post("/auto-create", response_model=ItineraryResponse)
def auto_create_itinerary(req: ItineraryRequest):
    try:
        
        pickup_lat, pickup_lng = geocode_address(req.pickup_address)
        activity_lat, activity_lng = geocode_address(req.activity_address)

      
        travel_minutes = get_travel_time_minutes(
            pickup_lat, pickup_lng,
            activity_lat, activity_lng
        )

        result = auto_schedule_itinerary(
            booking_date=req.booking_date,
            activity_open=req.activity_open,
            activity_close=req.activity_close,
            activity_duration_hr=req.activity_duration_hr,
            travel_minutes=travel_minutes,
            preferred_pickup_time=req.preferred_pickup_time
        )

        return {
            "pickup_time": result["pickup_time"].isoformat(),
            "activity_start_time": result["activity_start_time"].isoformat(),
            "activity_end_time": result["activity_end_time"].isoformat(),
            "buffer_minutes": result["buffer_minutes"],
            "auto_adjusted": result["auto_adjusted"]
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
