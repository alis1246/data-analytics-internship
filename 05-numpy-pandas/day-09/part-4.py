import numpy as np

# Add 100 to every element of the array [10, 20, 30, 40].

arr = np.array([10, 20, 30, 40])
result = arr + 100
print(result)

# Multiply every element of the array [5, 10, 15] by 3 using broadcasting.

arr = np.array([5, 10, 15])
result = arr * 3
print(result)

# Add [10, 20, 30] to every row of a 3x3 matrix.

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
result = matrix + np.array([10, 20, 30])
print(result)

# Add a different value to each row of a 3x3 matrix. Use the values 100, 200 and 300.

row_values = np.array([[100], [200], [300]])
result = matrix + row_values

print(result)

# Q5. Multiply each column of a 2x4 matrix by 2, 3, 4 and 5 respectively.

matrix = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80]
])
multipliers = np.array([2, 3, 4, 5])
result = matrix * multipliers

print(result)

# Q6. Subtract 500 from every element of a sales array.

sales = np.array([
    [2000, 3000, 4000],
    [5000, 6000, 7000]
])
result = sales - 500
print(result)

# Q7. Apply a 10% discount to each column of a 3x4 price matrix using broadcasting.

prices = np.array([
    [1000, 2000, 3000, 4000],
    [1500, 2500, 3500, 4500],
    [1200, 2200, 3200, 4200]
])
discount = np.array([0.10, 0.10, 0.10, 0.10])
result = prices * (1 - discount)
print(result)

# Q8. Add branch adjustments of 1000, 2000 and 3000 to the corresponding rows of a 3x4 matrix.

branch_adjustments = np.array([[1000], [2000], [3000]])
result = prices + branch_adjustments
print(result)

# Q9. Check whether shapes (3, 4) and (4,) are compatible for broadcasting.

a = np.ones((3, 4))
b = np.array([10, 20, 30, 40])
print("\nCompatible:", np.broadcast_shapes(a.shape, b.shape))

# Q10. Check whether shapes (3, 4) and (3,) are compatible. Explain why or why not.

a = np.ones((3, 4))
b = np.array([10, 20, 30])

try:
    result = a + b
    print(result)
except ValueError as error:
    print("\nBroadcasting failed:", error)


# A retail company has three branches selling four product categories. Its monthly sales are:
# import numpy as np
# sales = np.array([    [120000, 150000, 180000, 200000],    
#                       [100000, 130000, 160000, 190000],       
#                       [140000, 170000, 210000, 240000]
# ])

# The company has these business rules:
# - Each product category has a different growth adjustment: 5%, 8%, 10%, 12%.
# - Each branch receives an additional revenue adjustment of ₹5,000, ₹7,000 and ₹10,000 respectively.
# - The company then applies a 2% operational deduction to the adjusted revenue.

# Your tasks:
# 1. Apply the growth adjustment to each product category using broadcasting.
# 2. Add the branch-specific revenue adjustments.
# 3. Apply the 2% operational deduction.
# 4. Calculate total adjusted revenue for each branch.
# 5. Calculate total adjusted revenue for each product category.
# 6. Identify the highest adjusted revenue value.
# 7. Explain which broadcasting shapes you used and why they are compatible.

import numpy as np

sales = np.array([
    [120000, 150000, 180000, 200000],
    [100000, 130000, 160000, 190000],
    [140000, 170000, 210000, 240000]
])

growth_sales = np.array([1.05, 1.08, 1.10, 1.12])
sales_after_growth = sales * growth_sales

branch_adjustments = np.array([[5000], [7000], [10000]])
sales_after_branch_adj = sales_after_growth + branch_adjustments

final_adjusted_sales = sales_after_branch_adj * 0.98

total_branch_revenue = np.sum(final_adjusted_sales, axis=1)

total_category_revenue = np.sum(final_adjusted_sales, axis=0)

highest_adjusted_revenue = np.max(final_adjusted_sales)

print("Final adjusted sales matrix:",final_adjusted_sales)
print("Total adjusted revenue per branch:",total_branch_revenue)
print("Total adjusted revenue per product category:",total_category_revenue)
print("Highest single adjusted revenue value:",highest_adjusted_revenue)
