import os
import requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("EIA_API_KEY")
url = "https://api.eia.gov/v2/petroleum/sum/sndw/facet/series/"
facets =  requests.get(url, params={"api_key": KEY}).json()["response"]["facets"]

for f in facets:
    if "unaccounted" in f["name"].lower() or "adjust" in f["name"].lower():
        print(f["id"], "|", f["name"])
        
 