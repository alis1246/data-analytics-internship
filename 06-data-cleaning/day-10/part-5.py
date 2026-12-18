import pandas as pd

df = pd.read_csv(r"datasets\raw\type_conversion_sales.csv", encoding="latin-1")

# Q1. Display the data types of all columns.
print("\nDisplay column data types")
print(df.dtypes)

# Q2. Display complete DataFrame information.
print("\nDisplay DataFrame information")
df.info()

# Q3. Convert Quantity into a numeric column. Invalid values should become NaN.
print("\nConvert Quantity to numeric")
df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)
print(df["Quantity"])

# Q4. Convert Quantity into Pandas nullable integer type.
print("\nConvert Quantity to nullable integer")
df["Quantity"] = df["Quantity"].astype("Int64")
print(df["Quantity"])
print("Data type:", df["Quantity"].dtype)

# Q5. Remove the currency symbol and comma from UnitPrice, then convert UnitPrice into a numeric column.
print("\nClean and convert UnitPrice")

df["UnitPrice"] = (
    df["UnitPrice"]
    .astype("string")
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)

print(df["UnitPrice"])

# Q6. Convert OrderDate into datetime format.
# Invalid dates should become NaT.
print("\nConvert OrderDate to datetime")
df["OrderDate"] = pd.to_datetime(
    df["OrderDate"],
    format="%d-%m-%Y",
    errors="coerce"
)
print(df["OrderDate"])

# Q7. Extract year, month and day from OrderDate.
print("\nExtract date components")
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month
df["Day"] = df["OrderDate"].dt.day

print(df[["OrderDate", "Year", "Month", "Day"]])

# Q8. Extract month names and weekday names from OrderDate.
print("\nExtract month and weekday names")
df["MonthName"] = df["OrderDate"].dt.month_name()
df["DayName"] = df["OrderDate"].dt.day_name()

print(df[["OrderDate", "MonthName", "DayName"]])

# Q9. Convert Customer to string and PaymentMethod to category.
print("\nConvert text and categorical columns")
df["Customer"] = df["Customer"].astype("string")
df["PaymentMethod"] = df["PaymentMethod"].astype("category")

print(df[["Customer", "PaymentMethod"]].dtypes)

# Q10. Perform all required conversions, calculate Revenue,
# inspect the final data types and count invalid/missing values.
print("\nComplete data type conversion")

cleaned_df = pd.read_csv(
    r"datasets\raw\type_conversion_sales.csv",
    encoding="latin-1"
)

cleaned_df["Quantity"] = pd.to_numeric(
    cleaned_df["Quantity"],
    errors="coerce"
).astype("Int64")

cleaned_df["UnitPrice"] = (
    cleaned_df["UnitPrice"]
    .astype("string")
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

cleaned_df["UnitPrice"] = pd.to_numeric(
    cleaned_df["UnitPrice"],
    errors="coerce"
)

# Convert dates
cleaned_df["OrderDate"] = pd.to_datetime(
    cleaned_df["OrderDate"],
    format="%d-%m-%Y",
    errors="coerce"
)

cleaned_df["Year"] = cleaned_df["OrderDate"].dt.year
cleaned_df["Month"] = cleaned_df["OrderDate"].dt.month
cleaned_df["MonthName"] = cleaned_df["OrderDate"].dt.month_name()

cleaned_df["Customer"] = cleaned_df["Customer"].astype("string")
cleaned_df["PaymentMethod"] = (cleaned_df["PaymentMethod"].astype("category"))

cleaned_df["Revenue"] = (cleaned_df["Quantity"] * cleaned_df["UnitPrice"])

print("\nFinal cleaned dataset:")
print(cleaned_df)

print("\nFinal data types:")
print(cleaned_df.dtypes)

print("\nMissing values:")
print(cleaned_df.isna().sum())

print("\nTotal missing values:")
print(cleaned_df.isna().sum().sum())

# independent challenge



import pandas as pd

df = pd.read_csv(r"datasets\raw\type_conversion_sales.csv", encoding="latin-1")

# 2. Inspect all column data types
print("Original Data Types:")
print(df.dtypes)

# 3. Convert Quantity to a numeric nullable integer ('Int64')
# errors='coerce' turns invalid strings into NaN/pd.NA instead of crashing
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").astype("Int64")

# 4. Clean UnitPrice (remove currency symbols/commas/spaces) and convert to numeric
df["UnitPrice"] = (
    df["UnitPrice"]
    .astype(str)
    .str.replace(r"[$,\s]", "", regex=True)
)
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

# 5. Convert OrderDate into datetime format
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")

# 6. Extract Year, Month, and DayName
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month
df["DayName"] = df["OrderDate"].dt.day_name()

# 7. Calculate Revenue = Quantity * UnitPrice
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 8. Identify rows where Quantity, UnitPrice, or OrderDate could not be converted
invalid_rows = df[
    df["Quantity"].isna() | df["UnitPrice"].isna() | df["OrderDate"].isna()
]
print(f"Found {len(invalid_rows)} rows with conversion issues:")
print(invalid_rows)

# 9. Export the transformed dataset
output_path = r"datasets\processed\type_conversion_sales_cleaned.csv"
df.to_csv(output_path, index=False)
print(f"Cleaned dataset successfully exported to {output_path}")


