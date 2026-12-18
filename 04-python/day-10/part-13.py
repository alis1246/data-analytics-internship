import pandas as pd

df = pd.read_csv("datasets/raw/customer_categories.csv")

# Q1. Display the unique values and number of unique values in City, PaymentMethod, Satisfaction and Membership.
print("\nUnique Categories")

columns = [
    "City",
    "PaymentMethod",
    "Satisfaction",
    "Membership"
]
for column in columns:
    print(f"\n{column}")
    print("Unique Values:", df[column].unique())
    print("Unique Count:", df[column].nunique())

# Q2. Perform label encoding on Satisfaction. 
# Poor = 0, Average = 1, Good = 2, Excellent = 3.
print("\nSatisfaction Label Encoding")

satisfaction_mapping = {
    "Poor": 0,
    "Average": 1,
    "Good": 2,
    "Excellent": 3
}
df["Satisfaction_Encoded"] = df["Satisfaction"].map(
    satisfaction_mapping
)
print(df[["Satisfaction", "Satisfaction_Encoded"]])

# Q3. Perform one-hot encoding on PaymentMethod. Use integer values instead of Boolean values.
print("\nPayment Method One-Hot Encoding")

payment_encoded = pd.get_dummies(
    df,
    columns=["PaymentMethod"],
    dtype=int
)
print(payment_encoded.head())

# Q4. Perform one-hot encoding on City and PaymentMethod. Display the resulting DataFrame.
print("\nMultiple Column One-Hot Encoding")

multiple_encoded = pd.get_dummies(
    df,
    columns=["City", "PaymentMethod"],
    dtype=int
)
print(multiple_encoded.head())

# Q5. Perform one-hot encoding on PaymentMethod using drop_first=True.
print("\nOne-Hot Encoding with drop_first")

payment_encoded_reduced = pd.get_dummies(
    df,
    columns=["PaymentMethod"],
    drop_first=True,
    dtype=int
)
print(payment_encoded_reduced.head())

# Q6. Perform ordinal encoding on Membership.
# Bronze = 1, Silver = 2, Gold = 3.
print("\nMembership Ordinal Encoding")

membership_mapping = {
    "Bronze": 1,
    "Silver": 2,
    "Gold": 3
}
df["Membership_Encoded"] = df["Membership"].map(
    membership_mapping
)
print(df[["Membership", "Membership_Encoded"]])

# Q7. Perform frequency encoding on City. Replace each city with its frequency.

print("\nCity Frequency Encoding")

city_frequency = df["City"].value_counts()
df["City_Frequency"] = df["City"].map(
    city_frequency
)
print(df[["City", "City_Frequency"]])

# Q8. Convert City into Pandas categorical dtype. Display its dtype and available categories.

print("\nCategorical Data Type")

df["City"] = df["City"].astype("category")
print("Data Type:", df["City"].dtype)
print("Categories:", df["City"].cat.categories)

# Q9. Define Satisfaction as an ordered categorical column.
# Order: Poor, Average, Good, Excellent.
# Sort the DataFrame according to Satisfaction.

print("\nOrdered Categorical Data")

satisfaction_order = [
    "Poor",
    "Average",
    "Good",
    "Excellent"
]
df["Satisfaction"] = pd.Categorical(
    df["Satisfaction"],
    categories=satisfaction_order,
    ordered=True
)
sorted_df = df.sort_values("Satisfaction")
print(sorted_df[["Name", "Satisfaction"]])

# Q10. Create a final encoded dataset.
# One-hot encode City and PaymentMethod.
# Ordinal encode Satisfaction and Membership.
# Export the final dataset to CSV.

print("\nFinal Encoded Dataset")

final_df = pd.read_csv(
    "datasets/raw/customer_categories.csv"
)
final_df["Satisfaction"] = final_df["Satisfaction"].map(
    satisfaction_mapping
)
final_df["Membership"] = final_df["Membership"].map(
    membership_mapping
)
final_df = pd.get_dummies(
    final_df,
    columns=["City", "PaymentMethod"],
    dtype=int
)
print(final_df)

final_df.to_csv(
    "datasets/processed/customer_categories_encoded.csv",
    index=False
)

print("\nEncoded dataset exported successfully.")

# independent challenge
# Use customer_categories.csv.
# Your task is to build a transformed customer dataset.
# Requirements:
# 1. Identify all nominal and ordinal columns.
# 2. Convert Satisfaction into an ordered categorical column.
# 3. Encode Satisfaction as:
#    - Poor = 1
#    - Average = 2
#    - Good = 3
#    - Excellent = 4
# 4. Encode Membership as:
#    - Bronze = 1
#    - Silver = 2
#    - Gold = 3
# 5. Apply one-hot encoding to City.
# 6. Apply one-hot encoding to PaymentMethod.
# 7. Calculate frequency encoding for Education.
# 8. Create a final encoded DataFrame without unnecessarily retaining the original categorical columns.
# 9. Compare the original and transformed DataFrame shapes.
# 10. Export the transformed dataset to:
# datasets/processed/customer_categories_final_encoded.csv

import pandas as pd

# Load the dataset (adjust the path if your raw file is in a specific folder, e.g., 'datasets/raw/customer_categories.csv')
df = pd.read_csv(r"datasets\raw\customer_categories.csv")

# 1. Identify all nominal and ordinal columns
nominal_cols = ["City", "PaymentMethod"]
ordinal_cols = ["Satisfaction", "Membership", "Education"]

print("Nominal columns:", nominal_cols)
print("Ordinal columns:", ordinal_cols)

# 2. Convert Satisfaction into an ordered categorical column
satisfaction_order = ["Poor", "Average", "Good", "Excellent"]
df["Satisfaction"] = pd.Categorical(
    df["Satisfaction"], categories=satisfaction_order, ordered=True
)

# 3. Encode Satisfaction as: Poor = 1, Average = 2, Good = 3, Excellent = 4
satisfaction_map = {"Poor": 1, "Average": 2, "Good": 3, "Excellent": 4}
df["Satisfaction_encoded"] = df["Satisfaction"].map(satisfaction_map).astype(int)

# 4. Encode Membership as: Bronze = 1, Silver = 2, Gold = 3
membership_map = {"Bronze": 1, "Silver": 2, "Gold": 3}
df["Membership_encoded"] = df["Membership"].map(membership_map).astype(int)

# 5 & 6. Apply one-hot encoding to City and PaymentMethod
# 8. Create a final encoded DataFrame without unnecessarily retaining the original categorical columns
df_encoded = pd.get_dummies(
    df, columns=["City", "PaymentMethod"], drop_first=False, dtype=int
)

# 7. Calculate frequency encoding for Education
education_freq = df_encoded["Education"].value_counts(normalize=True)
df_encoded["Education_freq_encoded"] = df_encoded["Education"].map(
    education_freq
)

# Drop the remaining original categorical columns that have now been encoded
cols_to_drop = ["Satisfaction", "Membership", "Education"]
df_final = df_encoded.drop(columns=cols_to_drop)

# 9. Compare the original and transformed DataFrame shapes
print(f"Original DataFrame shape: {df.shape}")
print(f"Transformed DataFrame shape: {df_final.shape}")

# 10. Export the transformed dataset
df_final.to_csv(
    "datasets/processed/customer_categories_final_encoded.csv", index=False
)

