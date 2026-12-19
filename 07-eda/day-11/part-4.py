import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

# Q1. Calculate the skewness of Quantity and UnitPrice.
print("Q1 - Skewness:")
print(df[["Quantity", "UnitPrice"]].skew())

# Q2. Calculate the excess kurtosis of Quantity and UnitPrice.
print("\nExcess Kurtosis:")
print(df[["Quantity", "UnitPrice"]].kurt())

# Q3. Find the frequency of the 10 most common quantities.
print("\nMost Common Quantities:")
print(df["Quantity"].value_counts().head(10))

# Q4. Calculate the relative frequency percentage of the 10 most common countries.
print("\nCountry Relative Frequency:")
print(
    df["Country"]
    .value_counts(normalize=True)
    .head(10)
    .mul(100)
    .round(2)
)

# Q5. Calculate the mean and median of UnitPrice.
print("\nUnitPrice Mean and Median:")
print("Mean:", df["UnitPrice"].mean())
print("Median:", df["UnitPrice"].median())

# Q6. Group Quantity into ranges and calculate frequencies.
quantity_bins = [
    float("-inf"), 0, 1, 5, 10, 20, 50, 100, float("inf")
]
quantity_labels = [
    "Negative", "1", "2-5", "6-10",
    "11-20", "21-50", "51-100", "Above 100"
]
quantity_groups = pd.cut(
    df["Quantity"],
    bins=quantity_bins,
    labels=quantity_labels
)
print("\nQuantity Range Frequencies:")
print(quantity_groups.value_counts().sort_index())

# Q7. Group UnitPrice into ranges and calculate frequencies.
price_bins = [
    float("-inf"), 0, 1, 5, 10, 25, 50, 100, float("inf")
]

price_labels = [
    "Non-positive", "0-1", "1-5", "5-10",
    "10-25", "25-50", "50-100", "Above 100"
]

price_groups = pd.cut(
    df["UnitPrice"],
    bins=price_bins,
    labels=price_labels
)

print("\nUnitPrice Range Frequencies:")
print(price_groups.value_counts().sort_index())

# Q8. Identify the 10 most common product descriptions.
print("\nMost Common Product Descriptions:")
print(df["Description"].value_counts().head(10))

# Q9. Compare the mean and median of Quantity and provide a basic interpretation using their relationship.
print("\nQuantity Distribution Clue:")

quantity_mean = df["Quantity"].mean()
quantity_median = df["Quantity"].median()

print("Mean:", quantity_mean)
print("Median:", quantity_median)

if quantity_mean > quantity_median:
    print("Mean exceeds median: possible right-skewness.")
elif quantity_mean < quantity_median:
    print("Mean is below median: possible left-skewness.")
else:
    print("Mean and median are equal.")

print("Check skewness and the distribution before concluding.")

# Q10. Create a statistical distribution summary for Quantity and UnitPrice.
print("\nDistribution Summary:")

summary = df[["Quantity", "UnitPrice"]].agg(
    ["count", "mean", "median", "std", "min", "max"]
).T

summary["skewness"] = df[["Quantity", "UnitPrice"]].skew()
summary["excess_kurtosis"] = df[["Quantity", "UnitPrice"]].kurt()

print(summary)

# independent challenge
# Build a distribution report that:
# 1. Analyzes Quantity and UnitPrice.
# 2. Calculates mean, median, standard deviation, skewness and kurtosis.
# 3. Calculates frequency and relative frequency for Country.
# 4. Groups Quantity into meaningful ranges.
# 5. Groups UnitPrice into meaningful ranges.
# 6. Identifies the most frequent quantity and country.
# 7. Generates a final summary table.
# 8. Prints a short interpretation of each numerical variable.

import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

summary = []

# Analyze numerical distributions
for column in ["Quantity", "UnitPrice"]:

    data = df[column].dropna()

    mean_value = data.mean()
    median_value = data.median()
    skewness = data.skew()
    kurtosis = data.kurt()

    summary.append({
        "Variable": column,
        "Mean": mean_value,
        "Median": median_value,
        "Std": data.std(),
        "Skewness": skewness,
        "Excess_Kurtosis": kurtosis
    })

    print(f"DISTRIBUTION REPORT: {column}")

    print("Mean:", mean_value)
    print("Median:", median_value)
    print("Standard Deviation:", data.std())
    print("Skewness:", skewness)
    print("Excess Kurtosis:", kurtosis)

    if skewness > 0.5:
        print("Interpretation: Distribution is positively skewed.")
    elif skewness < -0.5:
        print("Interpretation: Distribution is negatively skewed.")
    else:
        print("Interpretation: Distribution has relatively low skewness.")


# Country frequency and relative frequency
print("COUNTRY DISTRIBUTION")

country_summary = pd.DataFrame({
    "Frequency": df["Country"].value_counts(),
    "Relative_Frequency_Percent": (
        df["Country"].value_counts(normalize=True) * 100
    )
})

print(country_summary.head(15).round(2))

print("\nMost Frequent Country:")
print(country_summary["Frequency"].idxmax())


# Quantity range distribution
quantity_bins = [
    float("-inf"), 0, 1, 5, 10, 20, 50, 100, float("inf")
]

quantity_labels = [
    "Negative", "1", "2-5", "6-10",
    "11-20", "21-50", "51-100", "Above 100"
]

df["Quantity_Range"] = pd.cut(
    df["Quantity"],
    bins=quantity_bins,
    labels=quantity_labels
)

quantity_distribution = df["Quantity_Range"].value_counts(
    sort=False
)

print("\nQuantity Range Distribution:")
print(quantity_distribution)


# UnitPrice range distribution
price_bins = [
    float("-inf"), 0, 1, 5, 10, 25, 50, 100, float("inf")
]

price_labels = [
    "Non-positive", "0-1", "1-5", "5-10",
    "10-25", "25-50", "50-100", "Above 100"
]

df["UnitPrice_Range"] = pd.cut(
    df["UnitPrice"],
    bins=price_bins,
    labels=price_labels
)

price_distribution = df["UnitPrice_Range"].value_counts(
    sort=False
)

print("\nUnitPrice Range Distribution:")
print(price_distribution)


# Most frequent quantity
print("\nMost Frequent Quantity:")
print(df["Quantity"].mode().tolist())


# Final numerical summary
summary_df = pd.DataFrame(summary)

print("FINAL NUMERICAL DISTRIBUTION SUMMARY")

print(summary_df.round(3).to_string(index=False))

print("\nDistribution report completed.")


