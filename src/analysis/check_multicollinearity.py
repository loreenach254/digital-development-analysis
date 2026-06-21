import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


data = df[
    [
        "gdp_per_capita",
        "mobile_subscriptions"
    ]
].dropna()


print(
    data.corr()
)