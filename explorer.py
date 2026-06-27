import argparse
from clients.joke_client import JokeClient

def main():
    parser = argparse.ArgumentParser(description="Explore Data from APIs")
    parser.add_argument("commend", help="What to fetch Example: 'joke'")

    args = parser.parse_args()

    if args.commend == "joke":
        client = JokeClient()
        joke = client.get_random_joke()
        if joke is None:
            return
        print(f"- {joke["setup"]}")
        print(f"{joke["punchline"]}😂😂")
    else:
        print(f"Unknown Commend: {args.commend}")
if __name__ == "__main__":
    main()