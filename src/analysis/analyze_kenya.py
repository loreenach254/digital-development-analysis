import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


kenya = df[
    df["country"] == "Kenya"
]


print("Kenya dataset:")
print(kenya.shape)


print("\nYear range:")
print(
    kenya["year"].min(),
    "-",
    kenya["year"].max()
)


print("\nLatest Kenya data:")
print(
    kenya[
        kenya["year"] == kenya["year"].max()
    ]
)


print("\nSummary statistics:")
print(
    kenya[
        [
            "gdp_per_capita",
            "internet_users",
            "mobile_subscriptions"
        ]
    ].describe()
)