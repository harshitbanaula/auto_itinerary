import requests


class TravelTimeError(Exception):
    pass


def get_travel_time_minutes(
    origin_lat: float,
    origin_lng: float,
    dest_lat: float,
    dest_lng: float
) -> int:

    url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{origin_lng},{origin_lat};{dest_lng},{dest_lat}"
    )

    params = {
        "overview": "false"
    }

    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    if data.get("code") != "Ok":
        raise TravelTimeError("OSRM routing failed")

    duration_seconds = data["routes"][0]["duration"]
    return int(duration_seconds / 60)
