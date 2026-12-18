import pandas as pd

customers = pd.read_csv("datasets/raw/customers.csv")
jan_orders = pd.read_csv("datasets/raw/orders_jan.csv")
feb_orders = pd.read_csv("datasets/raw/orders_feb.csv")

# Q1. Display the shape and column names of all three DataFrames.
print("\nDataset Information")

print("Customers Shape:", customers.shape)
print("Customers Columns:", customers.columns.tolist())

print("January Orders Shape:", jan_orders.shape)
print("January Columns:", jan_orders.columns.tolist())

print("February Orders Shape:", feb_orders.shape)
print("February Columns:", feb_orders.columns.tolist())

# Q2. Perform an INNER merge between customers and January orders using CustomerID. Display the result.
print("\nInner Merge")

inner_merged = pd.merge(
    customers,
    jan_orders,
    on="CustomerID",
    how="inner"
)
print(inner_merged)

# Q3. Perform a LEFT merge between customers and January orders.
# Retain all customers, including those without orders.
print("\nLeft Merge")

left_merged = pd.merge(
    customers,
    jan_orders,
    on="CustomerID",
    how="left"
)
print(left_merged)

# Q4. Perform a RIGHT merge between customers and January orders. Retain every January order.
print("\nRight Merge")

right_merged = pd.merge(
    customers,
    jan_orders,
    on="CustomerID",
    how="right"
)
print(right_merged)

# Q5. Perform an OUTER merge between customers and January orders. Retain all records from both DataFrames.
print("\nOuter Merge")

outer_merged = pd.merge(
    customers,
    jan_orders,
    on="CustomerID",
    how="outer"
)
print(outer_merged)

# Q6. Perform an OUTER merge with indicator=True. Display the source of each matched or unmatched record.
print("\nMerge Indicator")

indicator_merge = pd.merge(
    customers,
    jan_orders,
    on="CustomerID",
    how="outer",
    indicator=True
)
print(indicator_merge)

# Q7. Combine January and February orders vertically using concat().
print("\nVertical Concatenation")

all_orders = pd.concat(
    [jan_orders, feb_orders]
)
print(all_orders)

# Q8. Combine January and February orders again, this time using ignore_index=True.
# Display the resulting DataFrame and its shape.
print("\nConcatenation with Reset Index")

all_orders_reset = pd.concat(
    [jan_orders, feb_orders],
    ignore_index=True
)
print(all_orders_reset)
print("Combined Shape:", all_orders_reset.shape)

# Q9. Set CustomerID as the index in customers and January orders.
# Use join() to perform a LEFT join and display the result.
print("\nDataFrame Join")

customers_indexed = customers.set_index("CustomerID")
orders_indexed = jan_orders.set_index("CustomerID")

joined_df = customers_indexed.join(
    orders_indexed,
    how="left",
    rsuffix="_Order"
)
print(joined_df)

# Q10. Combine January and February orders using concat().
# Merge the combined orders with customer details using a LEFT merge.
# Use validate="many_to_one" and display the final result.
print("\nComplete Order Analysis")

all_orders = pd.concat(
    [jan_orders, feb_orders],
    ignore_index=True
)

final_df = pd.merge(
    all_orders,
    customers,
    on="CustomerID",
    how="left",
    validate="many_to_one"
)

print(final_df)
print("\nTotal Orders:", len(final_df))
print("Total Revenue:", final_df["Amount"].sum())
print("Orders by City:")
print(final_df.groupby("City")["Amount"].sum())

# independent challenge
# Your task is to create a consolidated sales analysis using all three datasets.

# Requirements:
# 1. Combine January and February orders into one DataFrame using concat().
# 2. Merge the consolidated orders with customer details using merge().
# 3. Retain all orders.
# 4. Calculate total revenue by city.
# 5. Calculate total revenue by customer.
# 6. Identify customers who have not placed any orders.
# 7. Identify the customer with the highest total purchase amount.
# 8. Calculate the number of orders placed in each month.
# 9. Use indicator=True in an appropriate merge to identify unmatched records.
# 10. Export the final consolidated dataset to: datasets/processed/consolidated_sales.csv

import os
import pandas as pd

customers = pd.read_csv(r"datasets/raw/customers.csv")
jan_orders = pd.read_csv(r"datasets/raw/orders_jan.csv")
feb_orders = pd.read_csv(r"datasets/raw/orders_feb.csv")

# Tag each dataset with its month before combining (supports Requirement 8)
jan_orders["month"] = "January"
feb_orders["month"] = "February"

# 1. Combine January and February orders using concat()
all_orders = pd.concat([jan_orders, feb_orders], ignore_index=True)

# 2, 3 & 9. Merge consolidated orders with customer details
#           Retain all orders & use indicator=True
consolidated_sales = pd.merge(
    all_orders,
    customers,
    on="CustomerID",
    how="left",
    indicator=True
)

# Identify any orders that did not match a record in customers.csv
unmatched_orders = consolidated_sales[consolidated_sales["_merge"] != "both"]
print("Unmatched Orders (Orders without matching customer details)")
print(unmatched_orders)

# 4. Calculate total revenue by city
revenue_by_city = (
    consolidated_sales.groupby("City", dropna=False)["Amount"]
    .sum()
    .reset_index()
    .sort_values(by="Amount", ascending=False)
)
print("\nTotal Revenue by City")
print(revenue_by_city)

# 5. Calculate total revenue by customer
revenue_by_customer = (
    consolidated_sales.groupby(["CustomerID", "CustomerName"], dropna=False)["Amount"]
    .sum()
    .reset_index()
    .sort_values(by="Amount", ascending=False)
)
print("\nTotal Revenue by Customer")
print(revenue_by_customer)

# 6 & 9. Identify customers who have NOT placed any orders
customer_order_audit = pd.merge(
    all_orders,
    customers,
    on="CustomerID",
    how="outer",
    indicator=True
)
inactive_customers = customer_order_audit[customer_order_audit["_merge"] == "right_only"]
print("\nCustomers With No Orders")
print(inactive_customers[["CustomerID", "CustomerName", "City"]])

# 7. Identify the customer with the highest total purchase amount
top_customer = revenue_by_customer.iloc[0]
print("\nTop Customer by Total Purchase Amount")
print(f"{top_customer['CustomerName']} (ID: {top_customer['CustomerID']}): {top_customer['Amount']}")

# 8. Calculate the number of orders placed in each month
orders_per_month = consolidated_sales["month"].value_counts()
print("\nNumber of Orders Placed in Each Month")
print(orders_per_month)

# 10. Export the final consolidated dataset
os.makedirs("datasets/processed", exist_ok=True)
output_path = "datasets/processed/consolidated_sales.csv"

consolidated_sales.to_csv(output_path, index=False)
print(f"\nConsolidated dataset successfully saved to {output_path}")