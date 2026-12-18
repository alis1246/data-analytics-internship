import pandas as pd

df = pd.read_csv("datasets/raw/inconsistent_sales.csv")

# Q1. Display all unique values in the City column.
print("\nUnique city values")
print(df["City"].unique())

# Q2. Count the number of unique values in the City column.
print("\nNumber of unique cities")
print(df["City"].nunique())

# Q3. Display the frequency of every value in PaymentMethod.
print("\nPayment method frequencies")
print(df["PaymentMethod"].value_counts(dropna=False))

# Q4. Remove leading and trailing spaces from Customer and City.
print("\nRemove extra spaces")
df["Customer"] = df["Customer"].str.strip()
df["City"] = df["City"].str.strip()

print(df[["Customer", "City"]])

# Q5. Convert Customer names to title case.
print("\nStandardize customer capitalization")
df["Customer"] = df["Customer"].str.title()
print(df["Customer"])

# Q6. Standardize all City names using title case.
print("\nStandardize city capitalization")
df["City"] = df["City"].str.title()
print(df["City"].unique())

# Q7. Correct spelling variations in the City column:
# Baroda -> Vadodara and Ahemdabad -> Ahmedabad.
print("\nCorrect city spelling variations")
df["City"] = df["City"].replace({
    "Baroda": "Vadodara",
    "Ahemdabad": "Ahmedabad"
})
print(df["City"].unique())

# Q8. Standardize PaymentMethod by removing spaces and
# converting values to uppercase.
print("\nStandardize payment method formatting")
df["PaymentMethod"] = (
    df["PaymentMethod"]
    .str.strip()
    .str.upper()
)
print(df["PaymentMethod"].unique())

# Q9. Replace inconsistent payment labels with standard values.
print("\nCorrect payment method variations")
df["PaymentMethod"] = df["PaymentMethod"].replace({
    "UPI PAYMENT": "UPI",
    "CREDIT CARD": "CARD",
    "CARD PAYMENT": "CARD",
    "CASH PAYMENT": "CASH"
})
print(df["PaymentMethod"].value_counts())

# Q10. Apply all cleaning operations and display the final standardized dataset and its unique categorical values.
print("\nComplete standardization")

cleaned_df = pd.read_csv("datasets/raw/inconsistent_sales.csv")

# Clean customer names
cleaned_df["Customer"] = (cleaned_df["Customer"].str.strip().str.title())

# Clean city names
cleaned_df["City"] = (cleaned_df["City"].str.strip().str.title())

cleaned_df["City"] = cleaned_df["City"].replace({
    "Baroda": "Vadodara",
    "Ahemdabad": "Ahmedabad"
})

# Clean payment methods
cleaned_df["PaymentMethod"] = (cleaned_df["PaymentMethod"].str.strip().str.upper())

cleaned_df["PaymentMethod"] = cleaned_df["PaymentMethod"].replace({
    "UPI PAYMENT": "UPI",
    "CREDIT CARD": "CARD",
    "CARD PAYMENT": "CARD",
    "CASH PAYMENT": "CASH"
})

print(cleaned_df)

print("\nFinal unique cities:")
print(cleaned_df["City"].unique())

print("\nFinal unique payment methods:")
print(cleaned_df["PaymentMethod"].unique())

print("\nFinal unique customers:")
print(cleaned_df["Customer"].unique())

# independent challenge
# Using inconsistent_sales.csv
# Your task:
# 1. Load the original dataset.
# 2. Count unique cities and payment methods before cleaning.
# 3. Remove unnecessary spaces from all text columns.
# 4. Standardize customer names.
# 5. Standardize city names.
# 6. Correct the known city spelling variations.
# 7. Standardize payment methods.
# 8. Count unique cities and payment methods after cleaning.
# 9. Export the result to:
# datasets/processed/inconsistent_sales_cleaned.csv

import os
import pandas as pd

df = pd.read_csv("datasets/raw/inconsistent_sales.csv")

# 2. Count unique cities and payment methods before cleaning
print("\nBEFORE CLEANING")
print("Unique cities count:", df['City'].nunique())
print("Unique payment methods count:", df['PaymentMethod'].nunique())
print("\nRaw cities:", df['City'].unique())
print("Raw payment methods:", df['PaymentMethod'].unique())

# 3. Remove unnecessary spaces from all text columns
text_cols = df.select_dtypes(include=['object', 'string']).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.replace(r'\s+', ' ', regex=True)

# 4. Standardize customer names
df['Customer'] = df['Customer'].str.title()

# 5. Standardize city names 
df['City'] = df['City'].str.title()

# 6. Correct the known city spelling variations
city_corrections = {
    'Nw York': 'New York',
    'New Yrk': 'New York',
    'Ny': 'New York',
    'Los Angles': 'Los Angeles',
    'La': 'Los Angeles',
    'Chicgo': 'Chicago',
    'San Fransisco': 'San Francisco',
    'Sf': 'San Francisco'
}
df['City'] = df['City'].replace(city_corrections)

# 7. Standardize payment methods 
df['PaymentMethod'] = df['PaymentMethod'].str.title()

payment_corrections = {
    'Cc': 'Credit Card',
    'Creditcard': 'Credit Card',
    'Credit': 'Credit Card',
    'Debit': 'Debit Card',
    'Debitcard': 'Debit Card',
    'Paypal': 'PayPal',
    'Upi': 'UPI'
}
df['PaymentMethod'] = df['PaymentMethod'].replace(payment_corrections)

# 8. Count unique cities and payment methods after cleaning
print("\nAFTER CLEANING")
print("Unique cities count:", df['City'].nunique())
print("Unique payment methods count:", df['PaymentMethod'].nunique())
print("\nCleaned cities:", df['City'].unique())
print("Cleaned payment methods:", df['PaymentMethod'].unique())

# 9. Export the result to datasets/processed/inconsistent_sales_cleaned.csv
os.makedirs('datasets/processed', exist_ok=True)
df.to_csv('datasets/processed/inconsistent_sales_cleaned.csv', index=False)
print("\nCleaned dataset successfully saved!")


