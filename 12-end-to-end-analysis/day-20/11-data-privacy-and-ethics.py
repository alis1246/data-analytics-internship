import pandas as pd
from pathlib import Path

input_file = Path("12-end-to-end-analysis/day-20/outputs/cleaned_transactions.csv")
output_dir = Path("12-end-to-end-analysis/day-20/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)

df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df = df.dropna(subset=["Country", "Revenue", "Quantity"])

country_report = (
    df.groupby("Country", as_index=False)
    .agg(
        NetRevenue=("Revenue", "sum"),
        NetQuantity=("Quantity", "sum"),
        TransactionRows=("InvoiceNo", "count"),
        InvoiceCount=("InvoiceNo", "nunique")
    )
)

customer_report = (
    df.dropna(subset=["CustomerID"])
    .groupby("Country", as_index=False)
    .agg(
        IdentifiableCustomers=("CustomerID", "nunique"),
        NetRevenue=("Revenue", "sum")
    )
)

country_report.to_csv(output_dir / "privacy_aware_country_report.csv", index=False)

customer_report.to_csv(output_dir / "privacy_aware_customer_summary.csv", index=False)

columns_to_remove = ["CustomerID"]
privacy_df = df.drop(columns=columns_to_remove, errors="ignore")

privacy_df.to_csv(output_dir / "privacy_aware_transactions.csv", index=False)

print("PRIVACY CHECK")
print("Original columns:", df.columns.tolist())
print("Exported columns:", privacy_df.columns.tolist())
print("CustomerID removed:", "CustomerID" not in privacy_df.columns)

print("\nCOUNTRY REPORT")
print(country_report.head(10).to_string(index=False))

print("\nPrivacy-aware files saved.")

# independent challenge
# Scenario: A company wants to share sales information with an external reporting team 
# without exposing individual customer identifiers.

import pandas as pd
from pathlib import Path

input_file = Path("12-end-to-end-analysis/day-20/outputs/cleaned_transactions.csv")
output_dir = Path("12-end-to-end-analysis/day-20/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

data = {
    "CustomerID": [101, 102, 103, 101, 104, 102],
    "Department": [
        "Technology", "Technology", "Furniture",
        "Technology", "Furniture", "Technology"
    ],
    "Revenue": [5000, 3000, 2000, 2500, 4000, 1500]
}

df = pd.DataFrame(data)

department_report = (
    df.groupby("Department", as_index=False)
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TransactionCount=("Revenue", "count")
    )
)

shared_data = df.drop(columns=["CustomerID"])

department_report.to_csv(output_dir / "department_report.csv", index=False)

shared_data.to_csv(output_dir / "sales_without_customer_id.csv", index=False)

print("DEPARTMENT REPORT")
print(department_report)

print("\nSHARED DATA")
print(shared_data)

print("\nCustomerID removed:",
      "CustomerID" not in shared_data.columns)


