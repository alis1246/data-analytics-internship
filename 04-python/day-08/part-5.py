# Q1. Create a list using comprehension
# Question: Given: numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Create a new list containing the squares of all numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [number ** 2 for number in numbers]
print(squares)

# Q2. Filter high-value sales
# Question: Given: sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000]
# Create a list containing only transactions worth ₹20,000 or more.

sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000]
high_sales = [amount for amount in sales if amount >= 20000]
print(high_sales)

# Q3. Convert sales into thousands
# Question: Given: sales = [10000, 25000, 50000, 75000, 100000]
# Convert every sales value into thousands.

sales = [10000, 25000, 50000, 75000, 100000]
sales_in_thousands = [amount / 1000 for amount in sales]
print(sales_in_thousands)

# Q4. Positive and negative values
# Question: Given: values = [10, -5, 20, -8, 0, 15, -2]
# Create separate lists containing positive values, negative values, and zero values.

values = [10, -5, 20, -8, 0, 15, -2]

positive_values = [value for value in values if value > 0]
negative_values = [value for value in values if value < 0]
zero_values = [value for value in values if value == 0]
print("Positive:", positive_values)
print("Negative:", negative_values)
print("Zero:", zero_values)

# Q5. Conditional classification
# Question: Given: sales = [12000, 25000, 8000, 45000, 18000]
# Create a new list classifying each transaction as "High" if it is at least ₹25,000, otherwise "Low".

sales = [12000, 25000, 8000, 45000, 18000]

classification = [
    "High" if amount >= 25000 else "Low"
    for amount in sales
]
print(classification)

# Q6. Clean employee names
# Question: Given: employees = [" rahul ", "PRIYA", " amit ", "NEHA "]
# Create a new list with extra spaces removed and names converted into title case.

employees = [" rahul ", "PRIYA", " amit ", "NEHA "]
clean_names = [name.strip().title() for name in employees]
print(clean_names)

# Q7. Dictionary comprehension
# Question: Given: products = {    "Laptop": 50000,    "Mouse": 500,    "Keyboard": 1500,    "Monitor": 12000}
# Create a new dictionary containing only products priced above ₹5,000.

products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Monitor": 12000
}

expensive_products = {
    product: price
    for product, price in products.items()
    if price > 5000
}

print(expensive_products)

# Q8. Set comprehension
# Question: Given: sales = [10000, 15000, 10000, 20000, 15000, 25000]
# Create a set containing unique sales values using set comprehension.

sales = [10000, 15000, 10000, 20000, 15000, 25000]
unique_sales = {amount for amount in sales}
print(unique_sales)

# Q9. Flatten a nested list
# Question: Given: monthly_sales = [    [10000, 12000, 15000],    [18000, 20000, 22000],    [25000, 28000, 30000]]
# Convert the nested list into a single list using nested list comprehension.

monthly_sales = [
    [10000, 12000, 15000],
    [18000, 20000, 22000],
    [25000, 28000, 30000]
]

all_sales = [
    amount
    for month in monthly_sales
    for amount in month
]
print(all_sales)

# Q10. Business transaction analysis
# Question: Given:
# transactions = [    
#                 {"id": 101, "amount": 12000, "status": "Completed"},    
#                 {"id": 102, "amount": 25000, "status": "Cancelled"},       
#                 {"id": 103, "amount": 18000, "status": "Completed"},    
#                 {"id": 104, "amount": 32000, "status": "Completed"},    
#                 {"id": 105, "amount": 15000, "status": "Pending"},    
#                 {"id": 106, "amount": 28000, "status": "Completed"},    
#                 {"id": 107, "amount": 9000, "status": "Cancelled"}
# ]

# Use list comprehensions to:
# - Extract completed transactions.
# - Extract their sales amounts.
# - Find completed transactions worth ₹20,000 or more.
# - Calculate total completed revenue.
# - Calculate average completed transaction value.

transactions = [
    {"id": 101, "amount": 12000, "status": "Completed"},
    {"id": 102, "amount": 25000, "status": "Cancelled"},
    {"id": 103, "amount": 18000, "status": "Completed"},
    {"id": 104, "amount": 32000, "status": "Completed"},
    {"id": 105, "amount": 15000, "status": "Pending"},
    {"id": 106, "amount": 28000, "status": "Completed"},
    {"id": 107, "amount": 9000, "status": "Cancelled"}
]

completed_transactions = [
    transaction
    for transaction in transactions
    if transaction["status"] == "Completed"
]

completed_sales = [
    transaction["amount"]
    for transaction in completed_transactions
]

high_value_sales = [
    transaction["amount"]
    for transaction in completed_transactions
    if transaction["amount"] >= 20000
]

total_revenue = sum(completed_sales)

average_revenue = (
    total_revenue / len(completed_sales)
    if completed_sales else 0
)

print("Completed Transactions:", completed_transactions)
print("Completed Sales:", completed_sales)
print("High-Value Sales:", high_value_sales)
print("Total Revenue:", total_revenue)
print("Average Revenue:", average_revenue)


