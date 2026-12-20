import pandas as pd
import numpy as np

# LOAD DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

revenue = df["Revenue"].dropna()
quantity = df["Quantity"].dropna()

# Q1. Calculate the coefficient of variation of revenue.
print("\nRevenue CV")

revenue_cv = (revenue.std(ddof=1) / abs(revenue.mean())) * 100
print(revenue_cv)

# Q2. Calculate the 25th percentile of revenue.
print("\n25th Percentile")
print(revenue.quantile(0.25))

# Q3. Calculate the 75th percentile of revenue.
print("\n75th Percentile")
print(revenue.quantile(0.75))

# Q4. Calculate the interquartile range of revenue.
print("\nIQR")
q1 = revenue.quantile(0.25)
q3 = revenue.quantile(0.75)
print(q3 - q1)

# Q5. Calculate the 90th percentile of transaction quantity.
print("\nQuantity 90th Percentile")
print(quantity.quantile(0.90))

# Q6. Calculate the 95th percentile of unit price.
print("\nUnit Price 95th Percentile")
print(df["UnitPrice"].quantile(0.95))

# Q7. Identify the lower and upper IQR boundaries for quantity.
print("\nQuantity Outlier Boundaries")

q1 = quantity.quantile(0.25)
q3 = quantity.quantile(0.75)

iqr = q3 - q1

print("Lower:", q1 - 1.5 * iqr)
print("Upper:", q3 + 1.5 * iqr)

# Q8. Count potential revenue outliers using the IQR rule.
print("\nRevenue Outlier Count")

q1 = revenue.quantile(0.25)
q3 = revenue.quantile(0.75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outlier_count = ((revenue < lower) | (revenue > upper)).sum()
print(outlier_count)

# Q9. Calculate the 10th, 50th and 90th percentiles of quantity.
print("\nQuantity Percentiles")
print(quantity.quantile([0.10, 0.50, 0.90]))

# Q10. Compare the revenue IQR for the top five countries based on transaction record count.
print("\nCountry-wise IQR")

top_five = df["Country"].value_counts().head(5).index

country_iqr = (
    df[df["Country"].isin(top_five)]
    .groupby("Country")["Revenue"]
    .apply(
        lambda x: x.quantile(0.75) - x.quantile(0.25)
    )
)

print(country_iqr.sort_values(ascending=False))

# independent challenge
# Using the Online Retail dataset:
# 1. Calculate the coefficient of variation for Quantity and Revenue.
# 2. Calculate Q1, Q2 and Q3 for both variables.
# 3. Calculate IQR for both variables.
# 4. Identify potential outliers using the IQR rule.
# 5. Calculate the 90th, 95th and 99th percentiles of UnitPrice.
# 6. Compare the revenue IQR of the five countries with the highest transaction-record counts.
# 7. Write observations explaining the differences.

import pandas as pd
import numpy as np

# LOAD DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 1. PREPARE VARIABLES

revenue = df["Revenue"].dropna()
quantity = df["Quantity"].dropna()

# 2. COEFFICIENT OF VARIATION
print("\nCOEFFICIENT OF VARIATION")

for name, data in {
    "Revenue": revenue,
    "Quantity": quantity
}.items():

    mean_value = data.mean()
    std_value = data.std(ddof=1)

    if abs(mean_value) > 1e-12:
        cv = std_value / abs(mean_value) * 100
    else:
        cv = np.nan

    print(f"{name} CV: {cv:.2f}%")

# 3. QUARTILES AND IQR
print("\nQUARTILES AND IQR")

for name, data in {
    "Revenue": revenue,
    "Quantity": quantity
}.items():

    q1 = data.quantile(0.25)
    q2 = data.quantile(0.50)
    q3 = data.quantile(0.75)

    iqr = q3 - q1

    print(f"\n{name}")
    print("Q1:", q1)
    print("Q2:", q2)
    print("Q3:", q3)
    print("IQR:", iqr)

# 4. POTENTIAL OUTLIERS
print("\nPOTENTIAL OUTLIERS")

for name, data in {
    "Revenue": revenue,
    "Quantity": quantity
}.items():

    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = data[
        (data < lower) |
        (data > upper)
    ]

    print(f"\n{name}")
    print("Lower Bound:", lower)
    print("Upper Bound:", upper)
    print("Outlier Count:", len(outliers))
    
# 5. UNIT PRICE PERCENTILES
print("\nUNIT PRICE PERCENTILES")

print(
    df["UnitPrice"].dropna().quantile(
        [0.90, 0.95, 0.99]
    )
)

# 6. COUNTRY-WISE IQR
top_five = df["Country"].value_counts().head(5).index

country_iqr = (
    df[df["Country"].isin(top_five)]
    .groupby("Country")["Revenue"]
    .apply(
        lambda x: x.quantile(0.75) - x.quantile(0.25)
    )
)

print("\nCOUNTRY-WISE REVENUE IQR")
print(country_iqr.sort_values(ascending=False))

# 7. FINAL INTERPRETATION
print("\nFINAL OBSERVATIONS")

print("""
1. CV compares variability relative to the mean, but
   interpretation depends on the variable and its mean.

2. Quartiles summarize the position of observations.

3. IQR measures the spread of the middle 50% of values.

4. IQR boundaries identify potential unusual observations.

5. Higher percentiles help identify the upper tail
   of a distribution.

6. Country-wise IQR comparisons show differences in
   transaction-line revenue variability.

7. Statistical outliers should be investigated before
   deciding whether to remove or retain them.
""")


