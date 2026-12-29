
import json
import urllib.request
import urllib.parse


def get_weather(city):

    city_url = "https://geocoding-api.open-meteo.com/v1/search?"

    params = urllib.parse.urlencode({
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    })

    try:
        with urllib.request.urlopen(city_url + params, timeout=15) as response:
            data = json.loads(response.read().decode())

        results = data.get("results", [])

        if not results:
            print("City not found!")
            return

        place = results[0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast?"

        weather_params = urllib.parse.urlencode({
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m",
            "timezone": "auto"
        })

        with urllib.request.urlopen(weather_url + weather_params, timeout=15) as response:
            weather_data = json.loads(response.read().decode())

        current = weather_data["current"]

        print("\n===== WEATHER REPORT =====")
        print("City:", place["name"])
        print("Country:", place.get("country", ""))
        print("Temperature:", current["temperature_2m"], "C")
        print("Feels Like:", current["apparent_temperature"], "C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")
        print("==========================")

    except Exception as error:
        print("Error:", error)


def main():

    print("WEATHER API INTEGRATION")

    while True:

        city = input("\nEnter city name (or exit): ").strip()

        if city.lower() == "exit":
            print("Thank you!")
            break

        if city:
            get_weather(city)
        else:
            print("Please enter city name!")


if __name__ == "__main__":
    main()
