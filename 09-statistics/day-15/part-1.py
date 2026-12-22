import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

# Q1. Calculate the covariance between advertising expenditure and sales using NumPy.
advertising = [10, 20, 30, 40, 50]
sales = [30, 45, 60, 75, 90]

covariance = np.cov(advertising, sales)[0, 1]
print("\nCovariance:", covariance)

# Q2. Calculate Pearson correlation between study hours and marks.
study_hours = [1, 2, 3, 4, 5]
marks = [20, 35, 50, 65, 80]

pearson_corr = np.corrcoef(study_hours, marks)[0, 1]
print("\nPearson correlation:", pearson_corr)

# Q3. Calculate Spearman correlation between product rankings and sales rankings.
product_rank = [1, 2, 3, 4, 5]
sales_rank = [2, 1, 3, 5, 4]

spearman_corr = spearmanr(product_rank, sales_rank).statistic
print("\nSpearman correlation:", spearman_corr)

# Q4. Create a DataFrame and calculate its covariance matrix.
data = pd.DataFrame({
    "Advertising": [100, 200, 300, 400, 500],
    "Sales": [200, 350, 500, 650, 800],
    "Profit": [30, 50, 70, 90, 110]
})

covariance_matrix = data.cov()
print("\nCovariance matrix:")
print(covariance_matrix)

# Q5. Calculate the Pearson correlation matrix for three variables.
data = pd.DataFrame({
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [20, 35, 50, 65, 80],
    "Sleep_Hours": [8, 7, 7, 6, 6]
})

correlation_matrix = data.corr(method="pearson")
print("\nPearson correlation matrix:")
print(correlation_matrix)

# Q6. Compare Pearson and Spearman correlation for a
# monotonically increasing but non-linear relationship.
x = [1, 2, 3, 4, 5, 6]
y = [2, 5, 10, 17, 26, 37]

pearson_value = pearsonr(x, y).statistic
spearman_value = spearmanr(x, y).statistic

print("\nPearson:", pearson_value)
print("\nSpearman:", spearman_value)

# Q7. Identify the variable most strongly correlated with Sales.
business_data = pd.DataFrame({
    "Advertising": [10, 20, 30, 40, 50],
    "Customers": [100, 150, 200, 250, 300],
    "Sales": [50, 90, 130, 170, 210]
})

sales_correlations = (
    business_data.corr()["Sales"]
    .drop("Sales")
)

strongest_variable = sales_correlations.abs().idxmax()

print("\nCorrelations with Sales:")
print(sales_correlations)
print("Strongest relationship:", strongest_variable)

# Q8. Find the correlation between temperature and ice cream sales.
temperature = [20, 22, 25, 28, 30, 32]
ice_cream_sales = [100, 120, 150, 180, 210, 230]

correlation = np.corrcoef(
    temperature,
    ice_cream_sales
)[0, 1]

print("\nTemperature-sales correlation:", correlation)

# Q9. Introduce an outlier and compare Pearson and Spearman.
hours = [1, 2, 3, 4, 5, 6]
performance = [10, 20, 30, 40, 50, 60]

performance_with_outlier = [10, 20, 30, 40, 50, 500]

pearson_before = pearsonr(hours, performance).statistic
pearson_after = pearsonr(
    hours,
    performance_with_outlier
).statistic

spearman_before = spearmanr(hours, performance).statistic
spearman_after = spearmanr(
    hours,
    performance_with_outlier
).statistic

print("\nPearson before:", pearson_before)
print("Pearson after:", pearson_after)
print("Spearman before:", spearman_before)
print("Spearman after:", spearman_after)

# Q10. Analyze whether customer purchase frequency is associated with total spending.
customers = pd.DataFrame({
    "Customer": ["A", "B", "C", "D", "E", "F"],
    "Orders": [2, 4, 5, 7, 8, 10],
    "Total_Spending": [500, 900, 1100, 1500, 1700, 2200]
})

result = pearsonr(
    customers["Orders"],
    customers["Total_Spending"]
)

print("\nOrders vs total spending")
print("Pearson correlation:", result.statistic)
print("P-value:", result.pvalue)

if result.statistic > 0:
    print("Higher order frequency is associated with higher spending.")
else:
    print("Higher order frequency is associated with lower spending.")

print("This association does not establish causation.")

# independent challenge
# A company wants to understand the relationship between its monthly advertising 
# expenditure and revenue.
# Your task:
# 1. Create a dataset with 12 months of advertising expenditure and revenue.
# 2. Calculate covariance.
# 3. Calculate Pearson correlation.
# 4. Calculate Spearman correlation.
# 5. Interpret the strength and direction of the relationship.
# 6. Plot a scatter plot.
# 7. Decide whether the company can claim that advertising causes revenue growth.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, spearmanr

# CREATE DATASET
data = pd.DataFrame({
    "Month": [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ],
    "Advertising": [
        10, 12, 15, 18, 20, 22,
        25, 27, 30, 32, 35, 40
    ],
    "Revenue": [
        50, 55, 65, 70, 78, 82,
        95, 100, 110, 118, 125, 145
    ]
})

print("\nDATASET")
print(data)

# CALCULATE COVARIANCE
covariance = data["Advertising"].cov(data["Revenue"])

print("\nCOVARIANCE")
print(covariance)

# CALCULATE PEARSON CORRELATION
pearson_result = pearsonr(
    data["Advertising"],
    data["Revenue"]
)

print("\nPEARSON CORRELATION")
print("Coefficient:", pearson_result.statistic)
print("P-value:", pearson_result.pvalue)


# 4. CALCULATE SPEARMAN CORRELATION

spearman_result = spearmanr(
    data["Advertising"],
    data["Revenue"]
)

print("\nSPEARMAN CORRELATION")
print("Coefficient:", spearman_result.statistic)
print("P-value:", spearman_result.pvalue)


# 5. INTERPRET THE RELATIONSHIP

correlation = pearson_result.statistic

if correlation >= 0.7:
    strength = "Strong positive"
elif correlation >= 0.3:
    strength = "Moderate positive"
elif correlation > -0.3:
    strength = "Weak"
elif correlation > -0.7:
    strength = "Moderate negative"
else:
    strength = "Strong negative"

print("\nBUSINESS INTERPRETATION")
print(strength, "linear relationship between advertising and revenue.")


# 6. VISUALIZE THE RELATIONSHIP

plt.figure(figsize=(9, 5))

sns.regplot(
    data=data,
    x="Advertising",
    y="Revenue",
    ci=None
)

plt.title("Advertising Expenditure vs Revenue")
plt.xlabel("Advertising Expenditure")
plt.ylabel("Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# 7. FINAL BUSINESS CONCLUSION

print("\nFINAL CONCLUSION")

print(
    "Advertising and revenue show a positive association."
)

print(
    "However, this analysis does not prove that advertising "
    "causes revenue growth."
)

print(
    "Other factors such as seasonality, pricing, demand, "
    "and market conditions may influence revenue."
)

