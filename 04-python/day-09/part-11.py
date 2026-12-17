import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones",
                "Printer", "Webcam", "Tablet", "Speaker", "Microphone"],
    "Category": ["Electronics", "Accessories", "Accessories", "Electronics",
                 "Accessories", "Electronics", "Accessories", "Electronics",
                 "Accessories", "Accessories"],
    "Price": [65000, 800, 1500, 12000, 2500, 8500, 1800, 30000, 3200, 2200],
    "Quantity": [5, 20, 15, 8, 12, 6, 18, 10, 14, 9],
    "City": ["Vadodara", "Ahmedabad", "Surat", "Mumbai", "Delhi",
             "Pune", "Vadodara", "Mumbai", "Surat", "Delhi"]
}

df = pd.DataFrame(
    data,
    index=["P101", "P102", "P103", "P104", "P105", "P106", "P107", "P108", "P109", "P110"]
)

# Q1. Select the row with index label P105 using loc.
print(df.loc["P105"])

# Q2. Select the first four rows using iloc.
print(df.iloc[:4])

# Q3. Select Product and Price columns for all rows using loc.
print(df.loc[:, ["Product", "Price"]])

# Q4. Select the first three rows and first three columns using iloc.
print(df.iloc[:3, :3])

# Q5. Select products whose price is greater than 5000 using loc.
print(df.loc[df["Price"] > 5000])

# Q6. Select Product, Price and City for products located in Vadodara.
print(df.loc[df["City"] == "Vadodara",["Product", "Price", "City"]])

# Q7. Select the last three rows using iloc.
print(df.iloc[-3:])

# Q8. Select rows P102, P104 and P108, showing only Product and Quantity.
print(df.loc[["P102", "P104", "P108"], ["Product", "Quantity"]])

# Q9. Select products with Price above 2000 and Quantity above 10.
print(df.loc[(df["Price"] > 2000) & (df["Quantity"] > 10), ["Product", "Price", "Quantity"]])

# Q10. Change the price of P103 to 1800 using loc, then change the quantity of the fifth row to 20 using iloc.
df.loc["P103", "Price"] = 1800
df.iloc[4, 3] = 20

print(df)

# independent challenge
# Use datasets/raw/online_retail.csv.
# Your task is to:
# 1. Load the dataset.
# 2. Use iloc to display the first 15 rows.
# 3. Display the last 10 rows using iloc.
# 4. Select only InvoiceNo, Description, Quantity, UnitPrice, and Country using loc.
# 5. Find all transactions from Germany using loc.
# 6. Find transactions where Quantity > 50 and UnitPrice > 20.
# 7. Display only Description, Quantity, and UnitPrice for transactions with positive quantities.
# 8. Select the first 100 rows and columns at positions 0, 2, 3, and 5 using iloc.
# 9. Find transactions from France with UnitPrice > 50, displaying only InvoiceNo, Description, and UnitPrice.
# 10. Find the transaction with the highest UnitPrice and display its relevant columns.

import pandas as pd

# 1. Load the dataset
df = pd.read_csv("datasets/raw/online_retail.csv", encoding="latin1")

# 2. Use iloc to display the first 15 rows
print(df.iloc[:15])

# 3. Display the last 10 rows using iloc
print(df.iloc[-10:])

# 4. Select only InvoiceNo, Description, Quantity, UnitPrice, and Country using loc
print(df.loc[:, ["InvoiceNo", "Description", "Quantity", "UnitPrice", "Country"]])

# 5. Find all transactions from Germany using loc
print(df.loc[df["Country"] == "Germany"])

# 6. Find transactions where Quantity > 50 and UnitPrice > 20
print(df.loc[(df["Quantity"] > 50) & (df["UnitPrice"] > 20)])

# 7. Display only Description, Quantity, and UnitPrice for transactions with positive quantities
print(df.loc[df["Quantity"] > 0, ["Description", "Quantity", "UnitPrice"]])

# 8. Select the first 100 rows and columns at positions 0, 2, 3, and 5 using iloc
print(df.iloc[:100, [0, 2, 3, 5]])

# 9. Find transactions from France with UnitPrice > 50, displaying only InvoiceNo, Description, and UnitPrice
print(df.loc[
    (df["Country"] == "France") & (df["UnitPrice"] > 50),
    ["InvoiceNo", "Description", "UnitPrice"],
]
)

# 10. Find the transaction with the highest UnitPrice and display its relevant columns
print(df.loc[ 
    df["UnitPrice"] == df["UnitPrice"].max(),
    ["InvoiceNo", "Description", "Quantity", "UnitPrice", "Country"],
]
)