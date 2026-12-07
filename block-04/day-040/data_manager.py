import os
import requests
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

class DataManager:
    """ This class is responsible for talking to the Google Sheet. """

    def __init__(self):
        self._token = os.environ["BEARER_TOKEN"]
        self._bearer_headers = {"Authorization": f"Bearer {self._token}"}
        self.prices_endpoint = os.environ["SHEETY_PRICES_ENDPOINT"]
        self.users_endpoint = os.environ["SHEETY_USERS_ENDPOINT"]
        self.destination_data = {}
        self.customer_data = {}

    def get_destination_data(self):
        response = requests.get(
            url=self.prices_endpoint,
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
            url=f"{self.prices_endpoint}/{row_id}",
            json=new_data,
            headers=self._bearer_headers
        )

    def get_customer_emails(self):
        response = requests.get(
            url=self.users_endpoint,
            headers=self._bearer_headers
        )
        data = response.json()
        self.customer_data = data["users"]
        return self.customer_data
