# ---------------------------------------
# REST API Demo - Tomorrow.io Weather
# ---------------------------------------

import requests
import json
import pandas as pd
import plotly.express as px
from pprint import pprint
from os import getenv

API_KEY = "HesrMGoJbPPWT0l4FkgBywHKf41QBOdV"
# API_KEY = getenv("API_KEY_TOMORROW")
LOCATION = "50.0755,14.4378"

def visualize_data(df: pd.DataFrame):
    """Vizualizace dat pomocí Plotly"""

    df_long = df.melt(id_vars="time", value_vars=["temperature", "humidity"],
                  var_name="metric", value_name="value")

    fig = px.line(df_long, x="time", y="value", color="metric",
                title="Teplota a vlhkost")
    fig.show()


def get_real_time_weather(location: str, api_key: str):
    """Získání aktuálního počasí z Tomorrow.io API"""
    # Sestavení URL pro API požadavek
    url = (
        f"https://api.tomorrow.io/v4/timelines?"
        f"location={location}"
        f"&fields=temperature,humidityAvg"
        f"&timesteps=1h"
        f"&apikey={api_key}"
        "&units=metric"
    )

    # Nastavení hlaviček pro požadavek
    headers = {"accept": "application/json", "accept-encoding": "deflate, gzip, br"}
    try:
        # Odeslání GET požadavku a zpracování odpovědi
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            # Ošetření chybových stavů HTTP
            print(f"Error: HTTP {response.status_code}, response: {response.text}")
            return None
    # Ošetření možných výjimek při požadavku a parsování JSON
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"JSON parsing failed: {e}")
        return None


def get_dataframe(json_body):
    """Transformace JSON odpovědi do pandas DataFrame"""
    intervals = json_body["data"]["timelines"][0]["intervals"]

    transformed = []
    for item in intervals:
        values = item["values"]
        transformed.append(
            {
                "time": item["startTime"],
                "temperature": values.get("temperature"),
                "humidity": values.get("humidityAvg"),  # správný klíč
            }
        )

    df = pd.DataFrame(transformed)
    return df


def main():
    print("--- Tomorrow.io Weather Demo ---")
    print("Stahuji data...")
    
    if not API_KEY:
        raise ValueError("API_KEY není nastaven v proměnných prostředí!")

    weather = get_real_time_weather(LOCATION, API_KEY)
    if not weather:
        print("Failed to get weather data")
        return

    print("Ukázka JSON odpovědi:")
    pprint(weather)

    # Transformace JSON do DataFrame
    df = get_dataframe(weather)
    
    try:
        # Uložení do CSV
        df.to_csv("weather.csv", index=False)
        print("Data uložena do weather.csv")
    except Exception as e:
        print(f"Failed to save CSV: {e}")
        return

    # Vizualizace
    visualize_data(df)


if __name__ == "__main__":
    main()
