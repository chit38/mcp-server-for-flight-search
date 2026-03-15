from services.flights import flight_services
from typing import Optional, List, Dict
from utils.utils import normalize_flight_offers
from mcp.server.fastmcp import FastMCP

mcp_app = FastMCP("flightSearchServer")


client = flight_services()

@mcp_app.tool()
def airport_search(keyword: str):
    """
    Search airports from city name or IATA code and Search city name using aiport name or IATA code using Amadeus API.
    """

    data = client.airport_search(keyword)
    normalized = []
    for item in data:
        normalized.append({
            "name": item.get("name"),
            "iataCode": item.get("iataCode"),
            "type": item.get("subType"),
            "country": item.get("address", {}).get("countryCode")
        })

    return normalized

@mcp_app.tool()
def get_flight_search_results(
    origin: str,
    destination: str,
    departure_date: str,

    # Basic Filters
    return_date: Optional[str] = None,
    adults: int = 1,
    children: int = 0,
    infants: int = 0,
    travel_class: str = "ECONOMY",
    currency_code: str = "INR",
    max_results: int = 10,

    # Optional Filters
    non_stop: Optional[bool] = None,
    departure_time_window: Optional[tuple] = None,
    arrival_time_window: Optional[tuple] = None,
    max_price: Optional[int] = None,
    included_airlines: Optional[List[str]] = None,
    excluded_airlines: Optional[List[str]] = None,
):
    """
    Search flights between orgin and destinations according to given filters. 
    """

    # Step 1: Call API service
    filtered_offers = client.search_flights(
        origin=origin,
        destination=destination,
        departure_date=departure_date,
        return_date=return_date,
        adults=adults,
        children=children,
        infants=infants,
        travel_class=travel_class,
        currency_code=currency_code,
        max_results=max_results,
        non_stop=non_stop,
        departure_time_window=departure_time_window,
        arrival_time_window=arrival_time_window,
        max_price=max_price,
        included_airlines=included_airlines,
        excluded_airlines=excluded_airlines,
    )

    # Step 2: Normalize response
    normalized_results = normalize_flight_offers(filtered_offers)

    return normalized_results

def get_cheapest_dates(
    origin: str,
    destination: str,
    one_way: Optional[bool] = None,
    non_stop: Optional[bool] = None,
    departure_date_range_start: Optional[str] = None,
    departure_date_range_end: Optional[str] = None,
    currency_code: str = "INR",
    duration_of_trip: Optional[int] = None,
) -> List[Dict]:
    """
    MCP wrapper for cheapest flight dates search.
    Returns LLM-friendly sorted results.
    """

    raw_results = client.cheapest_dates(
        origin=origin,
        destination=destination,
        one_way=one_way,
        non_stop=non_stop,
        departure_date_range_start=departure_date_range_start,
        departure_date_range_end=departure_date_range_end,
        currency_code=currency_code,
        duration_of_trip=duration_of_trip,
    )

    # Normalize lightly for LLM
    normalized = []

    for item in raw_results:
        normalized.append({
            "origin": item["origin"],
            "destination": item["destination"],
            "departure_date": item["departureDate"],
            "return_date": item.get("returnDate"),
            "price": float(item["price"]["total"])
        })

    # Sort cheapest first
    normalized.sort(key=lambda x: x["price"])

    return normalized

@mcp_app.tool()
def get_direct_destinations(
    departure_airport_code: str,
    arrival_country_code: Optional[str] = None
) -> List[Dict]:
    """
    MCP wrapper for retrieving all nonstop destinations
    from a given airport.
    """

    raw_results = client.airport_direct_destinations(
        departure_airport_code=departure_airport_code,
        arrival_country_code=arrival_country_code
    )

    normalized = []

    for item in raw_results:
        normalized.append({
            "destination": item.get("iataCode"),
            "country": item.get("address", {}).get("countryName"),
            "cityname":item.get("address", {}).get("cityName")
        })

    # Sort alphabetically by destination
    normalized.sort(key=lambda x: x["destination"])

    return normalized

@mcp_app.tool()
def get_airline_destinations(
        airline_code: str,
        arrival_country_code: Optional[str] = None
):
    '''
    Function for retrieving all destinations served by an airline. 
    '''
    data = client.airline_destinaions(
        airline_code=airline_code,
        arrival_country_code=arrival_country_code
    )

    normalised = []

    for item in data:
        normalised.append({
            "destination": item.get("iataCode"),
            "country": item.get("address", {}).get("countryName"),
            "cityname":item.get("name"),
        })

    return normalised

if __name__ == '__main__':
    mcp_app.run()

# print("Testing Airport search API")
# print(airport_search('Mumbai'))

# print('\n')
# print("Testing flight search api")
# print(get_flight_results('BOM', 'DXB', '2026-04-15'))

# print('\n')
# print('Testing direct destination API')
# print(get_direct_destinations('BOM', 'IN'))

# print('\n')
# print('Testing Airline destination API')
# print(get_airline_destinations('AI', 'IN'))