import requests
import time
from datetime import date, timedelta, datetime, timezone
from dotenv import load_dotenv
load_dotenv()

import os
from supabase import create_client

# load env
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
print("RAPIDAPI_KEY:", RAPIDAPI_KEY[:6], "...loaded")
print("SUPABASE_URL:", os.getenv("SUPABASE_URL"))
print("SUPABASE_KEY:", "loaded" if os.getenv("SUPABASE_KEY") else "missing")


ORIGIN = "BOI"
FLIGHTLIMIT = 2
DESTINATIONS = ["NRT", "FRA", "SGN"]
TRIP_LENGTH = 14
day_index = datetime.now(timezone.utc).toordinal() % 4

if day_index == 0:
    OFFSETS = [30, 90]
elif day_index == 1:
    OFFSETS = [60, 120]
elif day_index == 2:
    OFFSETS = [90]
else:
    OFFSETS = [120]

def fetch_price(origin, dest, dep_date, ret_date):
    url = "https://google-flights2.p.rapidapi.com/api/v1/searchFlights"
    params = {
        "departure_id": origin,
        "arrival_id": dest,
        "outbound_date": dep_date,
        "return_date": ret_date,
        "travel_class": "ECONOMY",
        "adults": "1",
        "currency": "USD",
        "language_code": "en-US",
        "country_code": "US",
        "search_type": "best",
        
    }
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "hostel-world-api.p.rapidapi.com"
    }
    return requests.get(url, params=params, headers=headers).json()

def main():
    today = date.today()
    totalCalls = 0

    for dest in DESTINATIONS:
        for offset in OFFSETS:
            dep = today + timedelta(days=offset)
            ret = dep + timedelta(days=TRIP_LENGTH)

            data = fetch_price(ORIGIN, dest, dep.isoformat(), ret.isoformat())
            totalCalls += 1
            print(data)
            index = 0
            for flight in data["data"]["itineraries"]['topFlights']:
                if index > FLIGHTLIMIT:
                    continue
                else:
                    index += 1
                print(flight)
                print("\n\n\n")

                # Extract price from new JSON structure
                try:
                    price = flight["price"]
                except Exception:
                    print("No price returned, reason:", flight)
                    time.sleep(1.5)
                    continue
                
                airlines = []
                for leg in flight['flights']:
                    airlines.append(leg['airline'])

                # Insert into Supabase
                supabase.table("flight_price_raw").insert({
                    "date_collected": today.isoformat(),
                    "origin": ORIGIN,
                    "destination": dest,
                    "departure_date": dep.isoformat(),
                    "return_date": ret.isoformat(),
                    "price": price,
                    "raw_json": flight,
                    "offset": offset,
                    "airline": ','.join(airlines),
                    "num_stops": len(flight['flights'])
                }).execute()

                print(f"Inserted price {price} for {dest} on {dep}")
                print("TOTAL CALLS IS ", totalCalls)

                # Sleep AFTER every request
                time.sleep(0.1)


if __name__ == "__main__":
    main()
