import os
import sys
import requests

CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_api_key() -> str:
    key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if not key:
        key = input("Enter your OpenWeatherMap API key: ").strip()
    return key


def fetch_json(url: str, params: dict) -> dict | None:
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as err:
        status = err.response.status_code if err.response is not None else "unknown"
        print(f"API HTTP error ({status}): Check city name or API key.")
    except requests.exceptions.RequestException as err:
        print(f"Network error: {err}")
    return None


def display_weather(city: str, api_key: str) -> None:
    params = {"q": city, "appid": api_key, "units": "metric"}

    current = fetch_json(CURRENT_WEATHER_URL, params)
    if not current:
        return

    name = current.get("name", city)
    country = current.get("sys", {}).get("country", "")
    weather_list = current.get("weather", [])
    description = weather_list[0].get("description", "N/A").title() if weather_list else "N/A"
    main = current.get("main", {})
    wind = current.get("wind", {})

    print(f"\n=== Current Weather: {name}, {country} ===")
    print(f"Condition   : {description}")
    print(f"Temperature : {main.get('temp', 'N/A')} °C (Feels like: {main.get('feels_like', 'N/A')} °C)")
    print(f"Humidity    : {main.get('humidity', 'N/A')}%")
    print(f"Pressure    : {main.get('pressure', 'N/A')} hPa")
    print(f"Wind Speed  : {wind.get('speed', 'N/A')} m/s")

    forecast = fetch_json(FORECAST_URL, params)
    if forecast and forecast.get("list"):
        print("\n--- Upcoming Forecast (Next 5 slots) ---")
        for slot in forecast["list"][:5]:
            dt_txt = slot.get("dt_txt", "")
            temp = slot.get("main", {}).get("temp", "N/A")
            hum = slot.get("main", {}).get("humidity", "N/A")
            desc = slot.get("weather", [{}])[0].get("description", "").title()
            print(f"{dt_txt} | {temp} °C | Humidity: {hum}% | {desc}")


def main() -> None:
    api_key = get_api_key()
    if not api_key:
        print("API key is required.")
        sys.exit(1)

    city = input("Enter city name (e.g., Namakkal, Villupuram, Chennai): ").strip()
    if not city:
        print("City name cannot be empty.")
        sys.exit(1)

    display_weather(city, api_key)


if __name__ == "__main__":
    main()
