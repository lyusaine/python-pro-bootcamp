import os
import requests
import smtplib
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

SMTP_ADDRESS = os.environ["EMAIL_PROVIDER_SMTP_ADDRESS"]
EMAIL = os.environ["MY_EMAIL"]
PASSWORD = os.environ["MY_EMAIL_PASSWORD"]

url = "https://www.amazon.es/DURACELL-Plus-Batteries-Pack-Reliability/dp/B094R69RXL"

header = {
    "Accept-Language": "es-ES,es;q=0.9,en-US;q=0.8,en;q=0.7",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:162.0) Gecko/20100101 Firefox/162.0"
}

response = requests.get(url, headers=header)

soup = BeautifulSoup(response.content, "html.parser")

price = soup.find(class_="a-offscreen").get_text()
price_without_currency = price.split("€")[0]
price_dot_format = price_without_currency.replace(",", ".")
price_as_float = float(price_dot_format)

title = soup.find(id="productTitle").get_text().strip()

BUY_PRICE = 15

if price_as_float < BUY_PRICE:
    message = f"{title} is on sale for {price}!"

    with smtplib.SMTP(SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        result = connection.login(EMAIL, PASSWORD)
        connection.sendmail(
            from_addr=EMAIL,
            to_addrs=EMAIL,
            msg=f"Subject: Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )
    print("Email sent!.")
