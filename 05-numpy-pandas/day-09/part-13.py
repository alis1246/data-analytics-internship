import pandas as pd
import numpy as np

data = {
    "Employee": ["Amit", "Riya", "Karan", "Neha", "Jay",
                 "Priya", "Rahul", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR",
                   "Finance", "IT", "HR"],
    "Salary": [45000, 60000, 55000, 75000, 40000,
               70000, 50000, 65000],
    "Experience": [2, 5, 4, 8, 1, 7, 3, 6],
    "Performance": [85, 95, 80, 90, 75, 90, 88, 95]
}

df = pd.DataFrame(data)

# Q1. Add a new column named AnnualBonus containing 10% of Salary.
df["AnnualBonus"] = df["Salary"] * 0.10
print(df)

# Q2. Add a TotalCompensation column containing Salary + AnnualBonus.
df["TotalCompensation"] = df["Salary"] + df["AnnualBonus"]
print(df)

# Q3. Create a PerformanceCategory column:
# Excellent if Performance >= 90, Good if >= 80, otherwise Average.
conditions = [
    df["Performance"] >= 90,
    df["Performance"] >= 80
]
choices = ["Excellent", "Good"]

df["PerformanceCategory"] = np.select(
    conditions,
    choices,
    default="Average"
)
print(df)

# Q4. Rename the Salary column to MonthlySalary.
df = df.rename(columns={"Salary": "MonthlySalary"})
print(df.columns)

# Q5. Remove the Experience column from a new DataFrame.
df_without_experience = df.drop(columns=["Experience"])
print(df_without_experience)

# Q6. Calculate the average monthly salary for each department.
print(df.groupby("Department")["MonthlySalary"].mean())

# Q7. Calculate total monthly salary and average performance by department.
department_summary = df.groupby("Department").agg(
    TotalSalary=("MonthlySalary", "sum"),
    AveragePerformance=("Performance", "mean")
)
print(department_summary)

# Q8. Increase the monthly salary of all IT employees by 5000.
df.loc[df["Department"] == "IT", "MonthlySalary"] += 5000
print(df)

# Q9. Create a new DataFrame containing only employees
# whose Performance is at least 85 and Experience is at least 4.
high_performers = df[
    (df["Performance"] >= 85) &
    (df["Experience"] >= 4)
].copy()
print(high_performers)

# Q10. Create a department-wise summary showing:
# employee count, highest salary, lowest salary and average salary.
summary = df.groupby("Department").agg(
    EmployeeCount=("Employee", "count"),
    HighestSalary=("MonthlySalary", "max"),
    LowestSalary=("MonthlySalary", "min"),
    AverageSalary=("MonthlySalary", "mean")
)
print(summary)

# independent challenge
# Use datasets/raw/online_retail.csv.

# Create a cleaned working copy and complete the following tasks.
# A. Data preparation
# 1. Load the dataset.
# 2. Create a LineValue column using Quantity × UnitPrice.
# 3. Create a TransactionType column identifying Sale, Return, and zero-quantity records.
# 4. Rename InvoiceNo to InvoiceNumber in your working DataFrame.
# 5. Remove rows with missing Description or CustomerID.
# 6. Retain positive quantities and positive unit prices in a separate sales DataFrame.
# B. DataFrame operations
# 7. Create a HighValueLine column. Classify a line as High Value if LineValue is at least 500; otherwise classify it as Regular.
# 8. Create a separate DataFrame containing only InvoiceNumber, Description, Quantity, UnitPrice, Country, and LineValue.
# 9. Sort the cleaned sales DataFrame by LineValue descending.
# 10. Export the cleaned sales data to datasets/processed/online_retail_cleaned.csv.
# C. Business analysis
# 11. Calculate total revenue by country.
# 12. Calculate total quantity sold by country.
# 13. Calculate average line value by country.
# 14. Find the top 10 product descriptions by total revenue.
# 15. Calculate transaction-line counts by country.
# 16. Identify the country with the highest total revenue, excluding the United Kingdom.
# D. Additional questions
# - How many rows were removed due to missing Description or CustomerID?
# - How many rows remain after your positive quantity and price filters?
# - What is the total revenue in the cleaned sales DataFrame?
# - Which product has the highest total revenue?
# - What percentage of cleaned sales revenue comes from the United Kingdom?

import pandas as pd
import numpy as np
import os

# 1. LOAD THE DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

print("\nORIGINAL DATASET")
print("Original shape:", df.shape)

# 2. CREATE LINE VALUE COLUMN
df["LineValue"] = df["Quantity"] * df["UnitPrice"]

# 3. CREATE TRANSACTION TYPE COLUMN
conditions = [
    df["Quantity"] < 0,
    df["Quantity"] > 0,
    df["Quantity"] == 0
]

choices = ["Return", "Sale", "Zero Quantity"]

df["TransactionType"] = np.select(
    conditions,
    choices,
    default="Unknown"
)

print("\nTRANSACTION TYPES")
print(df["TransactionType"].value_counts())

# 4. RENAME INVOICENO TO INVOICENUMBER
df = df.rename(
    columns={"InvoiceNo": "InvoiceNumber"}
)

# 5. REMOVE ROWS WITH MISSING DESCRIPTION OR CUSTOMERID
rows_before_cleaning = len(df)

cleaned_df = df.dropna(
    subset=["Description", "CustomerID"]
).copy()

rows_after_cleaning = len(cleaned_df)
rows_removed = rows_before_cleaning - rows_after_cleaning

print("\nMISSING VALUE CLEANING")
print("Rows before cleaning:", rows_before_cleaning)
print("Rows after cleaning:", rows_after_cleaning)
print("Rows removed:", rows_removed)

# 6. RETAIN POSITIVE QUANTITIES AND POSITIVE UNIT PRICES
sales_df = cleaned_df[
    (cleaned_df["Quantity"] > 0) &
    (cleaned_df["UnitPrice"] > 0)
].copy()

print("\nSALES DATA")
print("Rows after positive quantity and price filters:", len(sales_df))

# 7. CREATE HIGH VALUE LINE COLUMN
sales_df["HighValueLine"] = np.where(
    sales_df["LineValue"] >= 500,
    "High Value",
    "Regular"
)

print("\nLINE VALUE CLASSIFICATION")
print(sales_df["HighValueLine"].value_counts())

# 8. CREATE A DATAFRAME WITH REQUIRED COLUMNS
selected_columns = [
    "InvoiceNumber",
    "Description",
    "Quantity",
    "UnitPrice",
    "Country",
    "LineValue"
]

selected_sales_df = sales_df[selected_columns].copy()

print("\nSELECTED SALES COLUMNS")
print(selected_sales_df.head())

# 9. SORT CLEANED SALES BY LINE VALUE DESCENDING
sales_df = sales_df.sort_values(
    by="LineValue",
    ascending=False
)

print("\nTOP 10 SALES LINES")
print(
    sales_df[
        ["InvoiceNumber", "Description", "Quantity",
         "UnitPrice", "LineValue"]
    ].head(10)
)

# 10. EXPORT CLEANED SALES DATA
os.makedirs("datasets/processed", exist_ok=True)
output_path = "datasets/processed/online_retail_cleaned.csv"

sales_df.to_csv(
    output_path,
    index=False
)

print("\nEXPORT COMPLETED")
print("File saved at:", output_path)

# 11. CALCULATE TOTAL REVENUE BY COUNTRY
country_revenue = sales_df.groupby("Country").agg(
    TotalRevenue=("LineValue", "sum")
).sort_values(
    by="TotalRevenue",
    ascending=False
)

print("\nTOTAL REVENUE BY COUNTRY")
print(country_revenue)

# 12. CALCULATE TOTAL QUANTITY SOLD BY COUNTRY
country_quantity = sales_df.groupby("Country").agg(
    TotalQuantity=("Quantity", "sum")
).sort_values(
    by="TotalQuantity",
    ascending=False
)

print("\nTOTAL QUANTITY BY COUNTRY")
print(country_quantity)

# 13. CALCULATE AVERAGE LINE VALUE BY COUNTRY
country_average = sales_df.groupby("Country").agg(
    AverageLineValue=("LineValue", "mean")
).sort_values(
    by="AverageLineValue",
    ascending=False
)

print("\nAVERAGE LINE VALUE BY COUNTRY")
print(country_average)

# 14. TOP 10 PRODUCT DESCRIPTIONS BY TOTAL REVENUE
product_revenue = sales_df.groupby("Description").agg(
    TotalRevenue=("LineValue", "sum"),
    TotalQuantity=("Quantity", "sum")
).sort_values(
    by="TotalRevenue",
    ascending=False
)

top_10_products = product_revenue.head(10)

print("\nTOP 10 PRODUCTS BY REVENUE")
print(top_10_products)

# 15. TRANSACTION-LINE COUNTS BY COUNTRY
country_transactions = sales_df.groupby("Country").agg(
    TransactionLines=("InvoiceNumber", "count"),
    UniqueInvoices=("InvoiceNumber", "nunique")
).sort_values(
    by="TransactionLines",
    ascending=False
)

print("\nTRANSACTION COUNTS BY COUNTRY")
print(country_transactions)

# 16. HIGHEST REVENUE COUNTRY EXCLUDING UNITED KINGDOM
revenue_excluding_uk = country_revenue.drop(
    index="United Kingdom",
    errors="ignore"
)

top_country = revenue_excluding_uk.index[0]
top_country_revenue = revenue_excluding_uk.iloc[0]["TotalRevenue"]

print("\nTOP COUNTRY EXCLUDING UK")
print("Country:", top_country)
print("Total Revenue:", round(top_country_revenue, 2))

# ADDITIONAL ANALYTICAL QUESTIONS

# Q1. How many rows were removed due to missing Description or CustomerID?
print("\nRows removed due to missing Description or CustomerID:")
print(rows_removed)

# Q2. How many rows remain after positive quantity and price filters?
print("\nRows remaining after positive filters:")
print(len(sales_df))

# Q3. What is the total revenue in the cleaned sales DataFrame?
total_revenue = sales_df["LineValue"].sum()

print("\nTotal cleaned sales revenue:")
print(round(total_revenue, 2))

# Q4. Which product has the highest total revenue?
highest_revenue_product = product_revenue.iloc[0]

print("\nProduct with highest total revenue:")
print("Product:", product_revenue.index[0])
print("Revenue:", round(highest_revenue_product["TotalRevenue"], 2))

# Q5. What percentage of cleaned sales revenue comes from the United Kingdom?
uk_revenue = sales_df.loc[
    sales_df["Country"] == "United Kingdom",
    "LineValue"
].sum()

uk_revenue_percentage = (
    uk_revenue / total_revenue
) * 100

print("\nPercentage of revenue from United Kingdom:")
print(round(uk_revenue_percentage, 2), "%")

print("\nFINAL ANALYTICAL SUMMARY")

print("Original rows:", len(df))
print("Rows after missing-value cleaning:", len(cleaned_df))
print("Rows in final sales dataset:", len(sales_df))

print("Total cleaned revenue:", round(total_revenue, 2))
print("Top revenue country excluding UK:", top_country)
print("Top revenue product:", product_revenue.index[0])

print("\nAnalysis completed successfully.")

