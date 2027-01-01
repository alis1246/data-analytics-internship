import pandas as pd
from pathlib import Path

input_path = Path("datasets/raw/online_retail.csv")
output_dir = Path("12-end-to-end-analysis/day-20/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_path, encoding="latin1")

print("Original shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nMissing values:\n", df.isna().sum())

duplicate_count = df.duplicated().sum()
df = df.drop_duplicates().copy()

df["InvoiceNo"] = df["InvoiceNo"].astype("string").str.strip()
df["StockCode"] = df["StockCode"].astype("string").str.strip()
df["Description"] = df["Description"].astype("string").str.strip()
df["Country"] = df["Country"].astype("string").str.strip()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df["IsCancellation"] = df["InvoiceNo"].str.startswith("C", na=False)
df["IsReturn"] = df["Quantity"] < 0

required_valid = (
    df["InvoiceNo"].notna()
    & df["InvoiceDate"].notna()
    & df["Quantity"].notna()
    & df["UnitPrice"].notna()
    & (df["UnitPrice"] > 0)
    & df["StockCode"].notna()
)

valid_df = df[required_valid].copy()
invalid_df = df[~required_valid].copy()

sales_df = valid_df[~valid_df["IsCancellation"]].copy()

sales_df.to_csv(output_dir / "cleaned_transactions.csv", index=False)
valid_df.to_csv(output_dir / "valid_transactions_including_cancellations.csv", index=False)
invalid_df.to_csv(output_dir / "invalid_transactions.csv", index=False)

quality_report = pd.DataFrame({
    "Metric": [
        "Original records",
        "Exact duplicates removed",
        "Records after deduplication",
        "Valid records",
        "Invalid records",
        "Cancellation records among valid records",
        "Negative-quantity records among valid records",
        "Sales records excluding cancellations",
        "Missing CustomerID in sales records",
        "Missing Description in sales records"
    ],
    "Value": [
        len(pd.read_csv(input_path, encoding="latin1")),
        duplicate_count,
        len(df),
        len(valid_df),
        len(invalid_df),
        valid_df["IsCancellation"].sum(),
        valid_df["IsReturn"].sum(),
        len(sales_df),
        sales_df["CustomerID"].isna().sum(),
        sales_df["Description"].isna().sum()
    ]
})

quality_report.to_csv(output_dir / "data_quality_report.csv", index=False)

print("\nCleaning completed.")
print("Valid records:", len(valid_df))
print("Invalid records:", len(invalid_df))
print("Duplicates removed:", duplicate_count)
print("Sales records:", len(sales_df))
print("\nOutputs saved to:", output_dir)

# independent challenge
# Challenge: Prepare a small employee attendance dataset for analysis.

# The script should:
# - Identify duplicate records.
# - Handle invalid attendance dates.
# - Check missing employee IDs and departments.
# - Separate valid and invalid records.
# - Export both results.

import pandas as pd
from pathlib import Path

output_dir = Path("12-end-to-end-analysis/day-20/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104, 101, 105, None, 107],
    "Department": ["IT", "HR", "Sales", "IT", "IT", "HR", "Sales", None],
    "AttendanceDate": [
        "2026-12-01", "2026-12-01", "2026-12-01",
        "2026-12-01", "2026-12-01", "invalid",
        "2026-12-01", "2026-12-01"
    ],
    "Status": [
        "Present", "Absent", "Present", "Leave",
        "Present", "Present", "Absent", "Present"
    ]
})

df = df.drop_duplicates().copy()
df["AttendanceDate"] = pd.to_datetime(df["AttendanceDate"], errors="coerce")

valid_statuses = ["Present", "Absent", "Leave"]

valid_condition = (
    df["EmployeeID"].notna()
    & df["Department"].notna()
    & df["Department"].str.strip().ne("")
    & df["AttendanceDate"].notna()
    & df["Status"].isin(valid_statuses)
)

valid_df = df[valid_condition].copy()
invalid_df = df[~valid_condition].copy()

valid_df.to_csv(output_dir / "valid_attendance.csv", index=False)
invalid_df.to_csv(output_dir / "invalid_attendance.csv", index=False)

print("Total records:", len(df))
print("Valid records:", len(valid_df))
print("Invalid records:", len(invalid_df))
print("\nAttendance summary:")
print(valid_df["Status"].value_counts())


