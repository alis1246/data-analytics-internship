import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns

sns.set_theme(style="whitegrid")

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

df = df[
    df["Quantity"].between(-100, 100)
    & df["UnitPrice"].between(0, 500)
].copy()

df["MonthNumber"] = df["InvoiceDate"].dt.month

monthly_revenue = (df.groupby("MonthNumber")["Revenue"].sum().sort_index())

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Q1. Create a line chart with a meaningful title and axis labels.
plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o"
)

plt.title("Monthly Net Revenue")
plt.xlabel("Month Number")
plt.ylabel("Revenue (£)")

plt.show()

# Q2. Create a bar chart with a legend.
plt.figure(figsize=(9, 5))

plt.bar(
    country_revenue.index,
    country_revenue.values,
    label="Net Revenue"
)

plt.title("Country-wise Net Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.legend()

plt.show()

# Q3. Add an annotation to the highest revenue month.
peak_month = monthly_revenue.idxmax()
peak_value = monthly_revenue.max()

plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o"
)

plt.annotate(
    "Highest Revenue",
    xy=(peak_month, peak_value),
    xytext=(peak_month - 2, peak_value * 0.85),
    arrowprops={"arrowstyle": "->"}
)

plt.title("Monthly Revenue with Peak Annotation")
plt.show()

# Q4. Format the Y-axis as currency.
fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    country_revenue.index,
    country_revenue.values
)

ax.yaxis.set_major_formatter(
    mtick.StrMethodFormatter("£{x:,.0f}")
)

ax.set_title("Country-wise Revenue")
ax.set_ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Q5. Rotate the X-axis labels by 45 degrees.
plt.figure(figsize=(9, 5))

plt.bar(
    country_revenue.index,
    country_revenue.values
)

plt.xticks(rotation=45)
plt.title("Country Revenue")
plt.show()

# Q6. Add horizontal gridlines to a chart.
plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values
)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

plt.title("Monthly Revenue with Gridlines")
plt.show()


# Q7. Create a heatmap with annotations and a centered color scale.
sns.heatmap(
    df[["Quantity", "UnitPrice", "Revenue"]].corr(),
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.show()

# Q8. Create a horizontal bar chart with sorted revenue values.
sorted_revenue = country_revenue.sort_values()

plt.figure(figsize=(9, 5))

plt.barh(
    sorted_revenue.index,
    sorted_revenue.values
)

plt.title("Sorted Country Revenue")
plt.xlabel("Revenue (£)")
plt.show()

# Q9. Save a histogram with high resolution.
plt.figure(figsize=(9, 5))

plt.hist(
    df["Quantity"],
    bins=40,
    edgecolor="black"
)

plt.title("Quantity Distribution")

plt.savefig(
    "quantity-distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Q10. Create a chart with a custom title, legend, annotation and grid.
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    label="Monthly Net Revenue"
)

plt.title(
    "Online Retail Monthly Revenue Analysis",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Month Number")
plt.ylabel("Revenue (£)")
plt.legend()

peak_month = monthly_revenue.idxmax()
peak_value = monthly_revenue.max()

plt.annotate(
    f"Peak: {peak_value:,.0f}",
    xy=(peak_month, peak_value),
    xytext=(peak_month - 2, peak_value * 0.85),
    arrowprops={"arrowstyle": "->"}
)

plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# independent challenge
# Your report should contain:
# 1. Monthly net revenue line chart.
# 2. Top 10 countries by net revenue horizontal bar chart.
# 3. Quantity distribution histogram.
# 4. Quantity vs UnitPrice scatter plot.
# 5. Correlation heatmap.
# Requirements:
# - Meaningful titles and axis labels.
# - Currency formatting wherever revenue is shown.
# - A legend where applicable.
# - An annotation highlighting peak monthly revenue.
# - Appropriate gridlines.
# - Consistent formatting.
# - Save all five charts as PNG files.
# - Print three analytical observations.

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns

sns.set_theme(style="whitegrid")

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
    .head(10)
)

peak_month = monthly_revenue.idxmax()
peak_value = monthly_revenue.max()

# 1. Monthly revenue line chart
plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2,
    label="Net Revenue"
)

plt.annotate(
    f"Peak: £{peak_value:,.0f}",
    xy=(peak_month, peak_value),
    xytext=(peak_month - 2, peak_value * 0.85),
    arrowprops={"arrowstyle": "->"}
)

plt.title("Monthly Net Revenue Trend")
plt.xlabel("Month Number")
plt.ylabel("Revenue (£)")
plt.xticks(range(1, 13))
plt.legend()

plt.gca().yaxis.set_major_formatter(
    mtick.StrMethodFormatter("£{x:,.0f}")
)

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("monthly-revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# 2. Country revenue bar chart
sorted_revenue = country_revenue.sort_values()

plt.figure(figsize=(10, 6))

plt.barh(
    sorted_revenue.index,
    sorted_revenue.values,
    label="Net Revenue"
)

plt.title("Top 10 Countries by Net Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.legend()

plt.gca().xaxis.set_major_formatter(
    mtick.StrMethodFormatter("£{x:,.0f}")
)

plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig("country-revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# 3. Quantity histogram
plt.figure(figsize=(10, 6))

plt.hist(
    df["Quantity"],
    bins=40,
    edgecolor="black",
    alpha=0.75
)

plt.title("Transaction Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("quantity-distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# 4. Scatter plot
sample = df.sample(
    n=min(3000, len(df)),
    random_state=42
)

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=sample,
    x="Quantity",
    y="UnitPrice",
    alpha=0.4
)

plt.title("Quantity vs Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Unit Price (£)")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("quantity-price-scatter.png", dpi=300, bbox_inches="tight")
plt.show()

# 5. Correlation heatmap
correlation = df[
    ["Quantity", "UnitPrice", "Revenue"]
].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1,
    fmt=".2f"
)

plt.title("Correlation Matrix")
plt.tight_layout()

plt.savefig("correlation-heatmap.png", dpi=300, bbox_inches="tight")
plt.show()

# 6. Analytical observations
print("\nANALYTICAL OBSERVATIONS")

print(
    f"1. Month {peak_month} has the highest net transaction revenue."
)

print(
    f"2. {country_revenue.idxmax()} has the highest net revenue "
    "among the top 10 selected countries."
)

print(
    "3. Examine the correlation matrix and scatter plot together. "
    "Revenue is calculated from Quantity and UnitPrice, so their "
    "relationships should not be interpreted as causal evidence."
)

print("\nAll five visualizations have been saved successfully.")
