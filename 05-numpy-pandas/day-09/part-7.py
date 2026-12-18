import pandas as pd
import numpy as np

# Q1. Create a Series containing monthly sales of 10000, 15000, 20000 and 25000.
monthly_sales = pd.Series([10000, 15000, 20000, 25000])

print(monthly_sales)


# Q2. Create a Series with custom indexes representing four months.
monthly_sales = pd.Series(
    [12000, 15000, 18000, 22000],
    index=["January", "February", "March", "April"]
)

print(monthly_sales)


# Q3. Calculate total, average, minimum and maximum values of a sales Series.
sales = pd.Series([12000, 15000, 18000, 22000, 25000])

print("Total:", sales.sum())
print("Average:", sales.mean())
print("Minimum:", sales.min())
print("Maximum:", sales.max())


# Q4. Create an employee DataFrame using a dictionary.
employees = {
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["Sales", "IT", "HR"],
    "Salary": [30000, 45000, 35000]
}

df = pd.DataFrame(employees)
print(df)


# Q5. Create a DataFrame from a list of dictionaries.
employees = [
    {"Name": "Amit", "Age": 25, "Salary": 30000},
    {"Name": "Rahul", "Age": 28, "Salary": 45000},
    {"Name": "Priya", "Age": 26, "Salary": 35000}
]

df = pd.DataFrame(employees)
print(df)


# Q6. Create a DataFrame from a NumPy array with custom row and column labels.
data = np.array([
    [10000, 15000],
    [12000, 18000],
    [14000, 20000]
])

df = pd.DataFrame(
    data,
    index=["Branch A", "Branch B", "Branch C"],
    columns=["January", "February"]
)

print(df)


# Q7. Find the number of rows, columns and total elements in an employee DataFrame.
df = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Salary": [30000, 45000, 35000, 40000],
    "Experience": [2, 4, 3, 5]
})

print("Shape:", df.shape)
print("Dimensions:", df.ndim)
print("Elements:", df.size)


# Q8. Display the column names, row indexes and data types of a DataFrame.
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [50000, 20000, 15000],
    "Available": [True, False, True]
})

print("Columns:", df.columns)
print("Index:", df.index)
print("Data Types:")
print(df.dtypes)


# Q9. Create a sales DataFrame and calculate a 10% increase in all numerical sales values.
sales = pd.DataFrame({
    "January": [10000, 15000, 20000],
    "February": [12000, 18000, 22000],
    "March": [14000, 19000, 25000]
})

increased_sales = sales * 1.10
print(increased_sales)


# Q10. Create a DataFrame and identify the type returned by single and double column selection.
df = pd.DataFrame({
    "Employee": ["Amit", "Rahul", "Priya"],
    "Salary": [30000, 45000, 35000],
    "Department": ["Sales", "IT", "HR"]
})

single_column = df["Salary"]
multiple_column_selection = df[["Salary"]]
print("Single Column:", type(single_column))
print("Double Brackets:", type(multiple_column_selection))

# independent challenge
# Complete these tasks:
# 1. Display the complete DataFrame.
# 2. Identify its number of rows, columns, dimensions and total elements.
# 3. Display all column names and their data types.
# 4. Calculate the average salary of all employees.
# 5. Calculate the total salary expenditure.
# 6. Calculate the average performance score.
# 7. Create a new Series containing employee names with their performance scores as the index.
# 8. Create a new DataFrame containing only employee names, departments and salaries.
# 9. Increase every employee's salary by 8% and store the result in a new DataFrame.
# 10. Explain the difference between a Series and a DataFrame using this dataset.

import pandas as pd

# Initial Setup: Create the DataFrame
employee_data = {
    'Employee_ID': [101, 102, 103, 104, 105, 106],
    'Employee': ['Amit', 'Rahul', 'Priya', 'Neha', 'Karan', 'Sneha'],
    'Department': ['Sales', 'IT', 'HR', 'Sales', 'IT', 'HR'],
    'Salary': [35000, 50000, 40000, 45000, 60000, 38000],
    'Experience': [2, 5, 3, 4, 7, 2],
    'Performance_Score': [78, 92, 85, 88, 95, 80]
}

df = pd.DataFrame(employee_data)

# 1. Display the complete DataFrame
print("Complete DataFrame")
print(df, "\n")

# 2. Identify its number of rows, columns, dimensions and total elements
print("Shape, Dimensions, and Size")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("Dimensions:", df.ndim)
print("Total elements:", df.size, "\n")

# 3. Display all column names and their data types
print("Column Names and Data Types")
print(df.dtypes, "\n")

# 4. Calculate the average salary of all employees
print("Average Salary")
avg_salary = df['Salary'].mean()
print(f"Average Salary: {avg_salary:.2f}\n")

# 5. Calculate the total salary expenditure
print("Total Salary Expenditure")
total_salary = df['Salary'].sum()
print(f"Total Salary Expenditure: {total_salary}\n")

# 6. Calculate the average performance score
print("Average Performance Score")
avg_score = df['Performance_Score'].mean()
print(f"Average Performance Score: {avg_score:.2f}\n")

# 7. Create a new Series containing employee names with their performance scores as the index
print("Employee Series with Performance Score Index")
emp_series = pd.Series(df['Employee'].values, index=df['Performance_Score'])
print(emp_series, "\n")

# 8. Create a new DataFrame containing only employee names, departments and salaries
print("New DataFrame (Name, Department, Salary)")
new_df = df[['Employee', 'Department', 'Salary']]
print(new_df, "\n")

# 9. Increase every employee's salary by 8% and store the result in a new DataFrame
print("New DataFrame with 8% Salary Increase")
df_updated = df.copy()
df_updated['Salary'] = df_updated['Salary'] * 1.08
print(df_updated, "\n")

print("Series vs DataFrame Explanation")
print(
    "A Series is a 1-dimensional array holding a single column of data with an index "
    "(e.g., df['Employee'] or emp_series from task 7).\n"
    "A DataFrame is a 2-dimensional table with rows and multiple columns "
    "(e.g., the complete 'df' table containing IDs, names, departments, and salaries)."
) 





