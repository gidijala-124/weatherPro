"""Open-Meteo API client. No API key is required."""
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


class WeatherAPIError(Exception):
    """Raised when a weather API request cannot be completed."""


class OpenMeteoClient:
    def __init__(self, timeout=15):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "WeatherProDesktop/1.0"})

    def _get(self, url, params):
        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.Timeout as exc:
            raise WeatherAPIError("The request timed out. Please try again.") from exc
        except requests.ConnectionError as exc:
            raise WeatherAPIError(
                "Could not connect. Check your internet connection."
            ) from exc
        except requests.HTTPError as exc:
            raise WeatherAPIError(
                f"The weather service returned an error ({response.status_code})."
            ) from exc
        except (ValueError, requests.RequestException) as exc:
            raise WeatherAPIError("Could not read the weather service response.") from exc

    def search_city(self, city):
        data = self._get(
            GEOCODING_URL,
            {"name": city, "count": 5, "language": "en", "format": "json"},
        )
        results = data.get("results", [])
        if not results:
            raise WeatherAPIError(f"No matching city found for “{city}”.")
        return results

    def get_forecast(self, latitude, longitude):
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,relative_humidity_2m,apparent_temperature,"
                "is_day,precipitation,weather_code,cloud_cover,pressure_msl,"
                "wind_speed_10m,wind_direction_10m"
            ),
            "hourly": (
                "temperature_2m,precipitation_probability,weather_code"
            ),
            "daily": (
                "weather_code,temperature_2m_max,temperature_2m_min,"
                "sunrise,sunset,precipitation_probability_max"
            ),
            "timezone": "auto",
            "forecast_days": 5,
        }
        return self._get(FORECAST_URL, params)
