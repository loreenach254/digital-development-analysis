import pandas as pd
import statsmodels.api as sm


df = pd.read_csv(
    "data/processed/digital_development_2000_2024.csv"
)


results = []


# GDP and internet regression

data = df[
    [
        "gdp_per_capita",
        "internet_users"
    ]
].dropna()


X = sm.add_constant(
    data[["gdp_per_capita"]]
)

y = data["internet_users"]


model = sm.OLS(y, X).fit()


results.append(
    {
        "model": "GDP predicting internet users",
        "r_squared": model.rsquared,
        "predictor": "gdp_per_capita",
        "coefficient": model.params["gdp_per_capita"],
        "p_value": model.pvalues["gdp_per_capita"]
    }
)



# Mobile and internet regression

data = df[
    [
        "mobile_subscriptions",
        "internet_users"
    ]
].dropna()


X = sm.add_constant(
    data[["mobile_subscriptions"]]
)

y = data["internet_users"]


model = sm.OLS(y, X).fit()


results.append(
    {
        "model": "Mobile subscriptions predicting internet users",
        "r_squared": model.rsquared,
        "predictor": "mobile_subscriptions",
        "coefficient": model.params["mobile_subscriptions"],
        "p_value": model.pvalues["mobile_subscriptions"]
    }
)



# Multiple regression

data = df[
    [
        "gdp_per_capita",
        "mobile_subscriptions",
        "internet_users"
    ]
].dropna()


X = sm.add_constant(
    data[
        [
            "gdp_per_capita",
            "mobile_subscriptions"
        ]
    ]
)

y = data["internet_users"]


model = sm.OLS(y, X).fit()


results.append(
    {
        "model": "GDP and mobile subscriptions predicting internet users",
        "r_squared": model.rsquared,
        "predictor": "multiple predictors",
        "coefficient": "",
        "p_value": model.f_pvalue
    }
)



results_df = pd.DataFrame(results)


results_df.to_csv(
    "reports/regression_results.csv",
    index=False
)


print(results_df)
print("\nSaved reports/regression_results.csv")