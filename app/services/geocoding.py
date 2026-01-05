import requests


class GeocodingError(Exception):
    pass


def geocode_address(address: str) -> tuple[float, float]:
    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": address,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "auto-itinerary-app/1.0"  # REQUIRED by Nominatim
    }

    response = requests.get(url, params=params, headers=headers, timeout=10)
    data = response.json()

    if not data:
        raise GeocodingError(f"Geocoding failed for address: {address}")

    return float(data[0]["lat"]), float(data[0]["lon"])
