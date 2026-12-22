"""Entry point for WeatherPro."""
from weatherpro.app import WeatherProApp


def main():
    app = WeatherProApp()
    app.mainloop()


if __name__ == "__main__":
    main()
