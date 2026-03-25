import requests
import json
import os
import time
from datetime import datetime

CACHE_FILE = "weather_cache.json"
CACHE_SECONDS = 1800  # 30 min


def load_cache():
    if not os.path.exists(CACHE_FILE):
        return {}

    try:
        with open(CACHE_FILE) as f:
            data = json.load(f)

        # Remove expired entries
        valid_data = {}
        for city, info in data.items():
            if time.time() - info.get("timestamp", 0) < CACHE_SECONDS:
                valid_data[city] = info

        return valid_data

    except:
        return {}


def save_cache(city, info):
    data = load_cache()

    data[city.lower()] = {
        "info": info,
        "timestamp": time.time(),
        "fetched": datetime.now().strftime("%H:%M")
    }

    with open(CACHE_FILE, "w") as f:
        json.dump(data, f)


def get_weather(city):
    cache = load_cache()

    if city.lower() in cache:
        print(f"Using cached data ({cache[city.lower()]['fetched']})")
        return cache[city.lower()]["info"]

    url = f"http://wttr.in/{city}?format=j1"

    try:
        r = requests.get(url, timeout=6)
        r.raise_for_status()
        data = r.json()

        current = data["current_condition"][0]

        info = {
            "temp_c": current["temp_C"],
            "feelslike_c": current["FeelsLikeC"],
            "weather": current["weatherDesc"][0]["value"],
            "humidity": current["humidity"],
            "wind_kph": current["windspeedKmph"]
        }

        save_cache(city, info)
        return info

    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    print("Quick Weather CLI (uses wttr.in)\n")

    while True:
        print("1. Check weather")
        print("2. Exit")

        ch = input("Choose option: ")

        if ch == "2":
            break

        if ch != "1":
            print("Choose 1 or 2")
            continue

        city = input("City name (e.g. New York): ").strip()

        if not city:
            continue

        weather = get_weather(city)

        if weather:
            print(f"\n{city.title()} right now:")
            print(f"Condition: {weather['weather']}")
            print(f"Temperature: {weather['temp_c']}°C "
                  f"(feels like {weather['feelslike_c']}°C)")
            print(f"Humidity: {weather['humidity']}%")
            print(f"Wind: {weather['wind_kph']} km/h")
        else:
            print("Could not fetch weather.")


if __name__ == "__main__":
    main()