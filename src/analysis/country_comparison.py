import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


latest_year = df["year"].max()


latest = df[
    df["year"] == latest_year
]


print("Latest year:")
print(latest_year)


print("\nTop 10 countries by internet usage:")

top_internet = (
    latest
    .sort_values(
        "internet_users",
        ascending=False
    )
    [["country", "internet_users"]]
    .head(10)
)

print(top_internet)


print("\nBottom 10 countries by internet usage:")

bottom_internet = (
    latest
    .sort_values(
        "internet_users",
        ascending=True
    )
    [["country", "internet_users"]]
    .head(10)
)

print(bottom_internet)


print("\nTop 10 countries by mobile subscriptions:")

top_mobile = (
    latest
    .sort_values(
        "mobile_subscriptions",
        ascending=False
    )
    [["country", "mobile_subscriptions"]]
    .head(10)
)

print(top_mobile)