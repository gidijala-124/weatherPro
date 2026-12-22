"""Application settings and visual theme."""

APP_NAME = "WeatherPro"
APP_SIZE = "1180x780"
MIN_SIZE = (980, 680)

COLORS = {
    "background": "#0B1220",
    "sidebar": "#101A2B",
    "surface": "#142238",
    "surface_alt": "#192B43",
    "surface_hover": "#203651",
    "border": "#263B56",
    "text": "#F4F7FB",
    "muted": "#91A4BA",
    "accent": "#55B8FF",
    "accent_dark": "#2389D1",
    "cyan": "#56D6E8",
    "green": "#54D6A0",
    "yellow": "#FFD166",
    "orange": "#FF9F68",
    "red": "#FF7272",
}

WEATHER_CODES = {
    0: ("Clear sky", "☀"),
    1: ("Mainly clear", "🌤"),
    2: ("Partly cloudy", "⛅"),
    3: ("Overcast", "☁"),
    45: ("Fog", "🌫"),
    48: ("Rime fog", "🌫"),
    51: ("Light drizzle", "🌦"),
    53: ("Drizzle", "🌦"),
    55: ("Heavy drizzle", "🌧"),
    56: ("Freezing drizzle", "🌧"),
    57: ("Heavy freezing drizzle", "🌧"),
    61: ("Light rain", "🌦"),
    63: ("Rain", "🌧"),
    65: ("Heavy rain", "🌧"),
    66: ("Freezing rain", "🌧"),
    67: ("Heavy freezing rain", "🌧"),
    71: ("Light snow", "🌨"),
    73: ("Snow", "❄"),
    75: ("Heavy snow", "❄"),
    77: ("Snow grains", "🌨"),
    80: ("Rain showers", "🌦"),
    81: ("Heavy showers", "🌧"),
    82: ("Violent showers", "⛈"),
    85: ("Snow showers", "🌨"),
    86: ("Heavy snow showers", "❄"),
    95: ("Thunderstorm", "⛈"),
    96: ("Thunderstorm with hail", "⛈"),
    99: ("Severe thunderstorm", "⛈"),
}


def describe_weather(code):
    """Return a readable weather description and icon for a WMO code."""
    return WEATHER_CODES.get(code, ("Unknown conditions", "🌡"))
