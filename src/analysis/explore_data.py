import pandas as pd


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


print("Dataset shape:")
print(df.shape)


print("\nColumns:")
print(df.columns)


print("\nMissing values:")
print(df.isnull().sum())


print("\nMissing percentage:")
print(
    (df.isnull().mean() * 100).round(2)
)


print("\nCountries:")
print(
    df["country"].nunique()
)


print("\nYear range:")
print(
    df["year"].min(),
    "-",
    df["year"].max()
)


print("\nSummary statistics:")
print(
    df.describe()
)