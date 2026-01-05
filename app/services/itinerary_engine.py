from datetime import datetime, timedelta


def _combine(date_str: str, time_str: str) -> datetime:
    return datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")


def auto_schedule_itinerary(
    booking_date: str,
    activity_open: str,
    activity_close: str,
    activity_duration_hr: float,
    travel_minutes: int,
    preferred_pickup_time: str | None
):
    open_time = _combine(booking_date, activity_open)
    close_time = _combine(booking_date, activity_close)

    duration = timedelta(hours=activity_duration_hr)
    travel_time = timedelta(minutes=travel_minutes)

    latest_pickup = close_time - duration - travel_time
    if latest_pickup <= open_time:
        raise ValueError("Activity cannot be scheduled")

    if preferred_pickup_time:
        preferred = _combine(booking_date, preferred_pickup_time)
        pickup_time = min(preferred, latest_pickup)
        auto_adjusted = preferred > latest_pickup
    else:
        pickup_time = latest_pickup
        auto_adjusted = True

    arrival_time = pickup_time + travel_time
    activity_start = max(arrival_time, open_time)
    activity_end = activity_start + duration

    if activity_end > close_time:
        raise ValueError("Invalid itinerary timing")

    return {
        "pickup_time": pickup_time,
        "activity_start_time": activity_start,
        "activity_end_time": activity_end,
        "buffer_minutes": travel_minutes,
        "auto_adjusted": auto_adjusted
    }
