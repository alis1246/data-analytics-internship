import pandas as pd

df = pd.read_csv(r"datasets\raw\online_retail.csv", encoding="latin1")

# Q1. Display the number of rows and columns in the dataset.
print("\nDataset dimensions")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# Q2. Display the first 10 records.
print("\nFirst 10 records")
print(df.head(10))
# Q3. Display all column names.
print("\nColumn names")
print(df.columns.tolist())

# Q4. Display the data type of every column.
print("\nColumn data types")
print(df.dtypes)

# Q5. Separate numerical and categorical columns.
print("\nNumerical and categorical columns")

numerical_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(include="object").columns.tolist()

print("Numerical:", numerical_columns)
print("Categorical:", categorical_columns)

# Q6. Find the number of unique countries in the dataset.
print("\nUnique countries")
print(df["Country"].nunique())

# Q7. Display the 10 countries with the highest number of records.
print("\nTop 10 countries by transaction records")
print(df["Country"].value_counts().head(10))

# Q8. Find the number of missing values in every column.
print("\nMissing values")
print(df.isnull().sum())

# Q9. Generate descriptive statistics for numerical columns.
print("\nNumerical descriptive statistics")
print(df.describe())

# Q10. Identify the number of unique products and customers.
print("\nUnique products and customers")

print("Unique products:", df["StockCode"].nunique())
print("Unique customers:", df["CustomerID"].nunique())

# independent challenge
# Objective: Create a basic dataset profiling report using the Online Retail dataset.
# Your program should:
# 1. Display dataset dimensions.
# 2. Identify numerical and categorical columns.
# 3. Display missing-value counts.
# 4. Display unique-value counts.
# 5. Identify the five most frequent countries.
# 6. Generate numerical descriptive statistics.
# 7. Print five analytical questions that could be investigated using the dataset.

import pandas as pd

# Load dataset
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

# 1. Dataset dimensions
print("=" * 50)
print("DATASET PROFILE")
print("=" * 50)

print("\nDataset dimensions:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Identify numerical and categorical columns
numerical_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(include="object").columns.tolist()

print("\nNumerical columns:")
print(numerical_columns)

print("\nCategorical columns:")
print(categorical_columns)

# 3. Missing-value analysis
print("\nMissing values:")
print(df.isnull().sum())

# 4. Unique-value analysis
print("\nUnique values:")
print(df.nunique())

# 5. Five most frequent countries
print("\nTop five countries by record count:")
print(df["Country"].value_counts().head(5))


# 6. Numerical descriptive statistics
print("\nNumerical descriptive statistics:")
print(df.describe())


