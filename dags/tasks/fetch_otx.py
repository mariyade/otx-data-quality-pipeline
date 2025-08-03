import os
from dotenv import load_dotenv
import requests

load_dotenv()

OTX_API_KEY = os.getenv("OTX_API_KEY")
if not OTX_API_KEY:
    raise EnvironmentError("Missing OTX_API_KEY in environment or .env")

HEADERS = {"X-OTX-API-KEY": OTX_API_KEY}
INDICATOR_TYPES = ["IPv4", "domain", "url"]

def fetch_otx_data():
    all_data = []
    for indicator_type in INDICATOR_TYPES:
        url = "https://otx.alienvault.com/api/v1/indicators/export"
        params = {"type": indicator_type, "days": 1}
        response = requests.get(url, headers=HEADERS, params=params)
        if response.status_code == 200:
            print(f"Fetched indicators successfully.")
            data = response.json().get("results", [])
            all_data.extend(data)
        else:
            print(f"Failed to fetch: {response.status_code}")
    return all_data
