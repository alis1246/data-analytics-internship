import pandas as pd
import numpy as np
from scipy.stats import zscore

# Q1. Create a list of transaction values [100, 200, 300, 400, 500].
# Calculate the Z-score of every observation.
values = pd.Series([100, 200, 300, 400, 500])

z_scores = (values - values.mean()) / values.std()

print("\nZ-Scores")
print(z_scores)

# Q2. Calculate the Z-score of 80 when mean = 50 and standard deviation = 10.
value = 80
mean = 50
std = 10

z = (value - mean) / std

print("\nZ-Score")
print(z)

# Q3. Load the retail dataset and calculate Z-scores for positive transaction revenue.
df_practice = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df_practice["Revenue"] = (df_practice["Quantity"] * df_practice["UnitPrice"])

positive_revenue = df_practice.loc[df_practice["Revenue"] > 0, "Revenue"].dropna()

df_practice["Revenue_Z_Score"] = np.nan

df_practice.loc[positive_revenue.index, "Revenue_Z_Score"] = zscore(positive_revenue)

print("\nFirst 10 Revenue Z-Scores")
print(df_practice["Revenue_Z_Score"].head(10))

# Q4. Identify transactions with an absolute Z-score greater than 3. Count these observations.
potential_outliers = positive_revenue[
    (positive_revenue - positive_revenue.mean()).abs()
    > 3 * positive_revenue.std()
]

print("\nPotential Outlier Count")
print(len(potential_outliers))

# Q5. Find the five transactions with the highest positive Z-scores.
positive_z_scores = (positive_revenue - positive_revenue.mean()) / positive_revenue.std()
top_five = positive_z_scores.sort_values(ascending=False).head(5)

print("\nTop Five Z-Scores")
print(top_five)

# Q6. Find the five transactions with the lowest Z-scores.
bottom_five = positive_z_scores.sort_values(ascending=True).head(5)

print("\nBottom Five Z-Scores")
print(bottom_five)

# Q7. Create a new column that classifies transactions as High, Normal or Low based on Z-score.
# High: Z > 2
# Low: Z < -2
# Normal: otherwise.
classification = pd.Series("Normal", index=positive_z_scores.index)

classification[positive_z_scores > 2] = "High"
classification[positive_z_scores < -2] = "Low"

print("\nZ-Score Classification")
print(classification.value_counts())

# Q8. Calculate the average revenue Z-score for each country. Use countries with at least
# 100 positive-revenue transactions.
country_practice = df_practice[
    (df_practice["Revenue"] > 0) &
    (df_practice["Country"].notna())
].copy()

country_summary = country_practice.groupby("Country")[
    "Revenue"
].agg(["mean", "std", "count"])

valid_countries = country_summary[country_summary["count"] >= 100].index

country_practice = country_practice[country_practice["Country"].isin(valid_countries)].copy()

country_practice["Country_Z_Score"] = (
    country_practice["Revenue"]
    - country_practice["Country"].map(country_summary["mean"])
) / country_practice["Country"].map(country_summary["std"])

country_average_z = country_practice.groupby("Country")["Country_Z_Score"].mean()

print("\nAverage Country Z-Scores")
print(country_average_z.sort_values(ascending=False).head(10))

# Q9. Compare the number of observations beyond +2 and -2 standard deviations.
z_values = positive_z_scores

above_positive_two = (z_values > 2).sum()
below_negative_two = (z_values < -2).sum()

print("\nExtreme Observation Comparison")
print("Above +2:", above_positive_two)
print("Below -2:", below_negative_two)

# Q10. Calculate Z-scores for Quantity and UnitPrice
# using positive revenue records. Identify the records
# where either variable has an absolute Z-score > 3.
valid_data = df_practice[
    (df_practice["Revenue"] > 0) &
    (df_practice["Quantity"].notna()) &
    (df_practice["UnitPrice"].notna())
].copy()

valid_data["Quantity_Z"] = zscore(valid_data["Quantity"])
valid_data["UnitPrice_Z"] = zscore(valid_data["UnitPrice"])

extreme_records = valid_data[
    (valid_data["Quantity_Z"].abs() > 3) | (valid_data["UnitPrice_Z"].abs() > 3)
]

print("\nExtreme Quantity or UnitPrice Records")
print("Count:", len(extreme_records))

print(
    extreme_records[
        ["Quantity", "UnitPrice", "Revenue",
         "Quantity_Z", "UnitPrice_Z"]
    ].head(10)
)

# independent challenge:
# Analyse transaction revenue using Z-scores.

# 1. Load the retail dataset.
# 2. Calculate positive transaction revenue.
# 3. Calculate revenue Z-scores.
# 4. Classify transactions into:
#       High: Z-score > 2
#       Normal: -2 <= Z-score <= 2
#       Low: Z-score < -2
# 5. Calculate the count and percentage of each category.
# 6. Display the 10 highest Z-score transactions.
# 7. Visualize the Z-score distribution.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

# Load dataset
challenge_df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

challenge_df["Revenue"] = (challenge_df["Quantity"] * challenge_df["UnitPrice"])
 
challenge_df = challenge_df[challenge_df["Revenue"] > 0].copy()

# Calculate Z-scores

challenge_df["Z_Score"] = zscore(challenge_df["Revenue"])

# Classify transactions

conditions = [challenge_df["Z_Score"] > 2, challenge_df["Z_Score"] < -2]
categories = ["High", "Low"]

challenge_df["Category"] = np.select(conditions, categories, default="Normal")

# Calculate category statistics

category_summary = challenge_df.groupby("Category").agg(
    Transaction_Count=("Revenue", "count"),
    Average_Revenue=("Revenue", "mean"),
    Average_Z_Score=("Z_Score", "mean")
)

category_summary["Percentage"] = (
    category_summary["Transaction_Count"]
    / len(challenge_df)
) * 100

print("\nCHALLENGE CATEGORY SUMMARY")
print(category_summary)

# Display top 10 transactions

top_transactions = challenge_df.sort_values("Z_Score", ascending=False).head(10)

print("\nTOP 10 TRANSACTIONS")
print(
    top_transactions[
        ["InvoiceNo", "Description", "Country",
         "Revenue", "Z_Score", "Category"]
    ]
)

# Visualize Z-score distribution

plt.figure(figsize=(10, 6))

sns.histplot(
    challenge_df["Z_Score"],
    bins=60,
    kde=True
)

plt.axvline(
    -2,
    color="red",
    linestyle="--",
    label="Z = -2"
)

plt.axvline(
    2,
    color="red",
    linestyle="--",
    label="Z = +2"
)

plt.axvline(
    0,
    color="black",
    linestyle="-",
    label="Mean"
)

plt.title("Transaction Revenue Z-Score Analysis")
plt.xlabel("Z-Score")
plt.ylabel("Transaction Count")
plt.legend()
plt.tight_layout()
plt.show()

print("\nIndependent challenge completed.")


