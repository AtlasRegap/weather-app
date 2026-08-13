import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

print(f"My API Key is {api_key}")


def get_weather(city_name: str) -> dict | None:
    """Fetches weather data for a given city from the OpenWeatherMap API."""
    
    # This is the base URL for the API. 
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city_name,
        "appid": api_key,
        "units": "metric"
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None
    except Exception as err:
        print(f"An other error occurred: {err}")

def display_weather_report(data: dict) -> None:
    city = data['name']
    temperature = data['main']['temp']
    humidity = data['main']['humidity']
    
    print(f"--- Weather Report for {city} ---")
    print(f"Temperature: {temperature}")
    print(f"Humidity: {humidity}%")

# --- Test Code ---
if __name__ == "__main__":
    city = "London"
    print(f"Fetching weather for {city}...")
    weather_data = get_weather(city)
    
    if weather_data:
        
        display_weather_report(weather_data)
    else:
        print("Failed to get weather data.")
