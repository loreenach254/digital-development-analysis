import requests
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

INDICATORS = {
    "gdp_per_capita": "NY.GDP.PCAP.CD",
    "internet_users": "IT.NET.USER.ZS",
    "mobile_subscriptions": "IT.CEL.SETS.P2",
}

for name, indicator in INDICATORS.items():

    url = (
        f"https://api.worldbank.org/v2/country/all/"
        f"indicator/{indicator}"
        f"?format=json&per_page=20000"
    )

    response = requests.get(url)
    data = response.json()[1]

    records = []

    for row in data:

        records.append({
            "country": row["country"]["value"],
            "country_code": row["countryiso3code"],
            "year": row["date"],
            "value": row["value"]
        })

    df = pd.DataFrame(records)

    output = RAW_DIR / f"{name}.csv"

    df.to_csv(output, index=False)

    print(f"Saved {output}")
    