import os
import requests
import json
import dotenv
from typing import Optional, List, Dict
from datetime import datetime

dotenv.load_dotenv()

def get_access_token():
    url = "https://test.api.amadeus.com/v1/security/oauth2/token"
    
    payload = {
        "grant_type": "client_credentials",
        "client_id": os.getenv('API_KEY'),
        "client_secret": os.getenv('API_SECRET')
    }

    response = requests.post(url, data=payload)
    response.raise_for_status()
    
    return response.json()["access_token"]

class flight_services():
    def __init__(self):
        self.base_url = "https://test.api.amadeus.com"
    
    def airport_search(self,keyword: str):
        access_token = get_access_token()
        headers = {
            "Authorization": f"Bearer {access_token}"
        }

        params = {
            "keyword": keyword,
            "subType": "CITY,AIRPORT"
        }

        url = f"{self.base_url}/v1/reference-data/locations"

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json().get("data", [])

        return data

    def search_flights(
        self,
        origin: str,
        destination: str,
        departure_date: str,

        # ---- Basic Filters ----
        return_date: Optional[str] = None,
        adults: int = 1,
        children: int = 0,
        infants: int = 0,
        travel_class: str = "ECONOMY",
        currency_code: str = "INR",
        max_results: int = 10,

        # ---- Comfort Filters (Optional Only) ----
        non_stop: Optional[bool] = None,
        departure_time_window: Optional[tuple] = None,  # ("08:00", "18:00")
        arrival_time_window: Optional[tuple] = None,    # ("10:00", "22:00")
        max_price: Optional[int] = None,
        included_airlines: Optional[List[str]] = None,
        excluded_airlines: Optional[List[str]] = None,
    ) -> List[Dict]:

        url = f"{self.base_url}/v2/shopping/flight-offers"

        access_token = get_access_token()
        headers = {
            "Authorization": f"Bearer {access_token}"
        }

        # ---- Mandatory + Basic Defaults ----
        params = {
            "originLocationCode": origin,
            "destinationLocationCode": destination,
            "departureDate": departure_date,
            "adults": adults,
            "children": children,
            "infants": infants,
            "travelClass": travel_class,
            "currencyCode": currency_code,
            "max": max_results
        }

        if return_date:
            params["returnDate"] = return_date

        # ---- Optional Filters (ONLY IF PROVIDED) ----

        if non_stop is not None:
            params["nonStop"] = str(non_stop).lower()

        if max_price is not None:
            params["maxPrice"] = max_price

        if included_airlines:
            params["includedAirlineCodes"] = ",".join(included_airlines)

        if excluded_airlines:
            params["excludedAirlineCodes"] = ",".join(excluded_airlines)

        # ---- API Call ----
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        offers = response.json().get("data", [])

        # ---- Post-processing Filters (Time Windows) ----

        filtered_offers = []

        for offer in offers:
            itinerary = offer["itineraries"][0]
            segments = itinerary["segments"]

            departure_time = segments[0]["departure"]["at"]
            arrival_time = segments[-1]["arrival"]["at"]

            dep_time_obj = datetime.fromisoformat(departure_time)
            arr_time_obj = datetime.fromisoformat(arrival_time)

            # Departure Window Filter
            if departure_time_window:
                start, end = departure_time_window
                start_time = datetime.strptime(start, "%H:%M").time()
                end_time = datetime.strptime(end, "%H:%M").time()

                if not (start_time <= dep_time_obj.time() <= end_time):
                    continue

            # Arrival Window Filter
            if arrival_time_window:
                start, end = arrival_time_window
                start_time = datetime.strptime(start, "%H:%M").time()
                end_time = datetime.strptime(end, "%H:%M").time()

                if not (start_time <= arr_time_obj.time() <= end_time):
                    continue

            filtered_offers.append(offer)

        return filtered_offers
    
    def cheapest_dates(
            self,
            origin: str,
            destination: str,
            currency_code: str = 'INR',
            departure_date_range_start: str|None = None,
            departure_date_range_end: str|None = None,
            duration_of_trip: Optional[int] | None = None,
            one_way: Optional[bool] = None,
            non_stop: Optional[bool] = None,
    ):
        url = f"{self.base_url}/v1/shopping/flight-dates"

        access_token = get_access_token()
        headers = {
            "Authorization": f"Bearer {access_token}",
            "X-HTTP-Method-Override": "GET"
        }

        params = {
            "origin": origin,
            "destination": destination,
            # "currencyCode": currency_code
        }
        
        if one_way is not None:
            params["oneWay"] = str(one_way).lower()

        if non_stop is not None:
            params["nonStop"] = str(non_stop).lower()


        if departure_date_range_start:
            if departure_date_range_end:
                params["departureDate"] = f"{departure_date_range_start},{departure_date_range_end}"
            else:
                params["departureDate"] = f"{departure_date_range_start}"

        if not one_way and duration_of_trip != None:
            params['duration'] = str(duration_of_trip)

        print(params)
        response = requests.get(url, headers=headers, params=params)
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)
        response.raise_for_status()

        data = response.json().get("data", [])

        return data


    def airport_direct_destinations(
        self,
        departure_airport_code: str,
        arrival_country_code: Optional[str] = None
    ) -> List[Dict]:

        url = f"{self.base_url}/v1/airport/direct-destinations"

        access_token = get_access_token()

        headers = {
            "Authorization": f"Bearer {access_token}"
        }

        params = {
            "departureAirportCode": departure_airport_code
        }

        if arrival_country_code:
            params['arrivalCountryCode'] = arrival_country_code

        response = requests.get(url, headers=headers, params=params)

        # Debug helper
        if response.status_code != 200:
            print("STATUS:", response.status_code)
            print("RESPONSE:", response.text)

        response.raise_for_status()

        return response.json().get("data", [])
    
    def airline_destinaions(
            self,
            airline_code: str,
            arrival_country_code: Optional[str] = None
    ):
        url = f"{self.base_url}/v1/airline/destinations"

        access_token = get_access_token()

        headers = {
            "Authorization": f"Bearer {access_token}"
        }

        params = {
            "airlineCode": airline_code
        }

        if arrival_country_code:
            params['arrivalCountryCode'] = arrival_country_code

        
        response = requests.get(url, headers=headers, params=params)

        # Debug helper
        if response.status_code != 200:
            print("STATUS:", response.status_code)
            print("RESPONSE:", response.text)

        response.raise_for_status()

        return response.json().get("data", [])
        


