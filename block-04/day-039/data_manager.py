import os
import requests
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

SHEETY_PRICES_ENDPOINT = os.environ["SHEETY_ENDPOINT"]

class DataManager:
    """ This class is responsible for talking to the Google Sheet. """

    def __init__(self):
        self._token = os.environ["BEARER_TOKEN"]
        self._bearer_headers = {"Authorization": f"Bearer {self._token}"}
        self.destination_data = {}

    def get_destination_data(self):
        response = requests.get(
            url=SHEETY_PRICES_ENDPOINT,
            headers=self._bearer_headers
        )
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "price": {
                "lowestPrice": new_price
            }
        }
        requests.put(
            url=f"{SHEETY_PRICES_ENDPOINT}/{row_id}",
            json=new_data,
            headers=self._bearer_headers
        )
