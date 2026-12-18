import pandas as pd

df = pd.read_csv("datasets/raw/messy_sales.csv")

# 1. Display the dataset's first five rows.
print("1. First 5 rows:")
print(df.head())

# 2. Display the number of rows and columns.
print("\n2. Shape (rows, columns):")
print(df.shape)

# 3. Display the data types of all columns.
print("\n3. Data types:")
print(df.dtypes)

# 4. Count missing values in every column.
missing_counts = df.isnull().sum()
print("\n4. Missing values per column:")
print(missing_counts)

# 5. Calculate the percentage of missing values in every column.
missing_pct = (df.isnull().mean() * 100).round(2)
print("\n5. Percentage of missing values per column (%):")
print(missing_pct)

# 6. Calculate the total number of missing cells.
total_missing = df.isnull().sum().sum()
print("\n6. Total missing cells:")
print(total_missing)

# 7. Display only rows containing at least one missing value.
rows_with_missing = df[df.isnull().any(axis=1)]
print("\n7. Rows with at least one missing value:")
print(rows_with_missing)

# 8. Display rows where Quantity is missing.
missing_quantity = df[df["Quantity"].isnull()]
print("\n8. Rows where Quantity is missing:")
print(missing_quantity)

# 9. Identify columns having more than one missing value.
cols_more_than_one = missing_counts[missing_counts > 1]
print("\n9. Columns with more than one missing value:")
print(cols_more_than_one)

# 10. Write a short conclusion about the dataset's missing-value condition.
print("\n10. Conclusion:")
print(
    f"The dataset has {df.shape[0]} rows and {df.shape[1]} columns, with a total of "
    f"{total_missing} missing cells spread across {len(rows_with_missing)} rows. "
    f"Columns with more than one missing value ({list(cols_more_than_one.index)}) "
    f"will need cleaning—such as imputation or row removal—before running further analysis."
)
