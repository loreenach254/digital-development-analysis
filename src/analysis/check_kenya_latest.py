import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


kenya = df[
    df["country"] == "Kenya"
]


kenya = kenya.sort_values(
    "year"
)


pd.set_option(
    "display.max_columns",
    None
)


print(
    kenya[
        [
            "year",
            "gdp_per_capita",
            "internet_users",
            "mobile_subscriptions"
        ]
    ].tail(10)
)