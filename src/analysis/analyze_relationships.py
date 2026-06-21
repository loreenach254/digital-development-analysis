import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


print("Correlation matrix:")

correlation = df[
    [
        "gdp_per_capita",
        "internet_users",
        "mobile_subscriptions"
    ]
].corr()


print(correlation)


print("\nAverage values by year:")

year_summary = (
    df.groupby("year")
    [
        [
            "gdp_per_capita",
            "internet_users",
            "mobile_subscriptions"
        ]
    ]
    .mean()
)


print(year_summary.head())


print("\nLatest year comparison:")

latest = df[
    df["year"] == df["year"].max()
]


print(
    latest[
        [
            "country",
            "gdp_per_capita",
            "internet_users",
            "mobile_subscriptions"
        ]
    ]
    .sort_values(
        "internet_users",
        ascending=False
    )
    .head(10)
)