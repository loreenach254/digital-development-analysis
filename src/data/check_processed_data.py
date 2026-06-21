import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_data.csv"
)


print(df["country"].unique()[:50])