import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv",encoding="latin1")

# PART 1: Prepare numerical variables
numerical_data = df[
    ["Quantity", "UnitPrice"]
].dropna()

print("CORRELATION ANALYSIS")

# PART 2: Calculate Pearson correlation
pearson_corr = numerical_data.corr(method="pearson")
print("\nPearson Correlation Matrix:")
print(pearson_corr)

# PART 3: Calculate Spearman correlation
spearman_corr = numerical_data.corr(method="spearman")
print("\nSpearman Correlation Matrix:")
print(spearman_corr)

# PART 4: Calculate Kendall correlation
kendall_corr = numerical_data.corr(method="kendall")
print("\nKendall Correlation Matrix:")
print(kendall_corr)

# PART 5: Interpret Quantity and UnitPrice correlation
correlation = pearson_corr.loc["Quantity", "UnitPrice"]
print("\nQuantity vs UnitPrice:")
print("Pearson Correlation:", correlation)

if correlation > 0.7:
    print("Strong positive linear relationship.")
elif correlation > 0.3:
    print("Moderate positive linear relationship.")
elif correlation > 0:
    print("Weak positive linear relationship.")
elif correlation < -0.7:
    print("Strong negative linear relationship.")
elif correlation < -0.3:
    print("Moderate negative linear relationship.")
elif correlation < 0:
    print("Weak negative linear relationship.")
else:
    print("No linear correlation.")

# PART 6: Create a return-status category
df["Transaction_Type"] = "Normal"

df.loc[
    df["Quantity"] < 0,
    "Transaction_Type"
] = "Return/Cancellation"

# PART 7: Country vs Transaction Type
country_transaction = pd.crosstab(
    df["Country"],
    df["Transaction_Type"],
    margins=True
)

print("COUNTRY VS TRANSACTION TYPE")
print(country_transaction)

# PART 8: Country-wise transaction percentages

country_percentage = pd.crosstab(
    df["Country"],
    df["Transaction_Type"],
    normalize="index"
) * 100

print("\nCountry-wise Transaction Percentages:")
print(country_percentage.round(2))

# PART 9: Group Quantity into ranges

quantity_bins = [
    float("-inf"),
    0,
    1,
    5,
    10,
    20,
    50,
    float("inf")
]

quantity_labels = [
    "Negative",
    "1",
    "2-5",
    "6-10",
    "11-20",
    "21-50",
    "Above 50"
]

df["Quantity_Range"] = pd.cut(
    df["Quantity"],
    bins=quantity_bins,
    labels=quantity_labels
)

# PART 10: Country vs Quantity Range
country_quantity = pd.crosstab(
    df["Country"],
    df["Quantity_Range"]
)

print("COUNTRY VS QUANTITY RANGE")
print(country_quantity)

# PART 11: Overall quantity range percentages
quantity_percentage = pd.crosstab(
    df["Country"],
    df["Quantity_Range"],
    normalize="index"
) * 100

print("\nCountry-wise Quantity Range Percentages:")
print(quantity_percentage.round(2))

# PART 12: Final analysis summary
print("FINAL ANALYSIS SUMMARY")

print("\nTotal Countries:", df["Country"].nunique())
print("\nMost Frequent Country:",df["Country"].value_counts().idxmax())
print("\nTotal Return/Cancellation Records:",(df["Quantity"] < 0).sum())
print("\nTotal Normal Quantity Records:",(df["Quantity"] >= 0).sum())
print("\nCorrelation and Cross-tabulation Completed.")


