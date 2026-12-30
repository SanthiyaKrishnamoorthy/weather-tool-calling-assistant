
from weather_tool import get_weather


def main():
    city = input("Enter city name: ")

    try:
        weather = get_weather(city)

        print("\n========== WEATHER REPORT ==========")

        print(f"City: {weather['city']}")
        print(f"State: {weather['state']}")
        print(f"Country: {weather['country']}")

        print(f"\nTemperature: {weather['temperature']} °C")
        print(f"Feels Like: {weather['feels_like']} °C")
        print(f"Condition: {weather['condition']}")

        print(f"Humidity: {weather['humidity']}%")
        print(f"Rain: {weather['rain']} mm")
        print(f"Cloud Cover: {weather['cloud_cover']}%")

        print(f"Wind Speed: {weather['wind_speed']} km/h")
        print(f"Wind Direction: {weather['wind_direction']}°")

        print(f"\nTimezone: {weather['timezone']}")
        print(f"Observation Time: {weather['observation_time']}")

        print("====================================")

    except Exception as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
