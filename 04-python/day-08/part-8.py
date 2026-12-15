# Q1. Read a CSV file
# Read employees.csv using Pandas and display its first five rows.

import pandas as pd

df = pd.read_csv(r"datasets\raw\day-08\employees.csv")
print(df.head())

# Q2. Inspect a dataset
# Read sales.csv and display:
# 1. Dataset shape.
# 2. Column names.
# 3. Data types.
# 4. Statistical summary.

import pandas as pd

df = pd.read_csv(r"datasets\raw\day-08\employees.csv")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

# Q3. Read selected CSV columns
# Read only Product and Revenue columns from sales.csv.

import pandas as pd

df = pd.read_csv(
    r"datasets\raw\day-08\sales.csv",
    usecols=["Product", "Revenue"]
)
print(df)

# Q4. Export data to CSV
# Create a DataFrame containing three products and their prices. Save it as products.csv without the index.

import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Price": [50000, 500, 1200]
}

df = pd.DataFrame(data)
df.to_csv("products.csv", index=False)
print("CSV file created.")

# Q5. Read a specific Excel sheet
# Read the worksheet named "January" from monthly_sales.xlsx and display its contents.

import pandas as pd

df = pd.read_excel(
    r"datasets\raw\day-08\monthly_sales.xlsx",
    sheet_name="January"
)
print(df)

# Q6. Export multiple Excel sheets
# Create two DataFrames containing January and February sales data. 
# Export both into a single Excel workbook with separate sheets.

import pandas as pd

january = pd.DataFrame({
    "Product": ["Laptop", "Mouse"],
    "Sales": [100000, 5000]
})

february = pd.DataFrame({
    "Product": ["Keyboard", "Monitor"],
    "Sales": [12000, 45000]
})

with pd.ExcelWriter("sales_report.xlsx") as writer:

    january.to_excel(
        writer,
        sheet_name="January",
        index=False
    )

    february.to_excel(
        writer,
        sheet_name="February",
        index=False
    )

print("Excel report created.")

# Q7. Read JSON data
# Given the following JSON string, extract the company name and employee details.

json_string = '''
{
    "company": "ABC Technologies",
    "employees": [
        {"id": 101, "name": "Rahul"},
        {"id": 102, "name": "Priya"}
    ]
}
'''

import json

data = json.loads(json_string)
print("Company:", data["company"])
for employee in data["employees"]:
    print("ID:", employee["id"])
    print("Name:", employee["name"])
  
# Q8. Export data to JSON
# Create a dictionary containing product name, price and quantity. 
# Save it into product.json with proper indentation.  
import json

product = {
    "name": "Laptop",
    "price": 50000,
    "quantity": 5
}

with open("product.json", "w") as file:

    json.dump(product, file, indent=4)

print("JSON file created.")

# Q9. Analyse CSV data
# Read sales.csv containing the following columns:
# - Product
# - Quantity
# - Price
# Calculate the revenue for each product, total revenue and average revenue. 
# Export the resulting DataFrame to sales_analysis.xlsx.

import pandas as pd

df = pd.read_csv(r"datasets\raw\day-08\sales.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()

print(df)
print("Total Revenue:", total_revenue)
print("Average Revenue:", average_revenue)
df.to_excel("sales_analysis.xlsx", index=False)

# Q10. Independent challenge – Multi-format business report
# You receive the following sales records:
# sales_data = {    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Laptop"],    
#                   "Quantity": [2, 10, 5, 3, 1],    
#                   "Price": [50000, 500, 1200, 15000, 50000]}


# Build a program that:
# 1. Creates a DataFrame from the data.
# 2. Calculates revenue for each transaction.
# 3. Calculates total revenue and average revenue.
# 4. Identifies the highest-revenue transaction.
# 5. Saves detailed records into reports/sales_details.csv.
# 6. Saves detailed records into reports/sales_details.xlsx.
# 7. Saves summary statistics into reports/sales_summary.json.
# 8. Creates the reports directory automatically.

import pandas as pd
import json
from pathlib import Path

sales_data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Laptop"],
    "Quantity": [2, 10, 5, 3, 1],
    "Price": [50000, 500, 1200, 15000, 50000]
}

df = pd.DataFrame(sales_data)

df["Revenue"] = df["Quantity"] * df["Price"]
total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()
highest_revenue = df["Revenue"].max()
highest_product = df.loc[
    df["Revenue"].idxmax(),
    "Product"
]

reports_folder = Path("reports")
reports_folder.mkdir(exist_ok=True)

df.to_csv(
    reports_folder / "sales_details.csv",
    index=False
)

df.to_excel(
    reports_folder / "sales_details.xlsx",
    index=False
)

summary = {
    "total_revenue": int(total_revenue),
    "average_revenue": float(average_revenue),
    "highest_transaction_revenue": int(highest_revenue),
    "highest_revenue_product": highest_product,
    "total_transactions": int(len(df))
}

with open(
    reports_folder / "sales_summary.json",
    "w"
) as file:
    json.dump(summary, file, indent=4)

print("Business report generated successfully.")
print("\nSummary:")
print(summary)





























