import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


# Select variables needed for regression
model_data = df[
    [
        "gdp_per_capita",
        "internet_users"
    ]
].dropna()


print("Observations:")
print(model_data.shape)


X = model_data[
    ["gdp_per_capita"]
]

y = model_data[
    "internet_users"
]


# Fit linear regression model
model = LinearRegression()

model.fit(
    X,
    y
)


# Predictions
predictions = model.predict(X)


# Model results
r2 = r2_score(
    y,
    predictions
)


print("\nRegression coefficient:")
print(model.coef_[0])


print("\nIntercept:")
print(model.intercept_)


print("\nR-squared:")
print(r2)