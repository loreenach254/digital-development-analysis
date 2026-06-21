import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2025.csv"
)


df = df[
    df["year"] <= 2024
]


print(df.shape)

print(
    df["year"].min(),
    "-",
    df["year"].max()
)


df.to_csv(
    "data/processed/digital_development_2000_2024.csv",
    index=False
)

print(
    "Saved data/processed/digital_development_2000_2024.csv"
)