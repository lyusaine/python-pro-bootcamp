import requests
from datetime import datetime

PIXELA_ENDPOINT = "https://pixe.la/v1/users"
USERNAME = "YOUR USERNAME"
TOKEN = "YOUR SELF GENERATED TOKEN"
GRAPH_ID = "YOUR GRAPH ID"
HEADERS = {
    "X-USER-TOKEN": TOKEN
}

def create_user(endpoint, username, token):
    user_params = {
        "token": token,
        "username": username,
        "agreeTermsOfService": "yes",
        "notMinor": "yes",
    }

    response = requests.post(url=endpoint, json=user_params)
    return response.text


def create_graph(endpoint, username, graph_id, headers):
    graph_endpoint = f"{endpoint}/{username}/graphs"

    graph_config = {
        "id": graph_id,
        "name": "Cycling Graph",
        "unit": "Km",
        "type": "float",
        "color": "ajisai"
    }

    response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
    return response.text


def create_pixel(endpoint, username, graph_id, headers, current_date, quantity):
    pixel_creation_endpoint = f"{endpoint}/{username}/graphs/{graph_id}"

    pixel_data = {
        "date": current_date,
        "quantity": quantity
    }

    response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
    return response.text


def update_pixel(endpoint, username, graph_id, headers, current_date, quantity):
    update_endpoint = f"{endpoint}/{username}/graphs/{graph_id}/{current_date}"

    new_pixel_data = {
        "quantity": quantity
    }

    response = requests.put(url=update_endpoint, json=new_pixel_data, headers=headers)
    return response.text


def delete_pixel(endpoint, username, graph_id, headers, current_date):
    delete_endpoint = f"{endpoint}/{username}/graphs/{graph_id}/{current_date}"

    response = requests.delete(ur0l=delete_endpoint, headers=headers)
    return response.text


def formatted_date():
    today = datetime.now()
    return today.strftime(r"%Y%m%d")

def menu():
    print("\n" * 20)
    print("Select operation:")
    print("1. Create user")
    print("2. Create graph")
    print("3. Create activity")
    print("4. Update activity")
    print("5. Delete activity")
    print("0. Exit")

if __name__ == "__main__":
    while True:
        menu()
        choice = input("Enter choice(0-5): ")
        if choice == "0":
            break
        elif choice == "1":
            result = create_user(PIXELA_ENDPOINT, USERNAME, TOKEN)
            print(result)
        elif choice == "2":
            result = create_graph(PIXELA_ENDPOINT, USERNAME, GRAPH_ID, HEADERS)
            print(result)
        elif choice == "3":
            quantity = input("How many Km did you ride today? ")
            result = create_pixel(PIXELA_ENDPOINT, USERNAME, GRAPH_ID, HEADERS, formatted_date(), quantity)
            print(result)
        elif choice == "4":
            quantity = input("Update today's Km: ")
            result = update_pixel(PIXELA_ENDPOINT, USERNAME, GRAPH_ID, HEADERS, formatted_date(), quantity)
            print(result)
        elif choice == "5":
            result = delete_pixel(PIXELA_ENDPOINT, USERNAME, GRAPH_ID, HEADERS, formatted_date())
            print(result)
        else:
            print("Invalid choice.")

    print("Exiting...Come back tomorrow!")
