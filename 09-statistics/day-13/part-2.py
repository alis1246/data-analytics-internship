import pandas as pd
import numpy as np
from statistics import mode

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Q1. Calculate the mean transaction revenue.
print("\nMean Revenue")
print(df["Revenue"].mean())

# Q2. Calculate the median transaction revenue.
print("\nMedian Revenue")
print(df["Revenue"].median())

# Q3. Find the mode of transaction revenue.
print("\nMode Revenue")
print(df["Revenue"].mode())

# Q4. Calculate the range of transaction revenue.
print("\nRevenue Range")
revenue_range = (df["Revenue"].max() - df["Revenue"].min())
print(revenue_range)

# Q5. Calculate population variance of transaction revenue.
print("\nPopulation Variance")
print(df["Revenue"].var(ddof=0))

# Q6. Calculate sample variance of transaction revenue.
print("\nSample Variance")
print(df["Revenue"].var(ddof=1))

# Q7. Calculate population standard deviation.
print("\nPopulation Standard Deviation")
print(df["Revenue"].std(ddof=0))

# Q8. Calculate sample standard deviation.
print("\nSample Standard Deviation")
print(df["Revenue"].std(ddof=1))

# Q9. Calculate mean, median and standard deviation of quantity.
print("\nQuantity Statistics")
print("Mean:", df["Quantity"].mean())
print("Median:", df["Quantity"].median())
print("Standard Deviation:", df["Quantity"].std())

# Q10. Compare mean and median revenue for the top five countries by transaction record count.
print("\nCountry-wise Mean and Median")
top_five = df["Country"].value_counts().head(5).index
country_comparison = (
    df[df["Country"].isin(top_five)]
    .groupby("Country")["Revenue"]
    .agg(["mean", "median", "std"])
)
print(country_comparison)

# independent challenge
# Using the Online Retail dataset:
# 1. Calculate mean, median and mode for both Revenue and Quantity.
# 2. Calculate the range for both variables.
# 3. Calculate population and sample variance for both.
# 4. Calculate population and sample standard deviation for both.
# 5. Compare the mean and median for each variable.
# 6. Identify which variable has greater relative spread using standard deviation divided by the absolute mean.
# 7. Write observations explaining the results.

import pandas as pd
import numpy as np
from statistics import mode

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

revenue = df["Revenue"].dropna()
quantity = df["Quantity"].dropna()

variables = {
    "Revenue": revenue,
    "Quantity": quantity
}

# 1. CALCULATE STATISTICAL MEASURES
results = {}

for name, data in variables.items():

    results[name] = {
        "Mean": data.mean(),
        "Median": data.median(),
        "Mode": data.mode().iloc[0],
        "Range": data.max() - data.min(),
        "Population Variance": data.var(ddof=0),
        "Sample Variance": data.var(ddof=1),
        "Population Std": data.std(ddof=0),
        "Sample Std": data.std(ddof=1)
    }

result_df = pd.DataFrame(results)

print("\nSTATISTICAL COMPARISON")
print(result_df)

# 2. RELATIVE SPREAD
print("\nRELATIVE SPREAD")

for name, data in variables.items():
    mean_value = data.mean()
    std_value = data.std()

    if mean_value != 0:
        relative_spread = std_value / abs(mean_value)
    else:
        relative_spread = np.nan

    print(f"{name}: {relative_spread:.4f}")

# 3. INTERPRETATION
print("\nFINAL OBSERVATIONS")

print("""
1. Mean and median summarize the central values.

2. A large difference between mean and median can
   indicate skewness or the influence of extreme values.

3. Variance measures spread using squared deviations.

4. Standard deviation expresses spread in the
   original measurement unit.

5. Relative spread compares variability while accounting
   for the scale of the variable.

6. Revenue and quantity have different measurement units,
   so their raw standard deviations should not be directly
   compared as if they were on the same scale.
""")
