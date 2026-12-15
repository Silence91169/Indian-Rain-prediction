"""Thin client for the free Open-Meteo geocoding and forecast APIs."""

import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_SECONDS = 10


def get_current_weather(city_name, session=requests):
    """Return ({city, temperature, humidity}, None) or (None, error message).

    1. Geocode the city name to latitude/longitude.
    2. Fetch current 2 m temperature and relative humidity.
    """
    city_name = (city_name or "").strip()
    if not city_name or len(city_name) > 100:
        return None, "Please enter a city name (up to 100 characters)."

    try:
        geo = session.get(
            GEOCODE_URL,
            params={"name": city_name, "count": 1, "language": "en", "format": "json"},
            timeout=TIMEOUT_SECONDS,
        )
        geo.raise_for_status()
        results = geo.json().get("results")
        if not results:
            return None, "City not found."
        place = results[0]

        weather = session.get(
            FORECAST_URL,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m",
            },
            timeout=TIMEOUT_SECONDS,
        )
        weather.raise_for_status()
        current = weather.json().get("current", {})
        temp = current.get("temperature_2m")
        humidity = current.get("relative_humidity_2m")
        if temp is None or humidity is None:
            return None, "Weather service returned incomplete data."

        return {"city": place["name"], "temperature": temp, "humidity": humidity}, None
    except requests.RequestException as exc:
        return None, f"Weather service unavailable: {exc.__class__.__name__}"
    except (KeyError, ValueError):
        return None, "Weather service returned an unexpected response."
