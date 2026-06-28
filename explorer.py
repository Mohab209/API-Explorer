import argparse
from clients.joke_client import JokeClient
from clients.country_client import CountryClient
from clients.weather_client import WeatherClient

def Joke():
    client = JokeClient()
    joke = client.get_random_joke()

    if joke is None:
        return 
    print(f"- {joke["setup"]}")
    print(f"{joke["punchline"]}😂😂")

def Country(name: str):
    client = CountryClient()
    country = client.get_country(name)
    if country is None:
        return
    for i,v in country.items():
        print(f"{i}: {v}")

def Weather(name: str):
    client = WeatherClient()
    weather = client.get_weather(name)
    if weather is None:
        return
    for i,v in weather.items():
        print(f"{i}: {v}")

def main():
    parser = argparse.ArgumentParser(description="Explore Data from APIs")
    subparser = parser.add_subparsers(dest= "command", required=True)

    #Joke Subcommand
    subparser.add_parser("joke", help="Get Random Joke")

    #Country Subcommand
    country_parser = subparser.add_parser("country", help="Get Country Info")
    country_parser.add_argument("name", help="Country Name (e.g. egypt)")

    #Weather Subcommand
    weather_parser = subparser.add_parser("weather", help="Get Current Weather")
    weather_parser.add_argument("city", help="City Name (e.g. cairo)")

    args = parser.parse_args()

    if args.command == "joke":
        Joke()
    elif args.command == "country":
        Country(args.name)
    elif args.command == "weather":
        Weather(args.city)
if __name__ == "__main__":
    main()