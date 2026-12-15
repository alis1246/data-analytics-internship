# Q1. Variables and data types
# Create variables for: Customer name, Customer age, Monthly income, Number of purchases,
# Whether the customer is active
# Print each variable and its data type.

cust_name = "Rashmi"
cust_age = 20
monthly_income = 500000
no_of_pur = 16
is_active = True

print("Customer name:", cust_name)
print("Customer age:", cust_age)
print("Monthly income:", monthly_income)
print("No of purchases:", no_of_pur)
print("Is the customer active:", is_active)

print(type(cust_name))
print(type(cust_age))
print(type(monthly_income))
print(type(no_of_pur))
print(type(is_active))


# Q2. Type conversion
# given: price = "2499.50" & quantity = "4"
# Convert them into appropriate numerical types and calculate the total purchase amount.

price = "2499.50"
quantity = "4"

print(price, type(price))
print(quantity, type(quantity))

price = float(price)
quantity = int(quantity)

print(type(price))
print(type(quantity))

# Q3. Arithmetic operators

# A company sells 120 products at ₹750 each. Calculate:
# - Total revenue
# - Revenue after a ₹5,000 discount
# - Average revenue per product

products = 120
price_1 = 750

revenue = products*price_1
print("Revenue:", revenue)
discounted_revenue = revenue - 5000
print("Revenue after ₹5000 discount:", discounted_revenue)
avg_revenue = discounted_revenue / products
print("Average revenue per product:", avg_revenue)

# Q4. Comparison operators

# A salesperson has generated ₹85,000 in revenue. The target is ₹75,000.

# Check whether:
# - Revenue exceeds the target.
# - Revenue equals the target.
# - Revenue is below the target.

revenue_1 = 85000
target = 75000

print("Is revenue > target:",revenue_1 > target)
print("Is revenue = target:",revenue_1 == target)
print("Is revenue < target:",revenue_1 < target)

# Q5. Logical operators

# A customer qualifies for a premium category if:
# - Total purchases exceed ₹50,000.
# - Number of orders exceeds 10.
# Use logical operators to determine whether the customer qualifies.

total_purchases = int(input("Enter total number of purchases: "))
no_of_orders = int(input("Enter total number of orders: "))

is_premium = (total_purchases>50000) and (no_of_orders>10)
print("Customer qualifies for premium category:",is_premium)

# Q6. Assignment operators

# A business starts with ₹25,000 in revenue.
# - Add ₹10,000.
# - Subtract ₹3,000.
# - Increase the result by 20% using an appropriate assignment operation.
# Print the final revenue.

revenue_2 = 25000
revenue_2 = revenue_2 + 10000
revenue_2 = revenue_2 - 3000
revenue_2 = revenue_2 + 0.2*revenue_2
print("Revenue:",revenue_2)

# Q7. Membership operators

# Given: supported_formats = ["CSV", "Excel", "JSON", "SQL"]
# Check whether:
# - CSV is supported.
# - XML is supported.
# - SQL is not supported.

supported_formats = ["CSV", "Excel", "JSON", "SQL"]
print("CSV" in supported_formats)
print("XML" in supported_formats)
print("SQL" not in supported_formats)

# Q8. Business calculation

# A product has:
# - Selling price: ₹1,500
# - Cost price: ₹950
# - Quantity sold: 80
# Calculate total revenue, total cost, total profit and profit margin.

selling_price = 1500
cost_price = 950
quantity_sold = 80

total_revenue = selling_price * quantity_sold
total_cost = cost_price * quantity_sold
total_profit = quantity_sold * (selling_price - cost_price)
profit_margin = (total_profit / total_revenue) * 100

print(total_revenue)
print(total_cost)
print(total_profit)
print(profit_margin)

# Q9. Combined operators

# A company provides a bonus if an employee:
# - Has completed at least 2 years of service.
# - Has generated revenue above ₹5,00,000 OR has achieved more than 50 sales.
# Write an expression to determine bonus eligibility.

service_yrs = int(input("Enter years of service: "))
revenue_3 = int(input("Enter revenue generated: "))
sales_achieved = int(input("Enter number of sales achieved: "))

bonus_eligibility = (service_yrs > 2) and (revenue_3 > 500000 or sales_achieved > 50)
print("The employee is eligible for the bonus:",bonus_eligibility)

# Q10. Independent analytical calculation

# Given:
# total_revenue = 250000, total_orders = 100, total_cost = 175000
# Calculate:
# 1. Average order value.
# 2. Total profit.
# 3. Profit margin percentage.
# 4. Whether the profit margin is at least 25%.

total_revenue = 250000
total_orders = 100
total_cost = 175000

avg_order_value = total_revenue / total_orders
total_profit = total_revenue - total_cost
profit_margin_percentage = (total_profit / total_revenue) * 100
is_25 = (profit_margin_percentage >= 25)

print(avg_order_value)
print(total_profit)
print(profit_margin_percentage)
print(is_25)

# independent challenge

# Imagine an online store has the following information:
# - Product price: ₹2,000
# - Product cost: ₹1,200
# - Quantity sold: 50
# - Sales target: ₹90,000
# We want to calculate revenue, total cost, profit, profit margin, and whether the sales target was achieved.

unit_price = 2000
unit_cost = 1200
quantity_sold = 50
sales_target = 90000

revenue = unit_price * quantity_sold
total_cost = unit_cost * quantity_sold
profit = revenue - total_cost

profit_margin = (profit / revenue) * 100

target_achieved = revenue >= sales_target

print("Revenue:", revenue)
print("Total Cost:", total_cost)
print("Profit:", profit)
print("Profit Margin:", profit_margin, "%")
print("Target Achieved:", target_achieved)













