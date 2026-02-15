import platform
import datetime
import os

import requests
import json



# Get Access Token
def get_access_token():
    url = "https://test.api.amadeus.com/v1/security/oauth2/token"
    
    payload = {
        "grant_type": "client_credentials",
        "client_id": API_KEY,
        "client_secret": API_SECRET
    }

    response = requests.post(url, data=payload)
    response.raise_for_status()
    
    return response.json()["access_token"]


# 2️⃣ Search Flight Offers
def search_flights(access_token):
    url = "https://test.api.amadeus.com/v2/shopping/flight-offers"

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    params = {
        "originLocationCode": "BOM",        # Mumbai
        "destinationLocationCode": "DXB",   # Dubai
        "departureDate": "2026-05-10",
        "returnDate": "2026-05-15",
        "adults": 1,
        "travelClass": "ECONOMY",
        "nonStop": "true",
        "currencyCode": "INR",
        "max": 5
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    token = get_access_token()
    flight_data = search_flights(token)

    # Pretty print first result
    print(json.dumps(flight_data["data"][0], indent=2))
