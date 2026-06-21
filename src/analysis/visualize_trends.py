import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)

df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)

year_summary = (
    df.groupby("year")
    [
        [
            "gdp_per_capita",
            "internet_users",
            "mobile_subscriptions"
        ]
    ]
    .mean()
)


plt.figure(figsize=(10, 5))

plt.plot(
    year_summary.index,
    year_summary["internet_users"]
)

plt.title(
    "Average Internet Usage Across Countries (2000-2024)"
)

plt.xlabel("Year")

plt.ylabel(
    "Internet users (% of population)"
)

plt.grid(True)

plt.savefig(
    "data/processed/internet_growth.png",
    bbox_inches="tight"
)

plt.close()


plt.figure(figsize=(10, 5))

plt.plot(
    year_summary.index,
    year_summary["mobile_subscriptions"]
)

plt.title(
    "Average Mobile Subscriptions Across Countries (2000-2024)"
)

plt.xlabel("Year")

plt.ylabel(
    "Mobile subscriptions per 100 people"
)

plt.grid(True)

plt.savefig(
    "data/processed/mobile_growth.png",
    bbox_inches="tight"
)

plt.close()


plt.figure(figsize=(8, 6))

plt.scatter(
    df["gdp_per_capita"],
    df["internet_users"]
)

plt.title(
    "GDP per Capita and Internet Adoption"
)

plt.xlabel(
    "GDP per capita (US dollars)"
)

plt.ylabel(
    "Internet users (% of population)"
)

plt.grid(True)

plt.savefig(
    "data/processed/gdp_internet_relationship.png",
    bbox_inches="tight"
)

plt.close()


print("Visualizations saved")

