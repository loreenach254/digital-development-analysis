# Digital Development Analysis: GDP, Mobile Connectivity and Internet Adoption

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Data Source](https://img.shields.io/badge/Data-World%20Bank-green)
![Analysis](https://img.shields.io/badge/Method-Regression-orange)

## Overview

Digital access has expanded rapidly over the last two decades. This project explores how economic development and mobile connectivity relate to internet adoption across countries between 2000 and 2024.

Using World Bank data, I analysed three indicators:

- GDP per capita
- Internet users (% of population)
- Mobile cellular subscriptions (per 100 people)

The main goal was to understand whether economic development alone explains digital adoption, or whether mobile connectivity plays a bigger role.

---

## Questions explored

The analysis focused on the following questions:

1. Do countries with higher GDP per capita have higher internet usage?
2. How strongly is GDP related to mobile subscriptions?
3. Is mobile connectivity a better predictor of internet adoption than income level?
4. Do GDP and mobile subscriptions together improve the prediction of internet usage?

---

## Data Sources

The data used in this project were obtained from the World Bank Open Data platform.

Indicators:

| Indicator | Description |
|---|---|
| GDP per capita | GDP per capita (current US$) |
| Internet users | Percentage of individuals using the internet |
| Mobile subscriptions | Mobile cellular subscriptions per 100 people |

The analysis period was limited to:

**2000 - 2024**

This period was selected because it captures the major growth phase of mobile technology and internet adoption worldwide.

---

## Project Workflow

The project followed a complete data analysis workflow:

1. Downloaded and organised World Bank datasets.
2. Checked data quality and missing values.
3. Cleaned and merged datasets by country and year.
4. Performed exploratory analysis.
5. Analysed trends over time.
6. Built regression models to understand relationships between variables.
7. Created visualisations to communicate findings.

---

## Dataset Summary

After cleaning and filtering:

- Countries analysed: **217**
- Time period: **2000 - 2024**
- Country-year observations: **5,425**

---

# Exploratory Analysis

## Growth in Internet Usage

Internet adoption increased substantially during the study period.

Average internet usage increased from approximately:

- 8% in 2000
- 34% in 2010
- 64% in 2020
- 72% in 2024

The trend shows a rapid expansion of internet access globally, especially during the growth of mobile internet and digital services.

---

## Growth in Mobile Connectivity

Mobile subscriptions expanded even faster.

Average mobile subscriptions increased from:

- 16 subscriptions per 100 people in 2000
- 124 subscriptions per 100 people in 2024

Values above 100 indicate that some individuals have multiple SIM cards or mobile accounts.

---

# Regression Analysis

Three simple regression models and one multiple regression model were developed.

## 1. GDP per capita → Internet Users

**R² = 0.352**

GDP per capita explained approximately 35% of the variation in internet usage.

This indicates that wealthier countries generally have higher internet adoption, although income alone does not explain all differences.

---

## 2. GDP per capita → Mobile Subscriptions

**R² = 0.141**

GDP showed a weak relationship with mobile subscriptions.

This suggests that mobile connectivity has expanded widely across both high-income and lower-income countries.

---

## 3. Mobile Subscriptions → Internet Users

**R² = 0.563**

Mobile subscriptions showed the strongest single relationship with internet adoption.

Countries with greater mobile penetration generally had higher internet usage.

---

## 4. Multiple Regression Model

Predictors:

- GDP per capita
- Mobile subscriptions

Target:

- Internet users (% population)

Results:

- R² = 0.677
- Both predictors were statistically significant (p < 0.001)

Together, GDP and mobile subscriptions explained approximately 68% of the variation in internet usage.

---

# Main Findings

The analysis showed that:

- GDP per capita is positively associated with internet adoption.
- Mobile connectivity has a stronger relationship with internet usage than GDP alone.
- Mobile access appears to be an important pathway for expanding digital inclusion.
- Economic development still contributes additional explanatory power when combined with mobile connectivity.

---

# Visualisations

The project includes:

- GDP per capita vs Internet Usage
- Mobile Connectivity vs Internet Usage
- Actual vs Predicted Internet Usage from the regression model


## Key Visualisations

### GDP and Internet Usage

![GDP vs Internet Usage](reports/gdp_internet_relationship.png)


### Mobile Connectivity and Internet Usage

![Mobile vs Internet Usage](reports/mobile_internet_relationship.png)


### Model Performance

![Actual vs Predicted](reports/model_predictions.png)

---

# Limitations

This project uses observational country-level data, meaning the results show relationships but do not prove causation.

Other factors that may influence internet adoption were not included, such as:

- education levels
- infrastructure quality
- affordability
- government policies
- urbanisation

---

# Future Work

Possible extensions include:

- adding more digital development indicators
- analysing regional differences
- using panel regression methods
- building predictive models for future digital adoption

---

# Tools Used

Python:

- pandas
- matplotlib
- scikit-learn
- statsmodels

Methods:

- data cleaning
- exploratory data analysis
- correlation analysis
- linear regression
- multiple regression
- statistical testing

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/loreenach254/digital-development-analysis.git