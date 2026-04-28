from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_KEY = os.getenv('OPENWEATHER_API_KEY')

def fetch_weather(city):
    if not API_KEY:
        raise ValueError("API Key Not Found. Please set the OPENWEATHER_API_KEY environment variable.")
    url = f"https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }
    
    response = requests.get(url, params=params, timeout=10)
    if response.status_code != 200:
        raise ValueError(f"Error fetching weather data: {response.status_code} - {response.text}")
    return response.json()

if __name__ == "__main__":
    city = input("Enter the city name: ")
    try:
        data = fetch_weather(city)
        print(f"Weather data for {city}: {data}")
    except Exception as e:
        print(f"An error occurred while fetching weather data from OpenWeather API: {e}")
    
    
    
