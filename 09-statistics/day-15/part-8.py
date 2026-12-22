import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# LOAD DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["InvoiceDate"])

df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month

monthly = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())
monthly.index = monthly.index.to_timestamp()

# Q1. Calculate total revenue for each calendar year.
yearly_revenue = df.groupby("Year")["Revenue"].sum()

print(yearly_revenue.round(2))

# Q2. Identify the month with the highest total revenue.
print("Highest revenue month:", monthly.idxmax())
print("Revenue:", monthly.max())

# Q3. Calculate a 3-month moving average of monthly revenue.
moving_average = monthly.rolling(3).mean()

print(moving_average.round(2))

# Q4. Calculate a 6-month moving average.
moving_average_6 = monthly.rolling(6).mean()

print(moving_average_6.round(2))

# Q5. Calculate average transaction-line revenue for each calendar month.
monthly_average = df.groupby("Month")["Revenue"].mean()

print(monthly_average.round(2))

# Q6. Identify the calendar month with the highest average transaction-line revenue.
print("Highest average month:", monthly_average.idxmax())

# Q7. Calculate total revenue for each month-year combination.
month_year = df.groupby([df["InvoiceDate"].dt.year, df["InvoiceDate"].dt.month])["Revenue"].sum()

print(month_year)

# Q8. Calculate monthly revenue percentage change.
monthly_change = monthly.pct_change() * 100

print(monthly_change.round(2))

# Q9. Find months where revenue increased compared with the previous month.
increased_months = monthly_change[monthly_change > 0]

print(increased_months.round(2))

# Q10. Plot monthly revenue and its 3-month moving average.
moving_average = monthly.rolling(3).mean()

plt.figure(figsize=(10, 5))

plt.plot(monthly.index, monthly.values, label="Monthly Revenue")
plt.plot(
    moving_average.index,
    moving_average.values,
    label="3-Month Moving Average"
)

plt.legend()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# independent challenge
# Imagine you're a Data Analyst working for an online retail company.

# Management wants to understand how revenue changes over time and 
# whether certain months perform better than others.

# Your task is to:
# 1. Calculate monthly revenue.
# 2. Calculate 3-month and 6-month moving averages.
# 3. Calculate monthly revenue growth percentages.
# 4. Identify the highest and lowest revenue months.
# 5. Compare average revenue across calendar months.
# 6. Visualize monthly revenue and moving averages.
# 7. Identify the strongest and weakest calendar months by average transaction-line revenue.
# 8. Prepare a short analytical summary.

import pandas as pd
import matplotlib.pyplot as plt

# LOAD AND PREPARE DATA
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.month

# CALCULATE MONTHLY REVENUE
monthly = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

monthly.index = monthly.index.to_timestamp()

# 3. MOVING AVERAGES AND GROWTH
analysis = pd.DataFrame({
    "Revenue": monthly,
    "MA_3": monthly.rolling(3).mean(),
    "MA_6": monthly.rolling(6).mean(),
    "Growth_Percent": monthly.pct_change() * 100
})

print("MONTHLY ANALYSIS")
print(analysis.round(2))

# 4. HIGHEST AND LOWEST REVENUE MONTHS
print("\nHIGHEST REVENUE")
print(monthly.idxmax(), round(monthly.max(), 2))

print("\nLOWEST REVENUE")
print(monthly.idxmin(), round(monthly.min(), 2))

# 5. CALENDAR MONTH COMPARISON
seasonality = df.groupby("Month")["Revenue"].mean()

print("\nAVERAGE REVENUE BY CALENDAR MONTH")
print(seasonality.round(2))

print("Strongest month:", seasonality.idxmax())
print("Weakest month:", seasonality.idxmin())

# 6. VISUALIZE TRENDS
plt.figure(figsize=(10, 5))

plt.plot(monthly.index, monthly.values, label="Monthly Revenue")
plt.plot(
    analysis.index,
    analysis["MA_3"],
    label="3-Month Moving Average"
)
plt.plot(
    analysis.index,
    analysis["MA_6"],
    label="6-Month Moving Average"
)

plt.title("Retail Revenue Trend Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 7. VISUALIZE CALENDAR MONTH PERFORMANCE
plt.figure(figsize=(9, 5))

plt.bar(seasonality.index, seasonality.values)

plt.title("Average Transaction-Line Revenue by Calendar Month")
plt.xlabel("Calendar Month")
plt.ylabel("Average Revenue")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.show()

# 8. ANALYTICAL SUMMARY
print("\nANALYTICAL SUMMARY")

print("Number of monthly observations:", len(monthly))

print(
    "Average monthly revenue:",
    round(monthly.mean(), 2)
)

print(
    "Average monthly growth:",
    round(analysis["Growth_Percent"].mean(), 2),
    "%"
)

print(
    "Strongest calendar month:",
    seasonality.idxmax()
)

print(
    "Weakest calendar month:",
    seasonality.idxmin()
)


