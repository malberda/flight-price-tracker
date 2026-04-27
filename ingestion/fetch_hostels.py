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


GUESTS = 1
NUM_NIGHTS = 1
day_index = datetime.now(timezone.utc).toordinal() % 4

if day_index == 0:
    OFFSET = 30
elif day_index == 1:
    OFFSET = 60
elif day_index == 2:
    OFFSET = 90
else:
    OFFSET = 120

CITY_ROTATION = { #needs codes
    "japan": ["tokyo", "osaka", "kyoto"],
    "germany": ["berlin", "munich"],
    "amsterdam": ["amsterdam"],
    "belgium": ["brussels"],
    "vietnam": ["hanoi", "ho_chi_minh"],
}

CITY_CODES = {
    "berlin": 26,
    "munich": 20,
    "amsterdam": 15,
    "tokyo": 452,
    "osaka": 1420,
    "kyoto": 1478,
    "hanoi": 272,
    "ho_chi_minh": 20841,
    "brussels": 35,
}

ALL_CITIES = [
    "tokyo", "osaka", "kyoto",
    "berlin", "munich",
    "amsterdam",
    "brussels",
    "hanoi", "ho_chi_minh", 
]

day_index = datetime.utcnow().toordinal()

start = (day_index) % len(ALL_CITIES)
cities_today = [
    ALL_CITIES[(start + i*3) % len(ALL_CITIES)]
    for i in range(3)
]


def fetch_price(city_id, date_start, number_of_guests, number_of_nights):
    url = "https://hostel-world-api.p.rapidapi.com/hotel/search"
    params = {
        "guests": number_of_guests,
        "city_id": city_id,
        "num_nights": number_of_nights,
        "date_start": date_start,
    }
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "hostel-world-api.p.rapidapi.com"
    }
    return requests.get(url, params=params, headers=headers).json()

def main():
    today = date.today()
    date_start = today + timedelta(days=OFFSET)
    for city in [452]:#cities_today:
        data = fetch_price(452, date_start.isoformat(), GUESTS, NUM_NIGHTS)

        # print("relevant data", data, "\n\n\n\n\n")
        # print("relevant data v1", data['data'][0]['hotels'], "\n\n\n\n\n")
        for hotel in data['data'][0]['hotels']:
            for dorm in hotel['rooms']['dorms']:
                print("THE AVERAGE PRICES FOR DORMS IS IS ", dorm['average_price']['value'])
                print("THE CURRENCY IS  ", dorm['average_price']['currency'])

            for dorm in hotel['rooms']['privates']:
                print("THE AVERAGE PRICES FOR PRIVATES IS ", dorm['average_price']['value'])
                print("THE CURRENCY IS  ", dorm['average_price']['currency'])




print("Today's hostel cities:", cities_today)
if __name__ == "__main__":
    main()
