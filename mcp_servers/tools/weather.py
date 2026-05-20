import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry
import requests

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession(".cache", expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session)

def get_coordinates(location_name):
    """
    Get latitude and longitude from a location name using Open-Meteo Geocoding API.
    """
    geocode_url = "https://geocoding-api.open-meteo.com/v1/search"

    response = requests.get(geocode_url, params={"name": location_name, "count": 1})
    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"Location '{location_name}' not found.")

    result = data["results"][0]

    return {
        "name": result["name"],
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "country": result.get("country", "")
    }


def get_temperature(location_name):
    """
    Get current temperature for a given location name.
    """
    location = get_coordinates(location_name)

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": "temperature_2m"
    }

    responses = openmeteo.weather_api(url, params=params)

    response = responses[0]

    current = response.Current()
    temperature = current.Variables(0).Value()

    print(f"Location: {location['name']}, {location['country']}")
    print(f"Coordinates: {location['latitude']}°N, {location['longitude']}°E")
    print(f"Current Temperature: {temperature} °C")

    return temperature