# students/services.py
import requests


def get_weather(city: str):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 8.9475,     # Butuan City approximate latitude
        "longitude": 125.5406,  # Butuan City approximate longitude
        "current_weather": True,
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()
