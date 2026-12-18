import pandas as pd
import numpy as np

# Create a sample employee dataset for practice.
employee_data = {
    "Employee": ["Amit", "Rahul", "Priya", "Neha", "Karan", "Sneha"],
    "Department": ["Sales", "IT", "HR", "Sales", "IT", "HR"],
    "Salary": [30000, 45000, 35000, 40000, 60000, 38000],
    "Experience": [2, 5, 3, 4, 7, 2],
    "Performance": [78, 92, 85, 88, 95, 80]
}

df = pd.DataFrame(employee_data)

# Q1. Display the first three records of the employee dataset.
print(df.head(3))

# Q2. Display the last four records of the employee dataset.
print(df.tail(4))

# Q3. Display complete structural information about the DataFrame.
df.info()

# Q4. Generate descriptive statistics for all numerical columns.
print(df.describe())

# Q5. Generate descriptive statistics for categorical columns.
print(df.describe(include="object"))

# Q6. Display the number of rows, columns and total elements.
print("Shape:", df.shape)
print("Elements:", df.size)

# Q7. Identify the number of non-null values in every column.
print(df.count())

# Q8. Identify the number of unique values in every column.
print(df.nunique())

# Q9. Add missing values to a sample dataset and calculate missing-value counts.
missing_df = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Salary": [30000, 45000, np.nan, 40000],
    "Department": ["Sales", "IT", None, "HR"]
})

print(missing_df.isnull().sum())

# Q10. Generate a complete descriptive summary of numerical and categorical columns.
print(df.describe(include="all"))

# independent challenge
# Use datasets/raw/online_retail.csv.
# Complete the following tasks:
# 1. Import the complete dataset.
# 2. Display the first 10 records.
# 3. Display the last 10 records.
# 4. Display complete structural information using info().
# 5. Generate descriptive statistics for numerical columns.
# 6. Generate descriptive statistics for categorical columns.
# 7. Identify the number of rows, columns and total elements.
# 8. Calculate missing-value counts for every column.
# 9. Calculate the number of unique values in every column.
# 10. Identify:
# - Which numerical column has the highest average?
# - Which categorical column has the most unique values?
# - Which column has the most missing values?
# - What initial data-quality concerns can you identify?

import pandas as pd

# 1. Import the complete dataset
df = pd.read_csv('datasets/raw/online_retail.csv', encoding='latin1')

# 2. Display the first 10 records
print("First 10 Records")
print(df.head(10))

# 3. Display the last 10 records
print("\nLast 10 Records")
print(df.tail(10))

# 4. Display complete structural information using info()
print("\nDataset Info")
df.info()

# 5. Generate descriptive statistics for numerical columns
print("\nNumerical Descriptive Statistics")
print(df.describe())

# 6. Generate descriptive statistics for categorical columns
print("\nCategorical Descriptive Statistics")
print(df.describe(include=['object', 'category']))

# 7. Identify the number of rows, columns and total elements
print("\nDimensions")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print(f"Total Elements: {df.size}")

# 8. Calculate missing-value counts for every column
print("\nMissing Value Counts")
print(df.isnull().sum())

# 9. Calculate the number of unique values in every column
print("\nUnique Value Counts")
print(df.nunique())

