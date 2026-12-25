
import pandas as pd
from pathlib import Path
import logging

input_folder = Path("datasets/daily_sales")
output_folder = Path("reports/automated")

output_folder.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=output_folder / "automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

all_data = []

for file_path in input_folder.glob("*.csv"):

    try:
        df = pd.read_csv(file_path)

        df = df.drop_duplicates()

        df["Quantity"] = df["Quantity"].fillna(0)
        df["UnitPrice"] = df["UnitPrice"].fillna(0)

        df["Revenue"] = df["Quantity"] * df["UnitPrice"]

        all_data.append(df)

        logging.info(f"Processed {file_path.name}")

    except Exception as error:
        logging.error(f"{file_path.name}: {error}")

if all_data:

    combined_df = pd.concat(all_data, ignore_index=True)

    combined_df.to_csv(output_folder / "cleaned_sales.csv", index=False)

    summary = combined_df.groupby("Product").agg(
        total_quantity=("Quantity", "sum"),
        total_revenue=("Revenue", "sum")
    ).reset_index()

    summary.to_csv(output_folder / "sales_summary.csv", index=False)

    print("Automation completed.")
    print("Total records:", len(combined_df))
    print(summary)

else:
    print("No valid CSV data found.")

# independent challenge
# Task: Build an automated inventory-processing workflow.

# Your script should:
# 1. Read all CSV files from datasets/inventory/.
# 2. Remove duplicate records.
# 3. Fill missing stock quantities with zero.
# 4. Calculate inventory value using Stock * Price.
# 5. Combine all files.
# 6. Generate a category-wise inventory summary.
# 7. Export both cleaned data and summary.
# 8. Record processing activity in a log file.

import pandas as pd
from pathlib import Path
import logging

input_folder = Path("datasets/inventory")
output_folder = Path("reports/inventory")

output_folder.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=output_folder / "inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

inventory_data = []

for file_path in input_folder.glob("*.csv"):

    try:
        df = pd.read_csv(file_path)

        df = df.drop_duplicates()

        df["Stock"] = df["Stock"].fillna(0)
        df["Price"] = df["Price"].fillna(0)

        df["InventoryValue"] = df["Stock"] * df["Price"]

        inventory_data.append(df)

        logging.info(f"Processed {file_path.name}")

    except Exception as error:
        logging.error(f"{file_path.name}: {error}")

if inventory_data:

    inventory_df = pd.concat(inventory_data, ignore_index=True)

    inventory_df.to_csv(output_folder / "cleaned_inventory.csv", index=False)

    summary = inventory_df.groupby("Category").agg(
        total_stock=("Stock", "sum"),
        total_value=("InventoryValue", "sum")
    ).reset_index()

    summary.to_csv(output_folder / "inventory_summary.csv", index=False)

    print("Inventory automation completed.")
    print(summary)

else:
    print("No inventory files found.")


