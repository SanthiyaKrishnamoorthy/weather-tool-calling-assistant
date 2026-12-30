
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# Translate WMO weather codes into readable descriptions.
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}


def get_coordinates(city: str) -> dict:
    """
    Find geographical coordinates for a city.

    Args:
        city: Name of the city.

    Returns:
        Dictionary containing city name, country,
        latitude and longitude.
    """

    if not isinstance(city, str) or not city.strip():
        raise ValueError("A valid city name is required.")

    params = {
        "name": city.strip(),
        "count": 5,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()
    results = data.get("results", [])

    if not results:
        raise ValueError(f"Location '{city}' was not found.")

    # Select the most relevant result.
    location = results[0]

    return {
        "name": location["name"],
        "country": location.get("country", "Unknown"),
        "admin1": location.get("admin1", ""),
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }


def get_weather(city: str) -> dict:
    """
    Retrieve current weather conditions for a city.

    Args:
        city: Name of the city.

    Returns:
        Structured weather information.
    """

    location = get_coordinates(city)

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "is_day,"
            "precipitation,"
            "rain,"
            "weather_code,"
            "cloud_cover,"
            "wind_speed_10m,"
            "wind_direction_10m"
        ),
        "timezone": "auto"
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()
    current = data.get("current")

    if not current:
        raise ValueError("Weather information is unavailable.")

    weather_code = current.get("weather_code")

    return {
        "city": location["name"],
        "state": location["admin1"],
        "country": location["country"],
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "condition": WEATHER_CODES.get(
            weather_code,
            "Unknown weather condition"
        ),
        "precipitation": current["precipitation"],
        "rain": current["rain"],
        "cloud_cover": current["cloud_cover"],
        "wind_speed": current["wind_speed_10m"],
        "wind_direction": current["wind_direction_10m"],
        "is_day": bool(current["is_day"]),
        "timezone": data.get("timezone"),
        "observation_time": current.get("time")
    }
