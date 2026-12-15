# Q1. Create a text file
# Create employee.txt and write your name, department, and employee ID into it.

with open("employee.txt", "w") as file:

    file.write("Name: Rahul\n")
    file.write("Department: Analytics\n")
    file.write("Employee ID: 101\n")
    
# Q2. Read a file
# Read and display the complete contents of employee.txt.

with open("employee.txt", "r") as file:
    content = file.read()

print(content)

# Q3. Read lines separately
# Read employee.txt using readlines() and display each line separately.

with open("employee.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    print(line.strip())

# Q4. Append content
# Add the following information to employee.txt without deleting its existing contents:
# Experience: 1 year
# Status: Active

with open("employee.txt", "a") as file:

    file.write("Experience: 1 year\n")
    file.write("Status: Active\n")

# Q5. Count lines in a file
# Read employee.txt and calculate the total number of lines.

with open("employee.txt", "r") as file:
    lines = file.readlines()

print("Total Lines:", len(lines))

# Q6. Handle missing files
# Attempt to read customer_data.txt. If it doesn't exist, display an appropriate message

try:
    with open("customer_data.txt", "r") as file:
        content = file.read()

    print(content)

except FileNotFoundError:
    print("Customer data file not found.")

# Q7. Create a sales summary file
# Given the following data, calculate total revenue and write it into sales_summary.txt.
# sales = [12000, 18000, 25000, 15000, 30000]

sales = [12000, 18000, 25000, 15000, 30000]

total_revenue = sum(sales)

with open("sales_summary.txt", "w") as file:
    file.write(f"Total Revenue: Rs. {total_revenue}\n")

print("Summary saved.")

# Q8. Create a folder and file
# Create a folder called reports and save a file named analysis.txt inside it.

from pathlib import Path

folder = Path("reports")

folder.mkdir(exist_ok=True)

file_path = folder / "analysis.txt"

with open(file_path, "w") as file:
    file.write("Data analysis completed.")

print("File created successfully.")

# Q9. Copy file contents
# Read the contents of employee.txt and write the same contents into employee_backup.txt.

with open("employee.txt", "r") as source:
    content = source.read()

with open("employee_backup.txt", "w") as destination:
    destination.write(content)

print("Backup created successfully.")

# Q10. Independent challenge – Automated sales report
# Given:
# sales_data = {    "January": 45000,    
#                   "February": 60000,      
#                   "March": 75000,    
#                   "April": 55000,    
#                   "May": 90000
# }

# Write a program that:
# 1. Calculates total revenue.
# 2. Calculates average revenue.
# 3. Finds the highest and lowest revenue months.
# 4. Creates a reports folder.
# 5. Saves all results in reports/sales_analysis.txt.
# 6. Uses with open() for file handling.

from pathlib import Path

sales_data = {
    "January": 45000,
    "February": 60000,
    "March": 75000,
    "April": 55000,
    "May": 90000
}

total_revenue = sum(sales_data.values())

average_revenue = total_revenue / len(sales_data)

highest_month = max(sales_data, key=sales_data.get)

lowest_month = min(sales_data, key=sales_data.get)

reports_folder = Path("reports")
reports_folder.mkdir(exist_ok=True)

file_path = reports_folder / "sales_analysis.txt"

with open(file_path, "w") as file:

    file.write("SALES ANALYSIS REPORT\n\n")

    for month, revenue in sales_data.items():
        file.write(f"{month}: Rs. {revenue}\n")

    file.write("\nANALYSIS SUMMARY\n\n")
    file.write(f"Total Revenue: Rs. {total_revenue}\n")
    file.write(f"Average Revenue: Rs. {average_revenue:.2f}\n")
    file.write(f"Highest Revenue Month: {highest_month}\n")
    file.write(f"Lowest Revenue Month: {lowest_month}\n")

print("Report generated at:", file_path)



