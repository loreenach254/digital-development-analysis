import pandas as pd
from pathlib import Path


RAW_DIR = Path("data/raw")


files = [
    "gdp_per_capita.csv",
    "internet_users.csv",
    "mobile_subscriptions.csv"
]


for file in files:

    path = RAW_DIR / file

    df = pd.read_csv(path)

    print(file)

    print(df.shape)

    print(df.columns)

    print(df.head())