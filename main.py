from fastapi import FastAPI, HTTPException, Request
from fetch_weather import fetch_weather
from datetime import datetime, timezone, timedelta
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import os


app = FastAPI()

app.add_middleware(
  CORSMiddleware,
  allow_origins=["http://localhost:3000"],
  allow_methods=["*"],
  allow_headers=["*"],
)
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "templates"))

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


# Endpoint to get weather data for a city
@app.get("/weather/{city}")
def get_weather(city: str):
    try:
        weather_data = fetch_weather(city)
        return weather_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(f"An error occurred while fetching the weather details: {e.__str__()}"))
    

# get weather summary for a city
@app.get("/weather_summary/{city}")
def get_weather_summary(city : str):
    try:
        weather_data = fetch_weather(city)
        ist = timezone(timedelta(hours=5, minutes=30))
        sunrise = datetime.fromtimestamp(weather_data.get("sys", {}).get("sunrise"), tz=timezone.utc).astimezone(ist)
        sunset = datetime.fromtimestamp(weather_data.get("sys", {}).get("sunset"), tz=timezone.utc).astimezone(ist)
        
        summary = {
            "city": weather_data.get("name"),
            "temperature": weather_data.get("main", {}).get("temp"),
            "description": weather_data.get("weather", [{}])[0].get("description"),
            "humidity": weather_data.get("main", {}).get("humidity"),
            "wind_speed": weather_data.get("wind", {}).get("speed"),
            "weather": weather_data.get("weather", [{}])[0].get("description"),
            "sunrise_time": sunrise.isoformat(),
            "sunset_time": sunset.isoformat()
        }
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(f"An error occurred while fetching the weather details: {e.__str__()}"))