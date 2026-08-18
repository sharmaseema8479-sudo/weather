import json
from urllib.parse import quote
from urllib.request import Request, urlopen

def get_weather(city):
    url = f"https://wttr.in/{quote(city)}?format=j1"
    request = Request(url, headers={"User-Agent": "WeatherApp"})

    with urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))

def main():
    print("Simple Weather App")
    print("Type exit to close.\n")

    while True:
        city = input("Enter city name: ").strip()

        if city.lower() == "exit":
            print("Goodbye!")
            break

        if not city:
            print("Please enter a city name.\n")
            continue

        try:
            data = get_weather(city)
            current = data["current_condition"][0]
            condition = current["weatherDesc"][0]["value"]

            print("\n--- Weather Details ---")
            print("Condition:", condition)
            print("Temperature:", current["temp_C"], "°C")
            print("Feels like:", current["FeelsLikeC"], "°C")
            print("Humidity:", current["humidity"], "%")
            print("Wind speed:", current["windspeedKmph"], "km/h\n")

        except Exception:
            print("Weather not found. Check city name or internet.\n")

if __name__ == "__main__":
    main()