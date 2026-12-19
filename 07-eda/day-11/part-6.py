import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Q1. Calculate total revenue for each month.
monthly_revenue = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())
print("\nMonthly Revenue")
print(monthly_revenue)

# Q2. Find the month with the highest revenue.
monthly_revenue = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

print("\nHighest Revenue Month")
print(monthly_revenue.idxmax())
print("Revenue:", monthly_revenue.max())


# Q3. Calculate monthly order counts.
monthly_orders = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["InvoiceNo"].nunique())

print("\nMonthly Orders")
print(monthly_orders)

# Q4. Calculate month-over-month revenue growth.
monthly_revenue = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

growth = monthly_revenue.pct_change() * 100
print("\nRevenue Growth")
print(growth)

# Q5. Find the five countries with the lowest total revenue.
country_revenue = (df.groupby("Country")["Revenue"].sum().sort_values())

print("\nFive Lowest Revenue Countries")
print(country_revenue.head(5))

# Q6. Find transactions with Quantity greater than 100.
large_transactions = df[df["Quantity"] > 100]

print("\nLarge Quantity Transactions")
print(large_transactions[["InvoiceNo", "Description", "Quantity"]].head(20))

# Q7. Find transactions with UnitPrice greater than the 95th percentile.
price_threshold = df["UnitPrice"].quantile(0.95)
high_price_transactions = df[df["UnitPrice"] > price_threshold]

print("\nHigh Price Transactions")
print("95th percentile:", price_threshold)
print(high_price_transactions[["InvoiceNo", "Description", "UnitPrice"]].head(20))

# Q8. Identify daily revenue anomalies using Z-score.
daily_revenue = (df.groupby(df["InvoiceDate"].dt.date)["Revenue"].sum())

z_scores = ((daily_revenue - daily_revenue.mean()) / daily_revenue.std())

print("\nDaily Revenue Anomalies")
print(daily_revenue[z_scores.abs() > 3])

# Q9. Find products with the highest total negative quantity.
negative_quantity = df[df["Quantity"] < 0]

product_returns = (negative_quantity.groupby("Description")["Quantity"].sum().sort_values())

print("\nProducts with Highest Negative Quantity")
print(product_returns.head(10))

# Q10. Compare monthly revenue and monthly order volume.
monthly_revenue = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

monthly_orders = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["InvoiceNo"].nunique())

monthly_comparison = pd.DataFrame({
    "Revenue": monthly_revenue,
    "Orders": monthly_orders
})

print("\nMonthly Revenue vs Orders")
print(monthly_comparison)

# independent challenge
# Requirements
# 1. Calculate daily revenue.
# 2. Identify the five highest-revenue days.
# 3. Identify the five lowest-revenue days.
# 4. Calculate daily revenue Z-scores.
# 5. Identify days with an absolute Z-score greater than 3.
# 6. Find the top 10 products by total revenue.
# 7. Find the top 10 products by negative quantity.
# 8. Calculate monthly revenue and monthly order growth.
# 9. Identify months with negative revenue growth.
# 10. Print a final summary of your findings.

import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 1. Daily revenue
daily_revenue = (df.groupby(df["InvoiceDate"].dt.date)["Revenue"].sum().sort_index())
print("\n1. DAILY REVENUE")
print(daily_revenue)

# 2. Five highest-revenue days
print("\n2. TOP 5 REVENUE DAYS")
print(daily_revenue.nlargest(5))

# 3. Five lowest-revenue days
print("\n3. LOWEST 5 REVENUE DAYS")
print(daily_revenue.nsmallest(5))

# 4. Daily revenue Z-scores
daily_mean = daily_revenue.mean()
daily_std = daily_revenue.std()
daily_z_scores = ((daily_revenue - daily_mean) / daily_std)
print("\n4. DAILY REVENUE Z-SCORES")
print(daily_z_scores)

# 5. Identify unusual revenue days
anomaly_days = daily_z_scores[daily_z_scores.abs() > 3]
print("\n5. REVENUE ANOMALY DAYS")
print(anomaly_days)

# 6. Top 10 products by revenue
top_products = (df.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10))
print("\n6. TOP 10 PRODUCTS BY REVENUE")
print(top_products)

# 7. Top 10 products by negative quantity
negative_quantity = df[df["Quantity"] < 0]
top_negative_products = (negative_quantity.groupby("Description")["Quantity"].sum().sort_values().head(10))
print("\n7. TOP 10 PRODUCTS BY NEGATIVE QUANTITY")
print(top_negative_products)

# 8. Monthly revenue and order growth
df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_summary = df.groupby("Month").agg(Revenue=("Revenue", "sum"), Orders=("InvoiceNo", "nunique"))
monthly_summary["Revenue_Growth_%"] = (monthly_summary["Revenue"].pct_change() * 100)
monthly_summary["Order_Growth_%"] = (monthly_summary["Orders"].pct_change() * 100)
print("\n8. MONTHLY BUSINESS SUMMARY")
print(monthly_summary)

# 9. Months with negative revenue growth
declining_months = monthly_summary[monthly_summary["Revenue_Growth_%"] < 0]
print("\n9. MONTHS WITH NEGATIVE REVENUE GROWTH")
print(declining_months)

# 10. Final analytical summary
print("\n10. FINAL SUMMARY")
print("Total revenue:", df["Revenue"].sum())
print("Total unique orders:", df["InvoiceNo"].nunique())
print("Number of unusual revenue days:", len(anomaly_days))
print("Number of declining revenue months:", len(declining_months))
print("Highest revenue day:", daily_revenue.idxmax())
print("Lowest revenue day:", daily_revenue.idxmin())
print("Highest revenue product:", top_products.index[0])
print("Product with highest negative quantity:",top_negative_products.index[0])
