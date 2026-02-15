Perfect.
Since you're building **one MCP tool per Amadeus API**, let’s define a **clean, minimal, production-ready set** for a *flight planning-only agent* (no booking).

We’ll use:

* Only APIs available in **Amadeus Self-Service (test environment)**
* Only those useful for **planning, optimization, and intelligence**
* Structured in a way that fits directly into MCP tools

---

# ✈️ Final API Stack for Your Flight Planning Agent

| # | API Name                    | API Use                                   | Endpoint                           | MCP Tool Purpose           |
| - | --------------------------- | ----------------------------------------- | ---------------------------------- | -------------------------- |
| 1 | Airport & City Search       | Convert natural language city → IATA code | `/v1/reference-data/locations`     | Resolve airport codes      |
| 2 | Flight Offers Search        | Get priced flight offers                  | `/v2/shopping/flight-offers`       | Core flight search         |
| 3 | Flight Dates                | Find cheapest dates                       | `/v1/shopping/flight-dates`        | Flexible date optimization |
| 4 | Flight Destinations         | Budget-based destination discovery        | `/v1/shopping/flight-destinations` | Inspiration mode           |
| 5 | Airline Lookup              | Convert airline codes → names             | `/v1/reference-data/airlines`      | Clean output formatting    |
| 6 | Airport Direct Destinations | List nonstop routes from airport          | `/v1/airport/direct-destinations`  | Direct route intelligence  |

---

Now let’s go API by API in the structure you requested.

---

# 1️⃣ Airport & City Search

### API Name

Airport & City Search

### Use

Convert user input like “Mumbai” → `BOM`

### Endpoint

```
GET /v1/reference-data/locations
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/airport-and-city-search](https://developers.amadeus.com/self-service/category/air/api-doc/airport-and-city-search)

---

### Sample Input JSON (query params)

```json
{
  "keyword": "Mumbai",
  "subType": "CITY,AIRPORT"
}
```

---

### Sample Output JSON

```json
{
  "data": [
    {
      "type": "location",
      "subType": "CITY",
      "name": "Mumbai",
      "iataCode": "BOM",
      "address": {
        "countryCode": "IN"
      }
    }
  ]
}
```

---

# 2️⃣ Flight Offers Search (Core API)

### API Name

Flight Offers Search

### Use

Search available flight offers with pricing.

### Endpoint

```
GET /v2/shopping/flight-offers
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/flight-offers-search](https://developers.amadeus.com/self-service/category/air/api-doc/flight-offers-search)

---

### Sample Input JSON

```json
{
  "originLocationCode": "BOM",
  "destinationLocationCode": "DXB",
  "departureDate": "2026-05-10",
  "returnDate": "2026-05-15",
  "adults": 1,
  "travelClass": "ECONOMY",
  "nonStop": true,
  "currencyCode": "INR",
  "max": 5
}
```

---

### Sample Output JSON (Simplified)

```json
{
  "data": [
    {
      "type": "flight-offer",
      "price": {
        "currency": "INR",
        "total": "18500"
      },
      "itineraries": [
        {
          "duration": "PT3H25M",
          "segments": [
            {
              "departure": {
                "iataCode": "BOM",
                "at": "2026-05-10T09:00:00"
              },
              "arrival": {
                "iataCode": "DXB",
                "at": "2026-05-10T11:25:00"
              },
              "carrierCode": "EK"
            }
          ]
        }
      ],
      "validatingAirlineCodes": ["EK"]
    }
  ]
}
```

---

# 3️⃣ Flight Dates (Cheapest Date Search)

### API Name

Flight Dates

### Use

Find cheapest prices within a date range.

### Endpoint

```
GET /v1/shopping/flight-dates
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/flight-dates](https://developers.amadeus.com/self-service/category/air/api-doc/flight-dates)

---

### Sample Input JSON

```json
{
  "origin": "BOM",
  "destination": "DXB",
  "departureDate": "2026-05-01,2026-05-31",
  "oneWay": false,
  "duration": 5
}
```

---

### Sample Output JSON

```json
{
  "data": [
    {
      "type": "flight-date",
      "origin": "BOM",
      "destination": "DXB",
      "departureDate": "2026-05-12",
      "returnDate": "2026-05-17",
      "price": {
        "total": "17200"
      }
    }
  ]
}
```

---

# 4️⃣ Flight Destinations (Budget Discovery)

### API Name

Flight Destinations

### Use

Suggest destinations within a given budget.

### Endpoint

```
GET /v1/shopping/flight-destinations
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/flight-destinations](https://developers.amadeus.com/self-service/category/air/api-doc/flight-destinations)

---

### Sample Input JSON

```json
{
  "origin": "BOM",
  "maxPrice": 20000
}
```

---

### Sample Output JSON

```json
{
  "data": [
    {
      "type": "flight-destination",
      "origin": "BOM",
      "destination": "DXB",
      "departureDate": "2026-06-10",
      "returnDate": "2026-06-15",
      "price": {
        "total": "19000"
      }
    }
  ]
}
```

---

# 5️⃣ Airline Lookup

### API Name

Airline Code Lookup

### Use

Convert airline code → full airline name.

### Endpoint

```
GET /v1/reference-data/airlines
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/airline-code-lookup](https://developers.amadeus.com/self-service/category/air/api-doc/airline-code-lookup)

---

### Sample Input JSON

```json
{
  "airlineCodes": "EK"
}
```

---

### Sample Output JSON

```json
{
  "data": [
    {
      "type": "airline",
      "iataCode": "EK",
      "businessName": "Emirates",
      "commonName": "Emirates"
    }
  ]
}
```

---

# 6️⃣ Airport Direct Destinations

### API Name

Airport Direct Destinations

### Use

Find all nonstop destinations from an airport.

### Endpoint

```
GET /v1/airport/direct-destinations
```

### API Reference

[https://developers.amadeus.com/self-service/category/air/api-doc/airport-direct-destinations](https://developers.amadeus.com/self-service/category/air/api-doc/airport-direct-destinations)

---

### Sample Input JSON

```json
{
  "departureAirportCode": "BOM"
}
```

---

### Sample Output JSON

```json
{
  "data": [
    {
      "type": "location",
      "iataCode": "DXB",
      "address": {
        "countryName": "United Arab Emirates"
      }
    }
  ]
}
```

---

# ✅ Final Clean MCP Tool Mapping

| MCP Tool Name         | Backed By API               |
| --------------------- | --------------------------- |
| resolve_location      | Airport & City Search       |
| search_flights        | Flight Offers Search        |
| search_cheapest_dates | Flight Dates                |
| discover_destinations | Flight Destinations         |
| resolve_airline       | Airline Lookup              |
| get_direct_routes     | Airport Direct Destinations |

---

# 🔥 This Is Now Enterprise-Clean

Your architecture will look like:

LLM
→ resolve_location
→ search_cheapest_dates
→ search_flights
→ resolve_airline
→ optimization layer

This is now a **serious agentic system**, not a demo.

---

If you'd like next, I can:

* Design exact **MCP tool schemas**
* Create a **clean folder structure**
* Build a **complete architecture diagram**
* Or help design your **hotel API stack**

What should we tackle next?
