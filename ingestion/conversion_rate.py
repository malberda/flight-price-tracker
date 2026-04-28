import requests
import time
from datetime import date, timedelta, datetime, timezone
from dotenv import load_dotenv
import statistics
load_dotenv()

import os
from supabase import create_client

# load env
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))
print("RAPIDAPI_KEY:", RAPIDAPI_KEY[:6], "...loaded")
print("SUPABASE_URL:", os.getenv("SUPABASE_URL"))
print("SUPABASE_KEY:", "loaded" if os.getenv("SUPABASE_KEY") else "missing")


def fetch_fx_rate():
    url = "https://currency-converter5.p.rapidapi.com/currency/convert"
    params = {"format": 'json', "from": 'USD', 'to': "VND", 'amount': 1}
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "currency-converter5.p.rapidapi.com"
    }
    r = requests.get(url, params=params, headers=headers).json()
    print(r)
    return r


def main():
    today = date.today()
    fx_rate = fetch_fx_rate()
    rate = fx_rate['rates']['VND']['rate']
    print('rate is', rate)
    supabase.table("daily_conversion_rate").insert({
        "date": today.isoformat(),
        "vnd_to_usd": rate
    }).execute()

if __name__ == "__main__":
    main()
