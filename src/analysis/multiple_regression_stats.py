import pandas as pd
import statsmodels.api as sm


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


X = model_data[
    [
        "gdp_per_capita",
        "mobile_subscriptions"
    ]
]

y = model_data["internet_users"]


# Add intercept
X = sm.add_constant(X)


model = sm.OLS(y, X).fit()


print(model.summary())