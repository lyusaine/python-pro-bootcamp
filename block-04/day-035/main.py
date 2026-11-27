import requests
import os

OMW_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("OWM_API_KEY")

weather_params = {
    "lat": 43.362530,
    "lon": -1.791500,
    "appid": api_key,
    "cnt": 4
}

response = requests.get(OMW_ENDPOINT, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    print("☔It's going to rain today, Remember to bring an umbrella.")
