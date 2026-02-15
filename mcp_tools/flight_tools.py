from services.flights import flight_services
from typing import Optional, List
from utils.utils import normalize_flight_offers
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("flightSearchServer")


client = flight_services()

@mcp.tool()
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

@mcp.tool()
def get_flight_results(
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
    Searched files according to given filters. 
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


if __name__ == "__main__":
    mcp.run()

#print(get_flight_results(origin='BOM', destination='DXB', departure_date='2026-03-15'))