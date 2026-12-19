import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(
    subset=["Quantity", "UnitPrice", "Revenue", "Country"]
)

top_countries = df["Country"].value_counts().head(5).index
filtered_df = df[df["Country"].isin(top_countries)].copy()

# Q1. Create a box plot of UnitPrice.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.boxplot(df["UnitPrice"].dropna())
plt.title("Unit Price Box Plot")
plt.ylabel("Unit Price")
plt.show()


# Q2. Create a box plot of Quantity.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.boxplot(df["Quantity"].dropna())
plt.title("Quantity Box Plot")
plt.ylabel("Quantity")
plt.show()


# Q3. Create a box plot of Revenue.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.boxplot(df["Revenue"].dropna())
plt.title("Revenue Box Plot")
plt.ylabel("Revenue")
plt.show()


# Q4. Compare UnitPrice distributions across the top five countries.
import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(10, 5))

sns.boxplot(
    data=filtered_df,
    x="Country",
    y="UnitPrice"
)

plt.xticks(rotation=45)
plt.title("Unit Price by Country")
plt.show()


# Q5. Create a violin plot of Quantity by country.
import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(10, 5))

sns.violinplot(
    data=filtered_df,
    x="Country",
    y="Quantity",
    inner="quart",
    cut=0
)

plt.xticks(rotation=45)
plt.title("Quantity Distribution by Country")
plt.show()


# Q6. Display the median Revenue for each country.

print(
    filtered_df.groupby("Country")["Revenue"]
    .median()
    .sort_values(ascending=False)
)


# Q7. Calculate Q1, Q3 and IQR of UnitPrice.
q1 = df["UnitPrice"].quantile(0.25)
q3 = df["UnitPrice"].quantile(0.75)
iqr = q3 - q1

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)


# Q8. Count potential UnitPrice outliers using IQR.

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = df[
    (df["UnitPrice"] < lower)
    | (df["UnitPrice"] > upper)
]

print("Potential outliers:", len(outliers))


# Q9. Compare mean and median Revenue by country.

comparison = filtered_df.groupby("Country").agg(
    Mean_Revenue=("Revenue", "mean"),
    Median_Revenue=("Revenue", "median")
)

print(comparison.round(2))


# Q10. Create a violin plot of UnitPrice with an inner box.
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 5))

sns.violinplot(
    data=filtered_df,
    x="Country",
    y="UnitPrice",
    inner="box",
    cut=0
)

plt.xticks(rotation=45)
plt.title("Unit Price Distribution by Country")
plt.show()

# independent challenge
# Create an analysis that:
# 1. Selects the top five countries by transaction count.
# 2. Creates a box plot of Revenue by country.
# 3. Creates a violin plot of Revenue by country.
# 4. Creates a box plot of Quantity by country.
# 5. Calculates mean, median and standard deviation of Revenue for each country.
# 6. Identifies potential UnitPrice outliers using IQR.
# 7. Prints three analytical observations.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(
    subset=["Quantity", "UnitPrice", "Revenue", "Country"]
)

top_5 = df["Country"].value_counts().head(5).index
filtered_df = df[df["Country"].isin(top_5)].copy()

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=filtered_df,
    x="Country",
    y="Revenue"
)

plt.title("Revenue Distribution by Country")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))

sns.violinplot(
    data=filtered_df,
    x="Country",
    y="Revenue",
    inner="quart",
    cut=0
)

plt.title("Revenue Distribution by Country")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=filtered_df,
    x="Country",
    y="Quantity"
)

plt.title("Quantity Distribution by Country")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

summary = filtered_df.groupby("Country").agg(
    Mean_Revenue=("Revenue", "mean"),
    Median_Revenue=("Revenue", "median"),
    Revenue_Std=("Revenue", "std"),
    Transaction_Count=("Revenue", "count")
)

print("\nCOUNTRY-WISE SUMMARY")
print(summary.round(2))

q1 = df["UnitPrice"].quantile(0.25)
q3 = df["UnitPrice"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = df[
    (df["UnitPrice"] < lower)
    | (df["UnitPrice"] > upper)
]

print("\nUNIT PRICE OUTLIER ANALYSIS")
print("Lower limit:", lower)
print("Upper limit:", upper)
print("Potential outliers:", len(outliers))

highest_median = summary["Median_Revenue"].idxmax()
highest_mean = summary["Mean_Revenue"].idxmax()
highest_variation = summary["Revenue_Std"].idxmax()

print("\nANALYTICAL OBSERVATIONS")

print(
    f"1. {highest_median} has the highest median "
    "transaction-line revenue among the selected countries."
)

print(
    f"2. {highest_mean} has the highest mean "
    "transaction-line revenue among the selected countries."
)

print(
    f"3. {highest_variation} has the highest standard "
    "deviation in transaction-line revenue, indicating "
    "greater absolute variation."
)

print(
    "\nNote: These comparisons include negative transaction "
    "lines. Potential outliers require investigation and are "
    "not automatically data errors."
)
