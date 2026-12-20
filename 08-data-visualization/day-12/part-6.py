import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"],errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(
    subset=[
        "Quantity",
        "UnitPrice",
        "Revenue",
        "InvoiceDate",
        "Country"
    ]
)

df["MonthNumber"] = df["InvoiceDate"].dt.month
df["Month"] = df["InvoiceDate"].dt.month_name()

# Q1. Create a correlation heatmap for Quantity, UnitPrice and Revenue.
correlation = df[
    ["Quantity", "UnitPrice", "Revenue"]
].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    center=0
)

plt.title("Correlation Heatmap")
plt.show()

# Q2. Create a count plot of the top five countries.
top_5 = df["Country"].value_counts().head(5).index
top_5_df = df[df["Country"].isin(top_5)]

sns.countplot(
    data=top_5_df,
    x="Country",
    order=top_5
)

plt.xticks(rotation=45)
plt.title("Top Five Countries")
plt.show()

# Q3. Create a horizontal count plot of the top ten countries.
top_10 = df["Country"].value_counts().head(10).index

sns.countplot(
    data=df[df["Country"].isin(top_10)],
    y="Country",
    order=top_10
)

plt.title("Top Ten Countries by Transaction Count")
plt.show()

# Q4. Create a heatmap of monthly revenue by country.
monthly_pivot = df.pivot_table(
    index="Country",
    columns="MonthNumber",
    values="Revenue",
    aggfunc="sum"
)

monthly_pivot = monthly_pivot.reindex(
    columns=range(1, 13)
)

sns.heatmap(monthly_pivot.head(10), cmap="YlGnBu")

plt.title("Monthly Revenue by Country")
plt.show()

# Q5. Find the top five countries by transaction count.
print(df["Country"].value_counts().head(5))

# Q6. Find the top five countries by net revenue.
print(
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

# Q7. Create a heatmap of the correlation matrix for all numerical columns.
numeric_corr = df[
    ["Quantity", "UnitPrice", "Revenue"]
].corr()

sns.heatmap(
    numeric_corr,
    annot=True,
    cmap="viridis",
    fmt=".2f"
)

plt.title("Numerical Correlation Matrix")
plt.show()

# Q8. Count transaction records in each quantity range.
quantity_ranges = pd.cut(
    df["Quantity"],
    bins=[-float("inf"), 0, 5, 10, 50, float("inf")],
    labels=["Negative", "1-5", "6-10", "11-50", "Above 50"]
)

print(quantity_ranges.value_counts(sort=False))


# Q9. Create a count plot of the quantity ranges.
sns.countplot(
    x=quantity_ranges,
    order=["Negative", "1-5", "6-10", "11-50", "Above 50"]
)

plt.title("Transaction Records by Quantity Range")
plt.show()

# Q10. Create a heatmap of average transaction revenue by country and month.
average_pivot = df.pivot_table(
    index="Country",
    columns="MonthNumber",
    values="Revenue",
    aggfunc="mean"
)

average_pivot = average_pivot.reindex(
    columns=range(1, 13)
)

sns.heatmap(
    average_pivot.head(10),
    cmap="coolwarm",
    center=0,
    annot=False
)

plt.title("Average Transaction Revenue by Country and Month")
plt.show()

# independent challenge
# Your report must:
# 1. Identify the top 10 countries by transaction count.
# 2. Create a horizontal count plot for those countries.
# 3. Create a correlation heatmap.
# 4. Create a country-wise monthly revenue heatmap.
# 5. Calculate total net revenue by country.
# 6. Calculate average transaction-line revenue by country.
# 7. Print three analytical observations.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(
    subset=[
        "Quantity",
        "UnitPrice",
        "Revenue",
        "InvoiceDate",
        "Country"
    ]
)

df["MonthNumber"] = df["InvoiceDate"].dt.month

top_10 = df["Country"].value_counts().head(10).index
top_df = df[df["Country"].isin(top_10)].copy()

# Chart 1: Country transaction count
plt.figure(figsize=(10, 6))

sns.countplot(
    data=top_df,
    y="Country",
    order=top_10
)

plt.title("Top 10 Countries by Transaction Count")
plt.xlabel("Transaction Records")
plt.tight_layout()
plt.show()

# Chart 2: Correlation heatmap
correlation = df[["Quantity", "UnitPrice", "Revenue"]].corr()

plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Chart 3: Monthly revenue heatmap
monthly_pivot = top_df.pivot_table(
    index="Country",
    columns="MonthNumber",
    values="Revenue",
    aggfunc="sum"
)

monthly_pivot = monthly_pivot.reindex(
    columns=range(1, 13)
)

plt.figure(figsize=(12, 7))

sns.heatmap(
    monthly_pivot,
    cmap="YlGnBu",
    annot=False,
    linewidths=0.3
)

plt.title("Monthly Net Transaction Revenue by Country")
plt.xlabel("Month Number")
plt.tight_layout()
plt.show()

# Country-wise business summary
summary = df.groupby("Country").agg(
    Transaction_Count=("Revenue", "count"),
    Total_Net_Revenue=("Revenue", "sum"),
    Average_Line_Revenue=("Revenue", "mean")
)

summary = summary.sort_values(
    "Transaction_Count",
    ascending=False
)

print("\nCOUNTRY-WISE BUSINESS SUMMARY")
print(summary.head(10).round(2))

# Analytical observations
highest_count = summary["Transaction_Count"].idxmax()
highest_revenue = summary["Total_Net_Revenue"].idxmax()
highest_average = summary["Average_Line_Revenue"].idxmax()

print("\nANALYTICAL OBSERVATIONS")

print(
    f"1. {highest_count} has the highest transaction-record count."
)

print(
    f"2. {highest_revenue} has the highest total net transaction revenue."
)

print(
    f"3. {highest_average} has the highest average transaction-line revenue."
)

print(
    "\nInterpretation warning: Transaction records are not unique "
    "invoices. Revenue includes negative transaction lines and "
    "the averages can be influenced by extreme values."
)


