import requests_cache
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

# ==================== Conserve requests ====================
requests_cache.install_cache(
    "flight_cache",
    urls_expire_after={
        "*.sheety.co*": requests_cache.DO_NOT_CACHE,
        "*": 3600
    }
)

# ==================== Setup ====================
data_manager = DataManager()
sheet_data = data_manager.get_destination_data()

flight_search = FlightSearch()
notification_manager = NotificationManager()

# ==================== Retrieve customer emails ====================
customer_data = data_manager.get_customer_emails()
customer_email_list = [row["whatIsYourEmail"] for row in customer_data]

# ==================== Set the Dates and Origin Airport ====================
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))
ORIGIN_CITY_IATA = "BIO"

# ==================== Search for direct flights ====================
for destination in sheet_data:
    print(f"Getting direct flights for {destination['city']}...")
    flights = flight_search.check_flights(
        origin_city_code=ORIGIN_CITY_IATA,
        destination_city_code=destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )
    cheapest_flight = find_cheapest_flight(flights, return_date=six_month_from_today.strftime(r"%Y-%m-%d"))
    print(f"{destination['city']}: EUR {cheapest_flight.price}")

    # ==================== Search for indirect flight if N/A ====================
    if cheapest_flight.price == "N/A":
        print(f"No direct flight to {destination['city']}. Looking for indirect flights...")
        stopover_flights = flight_search.check_flights(
            origin_city_code=ORIGIN_CITY_IATA,
            destination_city_code=destination["iataCode"],
            from_time=tomorrow,
            to_time=six_month_from_today,
            is_direct=False
        )
        cheapest_flight = find_cheapest_flight(stopover_flights, return_date=six_month_from_today.strftime(r"%Y-%m-%d"))
        print(f"Cheapest indirect flight price is: EUR {cheapest_flight.price}")

    # ==================== Update prices spreadsheet ====================
    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        data_manager.update_lowest_price(destination["id"], cheapest_flight.price)
        
    # ==================== Send notifications and Emails ====================
        if cheapest_flight.stops == 0:
            message=f"🛩️Low price alert! Only EUR {cheapest_flight.price} to fly direct "\
                    f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "\
                    f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
        else:
            message=f"🛩️Low price alert! Only EUR {cheapest_flight.price} to fly "\
                    f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "\
                    f"with {cheapest_flight.stops} stop(s) "\
                    f"departing on {cheapest_flight.out_date} and returning on {cheapest_flight.return_date}."

        notification_manager.send_telegram_notification(message_body=message)

        notification_manager.send_emails(email_list=customer_email_list, email_body=message)
