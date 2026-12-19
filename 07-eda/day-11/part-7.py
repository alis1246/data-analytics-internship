import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# Q1. Calculate average monthly revenue.
monthly_revenue = df.groupby("Month")["Revenue"].sum()
average_monthly_revenue = monthly_revenue.mean()

print("\nAverage Monthly Revenue")
print(average_monthly_revenue)

# Q2. Find the month with the lowest revenue.
print("\nLowest Revenue Month")
print(monthly_revenue.idxmin())
print(monthly_revenue.min())

# Q3. Find the country contributing the highest revenue.
country_revenue = df.groupby("Country")["Revenue"].sum()

print("\nHighest Revenue Country")
print(country_revenue.idxmax())
print(country_revenue.max())

# Q4. Calculate the percentage contribution
# of each country to total revenue.

country_contribution = (
    country_revenue / country_revenue.sum()
) * 100

print("\nCountry Revenue Contribution (%)")
print(country_contribution.sort_values(ascending=False).head(10))

# Q5. Calculate average revenue per unique invoice for each country.
country_order_revenue = df.groupby("Country").agg(
    Revenue=("Revenue", "sum"),
    Orders=("InvoiceNo", "nunique")
)

country_order_revenue["Average_Revenue_Per_Invoice"] = (
    country_order_revenue["Revenue"] /
    country_order_revenue["Orders"]
)

print("\nAverage Revenue Per Invoice")
print(country_order_revenue.sort_values("Average_Revenue_Per_Invoice",ascending=False).head(10))

# Q6. Identify months where revenue decreased compared with the previous month.
monthly_growth = monthly_revenue.pct_change() * 100

print("\nRevenue Declining Months")
print(monthly_growth[monthly_growth < 0])

# Q7. Compare total positive and negative revenue.
positive_revenue = df.loc[df["Revenue"] > 0, "Revenue"].sum()
negative_revenue = df.loc[df["Revenue"] < 0, "Revenue"].sum()

print("\nPositive vs Negative Revenue")
print("Positive revenue:", positive_revenue)
print("Negative revenue:", negative_revenue)
print("Net revenue:", positive_revenue + negative_revenue)

# Q8. Identify the five products with the highest total revenue.
product_revenue = (df.groupby("Description")["Revenue"].sum().sort_values(ascending=False))

print("\nTop 5 Revenue Products")
print(product_revenue.head(5))

# Q9. Calculate monthly unique customer counts and identify the month with the highest count.
monthly_customers = (df.groupby("Month")["CustomerID"].nunique())

print("\nMonthly Unique Customers")
print(monthly_customers)

print("Highest customer month:", monthly_customers.idxmax())

# Q10. Compare monthly revenue and order growth to investigate whether both move in the same direction.
monthly_orders = (df.groupby("Month")["InvoiceNo"].nunique())

comparison = pd.DataFrame({
    "Revenue": monthly_revenue,
    "Orders": monthly_orders
})

comparison["Revenue_Growth_%"] = (comparison["Revenue"].pct_change() * 100)

comparison["Order_Growth_%"] = (comparison["Orders"].pct_change() * 100)

print("\nRevenue and Order Growth Comparison")
print(comparison)

# independent challenge
# Your tasks
# 1. Identify the three months with the highest revenue.
# 2. Identify the three months with the lowest revenue.
# 3. Calculate monthly revenue growth.
# 4. Calculate monthly order growth.
# 5. Identify countries contributing 80% of total net revenue, using cumulative contribution.
# 6. Identify the five products with the highest net revenue.
# 7. Identify the five products with the highest negative quantity.
# 8. Compare monthly customer counts and monthly order counts.
# 9. Evaluate whether declining order counts coincide with declining revenue.
# 10. Write five analytical observations and three testable hypotheses. 

import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# 1. Three months with highest revenue
monthly_revenue = (df.groupby("Month")["Revenue"].sum())
print("\n1. TOP 3 REVENUE MONTHS")
print(monthly_revenue.nlargest(3))

# 2. Three months with lowest revenue
print("\n2. LOWEST 3 REVENUE MONTHS")
print(monthly_revenue.nsmallest(3))

# 3. Monthly revenue growth
revenue_growth = monthly_revenue.pct_change() * 100
print("\n3. MONTHLY REVENUE GROWTH")
print(revenue_growth)

# 4. Monthly order growth
monthly_orders = (df.groupby("Month")["InvoiceNo"].nunique())
order_growth = monthly_orders.pct_change() * 100
print("\n4. MONTHLY ORDER GROWTH")
print(order_growth)

# 5. Countries contributing to 80% of net revenue
country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

country_contribution = (country_revenue / country_revenue.sum()) * 100
cumulative_contribution = country_contribution.cumsum()
countries_80 = cumulative_contribution[cumulative_contribution.shift(fill_value=0) < 80]

print("\n5. COUNTRIES CONTRIBUTING TO APPROXIMATELY 80%")
print(countries_80)

# 6. Five products with highest net revenue
product_revenue = (df.groupby("Description")["Revenue"].sum().sort_values(ascending=False))
print("\n6. TOP 5 PRODUCTS BY NET REVENUE")
print(product_revenue.head(5))

# 7. Five products with highest negative quantity
negative_quantity = df[df["Quantity"] < 0]
product_returns = (negative_quantity.groupby("Description")["Quantity"].sum().sort_values())
print("\n7. TOP 5 PRODUCTS BY NEGATIVE QUANTITY")
print(product_returns.head(5))

# 8. Compare customer and order counts
monthly_customers = (df.groupby("Month")["CustomerID"].nunique())
customer_order_comparison = pd.DataFrame({
    "Customers": monthly_customers,
    "Orders": monthly_orders
})
print("\n8. CUSTOMER VS ORDER COMPARISON")
print(customer_order_comparison)

# 9. Investigate whether revenue and order counts move in the same direction.
growth_comparison = pd.DataFrame({
    "Revenue_Growth": revenue_growth,
    "Order_Growth": order_growth
})
print("\n9. REVENUE AND ORDER GROWTH COMPARISON")
print(growth_comparison)
print("Correlation between monthly revenue and order counts:",monthly_revenue.corr(monthly_orders))

# 10. Five analytical observations
print("\n10. ANALYTICAL OBSERVATIONS")
print("1. Highest revenue month:", monthly_revenue.idxmax())
print("2. Lowest revenue month:", monthly_revenue.idxmin())
print("3. Highest revenue country:", country_revenue.idxmax())
print("4. Highest revenue product:", product_revenue.idxmax())
print("5. Product with highest negative quantity:",product_returns.index[0])

# Three testable hypotheses to investigate:
#
# H1: Months with fewer unique orders have lower net revenue.
#
# H2: A small number of countries contribute most of the
#     company's net revenue.
#
# H3: Certain products account for a disproportionate
#     share of negative transaction quantities.
