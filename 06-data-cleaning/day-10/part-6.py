import pandas as pd

df = pd.read_csv("datasets/raw/customer_text_data.csv")

# Q1. Convert all customer names into lowercase.
print("\nConvert customer names to lowercase")
print(df["FullName"].str.lower())

# Q2. Convert all customer names into title case.
print("\nConvert customer names to title case")
print(df["FullName"].str.title())

# Q3. Remove leading and trailing spaces from customer names.
print("\nRemove extra spaces")
df["FullName"] = df["FullName"].str.strip()
print(df["FullName"])

# Q4. Remove repeated spaces between words and standardize customer names into title case.
print("\nComplete customer name cleaning")
df["FullName"] = (df["FullName"].str.replace(r"\s+", " ", regex=True).str.title())
print(df["FullName"])

# Q5. Display records where the email address contains "gmail".
print("\nFilter Gmail customers")
gmail_records = df[df["Email"].str.contains("gmail", case=False, na=False)]
print(gmail_records)

# Q6. Create a new column containing email domains.
print("\nExtract email domains")
df["EmailDomain"] = df["Email"].str.extract(r"@(.+)$")
print(df[["Email", "EmailDomain"]])

# Q7. Extract numeric product IDs from ProductCode.
print("\nExtract numeric product IDs")
df["ProductID"] = df["ProductCode"].str.extract(r"(\d+)")
print(df[["ProductCode", "ProductID"]])

# Q8. Replace "Wireless" with "Bluetooth" in ProductDescription.
print("\nReplace product descriptions")
df["ProductDescription"] = (df["ProductDescription"].str.replace("Wireless", "Bluetooth", regex=False))
print(df["ProductDescription"])

# Q9. Split FullName into FirstName and LastName.
print("\nSplit customer names")
df[["FirstName", "LastName"]] = (df["FullName"].str.split(" ", n=1, expand=True))
print(df[["FullName", "FirstName", "LastName"]])

# Q10. Create a cleaned customer dataset by performing name cleaning, email standardization, domain extraction,
# phone conversion and product code extraction.
print("\nQComplete string transformation")
cleaned_df = pd.read_csv("datasets/raw/customer_text_data.csv")

cleaned_df["FullName"] = (
    cleaned_df["FullName"]
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)

cleaned_df["Email"] = cleaned_df["Email"].str.strip().str.lower()

cleaned_df["EmailDomain"] = (
    cleaned_df["Email"].str.extract(r"@(.+)$")
)

cleaned_df["ProductID"] = (
    cleaned_df["ProductCode"].str.extract(r"(\d+)")
)

cleaned_df[["FirstName", "LastName"]] = (
    cleaned_df["FullName"].str.split(" ", n=1, expand=True)
)

cleaned_df["NameLength"] = cleaned_df["FullName"].str.len()

cleaned_df["Phone"] = cleaned_df["Phone"].astype("string")

print(cleaned_df)

print("\nFinal columns:")
print(cleaned_df.columns.tolist())

print("\nEmail domain distribution:")
print(cleaned_df["EmailDomain"].value_counts())

print("\nProduct description distribution:")
print(cleaned_df["ProductDescription"].value_counts())

# independent challenge
# Using customer_text_data.csv, create a separate section below Q10.
# Your task:
# 1. Load the original dataset.
# 2. Clean customer names by removing unnecessary spaces and standardizing capitalization.
# 3. Standardize all email addresses to lowercase.
# 4. Extract the email username and domain into separate columns.
# 5. Extract the numeric portion of ProductCode.
# 6. Create FirstName and LastName columns.
# 7. Calculate the length of each customer's full name.
# 8. Identify customers whose email domain is gmail.com.
# 9. Identify products whose descriptions contain "Keyboard" (case-insensitive).
# 10. Export the cleaned dataset to: datasets/processed/customer_text_data_cleaned.csv

import os
import pandas as pd

df = pd.read_csv(r'datasets\raw\customer_text_data.csv')

# 2. Clean customer names by removing unnecessary spaces and standardizing capitalization
df['FullName'] = (
    df['FullName'].str.strip().str.replace(r'\s+', ' ', regex=True).str.title()
)

# 3. Standardize all email addresses to lowercase
df['Email'] = df['Email'].str.strip().str.lower()

# 4. Extract the email username and domain into separate columns
df[['EmailUsername', 'EmailDomain']] = df['Email'].str.split('@', expand=True)

# 5. Extract the numeric portion of ProductCode
df['ProductNumber'] = df['ProductCode'].str.extract(r'(\d+)')

# 6. Create FirstName and LastName columns
name_parts = df['FullName'].str.split(' ', n=1, expand=True)
df['FirstName'] = name_parts[0]
df['LastName'] = name_parts[1].fillna('')

# 7. Calculate the length of each customer's full name
df['NameLength'] = df['FullName'].str.len()

# 8. Identify customers whose email domain is gmail.com
gmail_customers = df[df['EmailDomain'] == 'gmail.com']
print('Gmail Customers:')
print(gmail_customers[['FullName', 'Email']])

# 9. Identify products whose descriptions contain "keyboard" (case-insensitive)
# Note: Replace 'Description' with the actual product description column name
keyboard_products = df[
    df['ProductDescription'].str.contains('keyboard', case=False, na=False)
]
print('\nKeyboard Products:')
print(keyboard_products[['ProductCode', 'ProductDescription']])

# 10. Export the cleaned dataset to datasets/processed/customer_text_data_cleaned.csv
os.makedirs('datasets/processed', exist_ok=True)
df.to_csv('datasets/processed/customer_text_data_cleaned.csv', index=False)


