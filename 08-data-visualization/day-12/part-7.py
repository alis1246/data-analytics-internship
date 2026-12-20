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

df = df[df["Quantity"].between(-100, 100) & df["UnitPrice"].between(0, 500)].copy()

df["MonthNumber"] = df["InvoiceDate"].dt.month

monthly_revenue = (
    df.groupby("MonthNumber")["Revenue"]
    .sum()
    .sort_index()
)

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

# Q1. Create a pair plot using Quantity, UnitPrice and Revenue.
pair_data = df[
    ["Quantity", "UnitPrice", "Revenue"]
].sample(
    n=min(1000, len(df)),
    random_state=42
)

sns.pairplot(pair_data)
plt.show()

# Q2. Create a pair plot with histograms on the diagonal.
sns.pairplot(
    pair_data,
    diag_kind="hist"
)
plt.show()

# Q3. Create a pair plot using only Quantity and UnitPrice.
sns.pairplot(
    df[["Quantity", "UnitPrice"]].sample(
        n=min(1000, len(df)),
        random_state=42
    )
)
plt.show()

# Q4. Create a 1-row, 2-column subplot with a line chart and bar chart.
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].plot(monthly_revenue.index, monthly_revenue.values)
axes[0].set_title("Monthly Revenue")

axes[1].bar(country_revenue.index, country_revenue.values)
axes[1].set_title("Country Revenue")

plt.tight_layout()
plt.show()

# Q5. Create a 2x2 subplot with line, bar, histogram and scatter charts.
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].plot(monthly_revenue.index, monthly_revenue.values)
axes[0, 0].set_title("Monthly Revenue")

axes[0, 1].bar(country_revenue.index, country_revenue.values)
axes[0, 1].set_title("Country Revenue")

axes[1, 0].hist(df["Quantity"], bins=30)
axes[1, 0].set_title("Quantity Distribution")

axes[1, 1].scatter(df["Quantity"], df["UnitPrice"], alpha=0.3)
axes[1, 1].set_title("Quantity vs Unit Price")

plt.tight_layout()
plt.show()

# Q6. Create three vertical subplots showing three distributions.
fig, axes = plt.subplots(3, 1, figsize=(9, 12))

axes[0].hist(df["Quantity"], bins=30)
axes[0].set_title("Quantity Distribution")

axes[1].hist(df["UnitPrice"], bins=30)
axes[1].set_title("Unit Price Distribution")

axes[2].hist(df["Revenue"], bins=30)
axes[2].set_title("Revenue Distribution")

plt.tight_layout()
plt.show()

# Q7. Create a pair plot with Country as hue for the top three countries.
top_3 = df["Country"].value_counts().head(3).index

country_data = df[df["Country"].isin(top_3)].sample(
    n=min(1000, len(df[df["Country"].isin(top_3)])),
    random_state=42
)

sns.pairplot(
    country_data,
    vars=["Quantity", "UnitPrice", "Revenue"],
    hue="Country",
    corner=True
)
plt.show()

# Q8. Create a 2x2 subplot containing four different chart types.
fig, axes = plt.subplots(2, 2, figsize=(13, 9))

axes[0, 0].boxplot(df["UnitPrice"])
axes[0, 0].set_title("Unit Price Box Plot")

axes[0, 1].hist(df["Quantity"], bins=30)
axes[0, 1].set_title("Quantity Histogram")

axes[1, 0].scatter(df["Quantity"], df["Revenue"], alpha=0.3)
axes[1, 0].set_title("Quantity vs Revenue")

axes[1, 1].plot(monthly_revenue.index, monthly_revenue.values)
axes[1, 1].set_title("Monthly Revenue")

plt.tight_layout()
plt.show()

# Q9. Create a pair plot using KDE distributions on the diagonal.
sns.pairplot(
    pair_data,
    diag_kind="kde",
    corner=True
)
plt.show()

# Q10. Save a 2x2 subplot dashboard as a PNG file.
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

axes[0, 0].plot(monthly_revenue.index, monthly_revenue.values)
axes[0, 0].set_title("Monthly Revenue")

axes[0, 1].bar(country_revenue.index, country_revenue.values)
axes[0, 1].set_title("Top Countries")

axes[1, 0].hist(df["Quantity"], bins=30)
axes[1, 0].set_title("Quantity Distribution")

axes[1, 1].scatter(df["Quantity"], df["UnitPrice"], alpha=0.3)
axes[1, 1].set_title("Quantity vs Unit Price")

plt.tight_layout()

plt.savefig(
    "day-12-subplot-dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# independent challenge
# Create a single figure with six charts in a 2 × 3 arrangement:
# 1. Monthly net revenue – line chart.
# 2. Top five countries by net revenue – bar chart.
# 3. Quantity distribution – histogram.
# 4. Unit price distribution – box plot.
# 5. Quantity vs UnitPrice – scatter plot.
# 6. Correlation matrix – heatmap.
# Additionally:
# - Give every chart an appropriate title.
# - Label the axes.
# - Use tight_layout().
# - Save the final dashboard as a PNG image.
# - Print three analytical observations.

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

df = df[df["Quantity"].between(-100, 100) & df["UnitPrice"].between(0, 500)].copy()
df["MonthNumber"] = df["InvoiceDate"].dt.month

monthly_revenue = (df.groupby("MonthNumber")["Revenue"].sum().sort_index())

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

correlation = df[["Quantity", "UnitPrice", "Revenue"]].corr()

fig, axes = plt.subplots(2, 3, figsize=(18, 11))

# 1. Monthly revenue
axes[0, 0].plot(monthly_revenue.index, monthly_revenue.values, marker="o")

axes[0, 0].set_title("Monthly Net Revenue")
axes[0, 0].set_xlabel("Month Number")
axes[0, 0].set_ylabel("Revenue")
axes[0, 0].grid(alpha=0.3)

# 2. Top countries
axes[0, 1].bar(country_revenue.index, country_revenue.values)

axes[0, 1].set_title("Top 5 Countries by Net Revenue")
axes[0, 1].set_xlabel("Country")
axes[0, 1].set_ylabel("Revenue")
axes[0, 1].tick_params(axis="x", rotation=45)

# 3. Quantity distribution
axes[0, 2].hist(df["Quantity"], bins=35, edgecolor="black")

axes[0, 2].set_title("Quantity Distribution")
axes[0, 2].set_xlabel("Quantity")
axes[0, 2].set_ylabel("Frequency")

# 4. Unit price box plot
axes[1, 0].boxplot(df["UnitPrice"], showmeans=True)

axes[1, 0].set_title("Unit Price Box Plot")
axes[1, 0].set_ylabel("Unit Price")

# 5. Scatter plot
axes[1, 1].scatter(df["Quantity"], df["UnitPrice"], alpha=0.3, s=12)

axes[1, 1].set_title("Quantity vs Unit Price")
axes[1, 1].set_xlabel("Quantity")
axes[1, 1].set_ylabel("Unit Price")

# 6. Correlation heatmap
sns.heatmap(correlation,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f",
    ax=axes[1, 2]
)

axes[1, 2].set_title("Correlation Matrix")

fig.suptitle("Online Retail - Visual Analytics Dashboard", fontsize=17)

plt.tight_layout()

plt.savefig(
    "day-12-final-dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nANALYTICAL OBSERVATIONS")

highest_country = country_revenue.idxmax()
highest_month = monthly_revenue.idxmax()

print(
    f"1. {highest_country} has the highest net transaction "
    "revenue among the top five countries."
)

print(
    f"2. Month {highest_month} has the highest net transaction "
    "revenue in the available dataset."
)

print(
    "3. Review the correlation matrix and scatter plot together "
    "to understand the relationships between Quantity, UnitPrice "
    "and Revenue. Remember that Revenue is mathematically derived "
    "from the other two variables."
)


