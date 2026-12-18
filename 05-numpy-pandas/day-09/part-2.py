# Q1. Create an array containing numbers 10 to 100 (step 10). Print the fourth element.
import numpy as np
arr = np.arange(10, 101, 10)

print(arr[3])

# Q2. Print the last three elements of the array.
print(arr[-3:])

# Q3. Reverse the array.
print(arr[::-1])

# Q4. Create a 3×3 array containing numbers 1 to 9. Extract the middle element.

import numpy as np
matrix = np.arange(1, 10).reshape(3, 3)

print(matrix[1, 1])

# Q5. Extract the second row.
print(matrix[1, :])

# Q6. Extract the first column.
print(matrix[:, 0])

# Q7. Extract the first two rows and last two columns.
print(matrix[0:2, 1:3])

# Q8. From an array [12, 45, 23, 67, 89, 34, 90], extract values greater than 50.
import numpy as np
values = np.array([12, 45, 23, 67, 89, 34, 90])

print(values[values > 50])

# Q9. Replace all values below 30 with zero.

values[values < 30] = 0
print(values)

# Q10. From the following array, extract values between 20 and 70 (exclusive).
import numpy as np
values = np.array([10, 20, 30, 40, 50, 60, 70, 80])

print(values[(values > 20) & (values < 70)])

# independent challenge
# 1. Display the sales of Branch 2 in Q3.
# 2. Extract all sales of Branch 4.
# 3. Extract Q1 sales for all branches.
# 4. Extract Q2 and Q3 sales for Branch 1 and Branch 3.
# 5. Find all sales greater than ₹18,000.
# 6. Find all sales below ₹15,000.
# 7. Count how many sales entries are greater than ₹20,000.
# 8. Replace all sales below ₹12,000 with ₹12,000.
# 9. Create a reversed copy of the original array.
# 10. Create a copy of the sales array and increase Branch 1's Q4 sales by 10%. Do not modify the original array.

import numpy as np

sales = np.array([
    [12000, 15000, 18000, 22000],  
    [10000, 14000, 16000, 19000],  
    [15000, 17000, 21000, 25000],  
    [11000, 13000, 17000, 20000]   
])

print("1. Branch 2 Q3 sales:", sales[1, 2])

print("2. Branch 4 all sales:", sales[3])

print("3. Q1 sales for all branches:", sales[:, 0])

print("4. Q2 & Q3 sales for Branch 1 & 3:\n", sales[[0, 2], 1:3])

print("5. Sales > 18,000:", sales[sales > 18000])

print("6. Sales < 15,000:", sales[sales < 15000])

count_gt_20k = np.sum(sales > 20000)
print("7. Count of sales > 20,000:", count_gt_20k)

sales_updated = sales.copy()
sales_updated[sales_updated < 12000] = 12000
print("8. Sales with values < 12,000 replaced:\n", sales_updated)

reversed_copy = sales[::-1, ::-1].copy()
print("9. Reversed copy:\n", reversed_copy)

sales_copy = sales.copy()
sales_copy[0, 3] = sales_copy[0, 3] * 1.10
print("10. Modified copy (Branch 1 Q4 +10%):\n", sales_copy)
print("Original array remains unchanged:\n", sales)





