import pandas as pd
import numpy as np

data = {
    "Employee": ["Amit", "Rahul", "Priya", "Neha", "Karan", "Sneha", "Arjun"],
    "Department": ["Sales", "IT", "HR", "Sales", "IT", "HR", "Sales"],
    "Salary": [30000, 50000, 35000, 45000, 60000, 38000, 55000],
    "Experience": [2, 5, 3, 4, 7, 2, 6],
    "Performance": [78, 92, 85, 88, 95, 80, 90]
}

df = pd.DataFrame(data)

# Q1. Select only the Employee column.
result = df["Employee"]

print(result)

# Q2. Select Employee, Department and Salary columns.
result = df[["Employee", "Department", "Salary"]]

print(result)


# Q3. Find employees earning more than 40000.
result = df[df["Salary"] > 40000]

print(result)


# Q4. Find employees belonging to the IT department.
result = df[df["Department"] == "IT"]

print(result)


# Q5. Find employees with salary greater than 40000 AND experience greater than 4 years.
result = df[(df["Salary"] > 40000) & (df["Experience"] > 4)]

print(result)


# Q6. Find employees belonging to either Sales or HR.
result = df[df["Department"].isin(["Sales", "HR"])]

print(result)


# Q7. Find employees whose salaries are between 35000 and 50000.
result = df[df["Salary"].between(35000, 50000)]

print(result)


# Q8. Find employees whose names contain the letter 'a', ignoring case.
result = df[
    df["Employee"].str.contains("a", case=False, na=False)
]

print(result)


# Q9. Find employees with performance scores greater than 85 OR experience less than 3 years.
result = df[ (df["Performance"] > 85) | (df["Experience"] < 3)]

print(result)


# Q10. Use query() to find employees earning at least 45000 and belonging to IT.
result = df.query("Salary >= 45000 and Department == 'IT'")

print(result)

# independent challenge
# Use datasets/raw/online_retail.csv.
# Complete these tasks:
# 1. Import the complete dataset.
# 2. Select only InvoiceNo, Description, Quantity, UnitPrice, and Country.
# 3. Find all transactions from the United Kingdom.
# 4. Find transactions where quantity is greater than 20.
# 5. Find transactions where unit price is greater than 100.
# 6. Find transactions from France, Germany, or Spain.
# 7. Find transactions where quantity is positive AND unit price is greater than 10.
# 8. Find product descriptions containing the word "POST", ignoring case.
# 9. Find records where CustomerID is missing.
# 10. Find transactions where quantity is between 5 and 20 and country is either France or Germany.

import pandas as pd

# 1. Import the complete dataset
df = pd.read_csv('datasets/raw/online_retail.csv', encoding='latin1')
print(f"1. Total dataset rows: {len(df)}")

# 2. Select only InvoiceNo, Description, Quantity, UnitPrice, and Country
task_2 = df[['InvoiceNo', 'Description', 'Quantity', 'UnitPrice', 'Country']]
print(f"2. Selected columns rows: {len(task_2)}")

# 3. Find all transactions from the United Kingdom
task_3 = df[df['Country'] == 'United Kingdom']
print(f"3. United Kingdom transactions: {len(task_3)}")

# 4. Find transactions where quantity is greater than 20
task_4 = df[df['Quantity'] > 20]
print(f"4. Quantity > 20: {len(task_4)}")

# 5. Find transactions where unit price is greater than 100
task_5 = df[df['UnitPrice'] > 100]
print(f"5. UnitPrice > 100: {len(task_5)}")

# 6. Find transactions from France, Germany, or Spain
task_6 = df[df['Country'].isin(['France', 'Germany', 'Spain'])]
print(f"6. France, Germany, or Spain: {len(task_6)}")

# 7. Find transactions where quantity is positive AND unit price is greater than 10
task_7 = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 10)]
print(f"7. Positive quantity AND UnitPrice > 10: {len(task_7)}")

# 8. Find product descriptions containing the word "POST", ignoring case
task_8 = df[df['Description'].str.contains('POST', case=False, na=False)]
print(f"8. Description contains 'POST': {len(task_8)}")

# 9. Find records where CustomerID is missing
task_9 = df[df['CustomerID'].isna()]
print(f"9. Missing CustomerID: {len(task_9)}")

# 10. Find transactions where quantity is between 5 and 20 and country is either France or Germany
task_10 = df[df['Quantity'].between(5, 20) & df['Country'].isin(['France', 'Germany'])]
print(f"10. Quantity 5-20 in France/Germany: {len(task_10)}")


