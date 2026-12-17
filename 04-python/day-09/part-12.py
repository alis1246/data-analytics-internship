import pandas as pd

data = {
    "Employee": ["Amit", "Riya", "Karan", "Neha", "Jay",
                 "Priya", "Rahul", "Sneha", "Vikas", "Anjali"],
    "Department": ["IT", "HR", "IT", "Finance", "HR",
                   "Finance", "IT", "HR", "Finance", "IT"],
    "Salary": [45000, 60000, 55000, 75000, 40000,
               70000, 50000, 65000, 72000, 48000],
    "Performance": [85, 95, 80, 90, 75, 90, 88, 95, 82, 85],
    "Experience": [2, 5, 4, 8, 1, 7, 3, 6, 9, 2]
}

df = pd.DataFrame(data)

# Q1. Sort employees by salary in ascending order.
print(df.sort_values(by="Salary"))

# Q2. Sort employees by salary in descending order.
print(df.sort_values(by="Salary", ascending=False))

# Q3. Sort employees by Department alphabetically and Salary descending.
print(
    df.sort_values(
        by=["Department", "Salary"],
        ascending=[True, False]
    )
)

# Q4. Find the top 3 highest-paid employees.
print(df.nlargest(3, "Salary"))

# Q5. Find the 3 employees with the lowest performance scores.
print(df.nsmallest(3, "Performance"))

# Q6. Add a dense rank based on Performance, highest score ranked first.
df["Performance_Rank"] = df["Performance"].rank(
    ascending=False,
    method="dense"
)
print(df)

# Q7. Add a salary rank using the minimum ranking method.
df["Salary_Rank"] = df["Salary"].rank(
    ascending=False,
    method="min"
)
print(df)

# Q8. Sort employees by Experience from highest to lowest.
print(df.sort_values(by="Experience", ascending=False))

# Q9. Find the top 2 salaries in each department.
# Sort by Department and Salary, then select the first two records per department.
print(
    df.sort_values(
        by=["Department", "Salary"],
        ascending=[True, False]
    ).groupby("Department").head(2)
)

# Q10. Create a combined leaderboard using Performance first and Salary second, both in descending order.
leaderboard = df.sort_values(
    by=["Performance", "Salary"],
    ascending=[False, False]
)

leaderboard["Overall_Rank"] = range(1, len(leaderboard) + 1)

print(
    leaderboard[
        ["Employee", "Performance", "Salary", "Overall_Rank"]
    ]
)

# independent challenge
# Use datasets/raw/online_retail.csv.
# Build an analysis that answers the following:
# A. Transaction analysis
# 1. Display the 15 transactions with the highest quantities.
# 2. Display the 15 transactions with the highest unit prices.
# 3. Find the 10 transactions with the lowest positive unit prices.
# 4. Sort transactions by Country alphabetically and Quantity descending.

# B. Revenue analysis
# 5. Create a LineValue column using Quantity × UnitPrice.
# 6. Rank transactions by LineValue using dense ranking.
# 7. Display the top 20 transactions by LineValue.
# 8. Display the bottom 10 transactions by LineValue.

# C. Country analysis
# 9. Calculate total LineValue for each country and rank countries by total LineValue.
# 10. Identify the top 5 countries by total LineValue, excluding the United Kingdom.

# D. Additional analytical questions
# - Which country has the highest total LineValue?
# - Which product description appears in the highest-value transaction?
# - How many transactions have a negative LineValue?
# - Are the highest unit-price transactions necessarily the highest-value transactions? Explain using your results.

import pandas as pd

df = pd.read_csv(r"datasets\raw\online_retail.csv", encoding="latin1")

# 1. Display the 15 transactions with the highest quantities
print("1. Top 15 Transactions by Highest Quantity")
top_15_qty = df.nlargest(15, "Quantity")
print(top_15_qty, "\n")

# 2. Display the 15 transactions with the highest unit prices
print("2. Top 15 Transactions by Highest Unit Price")
top_15_price = df.nlargest(15, "UnitPrice")
print(top_15_price, "\n")

# 3. Find the 10 transactions with the lowest positive unit prices
print("3. Bottom 10 Transactions by Lowest Positive Unit Price")
positive_prices = df[df["UnitPrice"] > 0]
lowest_10_pos_price = positive_prices.nsmallest(10, "UnitPrice")
print(lowest_10_pos_price, "\n")

# 4. Sort transactions by Country alphabetically and Quantity descending
print("4. Transactions Sorted by Country (A-Z) and Quantity (High-Low)")
sorted_country_qty = df.sort_values(
    by=["Country", "Quantity"], ascending=[True, False]
)
print(sorted_country_qty.head(20), "\n")

# 5. Create a LineValue column using Quantity * UnitPrice
df["LineValue"] = df["Quantity"] * df["UnitPrice"]

# 6. Rank transactions by LineValue using dense ranking
df["LineValue_Rank"] = df["LineValue"].rank(method="dense", ascending=False)
print("6. Sample Transactions with LineValue and Dense Rank")
print(
    df[
        ["InvoiceNo", "Description", "Quantity", "UnitPrice", "LineValue", "LineValue_Rank"]
    ].head(10),
    "\n",
)

# 7. Display the top 20 transactions by LineValue
print("7. Top 20 Transactions by LineValue")
top_20_value = df.nlargest(20, "LineValue")
print(top_20_value, "\n")

# 8. Display the bottom 10 transactions by LineValue
print("8. Bottom 10 Transactions by LineValue")
bottom_10_value = df.nsmallest(10, "LineValue")
print(bottom_10_value, "\n")

# 9. Calculate total LineValue for each country and rank countries by total LineValue
print("9. Country Revenue Ranking")
country_revenue = (
    df.groupby("Country", as_index=False)["LineValue"]
    .sum()
    .rename(columns={"LineValue": "Total_LineValue"})
)
country_revenue["Country_Rank"] = country_revenue["Total_LineValue"].rank(
    method="dense", ascending=False
)
country_revenue = country_revenue.sort_values(by="Country_Rank")
print(country_revenue, "\n")

# 10. Identify the top 5 countries by total LineValue, excluding the United Kingdom
print("10. Top 5 Countries by Total LineValue (Excluding United Kingdom)")
non_uk_countries = country_revenue[country_revenue["Country"] != "United Kingdom"]
top_5_non_uk = non_uk_countries.nlargest(5, "Total_LineValue")
print(top_5_non_uk, "\n")

print("--- D. Analytical Answers ---")

# Question 1: Which country has the highest total LineValue?
highest_country = country_revenue.nlargest(1, "Total_LineValue").iloc[0]
print(
    f"1. Highest total LineValue country: {highest_country['Country']} "
    f"(${highest_country['Total_LineValue']:,.2f})"
)

# Question 2: Which product description appears in the highest-value transaction?
highest_tx = df.nlargest(1, "LineValue").iloc[0]
print(
    f"2. Product in highest-value transaction: {highest_tx['Description']} "
    f"(LineValue: ${highest_tx['LineValue']:,.2f})"
)

# Question 3: How many transactions have a negative LineValue?
negative_tx_count = (df["LineValue"] < 0).sum()
print(f"3. Number of transactions with negative LineValue: {negative_tx_count}")

