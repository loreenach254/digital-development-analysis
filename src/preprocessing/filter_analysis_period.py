import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_country_data.csv"
)


df = df[
    df["year"] >= 2000
]


df.to_csv(
    "data/processed/digital_development_2000_2025.csv",
    index=False
)


print(df.shape)

print(df["year"].min(), "-", df["year"].max())

print(df.isnull().sum())