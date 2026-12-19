import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

# Q1. Calculate Q1, Q3, and IQR for Quantity.
quantity = df["Quantity"].dropna()

q1 = quantity.quantile(0.25)
q3 = quantity.quantile(0.75)
iqr = q3 - q1

print("Quantity:")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)

# Q2. Calculate the lower and upper IQR boundaries for Quantity.
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

print("\nQuantity Boundaries:")
print("Lower:", lower)
print("Upper:", upper)

# Q3. Identify all potential outliers in Quantity.
quantity_outliers = quantity[
    (quantity < lower) | (quantity > upper)
]

print("\nQuantity Outliers:")
print(quantity_outliers)

# Q4. Calculate the number and percentage of Quantity outliers.
outlier_count = len(quantity_outliers)
outlier_percentage = (outlier_count / len(quantity)) * 100

print("\nQuantity Outlier Statistics:")
print("Count:", outlier_count)
print("Percentage:", round(outlier_percentage, 2), "%")

# Q5. Calculate Q1, Q3, IQR, and boundaries for UnitPrice.
price = df["UnitPrice"].dropna()

price_q1 = price.quantile(0.25)
price_q3 = price.quantile(0.75)
price_iqr = price_q3 - price_q1

price_lower = price_q1 - 1.5 * price_iqr
price_upper = price_q3 + 1.5 * price_iqr

print("\nUnitPrice IQR Analysis:")
print("Q1:", price_q1)
print("Q3:", price_q3)
print("IQR:", price_iqr)
print("Lower Bound:", price_lower)
print("Upper Bound:", price_upper)

# Q6. Identify the potential outliers in UnitPrice.
price_outliers = price[
    (price < price_lower) | (price > price_upper)
]

print("\nUnitPrice Outliers:")
print(price_outliers)

# Q7. Count records having negative Quantity.
negative_quantity = df[df["Quantity"] < 0]

print("\nNegative Quantity Records:")
print("Count:", len(negative_quantity))
print(negative_quantity.head(10))

# Q8. Count records having zero or negative UnitPrice.
non_positive_price = df[df["UnitPrice"] <= 0]

print("\nNon-positive UnitPrice Records:")
print("Count:", len(non_positive_price))
print(non_positive_price.head(10))

# Q9. Compare the number of potential outliers in Quantity and UnitPrice.
print("\nOutlier Comparison:")
print("Quantity Outliers:", len(quantity_outliers))
print("UnitPrice Outliers:", len(price_outliers))

if len(quantity_outliers) > len(price_outliers):
    print("Quantity has more flagged observations.")
elif len(price_outliers) > len(quantity_outliers):
    print("UnitPrice has more flagged observations.")
else:
    print("Both have the same number of flagged observations.")

# Q10. Create boolean columns identifying potential outliers
# in Quantity and UnitPrice.
df["Quantity_Outlier"] = (
    (df["Quantity"] < lower) |
    (df["Quantity"] > upper)
)

df["UnitPrice_Outlier"] = (
    (df["UnitPrice"] < price_lower) |
    (df["UnitPrice"] > price_upper)
)

print("\nOutlier Flags:")
print(
    df[
        [
            "Quantity",
            "Quantity_Outlier",
            "UnitPrice",
            "UnitPrice_Outlier"
        ]
    ].head(15)
)

# independent challenge
# Build an outlier investigation program that:
# 1. Analyzes Quantity and UnitPrice separately.
# 2. Calculates Q1, Q3, IQR and both boundaries.
# 3. Counts potential outliers and calculates their percentages.
# 4. Displays the 10 highest flagged observations.
# 5. Counts negative quantities and non-positive prices.
# 6. Creates boolean outlier flags in the DataFrame.
# 7. Generates a final summary table.
# 8. Does not delete or overwrite the original values.

import pandas as pd
from pathlib import Path

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

columns = ["Quantity", "UnitPrice"]

summary = []

for column in columns:

    data = df[column].dropna()

    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outlier_mask = (
        (df[column] < lower) |
        (df[column] > upper)
    )

    outlier_count = outlier_mask.sum()
    outlier_percentage = (
        outlier_count / data.notna().sum()
    ) * 100

    df[f"{column}_Outlier"] = outlier_mask

    summary.append({
        "Variable": column,
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr,
        "Lower_Bound": lower,
        "Upper_Bound": upper,
        "Outlier_Count": outlier_count,
        "Outlier_Percentage": round(outlier_percentage, 2)
    })

    print(f"OUTLIER INVESTIGATION: {column}")
    print("=" * 55)

    print("Q1:", q1)
    print("Q3:", q3)
    print("IQR:", iqr)
    print("Lower Boundary:", lower)
    print("Upper Boundary:", upper)
    print("Outlier Count:", outlier_count)
    print("Outlier Percentage:", round(outlier_percentage, 2), "%")

    # Display highest flagged observations
    print("\n10 Highest Flagged Values:")

    flagged_values = df.loc[outlier_mask, column].sort_values(
        ascending=False
    )

    print(flagged_values.head(10).to_list())

# Investigate unusual retail records separately
negative_quantity_count = (df["Quantity"] < 0).sum()
non_positive_price_count = (df["UnitPrice"] <= 0).sum()

print("BUSINESS DATA QUALITY CHECKS")

print("Negative Quantity Records:", negative_quantity_count)
print("Non-positive UnitPrice Records:", non_positive_price_count)

# Generate summary table
summary_df = pd.DataFrame(summary)

print("FINAL OUTLIER SUMMARY")

print(summary_df.to_string(index=False))

# Display records flagged in either variable
flagged_records = df[
    df["Quantity_Outlier"] |
    df["UnitPrice_Outlier"]
]

print("\nTotal Records Flagged in Either Variable:")
print(len(flagged_records))

print("\nSample Flagged Records:")
print(
    flagged_records[
        [
            "InvoiceNo",
            "StockCode",
            "Quantity",
            "UnitPrice",
            "Quantity_Outlier",
            "UnitPrice_Outlier"
        ]
    ].head(10)
)

print("\nInvestigation completed. Original values preserved.")


