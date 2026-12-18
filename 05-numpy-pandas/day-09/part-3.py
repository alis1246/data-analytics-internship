import numpy as np

# Q1. Create an array containing numbers 1 to 12. Reshape it into 3 rows and 4 columns.

arr = np.arange(1, 13)
result = arr.reshape(3, 4)
print(result)

# Q2. Reshape the same array into 4 rows and 3 columns.

result = arr.reshape(4, 3)
print(result)

# Q3. Reshape the array into 2 rows using -1 to automatically calculate the number of columns.

result = arr.reshape(2, -1)
print(result)

# Q4. Convert the array into a 3D array with dimensions (2, 2, 3).

result = arr.reshape(2, 2, 3)
print(result)

# Q5. Create a 3x4 matrix and convert it into 1D using flatten().

matrix = np.arange(1, 13).reshape(3, 4)
result = matrix.flatten()
print(result)

# Q6. Convert the same matrix into 1D using ravel().

result = matrix.ravel()
print(result)

# Q7. Create a 2x3 matrix and reshape it into 3x2. Display the new shape.

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
result = matrix.reshape(3, 2)
print(result)
print("Shape:", result.shape)

# Q8. Create an array of 24 elements. Reshape it into 2 years, 3 branches and 4 quarters.

sales = np.arange(1, 25)
result = sales.reshape(2, 3, 4)
print(result)

# Q9. Create a 4x3 sales matrix. Calculate total sales for each branch using axis=1.

sales = np.array([
    [12000, 15000, 18000],
    [14000, 16000, 19000],
    [11000, 13000, 17000],
    [20000, 22000, 25000]
])
branch_totals = sales.sum(axis=1)
print("\nBranch totals:", branch_totals)

# Q10. Calculate total sales for each day using axis=0 on the same matrix.

daily_totals = sales.sum(axis=0)
print("\nDaily totals:", daily_totals)

# INDEPENDENT ASSIGNMENT

import numpy as np

# Create a dataset of 30 sales values. Reshape it into 5 branches and 6 months.
monthly_sales = np.arange(1000, 31000, 1000)
sales_data = monthly_sales.reshape(5, 6)
print("\nMonthly sales:\n", sales_data)

# Calculate total sales for each branch.
branch_total = sales_data.sum(axis=1)
print("\nBranch totals:", branch_total)

# Calculate total sales for each month.
month_total = sales_data.sum(axis=0)
print("\nMonthly totals:", month_total)

# Reshape the 30 values into 2 years, 5 branches and 3 periods per year.
yearly_sales = monthly_sales.reshape(2, 5, 3)
print("\nYearly sales:\n", yearly_sales)

# Flatten the 3D array into a 1D array.
flat_sales = yearly_sales.flatten()
print("\nFlattened sales:", flat_sales)


