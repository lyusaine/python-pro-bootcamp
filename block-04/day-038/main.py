import requests
from datetime import datetime
import os

GENDER = "male or female"
WEIGHT_KG = "weight as int"
HEIGHT_CM = "height as int"
AGE = "age as int"

APP_ID = os.environ["NT_APP_ID"]
API_KEY = os.environ["NT_API_KEY"]

NUTRITION_ENDPOINT = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
SHEETY_ENDPOINT = os.environ["SHEETY_ENDPOINT"]

workout_input = input("Tell me which exercises you did: ")

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

parameters = {
    "query": workout_input,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE,
    "gender": GENDER
}

response = requests.post(NUTRITION_ENDPOINT, json=parameters, headers=headers)
result = response.json()

# Saving the data in a Spreadsheet
today_date = datetime.now().strftime(r"%d/%m/%Y")
now_time = datetime.now().strftime(r"%X")

bearer_headers = {
    "Authorization": f"Bearer {os.environ['TOKEN']}"
}

for exercise in result["exercises"]:
    sheet_input = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    sheety_response = requests.post(SHEETY_ENDPOINT, json=sheet_input, headers=bearer_headers)
    print(sheety_response.text)
