# Q1. List operations

# Create a list containing monthly sales: [12000, 15000, 18000, 11000, 20000]
# - Print the first and last elements.
# - Add 25000 using append().
# - Remove 15000.
# - Sort the list.
# - Print the final list.

sales = [12000, 15000, 18000, 11000, 20000]

print("First element:", sales[0])
print("Last element:", sales[-1])

sales.append(25000)
sales.remove(15000)
sales.sort()

print("Final list:", sales)

# Q2. List slicing

# Given: sales = [10000, 12000, 14000, 16000, 18000, 20000, 22000]
# Extract:
# - First three elements.
# - Last three elements.
# - Elements from index 2 to 5.
# - Every alternate element.
# - The reversed list.

sales = [10000, 12000, 14000, 16000, 18000, 20000, 22000]

print("First three:", sales[:3])
print("Last three:", sales[-3:])
print("Index 2 to 5:", sales[2:5])
print("Alternate elements:", sales[::2])
print("Reversed list:", sales[::-1])

# Q3. Tuple analysis

# Create a tuple containing quarterly revenue: quarterly_revenue = (150000, 180000, 165000, 210000)
# - Print the second quarter's revenue.
# - Calculate total revenue.
# - Calculate average revenue.
# - Find the highest and lowest revenue.
# - Explain why a tuple is suitable here.

quarterly_revenue = (150000, 180000, 165000, 210000)

total_revenue = sum(quarterly_revenue)
average_revenue = total_revenue / len(quarterly_revenue)

print("Second Quarter:", quarterly_revenue[1])
print("Total Revenue:", total_revenue)
print("Average Revenue:", average_revenue)
print("Highest Revenue:", max(quarterly_revenue))
print("Lowest Revenue:", min(quarterly_revenue))

# Q4. Tuple unpacking

# Create a tuple: employee = ("Amit", 26, "Finance", 45000)
# Unpack it into four variables and print each variable separately.

employee = ("Amit", 26, "Finance", 45000)

name, age, department, salary = employee

print("Name:", name)
print("Age:", age)
print("Department:", department)
print("Salary:", salary)

# Q5. Dictionary operations

# Create a dictionary containing an employee's name, age, department, and salary.
# - Access the employee's name.
# - Update the salary.
# - Add an experience field.
# - Remove the age field.
# - Print all key-value pairs.

employee = {
    "name": "Rahul",
    "age": 25,
    "department": "Sales",
    "salary": 35000
}

print("Employee Name:", employee["name"])

employee["salary"] = 40000
employee["experience"] = 3

employee.pop("age")

for key, value in employee.items():
    print(key, ":", value)
    
# Q6. Department-wise revenue

# Create:
# department_revenue = {    "Sales": 250000,    "Marketing": 180000,    "Finance": 120000,    "Operations": 150000}
# Calculate:
# - Total revenue.
# - Average revenue.
# - Department with the highest revenue.
# - Department with the lowest revenue.

department_revenue = {
    "Sales": 250000,
    "Marketing": 180000,
    "Finance": 120000,
    "Operations": 150000
}

total_revenue = sum(department_revenue.values())
average_revenue = total_revenue / len(department_revenue)

highest_department = max(department_revenue, key=department_revenue.get)
lowest_department = min(department_revenue, key=department_revenue.get)

print("Total Revenue:", total_revenue)
print("Average Revenue:", average_revenue)
print("Highest Revenue Department:", highest_department)
print("Lowest Revenue Department:", lowest_department)

# Q7. Nested dictionaries

# Create a dictionary containing three employees, each with:
# - Employee ID
# - Name
# - Department
# - Salary
# Print the name and salary of each employee using a loop.
employees = {
    "E101": {
        "name": "Rahul",
        "department": "Sales",
        "salary": 35000
    },
    "E102": {
        "name": "Priya",
        "department": "Marketing",
        "salary": 42000
    },
    "E103": {
        "name": "Amit",
        "department": "Finance",
        "salary": 40000
    }
}

for employee_id, details in employees.items():
    print("Employee ID:", employee_id)
    print("Name:", details["name"])
    print("Salary:", details["salary"])
    print()
    
# Q8. Unique values using sets

# Given: customer_ids = [101, 102, 103, 101, 104, 102, 105, 103, 106]
# - Convert the list into a set.
# - Print the unique customer IDs.
# - Count the number of unique customers.
# - Add customer ID 107.

customer_ids = [101, 102, 103, 101, 104, 102, 105, 103, 106]

unique_customers = set(customer_ids)

print("Unique Customers:", unique_customers)
print("Number of Unique Customers:", len(unique_customers))

unique_customers.add(107)

print("Updated Set:", unique_customers)

# Q9. Set operations

# Given: online_customers = {101, 102, 103, 104, 105}, offline_customers = {103, 104, 105, 106, 107}
# Find:
# - All unique customers.
# - Customers using both channels.
# - Customers using only online channels.
# - Customers using only one of the two channels.

online_customers = {101, 102, 103, 104, 105}
offline_customers = {103, 104, 105, 106, 107}

all_customers = online_customers | offline_customers

both_channels = online_customers & offline_customers

only_online = online_customers - offline_customers

only_one_channel = online_customers ^ offline_customers

print("All Customers:", all_customers)
print("Both Channels:", both_channels)
print("Only Online:", only_online)
print("Only One Channel:", only_one_channel)

# Q10. Business data analysis

# Given:
# transactions = [    {"id": 101, "department": "Sales", "amount": 25000},    
#                     {"id": 102, "department": "Marketing", "amount": 18000},    
#                     {"id": 103, "department": "Sales", "amount": 32000},    
#                     {"id": 104, "department": "Finance", "amount": 12000},    
#                     {"id": 105, "department": "Marketing", "amount": 22000},    
#                     {"id": 106, "department": "Sales", "amount": 15000}]
# Calculate:
# - Total transaction value.
# - Number of transactions.
# - Average transaction value.
# - Total revenue for each department.
# - Number of unique departments.
# Use lists, dictionaries, sets, and loops.

transactions = [
    {"id": 101, "department": "Sales", "amount": 25000},
    {"id": 102, "department": "Marketing", "amount": 18000},
    {"id": 103, "department": "Sales", "amount": 32000},
    {"id": 104, "department": "Finance", "amount": 12000},
    {"id": 105, "department": "Marketing", "amount": 22000},
    {"id": 106, "department": "Sales", "amount": 15000}
]

total_value = 0
department_revenue = {}
unique_departments = set()

for transaction in transactions:

    amount = transaction["amount"]
    department = transaction["department"]

    total_value += amount

    if department not in department_revenue:
        department_revenue[department] = 0

    department_revenue[department] += amount

    unique_departments.add(department)

number_of_transactions = len(transactions)
average_value = total_value / number_of_transactions

print("Total Transaction Value:", total_value)
print("Number of Transactions:", number_of_transactions)
print("Average Transaction Value:", average_value)

print("\nDepartment-wise Revenue:")

for department, revenue in department_revenue.items():
    print(department, ":", revenue)

print("\nUnique Departments:", len(unique_departments))
print("Department Names:", unique_departments)