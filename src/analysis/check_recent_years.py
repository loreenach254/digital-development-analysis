import pandas as pd

df = pd.read_csv(
    "data/processed/digital_development_2000_2025.csv"
)

internet_by_year = (
    df.groupby("year")["internet_users"]
    .agg(["count", "mean"])
)

print(
    internet_by_year.tail(10)
)