import pandas as pd
import numpy as np

# LOAD AND PREPARE DATA
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

numerical_columns = ["Quantity", "UnitPrice", "Revenue"]

print("\nNUMERICAL DATA SUMMARY")
print(df[numerical_columns].describe())

# Q1. Calculate the skewness of the Revenue column.
print("\nRevenue Skewness")
print(df["Revenue"].skew())

# Q2. Calculate the kurtosis of the Revenue column.
print("\nRevenue Kurtosis")
print(df["Revenue"].kurt())

# Q3. Identify whether Quantity is positively or negatively skewed.
print("\nQuantity Skewness")
quantity_skew = df["Quantity"].skew()

if quantity_skew > 0:
    print("Positively skewed")
elif quantity_skew < 0:
    print("Negatively skewed")
else:
    print("Approximately symmetrical")

# Q4. Calculate skewness for UnitPrice.
print("\nUnitPrice Skewness")
print(df["UnitPrice"].skew())

# Q5. Compare mean and median of Revenue.
print("\nRevenue Mean and Median")
print("Mean:", df["Revenue"].mean())
print("Median:", df["Revenue"].median())

# Q6. Find the excess kurtosis of Quantity.
print("\nQuantity Kurtosis")
print(df["Quantity"].kurt())

# Q7. Calculate skewness and kurtosis for all numerical columns.
print("\nNumerical Distribution Statistics")
print(
    df[["Quantity", "UnitPrice", "Revenue"]]
    .agg(["skew", "kurt"])
)

# Q8. Find the five countries with the highest revenue skewness.
print("\nHighest Country-wise Revenue Skewness")

country_skew = (
    df.groupby("Country")["Revenue"]
    .agg(["skew", "count"])
)

country_skew = country_skew[country_skew["count"] >= 100]

print(
    country_skew
    .sort_values("skew", ascending=False)
    .head(5)
)

# Q9. Find the five countries with the lowest revenue skewness.
print("\nLowest Country-wise Revenue Skewness")

print(
    country_skew
    .sort_values("skew", ascending=True)
    .head(5)
)

# Q10. Compare skewness and kurtosis of Quantity, UnitPrice and Revenue in one DataFrame.
print("\nDistribution Comparison")

distribution_comparison = pd.DataFrame({
    "Skewness": df[["Quantity", "UnitPrice", "Revenue"]].skew(),
    "Excess_Kurtosis": df[["Quantity", "UnitPrice", "Revenue"]].kurt()
})

print(distribution_comparison)

# independent challenge
# Your task:
# 1. Group transactions by country.
# 2. Calculate mean, median, standard deviation, skewness and kurtosis.
# 3. Consider only countries having at least 100 transaction records.
# 4. Identify the five most positively skewed countries.
# 5. Identify the five most negatively skewed countries.
# 6. Identify the country with the highest excess kurtosis.
# 7. Print a short interpretation of the results.

import pandas as pd
import numpy as np

# LOAD AND PREPARE DATA
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

numerical_columns = ["Quantity", "UnitPrice", "Revenue"]

country_stats = (
    df.groupby("Country")["Revenue"]
    .agg(
        Mean="mean",
        Median="median",
        Std_Dev="std",
        Skewness="skew",
        Kurtosis="kurt",
        Transactions="count"
    )
)

# Retain countries with at least 100 records
country_stats = country_stats[country_stats["Transactions"] >= 100].copy()

# Five most positively skewed countries
print("\nTOP 5 POSITIVELY SKEWED COUNTRIES")
print(
    country_stats
    .sort_values("Skewness", ascending=False)
    .head(5)
)

# Five most negatively skewed countries
print("\nTOP 5 NEGATIVELY SKEWED COUNTRIES")
print(
    country_stats
    .sort_values("Skewness", ascending=True)
    .head(5)
)

# Country with highest excess kurtosis
highest_kurtosis_country = country_stats["Kurtosis"].idxmax()

print("\nHIGHEST EXCESS KURTOSIS")
print("Country:", highest_kurtosis_country)
print(
    "Excess Kurtosis:",
    country_stats.loc[highest_kurtosis_country, "Kurtosis"]
)

# Overall interpretation
print("\nANALYTICAL INTERPRETATION")
print(
    "Countries with positive skewness have a longer "
    "right tail in their transaction revenue distributions."
)
print(
    "Countries with negative skewness have a longer "
    "left tail in their transaction revenue distributions."
)
print(
    "The country with the highest excess kurtosis has "
    "the strongest relative tail behaviour among the "
    "countries included in this comparison."
)
print(
    "These patterns require further investigation and "
    "do not automatically indicate errors or unusual "
    "customer behaviour."
)


