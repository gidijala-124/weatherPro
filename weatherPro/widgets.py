"""Reusable UI widgets for WeatherPro."""
import customtkinter as ctk
import tkinter as tk
from .config import COLORS


class Panel(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            fg_color=COLORS["surface"],
            corner_radius=18,
            border_width=1,
            border_color=COLORS["border"],
            **kwargs,
        )


class MetricCard(Panel):
    def __init__(self, master, title, icon, accent):
        super().__init__(master, corner_radius=15)
        self.grid_columnconfigure(0, weight=1)
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(14, 5))
        ctk.CTkLabel(
            top, text=icon, font=ctk.CTkFont(size=17), text_color=accent
        ).pack(side="left")
        ctk.CTkLabel(
            top, text=title, font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLORS["muted"]
        ).pack(side="left", padx=8)
        self.value_label = ctk.CTkLabel(
            self, text="—", font=ctk.CTkFont(size=23, weight="bold"),
            text_color=COLORS["text"]
        )
        self.value_label.pack(anchor="w", padx=16, pady=(2, 0))
        self.detail_label = ctk.CTkLabel(
            self, text="Waiting for data", font=ctk.CTkFont(size=10),
            text_color=COLORS["muted"]
        )
        self.detail_label.pack(anchor="w", padx=16, pady=(0, 14))

    def update_values(self, value, detail):
        self.value_label.configure(text=value)
        self.detail_label.configure(text=detail)


class ForecastDay(Panel):
    def __init__(self, master):
        super().__init__(master, corner_radius=13)
        self.configure(height=116)
        self.pack_propagate(False)
        self.day = ctk.CTkLabel(
            self, text="—", font=ctk.CTkFont(size=11, weight="bold"),
            text_color=COLORS["muted"]
        )
        self.day.pack(pady=(12, 3))
        self.icon = ctk.CTkLabel(
            self, text="🌤", font=ctk.CTkFont(size=22)
        )
        self.icon.pack(pady=1)
        self.temps = ctk.CTkLabel(
            self, text="— / —", font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLORS["text"]
        )
        self.temps.pack(pady=(3, 0))

    def update_values(self, day, icon, high, low):
        self.day.configure(text=day)
        self.icon.configure(text=icon)
        self.temps.configure(text=f"{high:.0f}°  /  {low:.0f}°")


class HourlyChart(ctk.CTkFrame):
    """A lightweight temperature chart drawn with Tkinter Canvas."""

    def __init__(self, master):
        super().__init__(master, fg_color="transparent", height=190)
        self.canvas = tk.Canvas(
            self, height=180, bg=COLORS["surface"],
            highlightthickness=0, bd=0
        )
        self.canvas.pack(fill="both", expand=True)
        self.values = []
        self.bind("<Configure>", lambda _event: self.draw())

    def set_data(self, labels, values):
        self.labels = labels
        self.values = values
        self.after(50, self.draw)

    def draw(self):
        canvas = self.canvas
        canvas.delete("all")
        width = max(canvas.winfo_width(), 320)
        height = 180
        if not self.values:
            canvas.create_text(
                width / 2, 80, text="Hourly forecast will appear here",
                fill=COLORS["muted"], font=("Arial", 11)
            )
            return

        left, right, top, bottom = 28, width - 24, 22, 132
        low = min(self.values) - 2
        high = max(self.values) + 2
        span = max(high - low, 1)
        points = []
        count = len(self.values)

        for index, value in enumerate(self.values):
            x = left + (right - left) * index / max(count - 1, 1)
            y = bottom - (value - low) / span * (bottom - top)
            points.append((x, y))

        for fraction in (0, 0.5, 1):
            y = bottom - fraction * (bottom - top)
            canvas.create_line(
                left, y, right, y, fill=COLORS["border"], dash=(3, 5)
            )

        if len(points) > 1:
            for first, second in zip(points, points[1:]):
                canvas.create_line(
                    first[0], first[1], second[0], second[1],
                    fill=COLORS["accent"], width=3, smooth=True
                )

        for index, (x, y) in enumerate(points):
            canvas.create_oval(
                x - 4, y - 4, x + 4, y + 4,
                fill=COLORS["accent"], outline=COLORS["surface"]
            )
            canvas.create_text(
                x, y - 16, text=f"{self.values[index]:.0f}°",
                fill=COLORS["text"], font=("Arial", 9, "bold")
            )
            if index < len(self.labels):
                canvas.create_text(
                    x, 158, text=self.labels[index],
                    fill=COLORS["muted"], font=("Arial", 8)
                )
