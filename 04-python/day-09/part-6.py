import numpy as np

# Q1. Calculate total, average, minimum and maximum monthly sales.
sales = np.array([12000, 15000, 18000, 22000, 25000])

print("Total:", np.sum(sales))
print("Average:", np.mean(sales))
print("Minimum:", np.min(sales))
print("Maximum:", np.max(sales))

# Q2. Calculate the median and standard deviation of employee salaries.
salaries = np.array([25000, 30000, 35000, 40000, 100000])

print("Median:", np.median(salaries))
print("Standard Deviation:", np.std(salaries))

# Q3. Calculate total sales for each branch.
sales = np.array([
    [10000, 15000, 20000],
    [12000, 18000, 22000],
    [14000, 16000, 25000]
])

branch_totals = np.sum(sales, axis=1)
print(branch_totals)

# Q4. Calculate total sales for each product category.
sales = np.array([
    [10000, 15000, 20000],
    [12000, 18000, 22000],
    [14000, 16000, 25000]
])

category_totals = np.sum(sales, axis=0)
print(category_totals)

# Q5. Calculate the cumulative sales for each month.
monthly_sales = np.array([10000, 12000, 15000, 18000, 25000])

cumulative_sales = np.cumsum(monthly_sales)
print(cumulative_sales)

# Q6. Calculate the month-to-month sales differences.
monthly_sales = np.array([10000, 12000, 15000, 14000, 20000])

monthly_difference = np.diff(monthly_sales)
print(monthly_difference)

# Q7. Calculate the percentage growth between consecutive months.
monthly_sales = np.array([10000, 12000, 15000, 14000, 20000])

growth = (np.diff(monthly_sales) / monthly_sales[:-1]) * 100
print(growth)

# Q8. Find the index of the highest and lowest sales values.
sales = np.array([12000, 18000, 9000, 25000, 21000])

print("Highest Index:", np.argmax(sales))
print("Lowest Index:", np.argmin(sales))

# Q9. Round product prices to two decimal places.
prices = np.array([120.4567, 250.6789, 399.1234, 499.9876])

rounded_prices = np.round(prices, 2)
print(rounded_prices)

# Q10. Calculate average profit for each branch and average profit for each product category.
profit = np.array([
    [20000, 30000, 40000],
    [25000, 35000, 45000],
    [30000, 40000, 50000]
])

branch_average = np.mean(profit, axis=1)
category_average = np.mean(profit, axis=0)

print("Branch Average:", branch_average)
print("Category Average:", category_average)

# independent challenge
# Complete these tasks:
# 1. Calculate profit for every branch in every month.
# 2. Calculate total revenue and total expenses for each branch.
# 3. Calculate average monthly revenue for each branch.
# 4. Find the highest and lowest revenue month for each branch.
# 5. Calculate cumulative revenue for each branch.
# 6. Calculate month-to-month revenue differences for every branch.
# 7. Calculate monthly revenue growth percentages for every branch.
# 8. Calculate the average profit across all branches for each month.
# 9. Identify the branch with the highest overall profit.
# 10. Calculate the standard deviation of monthly revenue for each branch and explain what it tells you.

import numpy as np

revenue = np.array([
    [120000, 135000, 150000, 145000, 170000, 190000],
    [100000, 115000, 125000, 140000, 155000, 165000],
    [150000, 160000, 175000, 180000, 195000, 220000],
    [90000, 105000, 110000, 125000, 140000, 150000]
])

expenses = np.array([
    [80000, 85000, 95000, 90000, 105000, 115000],
    [65000, 70000, 75000, 85000, 90000, 95000],
    [95000, 100000, 110000, 115000, 125000, 140000],
    [60000, 65000, 70000, 75000, 85000, 90000]
])

profit = revenue - expenses
print("1. Monthly Profit per Branch:\n", profit)

total_revenue = np.sum(revenue, axis=1)
total_expenses = np.sum(expenses, axis=1)
print("\n2. Total Revenue per Branch:", total_revenue)
print("   Total Expenses per Branch:", total_expenses)

avg_branch_revenue = np.mean(revenue, axis=1)
print("\n3. Average Monthly Revenue per Branch:", np.round(avg_branch_revenue, 2))

highest_month = np.argmax(revenue, axis=1) + 1
lowest_month = np.argmin(revenue, axis=1) + 1
print("\n4. Highest Revenue Month per Branch:", highest_month)
print("   Lowest Revenue Month per Branch:", lowest_month)

cumulative_revenue = np.cumsum(revenue, axis=1)
print("\n5. Cumulative Revenue per Branch:\n", cumulative_revenue)

revenue_diff = np.diff(revenue, axis=1)
print("\n6. Month-to-Month Revenue Differences:\n", revenue_diff)

growth_pct = (revenue_diff / revenue[:, :-1]) * 100
print("\n7. Monthly Revenue Growth (%):\n", np.round(growth_pct, 2))

avg_monthly_profit = np.mean(profit, axis=0)
print("\n8. Average Profit per Month:", avg_monthly_profit)

total_profit = np.sum(profit, axis=1)
best_branch = np.argmax(total_profit) + 1
print(f"\n9. Highest Overall Profit: Branch {best_branch} (${total_profit[best_branch - 1]:,})")

revenue_std = np.std(revenue, axis=1)
print("\n10. Revenue Standard Deviation per Branch:", np.round(revenue_std, 2))


