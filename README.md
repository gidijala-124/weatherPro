# WeatherPro — Desktop Weather Dashboard

WeatherPro is a modern dark-themed desktop weather dashboard built with Python and CustomTkinter. It retrieves live weather information from the free Open-Meteo API and presents current conditions, hourly temperatures, and a five-day forecast.

> Beginner-friendly project structure with a practical API integration, reusable UI components, and background network requests.

## Features

- **City search** using Open-Meteo geocoding.
- **Current conditions:** temperature, feels-like temperature, weather description, and icon.
- **Weather metrics:** relative humidity, wind speed and direction, mean sea-level pressure, and current precipitation.
- **Hourly temperature chart** for the next 12 hours.
- **Five-day forecast** with daily weather icons and high/low temperatures.
- **Modern dark dashboard** with a sidebar, cards, and responsive scrolling content.
- **Background API requests** so the interface remains responsive while data loads.
- Helpful error messages for missing cities, network problems, and API failures.
- No API key required.

## Preview

The dashboard opens with London as a sample location. Search for another city using the search field at the top.

## Tech stack

- Python 3.9+
- CustomTkinter — desktop user interface
- Requests — HTTP API calls
- Open-Meteo — geocoding and weather data

## Project structure

```text
weatherpro/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── weatherpro/
    ├── __init__.py
    ├── app.py
    ├── api.py
    ├── config.py
    └── widgets.py
```

### File responsibilities

| File | Purpose |
|---|---|
| `main.py` | Starts the desktop application |
| `weatherpro/app.py` | Main window, layout, search flow, and data display |
| `weatherpro/api.py` | Open-Meteo API client and network error handling |
| `weatherpro/config.py` | Theme colors and weather-code descriptions |
| `weatherpro/widgets.py` | Reusable cards and hourly chart |

## Installation

### 1. Install Python

Install Python 3.9 or newer from [python.org](https://www.python.org/downloads/).

### 2. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/weatherpro.git
cd weatherpro
```

Or download the repository ZIP and extract it.

### 3. Create a virtual environment (recommended)

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run WeatherPro

```bash
python main.py
```

## API information

WeatherPro uses two public Open-Meteo endpoints:

- Geocoding API: `https://geocoding-api.open-meteo.com/v1/search`
- Forecast API: `https://api.open-meteo.com/v1/forecast`

The app requests current conditions, hourly temperature, and daily forecast fields. The forecast endpoint uses the location's automatic time zone.

Documentation: [Open-Meteo API](https://open-meteo.com/en/docs)

## Troubleshooting

- **No city found:** Check the spelling or search for a nearby larger city.
- **Network error:** Check your internet connection and try again.
- **Dependency error:** Activate your virtual environment and run `pip install -r requirements.txt`.
- **Window does not open on Linux:** Ensure your Python installation has Tk support and a graphical desktop session.

## Possible future improvements

- Search suggestions and saved favourite cities.
- Celsius/Fahrenheit toggle.
- Sunrise and sunset display.
- Weather alerts and precipitation charts.
- Packaging as a standalone desktop executable.

## License

This project is available under the MIT License. See `LICENSE` for details.
