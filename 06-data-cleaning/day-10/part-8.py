import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("datasets/raw/outlier_sales.csv")

# Q1. Display the descriptive statistics of the Revenue column.
print("\nRevenue Statistics")
print(df["Revenue"].describe())

# Q2. Calculate Q1, Q3 and IQR for Revenue.
print("\nIQR Calculation")

Q1 = df["Revenue"].quantile(0.25)
Q3 = df["Revenue"].quantile(0.75)

IQR = Q3 - Q1

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

# Q3. Calculate the lower and upper outlier boundaries.
print("\nOutlier Boundaries")

lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

# Q4. Identify all Revenue outliers using the IQR method.
print("\nRevenue Outliers")

outliers = df[
    (df["Revenue"] < lower_bound) |
    (df["Revenue"] > upper_bound)
]
print(outliers)

# Q5. Display the OrderID and Revenue of all non-outlier transactions.
print("\nNon-Outlier Transactions")

non_outliers = df[
    (df["Revenue"] >= lower_bound) &
    (df["Revenue"] <= upper_bound)
]
print(non_outliers[["OrderID", "Revenue"]])

# Q6. Calculate the Z-score for every Revenue value and identify observations 
# with an absolute Z-score greater than 3.
print("\nZ-Score Detection")

mean = df["Revenue"].mean()
std = df["Revenue"].std()

df["Z_Score"] = (df["Revenue"] - mean) / std
z_score_outliers = df[df["Z_Score"].abs() > 3]
print(z_score_outliers[["OrderID", "Revenue", "Z_Score"]])

# Q7. Create a new DataFrame after removing Revenue outliers.
print("\nDataFrame After Removing Outliers")

df_without_outliers = df[
    (df["Revenue"] >= lower_bound) &
    (df["Revenue"] <= upper_bound)
].copy()
print(df_without_outliers)

# Q8. Create a new column named Revenue_Capped by capping Revenue values at the IQR boundaries.

print("\nCapping Outliers")

df["Revenue_Capped"] = df["Revenue"].clip(
    lower=lower_bound,
    upper=upper_bound
)
print(df[["OrderID", "Revenue", "Revenue_Capped"]])

# Q9. Compare the mean and median of Revenue before and after removing outliers.
print("\nStatistical Comparison")

print("Original Mean:", df["Revenue"].mean())
print("Cleaned Mean:", df_without_outliers["Revenue"].mean())

print("Original Median:", df["Revenue"].median())
print("Cleaned Median:", df_without_outliers["Revenue"].median())

# Q10. Create a box plot to visualize Revenue outliers.
print("\nRevenue Box Plot")

plt.figure(figsize=(8, 5))
plt.boxplot(df["Revenue"])
plt.title("Revenue Outlier Detection")
plt.ylabel("Revenue")
plt.show()

# independent challenge
# Do this separately from the ten practice questions.
# Using outlier_sales.csv:
# 1. Calculate Q1, Q3 and IQR for the Quantity column.
# 2. Calculate the lower and upper boundaries.
# 3. Identify potential quantity outliers.
# 4. Investigate the corresponding OrderID, Customer, Quantity and Revenue.
# 5. Create a new column named Quantity_Capped.
# 6. Compare the original and capped quantity distributions.
# 7. Write a short conclusion explaining whether you would remove, cap or retain the unusual transaction, and why.

import pandas as pd

df = pd.read_csv(r'datasets\raw\outlier_sales.csv')

# 1. Calculate Q1, Q3, and IQR for the Quantity column
Q1 = df['Quantity'].quantile(0.25)
Q3 = df['Quantity'].quantile(0.75)
IQR = Q3 - Q1

print(f"Q1: {Q1}")
print(f"Q3: {Q3}")
print(f"IQR: {IQR}\n")

# 2. Calculate the lower and upper boundaries
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"Lower Boundary: {lower_bound}")
print(f"Upper Boundary: {upper_bound}\n")

# 3. Identify potential quantity outliers
outliers = df[(df['Quantity'] < lower_bound) | (df['Quantity'] > upper_bound)]

# 4. Investigate the corresponding OrderID, Customer, Quantity, and Revenue
print("Potential Quantity Outliers:")
print(outliers[['OrderID', 'Customer', 'Quantity', 'Revenue']], "\n")

# 5. Create a new column named Quantity_Capped (Winsorization)
df['Quantity_Capped'] = df['Quantity'].clip(lower=lower_bound, upper=upper_bound)

# 6. Compare the original and capped quantity distributions
print("Distribution Comparison (Original vs. Capped):")
print(df[['Quantity', 'Quantity_Capped']].describe())