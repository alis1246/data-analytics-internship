# VISUAL EXPLORATORY DATA ANALYSIS REPORT

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. SETUP
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

output_dir = "08-data-visualization/day-12/figures"
os.makedirs(output_dir, exist_ok=True)

sns.set_theme(style="whitegrid")

valid_revenue = df.dropna(subset=["Revenue"])
valid_quantity = df.dropna(subset=["Quantity"])
valid_price = df.dropna(subset=["UnitPrice"])

def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, filename),
        dpi=150,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()

# 2. CHART 1 - MONTHLY NET REVENUE TREND
monthly_revenue = (valid_revenue.groupby("Month")["Revenue"].sum())

plt.figure(figsize=(12, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2
)
plt.title("Monthly Net Transaction Revenue")
plt.xlabel("Month")
plt.ylabel("Net Revenue")
plt.xticks(rotation=45)
save_chart("01-monthly-revenue.png")

# 3. CHART 2 - TOP 10 COUNTRIES BY NET REVENUE
country_revenue = (
    valid_revenue.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
plt.barh(country_revenue.index, country_revenue.values)
plt.title("Top 10 Countries by Net Revenue")
plt.xlabel("Net Revenue")
plt.ylabel("Country")
save_chart("02-country-revenue.png")

# 4. CHART 3 - TRANSACTION RECORDS BY TOP 10 COUNTRIES
top_countries = (df["Country"].value_counts().head(10).index)

plt.figure(figsize=(12, 5))
sns.countplot(
    data=df[df["Country"].isin(top_countries)],
    x="Country",
    order=top_countries
)
plt.title("Transaction Records by Top 10 Countries")
plt.xlabel("Country")
plt.ylabel("Number of Transaction Records")
plt.xticks(rotation=45)
save_chart("03-country-count.png")

# 5. CHART 4 - QUANTITY DISTRIBUTION
plt.figure(figsize=(10, 5))
sns.histplot(
    data=valid_quantity,
    x="Quantity",
    bins=50
)
plt.title("Distribution of Transaction Quantities")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
save_chart("04-quantity-distribution.png")

# 6. CHART 5 - UNIT PRICE DISTRIBUTION
plt.figure(figsize=(10, 5))
sns.histplot(
    data=valid_price,
    x="UnitPrice",
    bins=50,
    kde=True
)
plt.title("Distribution of Unit Prices")
plt.xlabel("Unit Price")
plt.ylabel("Frequency")
save_chart("05-unit-price-distribution.png")

# 7. CHART 6 - REVENUE DISTRIBUTION
plt.figure(figsize=(10, 5))
sns.histplot(
    data=valid_revenue,
    x="Revenue",
    bins=60,
    kde=True
)
plt.title("Distribution of Transaction-Line Revenue")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
save_chart("06-revenue-distribution.png")

# 8. CHART 7 - QUANTITY VS UNIT PRICE
scatter_data = df.dropna(
    subset=["Quantity", "UnitPrice"]
).sample(
    n=min(5000, len(df.dropna(subset=["Quantity", "UnitPrice"]))),
    random_state=42
)

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=scatter_data,
    x="Quantity",
    y="UnitPrice",
    alpha=0.4,
    s=25
)
plt.title("Relationship Between Quantity and Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Unit Price")
save_chart("07-quantity-price-scatter.png")

# 9. CHART 8 - REVENUE DISTRIBUTION BY TOP COUNTRIES
top_revenue_countries = (
    valid_revenue.groupby("Country")["Revenue"]
    .sum()
    .nlargest(5)
    .index
)

box_data = valid_revenue[
    valid_revenue["Country"].isin(top_revenue_countries)
]

plt.figure(figsize=(12, 6))
sns.boxplot(
    data=box_data,
    x="Country",
    y="Revenue"
)
plt.title("Transaction Revenue Distribution by Top 5 Countries")
plt.xlabel("Country")
plt.ylabel("Transaction-Line Revenue")
plt.xticks(rotation=30)
save_chart("08-country-revenue-boxplot.png")

# 10. CHART 9 - MONTHLY TRANSACTION RECORDS
monthly_records = (
    df.groupby("Month")
    .size()
)

plt.figure(figsize=(12, 5))
plt.plot(
    monthly_records.index,
    monthly_records.values,
    marker="o"
)
plt.title("Monthly Transaction Record Count")
plt.xlabel("Month")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
save_chart("09-monthly-record-count.png")

# 11. CHART 10 - CORRELATION HEATMAP
correlation_data = df[
    ["Quantity", "UnitPrice", "Revenue"]
].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation_data,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    center=0
)
plt.title("Correlation Between Numerical Transaction Variables")
save_chart("10-correlation-heatmap.png")

# 12. CHART 11 - COUNTRY VS MONTH REVENUE HEATMAP
top_5_countries = (
    valid_revenue.groupby("Country")["Revenue"]
    .sum()
    .nlargest(5)
    .index
)

country_month_data = valid_revenue[
    valid_revenue["Country"].isin(top_5_countries)
].pivot_table(
    index="Country",
    columns="Month",
    values="Revenue",
    aggfunc="sum",
    fill_value=0
)

plt.figure(figsize=(14, 5))
sns.heatmap(
    country_month_data,
    cmap="YlGnBu",
    annot=False
)
plt.title("Monthly Net Revenue by Top 5 Countries")
plt.xlabel("Month")
plt.ylabel("Country")
save_chart("11-country-month-heatmap.png")

# 13. CHART 12 - QUANTITY VS REVENUE
quantity_revenue_sample = df.dropna(
    subset=["Quantity", "Revenue"]
).sample(
    n=min(5000, len(df.dropna(subset=["Quantity", "Revenue"]))),
    random_state=42
)

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=quantity_revenue_sample,
    x="Quantity",
    y="Revenue",
    alpha=0.4
)
plt.title("Relationship Between Quantity and Revenue")
plt.xlabel("Quantity")
plt.ylabel("Transaction-Line Revenue")
save_chart("12-quantity-revenue-scatter.png")

# 14. SUMMARY STATISTICS
print("VISUAL EDA REPORT - SUMMARY")

print("\nDataset Shape:", df.shape)

print("\nMonthly Net Revenue:")
print(monthly_revenue)

print("\nTop 10 Countries by Net Revenue:")
print(country_revenue.sort_values(ascending=False))

print("\nRevenue Descriptive Statistics:")
print(valid_revenue["Revenue"].describe())

print("\nQuantity Descriptive Statistics:")
print(valid_quantity["Quantity"].describe())

print("\nUnit Price Descriptive Statistics:")
print(valid_price["UnitPrice"].describe())

# 15. WRITTEN ANALYTICAL OBSERVATIONS
print("ANALYTICAL OBSERVATIONS")

print("""
1. Monthly revenue analysis shows how net transaction revenue
   changes over time.

2. Country-wise revenue analysis identifies the countries
   contributing the largest net transaction revenue.

3. Transaction record counts show where the dataset contains
   the highest number of records.

4. Quantity, unit price and revenue distributions help identify
   skewness and extreme transaction values.

5. Scatter plots help explore relationships between numerical
   transaction variables.

6. Box plots compare transaction revenue distributions across
   countries and highlight potential outliers.

7. The correlation heatmap summarizes linear relationships
   between numerical variables.

8. The country-month heatmap helps identify changes in
   country-level revenue across months.
""")

print("\nAll 12 charts saved in:", output_dir)
print("Visual EDA report completed.")
