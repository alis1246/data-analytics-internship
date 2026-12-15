# Q1. Basic function
# Question: Create a function named greet_analyst() that prints Welcome to Python Data Analytics! 
# Call the function three times.

def greet_analyst():
    print("Welcome to Python Data Analytics!")

greet_analyst()
greet_analyst()
greet_analyst()

# Q2. Profit calculation
# Question: Create a function calculate_profit(revenue, cost) that returns the profit. 
# Test it using revenue ₹1,50,000 and cost ₹95,000.

def calculate_profit(revenue, cost):
    profit = revenue - cost
    return profit

result = calculate_profit(150000, 95000)
print("Profit:", result)

# Q3. Average sales
# Question: Create a function that accepts a list of sales and returns the average sales value.

def calculate_average(sales):
    if len(sales) == 0:
        return None

    average = sum(sales) / len(sales)
    return average

sales = [12000, 15000, 18000, 11000, 20000]
print("Average Sales:", calculate_average(sales))

# Q4. Profit margin
# Question: Create a function that accepts revenue and cost and returns profit margin as a percentage. 
# Handle zero revenue.

def calculate_margin(revenue, cost):
    if revenue == 0:
        return 0

    profit = revenue - cost
    margin = (profit / revenue) * 100

    return margin

print("Profit Margin:", calculate_margin(150000, 95000), "%")
print("Profit Margin:", calculate_margin(0, 95000), "%")

# Q5. Default arguments
# Question: Create a function calculate_discount(price, discount_rate=10). 
# Calculate the final price using the default discount and then using a 25% discount.

def calculate_discount(price, discount_rate=10):
    discount = price * discount_rate / 100
    final_price = price - discount
    return final_price

print("Default Discount:", calculate_discount(1000))
print("25% Discount:", calculate_discount(1000, 25))

# Q6. Employee details
# Question: Create a function accepting employee name, department, and salary. 
# Call it using positional arguments and keyword arguments.

def employee_details(name, department, salary):
    print("Employee Name:", name)
    print("Department:", department)
    print("Salary:", salary)
    print()


# Positional 
employee_details("Rahul", "Sales", 35000)

# Keyword
employee_details(
    salary=42000,
    department="Marketing",
    name="Priya"
)

# Q7. Return multiple values
# Question: Create a function that accepts a sales list and returns total sales, average sales, 
# highest sale, and lowest sale. Use tuple unpacking.

def analyze_sales(sales):
    if len(sales) == 0:
        return None

    total = sum(sales)
    average = total / len(sales)
    highest = max(sales)
    lowest = min(sales)

    return total, average, highest, lowest

sales = [12000, 15000, 18000, 11000, 20000]

total, average, highest, lowest = analyze_sales(sales)

print("Total Sales:", total)
print("Average Sales:", average)
print("Highest Sale:", highest)
print("Lowest Sale:", lowest)

# Q8. Lambda function
# Question: Create lambda functions to calculate square, cube, profit, and classify sales as High or Low.

square = lambda number: number ** 2
cube = lambda number: number ** 3
calculate_profit = lambda revenue, cost: revenue - cost
classify_sales = lambda amount: "High" if amount >= 25000 else "Low"

print("Square:", square(5))
print("Cube:", cube(3))
print("Profit:", calculate_profit(100000, 65000))
print("Sales Classification:", classify_sales(30000))

# Q9. Department performance
# Question: Create a function that accepts a dictionary of department-wise revenue and returns the department with the highest revenue and its value.

def highest_revenue_department(department_revenue):
    if not department_revenue:
        return None

    department = max(
        department_revenue,
        key=department_revenue.get
    )
    
    revenue = department_revenue[department]
    return department, revenue

department_revenue = {
    "Sales": 250000,
    "Marketing": 180000,
    "Finance": 120000,
    "Operations": 150000
}

department, revenue = highest_revenue_department(department_revenue)

print("Highest Revenue Department:", department)
print("Revenue:", revenue)

# Q10. Mini business analysis
# Question: Create analyze_business() that accepts sales transactions and total cost. Return total revenue, average transaction value, highest transaction, lowest transaction, profit, and profit margin. Handle an empty sales list and non-positive revenue.

def analyze_business(sales, cost):

    if not sales:
        return "Error: Sales list cannot be empty."

    revenue = sum(sales)

    if revenue <= 0:
        return "Error: Revenue must be positive."

    average = revenue / len(sales)
    highest = max(sales)
    lowest = min(sales)

    profit = revenue - cost
    margin = (profit / revenue) * 100

    return {
        "Total Revenue": revenue,
        "Average Transaction": average,
        "Highest Transaction": highest,
        "Lowest Transaction": lowest,
        "Profit": profit,
        "Profit Margin": margin
    }


sales = [12000, 25000, 18000, 32000, 15000, 28000]
cost = 95000

result = analyze_business(sales, cost)

if isinstance(result, dict):
    for metric, value in result.items():
        print(metric, ":", value)
else:
    print(result)