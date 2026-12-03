import os
import requests
import pandas as pd
import duckdb
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("EIA_API_KEY")
URL = "https://api.eia.gov/v2/petroleum/sum/sndw/data/"   # weekly supply & disposition

SERIES = {
    "WCRFPUS2": "production",
    "WCRIMUS2": "imports",
    "WCREXUS2": "exports",
    "WCRRIUS2": "refinery_input",
    "WCRSTUS1": "stocks",
}


def fetch_series(series_id):
    params = {
        "api_key": KEY,
        "frequency": "weekly",
        "data[0]": "value",
        "facets[series][]": series_id,
        "length": 5000,
    }
    response = requests.get(URL, params=params)
    if response.status_code != 200:
        print("ERROR:",series_id, response.status_code, response.text[:300])
        return None
    rows = response.json()["response"]["data"]
    if not rows:
        print("WARNING: no data for", series_id)
        return None
    df = pd.DataFrame(rows)
    return df[["period", "series", "series-description", "value", "units"]]


tables = []
for series_id, name in SERIES.items():
    df = fetch_series(series_id)
    if df is None:
        continue
    df["name"] = name
    print(name, len(df), "rows")
    tables.append(df)

weekly = pd.concat(tables)
weekly["value"] = pd.to_numeric(weekly["value"])
weekly["period"] = pd.to_datetime(weekly["period"])

os.makedirs("data", exist_ok=True)
con = duckdb.connect("data/oil.duckdb")
con.register("weekly_df", weekly)
con.execute("CREATE OR REPLACE TABLE weekly AS SELECT * FROM weekly_df")
print(con.execute("SELECT name, COUNT(*) FROM weekly GROUP BY name").fetchall())