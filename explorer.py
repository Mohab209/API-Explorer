import argparse
from clients.joke_client import JokeClient
from clients.country_client import CountryClient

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


def main():
    parser = argparse.ArgumentParser(description="Explore Data from APIs")
    subparser = parser.add_subparsers(dest= "commend", required=True)

    #Joke Subcommend
    subparser.add_parser("joke", help="Get Random Joke")

    #Country Subcommend
    country_parser = subparser.add_parser("country", help="Get Country Info")
    country_parser.add_argument("name", help="Country Name (e.g. egypt)")

    args = parser.parse_args()

    if args.commend == "joke":
        Joke()
    elif args.commend == "country":
        Country(args.name)
if __name__ == "__main__":
    main()