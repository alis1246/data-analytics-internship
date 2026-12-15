# Q1. Conditional classification

# Create a variable revenue = 85000. Classify performance as:
# - Excellent: ₹1,00,000 or above
# - Good: ₹75,000 or above
# - Average: ₹50,000 or above
# - Poor: below ₹50,000

revenue = 85000

if revenue >= 100000:
    print("Excellent")
elif revenue >= 75000:
    print("Good")
elif revenue >= 50000:
    print("Average")
else:
    print("Poor")
    
# Q2. Employee bonus eligibility

# An employee qualifies for a bonus if:
# - Experience is at least 2 years.
# - Annual revenue is at least ₹5,00,000.
# Write a program that checks eligibility. 

years_of_service = 3
annual_revenue = 600000

if years_of_service >= 2:
    if annual_revenue >= 500000:
        print("Employee is eligible for bonus")
    else:
        print("Revenue requirement not met")
else:
    print("Experience requirement not met")   

# Q3. Total and average sales

# Given:
# sales = [12000, 15000, 18000, 11000, 20000]
# Use a for loop to calculate total and average sales.
    
sales = [12000, 15000, 18000, 11000, 20000]

total_sales = 0
for amount in sales:
    total_sales += amount

avg_sales = total_sales / len(sales)
print("Total sales:", total_sales)
print("Average sales:", avg_sales)    
    
# Q4. Count high-value transactions

# Given:
# sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000]
# Count transactions worth ₹25,000 or more.

sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000]

high_sales_count = 0

for amount in sales:
    if amount>=25000:
        high_sales_count+=1

print("High sales transactions:", high_sales_count)

# Q5. Positive and negative values

# Given:
# values = [10, -5, 20, -8, 0, 15, -2]
# Count positive, negative, and zero values separately.

values = [10, -5, 20, -8, 0, 15, -2]

pos_count = 0
neg_count = 0
zero_count = 0

for i in values:
    if i>0:
        pos_count+=1
    elif i<0:
        neg_count+=1
    else:
        zero_count+=1

print("Positive count:",pos_count)
print("Negative count:",neg_count)
print("Zero count:",zero_count)

# Q6. Multiplication table
# Use a for loop and range() to print the multiplication table of 7 from 1 to 10.

print("Multiplication table of 7")
for i in range(11):
    if i==0:
        continue
    print(f"7 X {i} =",7*i)

# Q7. Sales target using while

# Given: daily_sales = [10000, 15000, 12000, 18000, 20000, 25000]
# Use a while loop to determine how many days are needed to reach ₹50,000 in cumulative sales.

daily_sales = [10000, 15000, 12000, 18000, 20000, 25000]
days = 0
cummulative_sales = 0
while cummulative_sales < 50000 and days < len(daily_sales):
    cummulative_sales += daily_sales[days]
    days += 1
print("Days needed to reach 50000:",days)
print("Total cummulative sales:",cummulative_sales)
    
# Q8. Skip invalid records

# Given:
# sales = [12000, -500, 15000, 0, 20000, -1000, 25000]
# Use continue to skip invalid values and calculate total valid sales.

sales = [12000, -500, 15000, 0, 20000, -1000, 25000]

total_valid_sales = 0

for amount in sales:
    if amount <= 0:
        continue
    total_valid_sales += amount
print("Total valid sales:", total_valid_sales)

# Q9. First transaction above threshold

# Given:
# sales = [10000, 15000, 18000, 28000, 35000, 40000]
# Use break to find and print the first transaction exceeding ₹25,000.

sales = [10000, 15000, 18000, 28000, 35000, 40000]
value_exceeding = 25000

for i in sales:
    if i > value_exceeding:
        print("First transaction:",i)
        break

# Q10. Business performance analysis

# Given:
# sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000, 55000]
# Calculate:
# - Total sales
# - Average sales
# - Highest transaction
# - Lowest transaction
# - Number of transactions above average
# - Number of transactions below ₹10,000
    
sales = [12000, 25000, 8000, 45000, 18000, 30000, 5000, 55000]

total_sales = 0
avg_sales = 0
highest_trans = sales[0]
lowest_trans = sales[0]
above_avg_count = 0
below_10k_count = 0

for amount in sales:
    total_sales += amount
    
    if amount > highest_trans:
        highest_trans = amount
    if amount < lowest_trans:
        lowest_trans = amount
    if amount < 10000:
        below_10k_count += 1
        
avg_sales = total_sales / len(sales)

for amount in sales:
    if amount > avg_sales:
        above_avg_count += 1
        
print("Total sales:",total_sales)
print("Average sales:", avg_sales)
print("Highest transaction:",highest_trans)
print("Lowest transaction:",lowest_trans)
print("Transactions above average:",above_avg_count)
print("Transactions below 10k:",below_10k_count)






