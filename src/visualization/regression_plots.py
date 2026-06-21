import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


# GDP and internet relationship

gdp_data = df[
    [
        "gdp_per_capita",
        "internet_users"
    ]
].dropna()


X = gdp_data[
    ["gdp_per_capita"]
]

y = gdp_data[
    "internet_users"
]


model = LinearRegression()
model.fit(X, y)


gdp_values = pd.DataFrame(
    {
        "gdp_per_capita":
        sorted(gdp_data["gdp_per_capita"])
    }
)


plt.figure(figsize=(8, 5))

plt.scatter(
    gdp_data["gdp_per_capita"],
    gdp_data["internet_users"],
    alpha=0.4
)

plt.plot(
    gdp_values["gdp_per_capita"],
    model.predict(gdp_values)
)

plt.xlabel("GDP per capita (USD)")
plt.ylabel("Internet users (%)")
plt.title("Relationship between GDP per capita and Internet Usage")

plt.savefig(
    "reports/gdp_internet_relationship.png",
    bbox_inches="tight"
)

plt.close()



# Mobile subscriptions and internet relationship

mobile_data = df[
    [
        "mobile_subscriptions",
        "internet_users"
    ]
].dropna()


X = mobile_data[
    ["mobile_subscriptions"]
]

y = mobile_data[
    "internet_users"
]


model = LinearRegression()
model.fit(X, y)


mobile_values = pd.DataFrame(
    {
        "mobile_subscriptions":
        sorted(mobile_data["mobile_subscriptions"])
    }
)


plt.figure(figsize=(8, 5))

plt.scatter(
    mobile_data["mobile_subscriptions"],
    mobile_data["internet_users"],
    alpha=0.4
)

plt.plot(
    mobile_values["mobile_subscriptions"],
    model.predict(mobile_values)
)


plt.xlabel("Mobile subscriptions per 100 people")
plt.ylabel("Internet users (%)")
plt.title("Mobile Connectivity and Internet Usage")


plt.savefig(
    "reports/mobile_internet_relationship.png",
    bbox_inches="tight"
)

plt.close()



# Multiple regression prediction plot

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

y = model_data[
    "internet_users"
]


model = LinearRegression()
model.fit(X, y)


predicted = model.predict(X)


plt.figure(figsize=(8, 5))


plt.scatter(
    y,
    predicted,
    alpha=0.4
)


plt.xlabel("Actual internet users (%)")
plt.ylabel("Predicted internet users (%)")
plt.title("Actual vs Predicted Internet Usage")


plt.savefig(
    "reports/model_predictions.png",
    bbox_inches="tight"
)

plt.close()


print("Plots created successfully")