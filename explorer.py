import argparse
import json
from clients.joke_client import JokeClient
from clients.country_client import CountryClient
from clients.weather_client import WeatherClient

def save_to_json(data: dict, filename: str):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Saved to {filename}")

def Joke(save=False):
    client = JokeClient()
    joke = client.get_random_joke()

    if joke is None:
        return

    print(f"- {joke['setup']}")
    print(f"{joke['punchline']}😂😂")

    if save:
        save_to_json(joke, "joke.json")

def Country(name: str, save=False):
    client = CountryClient()
    country = client.get_country(name)

    if country is None:
        return

    for i, v in country.items():
        print(f"{i}: {v}")

    if save:
        save_to_json(country, f"{name}.json")

def Weather(name: str, save=False):
    client = WeatherClient()
    weather = client.get_weather(name)

    if weather is None:
        return

    for i, v in weather.items():
        print(f"{i}: {v}")

    if save:
        save_to_json(weather, f"{name}_weather.json")

def main():
    parser = argparse.ArgumentParser(description="Explore Data from APIs")
    subparser = parser.add_subparsers(dest="command", required=True)

    # Joke Subcommand
    joke_parser = subparser.add_parser("joke", help="Get Random Joke")
    joke_parser.add_argument("--save", action="store_true")

    # Country Subcommand
    country_parser = subparser.add_parser("country", help="Get Country Info")
    country_parser.add_argument("name", help="Country Name (e.g. egypt)")
    country_parser.add_argument("--save", action="store_true")

    # Weather Subcommand
    weather_parser = subparser.add_parser("weather", help="Get Current Weather")
    weather_parser.add_argument("city", help="City Name (e.g. cairo)")
    weather_parser.add_argument("--save", action="store_true")

    args = parser.parse_args()

    if args.command == "joke":
        Joke(args.save)

    elif args.command == "country":
        Country(args.name, args.save)

    elif args.command == "weather":
        Weather(args.city, args.save)

if __name__ == "__main__":
    main()