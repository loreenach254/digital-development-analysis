import pandas as pd


files = [
    "gdp_per_capita.csv",
    "internet_users.csv",
    "mobile_subscriptions.csv"
]


for file in files:

    df = pd.read_csv(
        f"data/raw/{file}"
    )

    print(file)

    print(
        df["year"].min(),
        "-",
        df["year"].max()
    )

    print()