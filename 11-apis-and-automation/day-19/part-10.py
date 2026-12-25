import pandas as pd
from pathlib import Path

input_folder = Path("datasets/daily_sales")
output_folder = Path("reports/validation")

output_folder.mkdir(parents=True, exist_ok=True)

files = list(input_folder.glob("*.csv"))

if not files:
    raise FileNotFoundError("No sales CSV files found.")

data = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

required_columns = ["Product", "Quantity", "UnitPrice"]

if not all(column in data.columns for column in required_columns):
    raise ValueError("Required columns are missing.")

data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")

data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="coerce")

data["validation_error"] = ""

data.loc[
    data["Product"].isna() | data["Product"].astype(str).str.strip().eq(""),
    "validation_error"
] += "Missing product; "

data.loc[
    data["Quantity"].isna(),
    "validation_error"
] += "Invalid or missing quantity; "

data.loc[
    data["UnitPrice"].isna(),
    "validation_error"
] += "Invalid or missing price; "

data.loc[
    data["Quantity"] <= 0,
    "validation_error"
] += "Quantity must be positive; "

data.loc[
    data["UnitPrice"] <= 0,
    "validation_error"
] += "Price must be positive; "

duplicate_mask = data.duplicated(subset=["Product", "Quantity", "UnitPrice"], keep="first")

data.loc[
    duplicate_mask,
    "validation_error"
] += "Duplicate record; "

valid_data = data[data["validation_error"] == ""].copy()

invalid_data = data[data["validation_error"] != ""].copy()

valid_data["Revenue"] = (valid_data["Quantity"] * valid_data["UnitPrice"])

valid_data.to_csv(output_folder / "valid_sales.csv", index=False)

invalid_data.to_csv(output_folder / "invalid_sales.csv", index=False)

report = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Valid Records",
        "Invalid Records",
        "Duplicate Records"
    ],
    "Count": [
        len(data),
        len(valid_data),
        len(invalid_data),
        duplicate_mask.sum()
    ]
})

report.to_csv(output_folder / "validation_report.csv", index=False)

print(report)
print("\nValidation completed.")

# independent challenge
# Task: Build an inventory data validation system using your two dummy files:
# - datasets/inventory/inventory_day_1.csv
# - datasets/inventory/inventory_day_2.csv
# Your script must:
# 1. Combine all inventory files.
# 2. Check required columns.
# 3. Detect missing product/category values.
# 4. Validate stock and price.
# 5. Detect duplicate records.
# 6. Separate valid and invalid records.
# 7. Calculate inventory value for valid records.
# 8. Export a validation report.

import pandas as pd
from pathlib import Path

input_folder = Path("datasets/inventory")
output_folder = Path("reports/inventory_validation")

output_folder.mkdir(parents=True, exist_ok=True)

files = list(input_folder.glob("*.csv"))

if not files:
    raise FileNotFoundError("No inventory CSV files found.")

data = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

required_columns = ["Product", "Category", "Stock", "Price"]

if not all(column in data.columns for column in required_columns):
    raise ValueError("Required columns are missing.")

data["Stock"] = pd.to_numeric(
    data["Stock"], errors="coerce"
)

data["Price"] = pd.to_numeric(
    data["Price"], errors="coerce"
)

data["validation_error"] = ""

for column in ["Product", "Category"]:

    missing = (
        data[column].isna()
        | data[column].astype(str).str.strip().eq("")
    )

    data.loc[
        missing, "validation_error"
    ] += f"Missing {column}; "

data.loc[
    data["Stock"].isna(),
    "validation_error"
] += "Invalid or missing stock; "

data.loc[
    data["Price"].isna(),
    "validation_error"
] += "Invalid or missing price; "

data.loc[
    data["Stock"] < 0,
    "validation_error"
] += "Negative stock; "

data.loc[
    data["Price"] < 0,
    "validation_error"
] += "Negative price; "

duplicate_mask = data.duplicated(subset=["Product", "Category", "Stock", "Price"], keep="first")

data.loc[
    duplicate_mask,
    "validation_error"
] += "Duplicate record; "

valid_data = data[data["validation_error"] == ""].copy()

invalid_data = data[data["validation_error"] != ""].copy()

valid_data["InventoryValue"] = (valid_data["Stock"] * valid_data["Price"])

valid_data.to_csv(output_folder / "valid_inventory.csv", index=False)

invalid_data.to_csv(output_folder / "invalid_inventory.csv", index=False)

report = pd.DataFrame({
    "Metric": [
        "Total Records",
        "Valid Records",
        "Invalid Records",
        "Duplicate Records"
    ],
    "Count": [
        len(data),
        len(valid_data),
        len(invalid_data),
        duplicate_mask.sum()
    ]
})

report.to_csv(output_folder / "inventory_validation_report.csv", index=False)

print(report)
print("\nInventory validation completed.")


