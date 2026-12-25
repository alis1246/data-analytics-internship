import pandas as pd

# Extract data from CSV
csv_data = pd.read_csv(r"datasets/raw/online_retail.csv",encoding="latin1")

print("CSV Data:")
print(csv_data.head())

# Extract data from Excel
excel_data = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Price": [50000, 500, 1000]
})

excel_data.to_excel("sample_products.xlsx", index=False)

extracted_excel = pd.read_excel("sample_products.xlsx")

print("\nExcel Data:")
print(extracted_excel)

# Extract data from an in-memory dictionary
api_like_data = [
    {"customer": "Rahul", "amount": 5000},
    {"customer": "Priya", "amount": 3000},
    {"customer": "Amit", "amount": 7000}
]

api_data = pd.DataFrame(api_like_data)

print("\nStructured JSON-like Data:")
print(api_data)

# Independent assignment
# Create a small ETL workflow using the simulated customer data from the practical:
# 1. Create a DataFrame containing at least five customer records.
# 2. Extract the records into a DataFrame.
# 3. Transform the data by removing duplicate customers and checking missing values.
# 4. Add a Customer_Category column based on purchase amount.
# 5. Load the cleaned result into cleaned_customers.csv.
# 6. Print the number of records before and after cleaning.

import pandas as pd

# 1. Create simulated customer data (at least 5 records, including a duplicate and missing value to test cleaning)
raw_customers = [
    {"customer_id": 101, "name": "Aarav Sharma", "purchase_amount": 450.00},
    {"customer_id": 102, "name": "Priya Patel", "purchase_amount": 120.50},
    {"customer_id": 103, "name": "Rohan Verma", "purchase_amount": 890.00},
    {"customer_id": 101, "name": "Aarav Sharma", "purchase_amount": 450.00},  # Duplicate record
    {"customer_id": 104, "name": "Sneha Gupta", "purchase_amount": None},    # Missing value
    {"customer_id": 105, "name": "Vikram Rao", "purchase_amount": 250.75},
    {"customer_id": 106, "name": "Ananya Iyer", "purchase_amount": 610.00},
]

# 2. Extract the records into a DataFrame
df = pd.DataFrame(raw_customers)
before_count = len(df)

# 3. Transform: Check for missing values, remove duplicates, and drop rows with missing data
print("Missing values per column:\n", df.isnull().sum(), "\n")

df_cleaned = df.drop_duplicates(subset=["customer_id"]).dropna(subset=["purchase_amount"]).copy()

# 4. Transform: Add a 'Customer_Category' column based on purchase amount
def categorize_customer(amount):
    if amount >= 500:
        return "VIP"
    elif amount >= 200:
        return "Regular"
    else:
        return "Standard"

df_cleaned["Customer_Category"] = df_cleaned["purchase_amount"].apply(categorize_customer)

# 5. Load: Save the cleaned result into cleaned_customers.csv
df_cleaned.to_csv("cleaned_customers.csv", index=False)

# 6. Print the number of records before and after cleaning
after_count = len(df_cleaned)
print(f"Number of records before cleaning: {before_count}")
print(f"Number of records after cleaning: {after_count}")


