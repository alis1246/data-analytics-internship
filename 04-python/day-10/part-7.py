import pandas as pd

df = pd.read_csv("datasets/raw/datetime_sales.csv")

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["DeliveryDate"] = pd.to_datetime(df["DeliveryDate"])

df["OrderTime"] = pd.to_datetime(df["OrderTime"],format="%H:%M:%S")

# Q1. Display the data types of OrderDate and DeliveryDate.
print("\nDisplay date column data types")
print(df[["OrderDate", "DeliveryDate"]].dtypes)

# Q2. Extract year, month and day from OrderDate.
print("\nExtract date components")
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month
df["Day"] = df["OrderDate"].dt.day

print(df[["OrderDate", "Year", "Month", "Day"]])

# Q3. Extract month names, weekday names and quarters.
print("\nExtract month, weekday and quarter")
df["MonthName"] = df["OrderDate"].dt.month_name()
df["DayName"] = df["OrderDate"].dt.day_name()
df["Quarter"] = df["OrderDate"].dt.quarter

print(df[["OrderDate", "MonthName", "DayName", "Quarter"]])

# Q4. Filter all orders placed during February 2026.
print("\nFilter February 2026 orders")
february_orders = df[
    (df["OrderDate"] >= "2026-02-01") &
    (df["OrderDate"] < "2026-03-01")
]
print(february_orders)

# Q5. Calculate delivery duration in days for every order.
print("\nCalculate delivery duration")
df["DeliveryDays"] = (
    df["DeliveryDate"] - df["OrderDate"]
).dt.days

print(df[["OrderID", "DeliveryDays"]])

# Q6. Calculate the average delivery duration.
print("\nAverage delivery duration")
average_delivery = df["DeliveryDays"].mean()
print("Average delivery days:", average_delivery)

# Q7. Create an ExpectedDelivery column by adding five days to every OrderDate.
print("\nCalculate expected delivery date")
df["ExpectedDelivery"] = (
    df["OrderDate"] + pd.Timedelta(days=5)
)
print(df[["OrderDate", "ExpectedDelivery"]])

# Q8. Identify orders placed on weekends.
print("\nFilter weekend orders")
weekend_orders = df[
    df["OrderDate"].dt.dayofweek >= 5
]
print(weekend_orders)

# Q9. Calculate monthly total revenue using resampling.
print("\nMonthly revenue")

monthly_revenue = (
    df.set_index("OrderDate")["Revenue"]
    .resample("MS")
    .sum()
)

print(monthly_revenue)

# Q10. Perform a complete date analysis:
# Calculate delivery days, extract date components, identify weekday sales, and summarize monthly revenue.
print("\nComplete DateTime analysis")

analysis_df = pd.read_csv("datasets/raw/datetime_sales.csv")

analysis_df["OrderDate"] = pd.to_datetime(
    analysis_df["OrderDate"]
)
analysis_df["DeliveryDate"] = pd.to_datetime(
    analysis_df["DeliveryDate"]
)

analysis_df["DeliveryDays"] = (
    analysis_df["DeliveryDate"] - analysis_df["OrderDate"]
).dt.days

analysis_df["Year"] = analysis_df["OrderDate"].dt.year
analysis_df["Month"] = analysis_df["OrderDate"].dt.month
analysis_df["MonthName"] = (
    analysis_df["OrderDate"].dt.month_name()
)
analysis_df["DayName"] = (
    analysis_df["OrderDate"].dt.day_name()
)
analysis_df["Quarter"] = analysis_df["OrderDate"].dt.quarter

analysis_df["IsWeekend"] = (
    analysis_df["OrderDate"].dt.dayofweek >= 5
)

monthly_summary = (
    analysis_df.groupby(["Year", "Month", "MonthName"])
    ["Revenue"]
    .sum()
    .reset_index()
)

weekday_summary = (
    analysis_df.groupby("DayName")["Revenue"]
    .sum()
    .reset_index()
)

print("\nComplete dataset:")
print(analysis_df)

print("\nMonthly revenue:")
print(monthly_summary)

print("\nRevenue by weekday:")
print(weekday_summary)

print("\nAverage delivery duration:")
print(analysis_df["DeliveryDays"].mean())

print("\nHighest revenue order:")
print(
    analysis_df.loc[
        analysis_df["Revenue"].idxmax()
    ]
)

# independent challenge
# Using datetime_sales.csv, create a separate section below Q10.
# Your task:
# 1. Load the original dataset.
# 2. Convert all date and time columns into appropriate datetime types.
# 3. Calculate delivery duration in days.
# 4. Extract year, month, month name, weekday and quarter.
# 5. Identify weekend orders.
# 6. Calculate monthly revenue.
# 7. Calculate average revenue by weekday.
# 8. Identify the month with the highest revenue.
# 9. Identify the order with the longest delivery duration.
# 10. Export the transformed dataset to:
# datasets/processed/datetime_sales_analyzed.csv

import pandas as pd

df = pd.read_csv(r'datasets\raw\datetime_sales.csv')

# 2. Convert all date and time columns into appropriate datetime types
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['DeliveryDate'] = pd.to_datetime(df['DeliveryDate'])

# 3. Calculate delivery duration in days
df['delivery_duration_days'] = (df['DeliveryDate'] - df['OrderDate']).dt.days

# 4. Extract year, month, month name, weekday, and quarter
df['year'] = df['OrderDate'].dt.year
df['month'] = df['OrderDate'].dt.month
df['month_name'] = df['OrderDate'].dt.month_name()
df['weekday'] = df['OrderDate'].dt.day_name()
df['quarter'] = df['OrderDate'].dt.quarter

# 5. Identify weekend orders (Saturday = 5, Sunday = 6)
df['is_weekend'] = df['OrderDate'].dt.dayofweek >= 5

# 6. Calculate monthly revenue
# Replace 'revenue' with your actual sales/revenue column name
monthly_revenue = df.groupby(['year', 'month', 'month_name'])['Revenue'].sum().reset_index()
print("\nMonthly Revenue")
print(monthly_revenue)

# 7. Calculate average revenue by weekday
weekday_avg_revenue = df.groupby('weekday')['Revenue'].mean().reset_index()
print("\n--- Average Revenue by Weekday ---")
print(weekday_avg_revenue)

# 8. Identify the month with the highest revenue
highest_rev_month = monthly_revenue.loc[monthly_revenue['Revenue'].idxmax()]
print(f"\nHighest Revenue Month: {highest_rev_month['month_name']} ({highest_rev_month['Revenue']:.2f})")

# 9. Identify the order with the longest delivery duration
longest_delivery_order = df.loc[df['delivery_duration_days'].idxmax()]
print("\nOrder with Longest Delivery Duration")
print(longest_delivery_order)

# 10. Export the transformed dataset
import os
os.makedirs('datasets/processed', exist_ok=True)
df.to_csv('datasets/processed/datetime_sales_analyzed.csv', index=False)