import pandas as pd

df = pd.read_csv("datasets/raw/messy_sales.csv")

# Q1. Display the total number of missing values in the dataset.
print("\nTotal missing values")
print(df.isna().sum().sum())

# Q2. Remove all rows containing at least one missing value.
print("\nRemove rows with any missing values")
df_no_missing_rows = df.dropna()
print(df_no_missing_rows)

# Q3. Remove rows only when the Customer column is missing.
print("\nRemove rows with missing Customer")
df_customer_cleaned = df.dropna(subset=["Customer"])
print(df_customer_cleaned)

# Q4. Remove columns containing at least one missing value.
print("\nRemove columns with missing values")
df_no_missing_columns = df.dropna(axis=1)
print(df_no_missing_columns.columns.tolist())

# Q5. Remove rows only when all their values are missing.
print("\nRemove completely empty rows")
df_no_empty_rows = df.dropna(how="all")
print(df_no_empty_rows)

# Q6. Replace missing Customer values with "Unknown".
print("\nFill missing Customer values")
df_customer_filled = df.copy()
df_customer_filled["Customer"] = (
    df_customer_filled["Customer"].fillna("Unknown")
)
print(df_customer_filled[["OrderID", "Customer"]])

# Q7. Replace missing Quantity values with the column median.
print("\nFill missing Quantity with median")
df_quantity_filled = df.copy()
median_quantity = df_quantity_filled["Quantity"].median()

df_quantity_filled["Quantity"] = (
    df_quantity_filled["Quantity"].fillna(median_quantity)
)
print(df_quantity_filled[["OrderID", "Quantity"]])

# Q8. Replace missing UnitPrice values with the column mean.
print("\nFill missing UnitPrice with mean")
df_price_filled = df.copy()
mean_price = df_price_filled["UnitPrice"].mean()

df_price_filled["UnitPrice"] = (
    df_price_filled["UnitPrice"].fillna(mean_price)
)
print(df_price_filled[["OrderID", "UnitPrice"]])

# Q9. Replace missing City values with the most frequent city (mode).
print("\nFill missing City with mode")
df_city_filled = df.copy()
most_frequent_city = df_city_filled["City"].mode()[0]

df_city_filled["City"] = (
    df_city_filled["City"].fillna(most_frequent_city)
)
print(df_city_filled[["OrderID", "City"]])

# Q10. Fill missing values in Customer, Quantity, UnitPrice,
# City and PaymentMethod using appropriate replacement values.
print("\nApply multiple missing-value treatments")

df_cleaned = df.copy()

df_cleaned["Customer"] = df_cleaned["Customer"].fillna("Unknown")
df_cleaned["Quantity"] = df_cleaned["Quantity"].fillna(
    df_cleaned["Quantity"].median()
)
df_cleaned["UnitPrice"] = df_cleaned["UnitPrice"].fillna(
    df_cleaned["UnitPrice"].median()
)
df_cleaned["City"] = df_cleaned["City"].fillna(
    df_cleaned["City"].mode()[0]
)
df_cleaned["PaymentMethod"] = (
    df_cleaned["PaymentMethod"].fillna("Not Specified")
)

print(df_cleaned)

print("\nRemaining missing values:")
print(df_cleaned.isna().sum())

print("\nOriginal missing-value count:", df.isna().sum().sum())
print("Cleaned missing-value count:", df_cleaned.isna().sum().sum())

# independent challenge
# Your task:
# 1. Load the original dataset.
# 2. Create a copy of the DataFrame.
# 3. Fill missing Customer values with "Unknown".
# 4. Fill missing Quantity using its median.
# 5. Fill missing UnitPrice using its median.
# 6. Remove rows where OrderDate is missing.
# 7. Display the missing-value count before and after cleaning.
# 8. Display the final cleaned dataset.
# Additional requirement: Explain why you chose fillna() for some columns and dropna() for OrderDate.

# Do not modify the original CSV.

import pandas as pd

df = pd.read_csv(r"datasets\\raw\\messy_sales.csv")

# 7i. Display the missing-value count BEFORE cleaning
print("Missing values BEFORE cleaning:")
print(df.isnull().sum())

# 2. Create a copy of the DataFrame so the original remains unmodified
df_cleaned = df.copy()

# 3. Fill missing Customer values with "Unknown"
df_cleaned['Customer'] = df_cleaned['Customer'].fillna("Unknown")

# 4. Fill missing Quantity using its median
df_cleaned['Quantity'] = df_cleaned['Quantity'].fillna(df_cleaned['Quantity'].median())

# 5. Fill missing UnitPrice using its median
df_cleaned['UnitPrice'] = df_cleaned['UnitPrice'].fillna(df_cleaned['UnitPrice'].median())

# 6. Remove rows where OrderDate is missing
df_cleaned = df_cleaned.dropna(subset=['OrderDate'])

# 7ii. Display the missing-value count AFTER cleaning
print("\nMissing values AFTER cleaning:")
print(df_cleaned.isnull().sum())

# 8. Display the final cleaned dataset
print("\nFinal Cleaned Dataset:")
print(df_cleaned)
