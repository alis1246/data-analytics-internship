
import pandas as pd
import numpy as np

# 1. IMPORT AND DATA LOADING
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

print("EXPLORATORY DATA ANALYSIS - ONLINE RETAIL")

eda = df.copy()

# Convert data types
eda["InvoiceDate"] = pd.to_datetime(
    eda["InvoiceDate"], errors="coerce"
)

eda["Quantity"] = pd.to_numeric(
    eda["Quantity"], errors="coerce"
)

eda["UnitPrice"] = pd.to_numeric(
    eda["UnitPrice"], errors="coerce"
)

# Create analytical columns
eda["Revenue"] = eda["Quantity"] * eda["UnitPrice"]
eda["Month"] = eda["InvoiceDate"].dt.to_period("M")
eda["Date"] = eda["InvoiceDate"].dt.date

# 2. DATASET OVERVIEW
print("1. DATASET OVERVIEW")

print("Dataset shape:", eda.shape)

print("\nFirst five records:")
print(eda.head())

print("\nColumn information:")
eda.info()

print("\nNumerical summary:")
print(eda.describe())

print("\nUnique values per column:")
print(eda.nunique())

# 3. DATA QUALITY ANALYSIS
print("2. DATA QUALITY ANALYSIS")
print("\nMissing values:")
print(eda.isnull().sum())

print("\nMissing value percentages:")
print((eda.isnull().mean() * 100).round(2))

print("\nDuplicate rows:", eda.duplicated().sum())

print("\nInvalid dates:", eda["InvoiceDate"].isna().sum())

print("\nNegative quantities:", (eda["Quantity"] < 0).sum())

print("\nZero or negative unit prices:", (eda["UnitPrice"] <= 0).sum())

print("\nCancellation invoice count:", eda["InvoiceNo"].astype(str).str.startswith("C").sum())

# Analysis subset with essential fields available
analysis = eda.dropna(
    subset=["InvoiceDate", "Quantity", "UnitPrice", "InvoiceNo"]
).copy()

# 4. NUMERICAL AND CATEGORICAL VARIABLES
print("3. VARIABLE ANALYSIS")

numerical_columns = [
    "Quantity",
    "UnitPrice",
    "Revenue"
]

categorical_columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Country"
]

print("\nNumerical variables:")
print(numerical_columns)

print("\nCategorical / identifier variables:")
print(categorical_columns)

for column in categorical_columns:
    print(f"\nUnique values in {column}:",
          analysis[column].nunique())

# 5. DESCRIPTIVE STATISTICS
print("4. DESCRIPTIVE STATISTICS")

for column in numerical_columns:

    print(f"\nStatistics for {column}")
    print("Mean:", analysis[column].mean())
    print("Median:", analysis[column].median())
    print("Mode:", analysis[column].mode().head().tolist())
    print("Variance:", analysis[column].var())
    print("Standard deviation:", analysis[column].std())
    print("Q1:", analysis[column].quantile(0.25))
    print("Q2:", analysis[column].quantile(0.50))
    print("Q3:", analysis[column].quantile(0.75))
    print("90th percentile:", analysis[column].quantile(0.90))

# 6. OUTLIER DETECTION USING IQR
print("5. OUTLIER DETECTION")

for column in numerical_columns:
    Q1 = analysis[column].quantile(0.25)
    Q3 = analysis[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = analysis[(analysis[column] < lower) | (analysis[column] > upper)]

    print(f"\n{column}")
    print("Lower fence:", lower)
    print("Upper fence:", upper)
    print("Outlier count:", len(outliers))
    print("Outlier percentage:", round(len(outliers) / len(analysis) * 100, 2), "%")

# 7. DISTRIBUTION ANALYSIS
print("6. DISTRIBUTION ANALYSIS")

for column in numerical_columns:

    print(f"\nDistribution of {column}")

    print("Skewness:", analysis[column].skew())
    print("Kurtosis:", analysis[column].kurt())

    if analysis[column].skew() > 0.5:
        print("Interpretation: Positively skewed")

    elif analysis[column].skew() < -0.5:
        print("Interpretation: Negatively skewed")

    else:
        print("Interpretation: Approximately symmetric")

print("\nCountry frequency:")
print(analysis["Country"].value_counts().head(10))

# 8. CORRELATION ANALYSIS
print("7. CORRELATION ANALYSIS")

correlation_data = analysis[
    ["Quantity", "UnitPrice"]
].dropna()

print("\nPearson correlation:")
print(correlation_data.corr(method="pearson"))

print("\nSpearman correlation:")
print(correlation_data.corr(method="spearman"))

print("\nKendall correlation:")
print(correlation_data.corr(method="kendall"))

print(
    "\nNote: Invoice and customer identifiers are excluded "
    "because they are not meaningful continuous measurements."
)

# 9. CROSS-TABULATION
print("8. CROSS-TABULATION")

analysis["Transaction_Type"] = np.select(
    [
        analysis["Quantity"] < 0,
        analysis["Quantity"] == 0,
        analysis["Quantity"] > 0
    ],
    [
        "Negative Quantity",
        "Zero Quantity",
        "Positive Quantity"
    ],
    default="Unknown"
)

country_transactions = pd.crosstab(
    analysis["Country"],
    analysis["Transaction_Type"]
)

print("\nCountry vs Transaction Type:")
print(country_transactions.head(15))

print("\nRow-normalized percentages:")
print(
    pd.crosstab(
        analysis["Country"],
        analysis["Transaction_Type"],
        normalize="index"
    ).head(15).round(3) * 100
)

# 10. MONTHLY REVENUE AND ORDER TRENDS
print("9. MONTHLY BUSINESS TRENDS")

monthly_summary = analysis.groupby("Month").agg(
    Revenue=("Revenue", "sum"),
    Orders=("InvoiceNo", "nunique"),
    Customers=("CustomerID", "nunique")
)

monthly_summary["Revenue_Growth_%"] = (
    monthly_summary["Revenue"].pct_change() * 100
)

monthly_summary["Order_Growth_%"] = (
    monthly_summary["Orders"].pct_change() * 100
)

print("\nMonthly summary:")
print(monthly_summary)

print("\nTop five revenue months:")
print(monthly_summary.nlargest(5, "Revenue"))

print("\nLowest five revenue months:")
print(monthly_summary.nsmallest(5, "Revenue"))

# 11. COUNTRY AND PRODUCT PERFORMANCE
print("10. COUNTRY AND PRODUCT PERFORMANCE")

country_revenue = (
    analysis.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 countries by revenue:")
print(country_revenue.head(10))

product_revenue = (
    analysis.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 products by revenue:")
print(product_revenue.head(10))

# 12. DAILY REVENUE ANOMALY DETECTION
print("11. DAILY REVENUE ANOMALIES")

daily_revenue = (
    analysis.groupby("Date")["Revenue"]
    .sum()
)

daily_std = daily_revenue.std()

if daily_std > 0:

    daily_z_score = (
        (daily_revenue - daily_revenue.mean()) / daily_std
    )

    daily_anomalies = daily_revenue[
        daily_z_score.abs() > 3
    ]

    print("\nUnusual revenue days:")
    print(daily_anomalies)

else:
    daily_anomalies = pd.Series(dtype=float)
    print("Daily revenue has no variation.")

# 13. NEGATIVE REVENUE AND RETURNS INVESTIGATION
print("12. NEGATIVE REVENUE INVESTIGATION")

negative_transactions = analysis[
    analysis["Revenue"] < 0
]

print("\nNegative revenue transaction count:",
      len(negative_transactions))

print("\nTotal negative revenue:",
      negative_transactions["Revenue"].sum())

print("\nTop products by negative quantity:")

negative_quantity = analysis[
    analysis["Quantity"] < 0
]

product_negative_quantity = (
    negative_quantity.groupby("Description")["Quantity"]
    .sum()
    .sort_values()
)

print(product_negative_quantity.head(10))
# 14. ANALYTICAL OBSERVATIONS

print("13. AUTOMATED ANALYTICAL OBSERVATIONS")

print(
    "\nObservation 1: The dataset contains",
    len(analysis),
    "records available for the main analysis."
)

print(
    "\nObservation 2: The highest revenue country is:",
    country_revenue.idxmax()
)

print(
    "\nObservation 3: The highest revenue month is:",
    monthly_summary["Revenue"].idxmax()
)

print(
    "\nObservation 4: The lowest revenue month is:",
    monthly_summary["Revenue"].idxmin()
)

print(
    "\nObservation 5: The dataset contains",
    len(negative_transactions),
    "negative-revenue transaction lines."
)

print(
    "\nObservation 6: The dataset contains",
    len(daily_anomalies),
    "daily revenue anomalies based on the Z-score threshold."
)

print(
    "\nObservation 7: The product with the highest net revenue is:",
    product_revenue.idxmax()
)

print(
    "\nObservation 8: The number of months with negative revenue growth is:",
    (monthly_summary["Revenue_Growth_%"] < 0).sum()
)

# 15. ANALYTICAL QUESTIONS AND HYPOTHESES
print("14. ANALYTICAL QUESTIONS AND HYPOTHESES")

print("""
ANALYTICAL QUESTIONS:

1. Which months generated the highest and lowest revenue?
2. Which countries contribute the most to total revenue?
3. Are monthly order counts increasing or decreasing?
4. Which products have the highest negative quantities?
5. Are there unusual daily revenue fluctuations?

HYPOTHESES TO INVESTIGATE:

H1: Changes in monthly order volume are associated with
    changes in monthly revenue.

H2: A relatively small group of countries contributes
    a large share of total revenue.

H3: Certain products account for a disproportionate
    share of negative transaction quantities.
""")

# 16. FINAL SUMMARY
print("FINAL EDA SUMMARY")

print("Original dataset records:", len(df))
print("Analyzed records:", len(analysis))
print("Number of countries:", analysis["Country"].nunique())
print("Number of products:", analysis["StockCode"].nunique())
print("Number of months:", analysis["Month"].nunique())

print("Total net revenue:", analysis["Revenue"].sum())

print("Total unique invoice identifiers:",
      analysis["InvoiceNo"].nunique())

print("\nEDA COMPLETED")
