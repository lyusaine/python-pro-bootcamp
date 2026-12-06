import requests_cache
from pprint import pprint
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
# pprint(sheet_data)
flight_search = FlightSearch()
notification_manager = NotificationManager()
ORIGIN_CITY_IATA = "BIO"

# ==================== Set the Dates ====================

tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))

# ==================== Find cheap flights ====================

for destination in sheet_data:
    pprint(f"Getting flights for {destination['city']}...")
    flights = flight_search.check_flights(
        origin_city_code=ORIGIN_CITY_IATA,
        destination_city_code=destination["iataCode"],
        from_time=tomorrow.strftime(r"%Y-%m-%d"),
        to_time=six_month_from_today.strftime(r"%Y-%m-%d")
    )

    cheapest_flight = find_cheapest_flight(flights, return_date=six_month_from_today.strftime(r"%Y-%m-%d"))
    pprint(f"{destination['city']}: EUR {cheapest_flight.price}")

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        pprint(f"Lower price flight found to {destination['city']}!")
        data_manager.update_lowest_price(destination["id"], cheapest_flight.price)

        # Send notification
        notification_manager.send_message(
            message=f"🛩️Low price alert! Only EUR {cheapest_flight.price} to fly "
                    f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                    f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
        )
