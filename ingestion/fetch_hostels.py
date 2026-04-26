from datetime import datetime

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


print("Today's hostel cities:", cities_today)
