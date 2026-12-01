import os
import requests
from dotenv import load_dotenv

load_dotenv() # reads your .env file
key = os.getenv("EIA_API_KEY") #pulls key out

url = "https://api.eia.gov/v2/petroleum/stoc/wstk/data/"
params = {
    "api_key": key,
    "frequency": "weekly",
    "data[0]": "value",
    "facets[series][]": "WCESTUS1",  # US crude stocks, excl. emergency reserve 
    "sort[0][column]": "period", 
    "sort[0][direction]": "desc",
    "length": 5,
}

response = requests.get(url, params=params)
rows = response.json()["response"]["data"]

for row in rows:
    print(row["period"], row["value"], row["units"])