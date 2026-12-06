import os
import requests
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

class NotificationManager:
    """ This class is responsible for sending notifications with the deal flight details. """

    def __init__(self):
        self._bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
        self._chat_id = os.environ["TELEGRAM_CHAT_ID"]

    def send_message(self, message):
        telegram_endpoint = f"https://api.telegram.org/bot{self._bot_token}/sendMessage"
        telegram_params = {
            "chat_id": self._chat_id,
            "parse_mode": "Markdown",
            "text": message
        }
        requests.get(telegram_endpoint, params=telegram_params)
