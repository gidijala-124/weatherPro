"""Main WeatherPro desktop application."""
import threading
from datetime import datetime
import customtkinter as ctk

from .api import OpenMeteoClient, WeatherAPIError
from .config import APP_NAME, APP_SIZE, MIN_SIZE, COLORS, describe_weather
from .widgets import Panel, MetricCard, ForecastDay, HourlyChart


class WeatherProApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title(APP_NAME)
        self.geometry(APP_SIZE)
        self.minsize(*MIN_SIZE)
        self.configure(fg_color=COLORS["background"])

        self.client = OpenMeteoClient()
        self.is_loading = False
        self.city_var = ctk.StringVar(value="London")
        self.status_var = ctk.StringVar(value="Search for a city to get started.")
        self.city_results = []

        self._build_layout()
        self.after(350, lambda: self.search_weather("London"))

    def _build_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()

        self.content = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["background"], corner_radius=0,
            scrollbar_button_color=COLORS["border"]
        )
        self.content.grid(row=0, column=1, sticky="nsew", padx=25, pady=20)
        self.content.grid_columnconfigure(0, weight=1)

        self._build_header()
        self._build_hero()
        self._build_metrics()
        self._build_hourly()
        self._build_daily()
        self._build_footer()

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(
            self, width=215, corner_radius=0,
            fg_color=COLORS["sidebar"]
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        brand = ctk.CTkFrame(sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=22, pady=(28, 35))
        ctk.CTkLabel(
            brand, text="◉", font=ctk.CTkFont(size=27, weight="bold"),
            text_color=COLORS["accent"]
        ).pack(side="left")
        ctk.CTkLabel(
            brand, text="WeatherPro",
            font=ctk.CTkFont(size=19, weight="bold"),
            text_color=COLORS["text"]
        ).pack(side="left", padx=8)

        ctk.CTkLabel(
            sidebar, text="WORKSPACE", anchor="w",
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color=COLORS["muted"]
        ).pack(fill="x", padx=22, pady=(0, 10))

        self.nav_button = ctk.CTkButton(
            sidebar, text="  ◫   Weather overview", anchor="w",
            height=42, corner_radius=10,
            fg_color="#1C3855", hover_color=COLORS["surface_hover"],
            text_color=COLORS["text"], font=ctk.CTkFont(size=12, weight="bold"),
            command=lambda: self.content._parent_canvas.yview_moveto(0)
        )
        self.nav_button.pack(fill="x", padx=14)

        info = ctk.CTkFrame(
            sidebar, fg_color=COLORS["surface"], corner_radius=14
        )
        info.pack(side="bottom", fill="x", padx=14, pady=18)
        ctk.CTkLabel(
            info, text="WEATHER DATA", anchor="w",
            text_color=COLORS["muted"], font=ctk.CTkFont(size=9, weight="bold")
        ).pack(fill="x", padx=13, pady=(13, 5))
        ctk.CTkLabel(
            info, text="Powered by\nOpen-Meteo",
            anchor="w", justify="left",
            text_color=COLORS["text"], font=ctk.CTkFont(size=12, weight="bold")
        ).pack(fill="x", padx=13, pady=(0, 13))

    def _build_header(self):
        header = ctk.CTkFrame(self.content, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        header.grid_columnconfigure(0, weight=1)

        title_area = ctk.CTkFrame(header, fg_color="transparent")
        title_area.grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(
            title_area, text="Weather overview",
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w")
        ctk.CTkLabel(
            title_area, text="Live conditions and a five-day outlook",
            font=ctk.CTkFont(size=11), text_color=COLORS["muted"]
        ).pack(anchor="w", pady=(3, 0))

        search = ctk.CTkFrame(header, fg_color="transparent")
        search.grid(row=0, column=1, sticky="e")
        self.search_entry = ctk.CTkEntry(
            search, textvariable=self.city_var, width=205, height=39,
            placeholder_text="Search city...",
            border_color=COLORS["border"], fg_color=COLORS["surface"],
            text_color=COLORS["text"]
        )
        self.search_entry.pack(side="left", padx=(0, 8))
        self.search_entry.bind("<Return>", lambda _event: self.on_search())
        self.search_button = ctk.CTkButton(
            search, text="Search", width=78, height=39,
            corner_radius=10, command=self.on_search
        )
        self.search_button.pack(side="left")

    def _build_hero(self):
        self.hero = ctk.CTkFrame(
            self.content, fg_color="#173957", corner_radius=20,
            border_width=1, border_color="#285477"
        )
        self.hero.grid(row=1, column=0, sticky="ew", pady=(0, 17))
        self.hero.grid_columnconfigure(0, weight=1)

        left = ctk.CTkFrame(self.hero, fg_color="transparent")
        left.grid(row=0, column=0, sticky="w", padx=25, pady=22)

        self.location_label = ctk.CTkLabel(
            left, text="Loading location...",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color=COLORS["text"]
        )
        self.location_label.pack(anchor="w")
        self.date_label = ctk.CTkLabel(
            left, text="Current weather",
            font=ctk.CTkFont(size=10), text_color="#B8D5EC"
        )
        self.date_label.pack(anchor="w", pady=(4, 10))

        self.description_label = ctk.CTkLabel(
            left, text="Getting the latest conditions",
            font=ctk.CTkFont(size=13), text_color="#D7EAF8"
        )
        self.description_label.pack(anchor="w")

        right = ctk.CTkFrame(self.hero, fg_color="transparent")
        right.grid(row=0, column=1, sticky="e", padx=28, pady=15)
        self.weather_icon = ctk.CTkLabel(
            right, text="🌤", font=ctk.CTkFont(size=48)
        )
        self.weather_icon.pack()
        self.temperature_label = ctk.CTkLabel(
            right, text="—°",
            font=ctk.CTkFont(size=43, weight="bold"),
            text_color=COLORS["text"]
        )
        self.temperature_label.pack()
        self.feels_label = ctk.CTkLabel(
            right, text="Feels like —°",
            font=ctk.CTkFont(size=10), text_color="#B8D5EC"
        )
        self.feels_label.pack()

    def _build_metrics(self):
        metrics = ctk.CTkFrame(self.content, fg_color="transparent")
        metrics.grid(row=2, column=0, sticky="ew", pady=(0, 17))
        for column in range(4):
            metrics.grid_columnconfigure(column, weight=1, uniform="metric")

        self.metric_cards = [
            MetricCard(metrics, "HUMIDITY", "💧", COLORS["cyan"]),
            MetricCard(metrics, "WIND SPEED", "〰", COLORS["accent"]),
            MetricCard(metrics, "PRESSURE", "◉", COLORS["yellow"]),
            MetricCard(metrics, "PRECIPITATION", "☂", COLORS["green"]),
        ]
        for index, card in enumerate(self.metric_cards):
            card.grid(
                row=0, column=index, sticky="ew",
                padx=(0 if index == 0 else 6, 0 if index == 3 else 6)
            )

    def _build_hourly(self):
        panel = Panel(self.content)
        panel.grid(row=3, column=0, sticky="ew", pady=(0, 17))
        heading = ctk.CTkFrame(panel, fg_color="transparent")
        heading.pack(fill="x", padx=18, pady=(15, 0))
        ctk.CTkLabel(
            heading, text="Hourly temperature",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=COLORS["text"]
        ).pack(side="left")
        ctk.CTkLabel(
            heading, text="Next 12 hours",
            font=ctk.CTkFont(size=10), text_color=COLORS["muted"]
        ).pack(side="right")
        self.hourly_chart = HourlyChart(panel)
        self.hourly_chart.pack(fill="x", padx=12, pady=(4, 8))

    def _build_daily(self):
        panel = Panel(self.content)
        panel.grid(row=4, column=0, sticky="ew", pady=(0, 17))
        ctk.CTkLabel(
            panel, text="5-day forecast",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", padx=18, pady=(15, 12))
        self.daily_row = ctk.CTkFrame(panel, fg_color="transparent")
        self.daily_row.pack(fill="x", padx=12, pady=(0, 14))
        self.forecast_cards = []
        for index in range(5):
            card = ForecastDay(self.daily_row)
            card.pack(side="left", fill="x", expand=True, padx=5)
            self.forecast_cards.append(card)

    def _build_footer(self):
        footer = ctk.CTkFrame(self.content, fg_color="transparent")
        footer.grid(row=5, column=0, sticky="ew", pady=(0, 8))
        self.status_label = ctk.CTkLabel(
            footer, textvariable=self.status_var,
            font=ctk.CTkFont(size=10), text_color=COLORS["muted"]
        )
        self.status_label.pack(side="left")
        ctk.CTkLabel(
            footer, text="Units: °C  ·  km/h  ·  hPa",
            font=ctk.CTkFont(size=10), text_color=COLORS["muted"]
        ).pack(side="right")

    def on_search(self):
        city = self.city_var.get().strip()
        if not city:
            self.status_var.set("Enter a city name before searching.")
            return
        self.search_weather(city)

    def search_weather(self, city):
        if self.is_loading:
            return
        self.is_loading = True
        self.search_button.configure(state="disabled", text="Loading...")
        self.status_var.set(f"Finding weather for {city}...")
        threading.Thread(
            target=self._fetch_weather, args=(city,), daemon=True
        ).start()

    def _fetch_weather(self, city):
        try:
            places = self.client.search_city(city)
            place = places[0]
            forecast = self.client.get_forecast(
                place["latitude"], place["longitude"]
            )
            self.after(0, lambda: self._render_weather(place, forecast))
        except WeatherAPIError as error:
            self.after(0, lambda message=str(error): self._show_error(message))
        except (KeyError, TypeError, IndexError) as error:
            self.after(
                0, lambda: self._show_error(
                    "The weather service returned incomplete data. Try again."
                )
            )

    def _render_weather(self, place, data):
        current = data.get("current", {})
        hourly = data.get("hourly", {})
        daily = data.get("daily", {})
        if not current or not daily:
            self._show_error("Weather data is currently unavailable.")
            return

        city = place.get("name", "Unknown city")
        region = place.get("admin1", "")
        country = place.get("country", "")
        location = ", ".join(part for part in (city, region, country) if part)
        self.location_label.configure(text=f"📍  {location}")

        local_time = current.get("time", "")
        try:
            parsed = datetime.fromisoformat(local_time)
            date_text = parsed.strftime("%A, %d %B · %I:%M %p")
        except (ValueError, TypeError):
            date_text = "Current local conditions"
        self.date_label.configure(text=date_text)

        code = int(current.get("weather_code", -1))
        description, icon = describe_weather(code)
        temperature = current.get("temperature_2m", 0)
        feels = current.get("apparent_temperature", 0)
        self.weather_icon.configure(text=icon)
        self.temperature_label.configure(text=f"{temperature:.0f}°C")
        self.description_label.configure(text=description)
        self.feels_label.configure(text=f"Feels like {feels:.0f}°C")

        self.metric_cards[0].update_values(
            f"{current.get('relative_humidity_2m', '—')}%",
            "Relative humidity"
        )
        self.metric_cards[1].update_values(
            f"{current.get('wind_speed_10m', '—')} km/h",
            f"Direction: {current.get('wind_direction_10m', '—')}°"
        )
        self.metric_cards[2].update_values(
            f"{current.get('pressure_msl', '—')} hPa",
            "Mean sea-level pressure"
        )
        self.metric_cards[3].update_values(
            f"{current.get('precipitation', '—')} mm",
            "Current precipitation"
        )

        self._update_hourly(hourly, local_time)
        self._update_daily(daily)
        self.status_var.set(f"Updated successfully · Data for {city}")
        self.search_button.configure(state="normal", text="Search")
        self.is_loading = False

    def _update_hourly(self, hourly, current_time):
        times = hourly.get("time", [])
        temperatures = hourly.get("temperature_2m", [])
        if not times or not temperatures:
            self.hourly_chart.set_data([], [])
            return

        start = 0
        if current_time in times:
            start = times.index(current_time)
        elif current_time:
            current_hour = current_time[:13]
            for index, time_value in enumerate(times):
                if time_value[:13] >= current_hour:
                    start = index
                    break

        end = min(start + 12, len(times), len(temperatures))
        labels = []
        values = []
        for index in range(start, end):
            try:
                labels.append(datetime.fromisoformat(times[index]).strftime("%I %p").lstrip("0"))
                values.append(float(temperatures[index]))
            except (ValueError, TypeError):
                continue
        self.hourly_chart.set_data(labels, values)

    def _update_daily(self, daily):
        dates = daily.get("time", [])
        codes = daily.get("weather_code", [])
        highs = daily.get("temperature_2m_max", [])
        lows = daily.get("temperature_2m_min", [])
        for index, card in enumerate(self.forecast_cards):
            if index >= len(dates):
                break
            try:
                day = datetime.fromisoformat(dates[index]).strftime("%a")
                _description, icon = describe_weather(int(codes[index]))
                card.update_values(
                    day, icon, float(highs[index]), float(lows[index])
                )
            except (ValueError, TypeError, IndexError):
                card.update_values("—", "🌡", 0, 0)

    def _show_error(self, message):
        self.status_var.set(message)
        self.search_button.configure(state="normal", text="Search")
        self.is_loading = False
