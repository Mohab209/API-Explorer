# API Explorer 🔍

A simple CLI tool to fetch data from various free APIs and optionally save the results to JSON files.

## Features

- 😂 Get a random joke
- 🌍 Look up country information
- 🌤️ Check current weather in Egyptian cities
- 💾 Optionally save any result to a JSON file

---

## Installation

```bash
git clone https://github.com/Mohab209/API-Explorer.git
cd api-explorer

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

---

Requires Python 3.12 or newer. On macOS/Linux activate with `source venv/bin/activate`.

The `country` command needs a REST Countries API key: copy `.env.example` to `.env` and set `RESTCOUNTRIES_API_KEY`.

---

## Usage

### Get a random joke

```bash
python explorer.py joke
```

### Look up a country

```bash
python explorer.py country egypt
python explorer.py country japan
python explorer.py country brazil
```

### Get the current weather in an Egyptian city

```bash
python explorer.py weather Cairo
python explorer.py weather Alexandria
```

---

## Save Results to a JSON File

Add the `--save` flag to any command:

```bash
python explorer.py country egypt --save
python explorer.py weather Cairo --save
python explorer.py joke --save
```

---

## Project Structure

```text
api-explorer/
├── clients/
│   ├── joke_client.py
│   ├── country_client.py
│   └── weather_client.py
├── explorer.py
├── egypt_cities.json
├── .env.example
├── requirements.txt
└── README.md
```

---

## APIs Used

- [Official Joke API](https://official-joke-api.appspot.com)
- [REST Countries API](https://api.restcountries.com/countries/v5)
- [Open-Meteo API](https://api.open-meteo.com/v1/forecast)

---

## Author

**Mohab Ahmed**  
Data Analyst
