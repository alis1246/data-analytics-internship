import numpy as np

# Increase every employee's salary by 12%.
salaries = np.array([25000, 30000, 35000, 40000])

updated_salaries = salaries * 1.12
print(updated_salaries)

# Calculate profit by subtracting expenses from revenue.
revenue = np.array([50000, 75000, 90000, 120000])
expenses = np.array([30000, 45000, 55000, 70000])

profit = revenue - expenses
print(profit)

# Give a 10% discount when product price is at least 5000; otherwise give 5%.
prices = np.array([2000, 4500, 6000, 8000, 12000])

discounted_prices = np.where(
    prices >= 5000,
    prices * 0.90,
    prices * 0.95
)

print(discounted_prices)

# Classify sales as Low (<10000), Medium (10000–20000), or High (>20000).
sales = np.array([5000, 12000, 18000, 25000, 30000])

conditions = [
    sales < 10000,
    (sales >= 10000) & (sales <= 20000),
    sales > 20000
]
categories = ["Low", "Medium", "High"]

classification = np.select(conditions, categories, default="Unknown")
print(classification)

# Calculate the commission at 8% for every salesperson.
sales = np.array([15000, 20000, 25000, 30000])

commission = sales * 0.08
print(commission)

# Calculate the percentage growth from previous-year sales to current-year sales.
previous_sales = np.array([10000, 15000, 20000, 25000])
current_sales = np.array([12000, 18000, 22000, 30000])

growth = ((current_sales - previous_sales) / previous_sales) * 100
print(growth)

# Find the absolute difference between target sales and actual sales.
target = np.array([20000, 25000, 30000, 35000])
actual = np.array([18000, 27000, 28000, 40000])

difference = np.abs(target - actual)
print(difference)

# Calculate the square root of the number of customer orders.
orders = np.array([16, 25, 36, 49, 64])

square_roots = np.sqrt(orders)
print(square_roots)

# Q9. Calculate the final price after adding 18% GST to each product.
base_prices = np.array([1000, 2500, 4000, 5000])

final_prices = base_prices * 1.18
print(final_prices)

# Calculate the profit margin percentage for each product.
revenue = np.array([50000, 80000, 100000, 120000])
expenses = np.array([30000, 50000, 65000, 90000])

profit = revenue - expenses
profit_margin = (profit / revenue) * 100
print(profit_margin)

# independent challenege
# Complete these tasks:
# 1. Calculate profit for every branch and product category using vectorization.
# 2. Calculate the profit margin percentage for every category.
# 3. Apply a 10% bonus to profits where profit exceeds ₹60,000. Otherwise, apply a 5% bonus.
# 4. Classify each profit margin:
#    - Below 20%: Low
#    - 20% to 30%: Moderate
#    - Above 30%: High
# 5. Calculate total revenue and total profit for each branch.
# 6. Identify the branch with the highest total profit.
# 7. Identify the product category with the highest overall revenue.
# 8. Calculate the average profit margin across all branches and categories.
# Rules:
# - Do not use explicit for or while loops for the calculations.
# - Use NumPy vectorized operations, np.where() or np.select().
# - Keep the calculations readable with meaningful variable names.

import numpy as np

# Rows represent branches; columns represent product categories.
sales = np.array([
    [120000, 150000, 180000, 200000],
    [100000, 130000, 160000, 190000],
    [140000, 170000, 210000, 240000],
    [110000, 145000, 175000, 205000]
])

expenses = np.array([
    [70000, 90000, 110000, 120000],
    [60000, 80000, 95000, 115000],
    [85000, 100000, 130000, 145000],
    [65000, 85000, 105000, 125000]
])

profit = sales - expenses
print("Profit Matrix:\n", profit)

profit_margin = (profit / sales) * 100
print("\n2. Profit Margin (%):\n", np.round(profit_margin, 2))

bonus = np.where(profit > 60000, profit * 0.10, profit * 0.05)
adjusted_profit = profit + bonus
print("\n3. Bonus Amount:\n", bonus)
print("   Profit After Bonus:\n", adjusted_profit)

conditions = [
    profit_margin < 20,
    (profit_margin >= 20) & (profit_margin <= 30),
    profit_margin > 30
]
choices = ["Low", "Moderate", "High"]
margin_classification = np.select(conditions, choices, default="Unknown")
print("\n4. Profit Margin Classification:\n", margin_classification)

total_branch_revenue = np.sum(sales, axis=1)
total_branch_profit = np.sum(profit, axis=1)
print("\n5. Total Revenue per Branch:", total_branch_revenue)
print("   Total Profit per Branch:", total_branch_profit)

highest_profit_branch = np.argmax(total_branch_profit)
print(f"\n6. Branch with Highest Total Profit: Branch {highest_profit_branch + 1} (Index {highest_profit_branch}) with ₹{total_branch_profit[highest_profit_branch]}")

total_category_revenue = np.sum(sales, axis=0)
highest_rev_category = np.argmax(total_category_revenue)
print(f"\n7. Product Category with Highest Revenue: Category {highest_rev_category + 1} (Index {highest_rev_category}) with ₹{total_category_revenue[highest_rev_category]}")

average_profit_margin = np.mean(profit_margin)
print(f"\n8. Average Profit Margin Across All Branches & Categories: {average_profit_margin:.2f}%")



