# Q1. Import NumPy using the standard alias and create an array containing the numbers 10, 20, 30, 40 and 50.
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print(numbers)

# Q2. Create a NumPy array containing five zeros.
import numpy as np

zeros = np.zeros(5)
print(zeros)

# Q3. Create an array containing all even numbers from 2 to 20 using np.arange().
import numpy as np

even_numbers = np.arange(2, 21, 2)
print(even_numbers)

# Q4. Create an array containing six equally spaced values between 0 and 50 using np.linspace().
import numpy as np

numbers = np.linspace(0, 50, 6)
print(numbers)

# Q5. Create a 2D array representing sales of three branches over two months. Use these values:
# - Branch A: 10000, 15000
# - Branch B: 12000, 18000
# - Branch C: 14000, 20000
import numpy as np

sales = np.array([
    [10000, 15000],
    [12000, 18000],
    [14000, 20000]
])
print(sales)

# Q6. Find the dimensions, shape and total number of elements in the array from Q5.

print("Dimensions:", sales.ndim)
print("Shape:", sales.shape)
print("Total Elements:", sales.size)

# Q7. Create a 3D array containing two matrices, each having two rows and three columns.
import numpy as np
data = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(data)
print("Shape:", data.shape)
print("Dimensions:", data.ndim)

# Q8. Create a NumPy array containing 10, 20, 30 and explicitly set its data type to float.
import numpy as np
numbers = np.array([10, 20, 30], dtype=float)

print(numbers)
print(numbers.dtype)

# Q9. Convert the following floating-point array into integers.
import numpy as np

prices = np.array([10.5, 20.8, 30.9, 40.2])
integer_prices = prices.astype(int)
print(integer_prices)

# Q10. A company stores sales data for four cities over three months. Create a 2D NumPy array with the following data and display its shape, dimensions and data type.
# City	    January   February   March
# Vadodara	 25000	   28000	 30000
# Ahmedabad	 35000	   38000	 42000
# Surat	     22000	   26000	 29000
# Rajkot	 18000	   21000	 24000
import numpy as np
city_sales = np.array([
    [25000, 28000, 30000],
    [35000, 38000, 42000],
    [22000, 26000, 29000],
    [18000, 21000, 24000]
])

print(city_sales)

print("Shape:", city_sales.shape)
print("Dimensions:", city_sales.ndim)
print("Data Type:", city_sales.dtype)

# Your assignment:
# 1. Create a 1D array containing daily sales for seven days.
# 2. Create a 2D array containing sales for four branches over three months.
# 3. Create a 3D array containing sales for two years, three branches and four quarters.
# 4. Display ndim, shape, size and dtype for all three arrays.
# 5. Create arrays using zeros(), ones(), arange() and linspace().
# 6. Convert a floating-point array into integers and explain what happens to decimal values.

import numpy as np

daily_sales = np.array([1450.50, 1620.00, 1380.75, 1910.25, 2100.00, 2450.80, 1890.40])
print("1. 1D Daily Sales Array:\n", daily_sales, "\n")

branch_monthly_sales = np.array([
    [42000, 45000, 48000],  
    [38000, 39500, 41000],  
    [51000, 53000, 52500],  
    [29000, 31500, 33000]   
])
print("2. 2D Branch Monthly Sales Array:\n", branch_monthly_sales, "\n")

yearly_sales = np.array([
    # Year 1
    [
        [12000, 14000, 13500, 16000], 
        [10500, 11000, 12000, 13000],  
        [15000, 16500, 17000, 19000]   
    ],
    # Year 2
    [
        [13000, 15000, 14500, 17500],  
        [11500, 12000, 13500, 14500],  
        [16000, 18000, 18500, 21000]   
    ]
])
print("3. 3D Yearly Sales Array:\n", yearly_sales, "\n")

arrays = [
    ("1D Daily Sales", daily_sales),
    ("2D Branch Monthly Sales", branch_monthly_sales),
    ("3D Yearly Sales", yearly_sales)
]

print("4. Array Attributes:")
for name, arr in arrays:
    print(f"--- {name} ---")
    print(f"ndim (Dimensions): {arr.ndim}")
    print(f"shape (Rows/Cols): {arr.shape}")
    print(f"size (Total items): {arr.size}")
    print(f"dtype (Data type):  {arr.dtype}\n")

zeros_arr = np.zeros((2, 4))          
ones_arr = np.ones((3, 3))            
arange_arr = np.arange(5, 30, 5)      
linspace_arr = np.linspace(0, 100, 5) 

print("5. Special Arrays:")
print("zeros():\n", zeros_arr)
print("ones():\n", ones_arr)
print("arange():", arange_arr)
print("linspace():", linspace_arr, "\n")

int_daily_sales = daily_sales.astype(int)
print("6. Converted Integer Array:\n", int_daily_sales)



