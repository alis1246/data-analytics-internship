# Q1. Safe division
# Write a program that divides two numbers and handles division by zero.

num1 = 100
num2 = 0

try:
    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

# Q2. Valid number conversion
# Convert the string "25000" into an integer. Handle invalid conversions.

sales = "25000"

try:
    sales = int(sales)
    print("Sales:", sales)

except ValueError:
    print("Invalid sales value.")

# Q3. Handle invalid input
# Convert "ABC" into a float and handle the exception.

value = "ABC"

try:
    number = float(value)
    print(number)

except ValueError as error:
    print("Conversion failed:", error)
    
# Q4. Handle missing dictionary keys
# Given the following dictionary, safely access the employee's department using exception handling.

employee = {
    "id": 101,
    "name": "Rahul"
}

try:
    print(employee["department"])

except KeyError:
    print("Department information is missing.")

# Q5. Handle invalid list indexes
# Access the fifth element of this list and handle the exception.
# sales = [10000, 20000, 30000]

sales = [10000, 20000, 30000]

try:
    print(sales[4])

except IndexError:
    print("Requested index does not exist.")
    
# Q6. Use try, except, and else
# Calculate the profit from revenue of ₹80,000 and cost of ₹55,000. Display a success message using else.
    
revenue = 80000
cost = 55000

try:
    profit = revenue - cost

except TypeError:
    print("Invalid calculation.")

else:
    print("Profit:", profit)
    print("Calculation successful.")

# Q7. Use finally
# Write a program that attempts to convert "15000" into an integer 
# and displays "Process completed" regardless of the result.
    
value = "15000"

try:
    sales = int(value)
    print("Sales:", sales)

except ValueError:
    print("Invalid value.")

finally:
    print("Process completed.")  
    
# Q8. Raise an exception
# Create a function that accepts a sales amount. Raise a ValueError if the amount is negative.  
    
def validate_sales(sales):

    if sales < 0:
        raise ValueError("Sales cannot be negative.")

    return "Valid sales amount."


print(validate_sales(25000))

# Q9. Process valid sales records
# Given this list, calculate total valid sales while skipping invalid values.
# sales = ["10000", "20000", "N/A", "15000", None, "25000"]

sales = ["10000", "20000", "N/A", "15000", None, "25000"]

valid_sales = []
invalid_values = []

for value in sales:

    try:
        amount = float(value)
        valid_sales.append(amount)

    except (ValueError, TypeError):
        invalid_values.append(value)

print("Valid Sales:", valid_sales)
print("Total Sales:", sum(valid_sales))
print("Invalid Values:", invalid_values)

# Q10. Independent business analysis challenge
# You receive the following transaction records:
# transactions = [    {"id": 1, "amount": "12000"},    
#                     {"id": 2, "amount": "25000"},    
#                     {"id": 3, "amount": "N/A"},      
#                     {"id": 4, "amount": "18000"},    
#                     {"id": 5, "amount": None},    
#                     {"id": 6, "amount": "35000"},    
#                     {"id": 7, "amount": "-5000"}
# ]

# Write a program that:
# 1. Converts valid amounts into numbers.
# 2. Rejects invalid and negative amounts.
# 3. Stores invalid transaction IDs.
# 4. Calculates total valid revenue.
# 5. Calculates average valid transaction amount.
# 6. Displays the highest valid transaction.

transactions = [
    {"id": 1, "amount": "12000"},
    {"id": 2, "amount": "25000"},
    {"id": 3, "amount": "N/A"},
    {"id": 4, "amount": "18000"},
    {"id": 5, "amount": None},
    {"id": 6, "amount": "35000"},
    {"id": 7, "amount": "-5000"}
]

valid_amounts = []
invalid_ids = []

for transaction in transactions:

    try:
        amount = float(transaction["amount"])

        if amount < 0:
            raise ValueError("Negative transaction amount")

        valid_amounts.append(amount)

    except (ValueError, TypeError):
        invalid_ids.append(transaction["id"])

if valid_amounts:

    total_revenue = sum(valid_amounts)
    average_amount = total_revenue / len(valid_amounts)
    highest_transaction = max(valid_amounts)

    print("Valid Transactions:", valid_amounts)
    print("Total Revenue:", total_revenue)
    print("Average Transaction:", average_amount)
    print("Highest Transaction:", highest_transaction)
    print("Invalid Transaction IDs:", invalid_ids)

else:
    print("No valid transactions available.")
    
