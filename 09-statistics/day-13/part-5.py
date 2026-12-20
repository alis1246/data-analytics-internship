import pandas as pd
import numpy as np

# LOAD AND PREPARE DATA
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Q1. Calculate the probability of a transaction coming from Germany.
germany_count = (df["Country"] == "Germany").sum()
print("\nProbability of Germany Transaction")
print(germany_count / len(df))

# Q2. Calculate the probability of a transaction NOT coming from Germany.
probability_germany = germany_count / len(df)
print("\nProbability of Non-Germany Transaction")
print(1 - probability_germany)

# Q3. Calculate the probability of negative revenue.
negative_count = (df["Revenue"] < 0).sum()
print("\nNegative Revenue Probability")
print(negative_count / len(df))

# Q4. Calculate the probability of a transaction having Quantity greater than 10.
quantity_above_10 = (df["Quantity"] > 10).sum()
print("\nQuantity Greater Than 10")
print(quantity_above_10 / len(df))

# Q5. Calculate the probability of a transaction being from UK OR Germany.
uk_count = (df["Country"] == "United Kingdom").sum()
germany_count = (df["Country"] == "Germany").sum()
uk_or_germany = (df["Country"].isin(["United Kingdom", "Germany"])).sum()
print("\nUK OR Germany Probability")
print(uk_or_germany / len(df))

# Q6. Calculate the probability of a transaction being from UK AND having negative revenue.
uk_negative_count = ((df["Country"] == "United Kingdom") & (df["Revenue"] < 0)).sum()
print("\nUK AND Negative Revenue")
print(uk_negative_count / len(df))

# Q7. Calculate the probability of negative revenue given that the transaction is from UK.
print("\nNegative Revenue Given UK")
print(uk_negative_count / uk_count)

# Q8. Calculate the probability of a positive revenue transaction.
positive_count = (df["Revenue"] > 0).sum()
print("\nPositive Revenue Probability")
print(positive_count / len(df))

# Q9. Find the country with the highest probability of negative revenue among countries with at least
# 100 transaction records.
country_stats = (
    df.assign(
        Is_Negative=df["Revenue"] < 0
    )
    .groupby("Country")
    .agg(
        Negative_Probability=("Is_Negative", "mean"),
        Transactions=("Is_Negative", "count")
    )
)

country_stats = country_stats[
    country_stats["Transactions"] >= 100
]

print("\nHighest Negative Revenue Probability")

print(
    country_stats
    .sort_values(
        "Negative_Probability",
        ascending=False
    )
    .head(1)
)

# Q10. Calculate the probability of a high-value transaction, defined as revenue above the 90th
# percentile of positive revenue.
positive_revenue = df.loc[df["Revenue"] > 0, "Revenue"]
threshold = positive_revenue.quantile(0.90)
high_value_count = (df["Revenue"] > threshold).sum()
print("\nQHigh-Value Transaction Probability")
print(high_value_count / len(df))

# independent challenge
# Your task is to:
# 1. Calculate the overall probability of negative revenue.
# 2. Calculate the probability of negative revenue for every country.
# 3. Consider countries with at least 100 transactions.
# 4. Identify the three countries with the highest negative-revenue probability.
# 5. Calculate the probability of a transaction having positive revenue given that it comes from Germany.
# 6. Compare the probability of positive revenue in Germany against the overall probability.
# 7. Print a business interpretation.

import pandas as pd
import numpy as np

# Load & Prepare Data
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Overall probabilities
total_records = len(df)

negative_records = (df["Revenue"] < 0).sum()
positive_records = (df["Revenue"] > 0).sum()

overall_negative_probability = (negative_records / total_records)
overall_positive_probability = (positive_records / total_records)

print("\nOVERALL PROBABILITIES")
print("Negative Revenue:", overall_negative_probability)
print("Positive Revenue:", overall_positive_probability)

# Country-wise probabilities
country_analysis = (
    df.assign(
        Is_Negative=df["Revenue"] < 0,
        Is_Positive=df["Revenue"] > 0
    )
    .groupby("Country")
    .agg(
        Total_Transactions=("Revenue", "count"),
        Negative_Probability=("Is_Negative", "mean"),
        Positive_Probability=("Is_Positive", "mean")
    )
)

country_analysis = country_analysis[
    country_analysis["Total_Transactions"] >= 100
]

print("\nTOP 3 COUNTRIES BY NEGATIVE REVENUE PROBABILITY")

print(
    country_analysis
    .sort_values(
        "Negative_Probability",
        ascending=False
    )
    .head(3)
)

# Germany conditional probability
germany_data = df[df["Country"] == "Germany"]
germany_positive_probability = ((germany_data["Revenue"] > 0).mean())

print("\nGERMANY ANALYSIS")

print("Germany Positive Revenue Probability:", germany_positive_probability)
print("Overall Positive Revenue Probability:", overall_positive_probability)

# Compare probabilities
difference = (germany_positive_probability - overall_positive_probability)
print("\nBUSINESS INTERPRETATION")
if difference > 0:
    print(
        "Germany has a higher observed probability "
        "of positive-revenue transactions than "
        "the overall dataset."
    )
elif difference < 0:
    print(
        "Germany has a lower observed probability "
        "of positive-revenue transactions than "
        "the overall dataset."
    )
else:
    print(
        "Germany has the same observed probability "
        "as the overall dataset."
    )
print(
    "Difference in probability:",
    difference
)

print("\nAnalysis completed.")


