import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


model_data = df[
    [
        "gdp_per_capita",
        "mobile_subscriptions",
        "internet_users"
    ]
].dropna()


print("Observations:")
print(model_data.shape)


X = model_data[
    [
        "gdp_per_capita",
        "mobile_subscriptions"
    ]
]

y = model_data[
    "internet_users"
]


model = LinearRegression()

model.fit(
    X,
    y
)


predictions = model.predict(X)


r2 = r2_score(
    y,
    predictions
)


print("\nGDP coefficient:")
print(model.coef_[0])


print("\nMobile coefficient:")
print(model.coef_[1])


print("\nIntercept:")
print(model.intercept_)


print("\nR-squared:")
print(r2)