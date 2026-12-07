import os
import requests
import smtplib
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

class NotificationManager:
    """ This class is responsible for sending notifications with the deal flight details. """

    def __init__(self):
        self._bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
        self._chat_id = os.environ["TELEGRAM_CHAT_ID"]
        self.email = os.environ["MY_EMAIL"]
        self.email_password = os.environ["MY_EMAIL_PASSWORD"]
        self.connection = smtplib.SMTP(os.environ["EMAIL_PROVIDER_SMTP_ADDRESS"])

    def send_telegram_notification(self, message_body):
        telegram_endpoint = f"https://api.telegram.org/bot{self._bot_token}/sendMessage"
        telegram_params = {
            "chat_id": self._chat_id,
            "parse_mode": "Markdown",
            "text": message_body
        }
        requests.get(telegram_endpoint, params=telegram_params)

    def send_emails(self, email_list, email_body):
        with self.connection:
            self.connection.starttls()
            self.connection.login(self.email, self.email_password)
            for email in email_list:
                self.connection.sendmail(
                    from_addr=self.email,
                    to_addrs=email,
                    msg=f"Subject:New Low Price Flight!\n\n{email_body}".encode('utf-8')
                )
