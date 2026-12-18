import pandas as pd

df = pd.read_csv("datasets/raw/employee_performance.csv")

# Q1. Display the first five rows of the dataset.
print("\nFirst Five Rows")
print(df.head())

# Q2. Create a new column named UpdatedSalary by increasing every employee's salary by 10% using apply().
print("\nUpdated Salary")

df["UpdatedSalary"] = df["Salary"].apply(
    lambda salary: salary * 1.10
)
print(df[["Name", "Salary", "UpdatedSalary"]])

# Q3. Create a SalaryCategory column using apply().
# Salary >= 60000: High
# Salary >= 40000: Medium
# Otherwise: Low
print("\nSalary Categories")

def salary_category(salary):
    if salary >= 60000:
        return "High"
    elif salary >= 40000:
        return "Medium"
    else:
        return "Low"
    
df["SalaryCategory"] = df["Salary"].apply(salary_category)
print(df[["Name", "Salary", "SalaryCategory"]])

# Q4. Calculate employee bonuses using apply() with axis=1.
# Excellent: 20% of salary
# Good: 10% of salary
# Average: 5% of salary
# Poor: 2% of salary
print("\nEmployee Bonuses")

def calculate_bonus(row):
    if row["Performance"] == "Excellent":
        return row["Salary"] * 0.20
    elif row["Performance"] == "Good":
        return row["Salary"] * 0.10
    elif row["Performance"] == "Average":
        return row["Salary"] * 0.05
    else:
        return row["Salary"] * 0.02

df["Bonus"] = df.apply(calculate_bonus, axis=1)
print(df[["Name", "Salary", "Performance", "Bonus"]])

# Q5. Convert Performance categories into numerical scores using map().
# Excellent: 4, Good: 3, Average: 2, Poor: 1
print("\nPerformance Scores")

performance_mapping = {
    "Excellent": 4,
    "Good": 3,
    "Average": 2,
    "Poor": 1
}
df["PerformanceScore"] = df["Performance"].map(performance_mapping)
print(df[["Name", "Performance", "PerformanceScore"]])

# Q6. Convert Department values using map().
# IT: Information Technology
# HR: Human Resources
# Finance: Finance Department
print("\nDepartment Mapping")

department_mapping = {
    "IT": "Information Technology",
    "HR": "Human Resources",
    "Finance": "Finance Department"
}
df["DepartmentFull"] = df["Department"].map(department_mapping)
print(df[["Name", "Department", "DepartmentFull"]])

# Q7. Create a new column named ExperienceLevel using map().
# 0-2 years: Beginner
# 3-5 years: Intermediate
# More than 5 years: Experienced
print("\nExperience Levels")

def experience_level(years):
    if years <= 2:
        return "Beginner"
    elif years <= 5:
        return "Intermediate"
    else:
        return "Experienced"

df["ExperienceLevel"] = df["Experience"].map(experience_level)
print(df[["Name", "Experience", "ExperienceLevel"]])

# Q8. Replace IT with Information Technology and HR with Human Resources in the Department column.
print("\nReplace Department Values")

df["Department"] = df["Department"].replace({
    "IT": "Information Technology",
    "HR": "Human Resources"
})
print(df[["Name", "Department"]])

# Q9. Replace Excellent with Outstanding and Poor with Needs Improvement in Performance.
print("\nReplace Performance Values")

df["Performance"] = df["Performance"].replace({
    "Excellent": "Outstanding",
    "Poor": "Needs Improvement"
})
print(df[["Name", "Performance"]])

# Q10. Create a new column named CityCode by mapping Vadodara to VAD, Ahmedabad to AHD
# and Surat to SRT. Display Name, City and CityCode.
print("\nCity Codes")

city_mapping = {
    "Vadodara": "VAD",
    "Ahmedabad": "AHD",
    "Surat": "SRT"
}
df["CityCode"] = df["City"].map(city_mapping)
print(df[["Name", "City", "CityCode"]])

# independent challenge
# Using employee_performance.csv:
# 1. Create a new column ExperienceBonus:
# - Experience of 1–2 years: 5% of salary.
# - Experience of 3–5 years: 10% of salary.
# - Experience above 5 years: 15% of salary.
# 2. Use apply() to calculate the bonus.
# 3. Create a PerformanceRank column using map():
# - Excellent = 4
# - Good = 3
# - Average = 2
# - Poor = 1
# 4. Use replace() to standardize the city names:
# - Vadodara → Baroda
# - Ahmedabad → Amdavad
# - Surat → SMC
# 5. Create TotalCompensation by adding Salary and ExperienceBonus.
# 6. Identify the employee with the highest TotalCompensation.
# 7. Display the final DataFrame with:
# - Name
# - Department
# - Experience
# - Performance
# - PerformanceRank
# - Salary
# - ExperienceBonus
# - TotalCompensation
# Your goal: Use all three methods correctly, not just produce the final output.

import pandas as pd

df = pd.read_csv(r'datasets\raw\employee_performance.csv')

# 1 & 2. Create ExperienceBonus using apply()
def calculate_bonus(row):
    exp = row['Experience']
    salary = row['Salary']
    if 1 <= exp <= 2:
        return salary * 0.05
    elif 3 <= exp <= 5:
        return salary * 0.10
    elif exp > 5:
        return salary * 0.15
    else:
        return 0

df['ExperienceBonus'] = df.apply(calculate_bonus, axis=1)

# 3. Create PerformanceRank column using map()
rank_mapping = {
    'Excellent': 4,
    'Good': 3,
    'Average': 2,
    'Poor': 1
}
df['PerformanceRank'] = df['Performance'].map(rank_mapping)

# 4. Use replace() to standardize city names
city_mapping = {
    'Vadodara': 'Baroda',
    'Ahmedabad': 'Amdavad',
    'Surat': 'SMC'
}
df['City'] = df['City'].replace(city_mapping)

# 5. Create TotalCompensation by adding Salary and ExperienceBonus
df['TotalCompensation'] = df['Salary'] + df['ExperienceBonus']

# 6. Identify the employee with the highest TotalCompensation
highest_paid_employee = df.loc[df['TotalCompensation'].idxmax()]
print("Employee with the highest TotalCompensation:")
print(highest_paid_employee)
print("\n" + "="*50 + "\n")

# 7. Display the final DataFrame with specific columns
final_columns = [
    'Name',
    'Department',
    'Experience',
    'Performance',
    'PerformanceRank',
    'Salary',
    'ExperienceBonus',
    'TotalCompensation'
]
final_df = df[final_columns]
print("Final DataFrame:")
print(final_df)


