import pandas as pd
from pathlib import Path


RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)


income_groups = [
    "High income",
    "Low income",
    "Lower middle income",
    "Upper middle income",
    "Not classified"
]


gdp = pd.read_csv(
    RAW_DIR / "gdp_per_capita.csv"
)

internet = pd.read_csv(
    RAW_DIR / "internet_users.csv"
)

mobile = pd.read_csv(
    RAW_DIR / "mobile_subscriptions.csv"
)


gdp = gdp[
    ~gdp["country"].isin(income_groups)
]

internet = internet[
    ~internet["country"].isin(income_groups)
]

mobile = mobile[
    ~mobile["country"].isin(income_groups)
]


gdp = gdp.rename(
    columns={
        "value": "gdp_per_capita"
    }
)

internet = internet.rename(
    columns={
        "value": "internet_users"
    }
)

mobile = mobile.rename(
    columns={
        "value": "mobile_subscriptions"
    }
)


df = gdp.merge(
    internet,
    on=[
        "country",
        "country_code",
        "year"
    ]
)

df = df.merge(
    mobile,
    on=[
        "country",
        "country_code",
        "year"
    ]
)


output = (
    PROCESSED_DIR /
    "digital_development_data.csv"
)

df.to_csv(
    output,
    index=False
)

print(df.shape)

print(df.head())

print(
    f"Saved {output}"
)