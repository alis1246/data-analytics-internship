import pandas as pd
import json

# Create sample CSV file for practice.
sample_data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Monitor"],
    "Category": ["Electronics", "Electronics", "Electronics", "Electronics"],
    "Quantity": [5, 10, 8, 6],
    "Price": [50000, 20000, 15000, 12000]
}

sample_df = pd.DataFrame(sample_data)
sample_df.to_csv("practice_sales.csv", index=False)

# Q1. Import the sample CSV file and display its complete contents.
df = pd.read_csv("practice_sales.csv")

print(df)

# Q2. Import only the Product and Price columns from the CSV file.
df = pd.read_csv(
    "practice_sales.csv",
    usecols=["Product", "Price"]
)

print(df)

# Q3. Import only the first two rows from the CSV file.
df = pd.read_csv(
    "practice_sales.csv",
    nrows=2
)

print(df)

# Q4. Import the CSV file and assign custom column names when the file has no header.
df = pd.read_csv(
    "practice_sales.csv",
    header=None,
    names=["Product", "Category", "Quantity", "Price"]
)

print(df)

# Q5. Import an Excel file containing sales information.
sample_df.to_excel("practice_sales.xlsx", index=False)

df = pd.read_excel("practice_sales.xlsx")
print(df)

# Q6. Import only the Product and Quantity columns from the Excel file.
df = pd.read_excel(
    "practice_sales.xlsx",
    usecols=["Product", "Quantity"]
)

print(df)

# Q7. Create a JSON file from a dictionary and import it into a DataFrame.
employee_data = {
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["Sales", "IT", "HR"],
    "Salary": [30000, 45000, 35000]
}

with open("practice_employees.json", "w") as file:
    json.dump(employee_data, file)

df = pd.read_json("practice_employees.json")

print(df)

# Q8. Import the existing Online Retail dataset using only three selected columns.
df = pd.read_csv(
    r"datasets/raw/online_retail.csv",
    usecols=["Description", "Quantity", "UnitPrice"],
    encoding="latin1"
)

print(df.head())

# Q9. Import only the first 500 rows of the Online Retail dataset.
df = pd.read_csv(
    "datasets/raw/online_retail.csv",
    nrows=500,
    encoding="latin1"
)

print("Shape:", df.shape)
print(df.head())

# Q10. Import the Online Retail dataset, select three columns and export the result to a new CSV file.
df = pd.read_csv(
    "datasets/raw/online_retail.csv",
    usecols=["InvoiceNo", "Description", "Quantity"],
    encoding="latin1"
)

df.to_csv(
    "online_retail_selected.csv",
    index=False
)

print("Selected dataset exported successfully.")

# independent challenge
# Use datasets/raw/online_retail.csv.
# Complete these tasks:
# 1. Import the complete CSV dataset.
# 2. Import only InvoiceNo, Description, Quantity, UnitPrice, and Country.
# 3. Import the first 5,000 rows and store them in a separate DataFrame.
# 4. Import only Description, Quantity, and UnitPrice for the first 2,000 rows.
# 5. Export the selected 2,000-row dataset to online_retail_sample.csv.
# 6. Export the same dataset to an Excel file named online_retail_sample.xlsx.
# 7. Export the same dataset to JSON using the records orientation.
# 8. Import the exported Excel file again and verify its shape.
# 9. Import the exported JSON file again and verify its shape.
# 10. Explain why importing selected columns and limited rows can be useful when working with large datasets.

import os
import pandas as pd

# Define file paths (keeping generated files separate from the raw dataset)
raw_file_path = "datasets/raw/online_retail.csv"
output_dir = "datasets/processed"
os.makedirs(output_dir, exist_ok=True)

# 1. Import the complete CSV dataset
full_retail_df = pd.read_csv(raw_file_path, encoding="latin1")

# 2. Import only InvoiceNo, Description, Quantity, UnitPrice, and Country
selected_cols_df = pd.read_csv(
    raw_file_path,
    usecols=["InvoiceNo", "Description", "Quantity", "UnitPrice", "Country"],
    encoding="latin1"
)

# 3. Import the first 5,000 rows and store them in a separate DataFrame
first_5000_rows_df = pd.read_csv(raw_file_path, nrows=5000)

# 4. Import only Description, Quantity, and UnitPrice for the first 2,000 rows
retail_sample_df = pd.read_csv(
    raw_file_path,
    usecols=["Description", "Quantity", "UnitPrice"],
    nrows=2000,
)

# 5. Export the selected 2,000-row dataset to online_retail_sample.csv
csv_output_path = os.path.join(output_dir, "online_retail_sample.csv")
retail_sample_df.to_csv(csv_output_path, index=False)

# 6. Export the same dataset to an Excel file named online_retail_sample.xlsx
excel_output_path = os.path.join(output_dir, "online_retail_sample.xlsx")
retail_sample_df.to_excel(excel_output_path, index=False)

# 7. Export the same dataset to JSON using the records orientation
json_output_path = os.path.join(output_dir, "online_retail_sample.json")
retail_sample_df.to_json(json_output_path, orient="records", indent=4)

# 8. Import the exported Excel file again and verify its shape
imported_excel_df = pd.read_excel(excel_output_path)
print("Imported Excel shape:", imported_excel_df.shape)  # Expected: (2000, 3)

# 9. Import the exported JSON file again and verify its shape
imported_json_df = pd.read_json(json_output_path)
print("Imported JSON shape:", imported_json_df.shape)  # Expected: (2000, 3)

