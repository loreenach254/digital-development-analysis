import requests
import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_data.csv"
)


url = (
    "https://api.worldbank.org/v2/country"
    "?format=json&per_page=400"
)


response = requests.get(url)

countries = response.json()[1]


country_codes = []

for country in countries:

    if country["region"]["value"] != "Aggregates":

        country_codes.append(
            country["id"]
        )


df = df[
    df["country_code"].isin(country_codes)
]


df.to_csv(
    "data/processed/digital_development_country_data.csv",
    index=False
)


print(df.shape)

print(df["country"].nunique())

print("Saved data/processed/digital_development_country_data.csv")