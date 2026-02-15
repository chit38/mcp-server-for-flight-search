import re
from datetime import datetime
from typing import List, Dict

def parse_duration(duration_str: str) -> int:
    """
    Convert ISO8601 duration (PT3H25M) into total minutes.
    """
    hours = re.search(r"(\d+)H", duration_str)
    minutes = re.search(r"(\d+)M", duration_str)

    h = int(hours.group(1)) if hours else 0
    m = int(minutes.group(1)) if minutes else 0

    return h * 60 + m


def normalize_flight_offers(filtered_offers: List[Dict]) -> List[Dict]:
    """
    Normalize already-filtered Amadeus flight offers.
    """

    normalized = []

    for offer in filtered_offers:

        price_total = float(offer["price"]["total"])
        currency = offer["price"]["currency"]

        itinerary = offer["itineraries"][0]
        segments = itinerary["segments"]

        total_duration_minutes = parse_duration(itinerary["duration"])
        stops = len(segments) - 1

        departure_dt = datetime.fromisoformat(
            segments[0]["departure"]["at"]
        )

        arrival_dt = datetime.fromisoformat(
            segments[-1]["arrival"]["at"]
        )

        segment_list = []

        for seg in segments:
            seg_departure = datetime.fromisoformat(
                seg["departure"]["at"]
            )
            seg_arrival = datetime.fromisoformat(
                seg["arrival"]["at"]
            )

            segment_list.append({
                "from": seg["departure"]["iataCode"],
                "to": seg["arrival"]["iataCode"],
                "departure_time": seg_departure.strftime("%H:%M"),
                "arrival_time": seg_arrival.strftime("%H:%M"),
                "airline": seg["carrierCode"],
                "flight_number": seg["number"]
            })

        normalized.append({
            "price": price_total,
            "currency": currency,
            "total_duration_minutes": total_duration_minutes,
            "stops": stops,
            "departure_time": departure_dt.strftime("%Y-%m-%d %H:%M"),
            "arrival_time": arrival_dt.strftime("%Y-%m-%d %H:%M"),
            "primary_airline": offer.get(
                "validatingAirlineCodes", ["Unknown"]
            )[0],
            "segments": segment_list
        })

    return normalized