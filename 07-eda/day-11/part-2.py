import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

# Q1. Calculate the mean Quantity.
print("Mean Quantity:")
print(df["Quantity"].mean())

# Q2. Calculate the median UnitPrice.
print("\nMedian UnitPrice:")
print(df["UnitPrice"].median())

# Q3. Find the mode of Quantity.
print("\nMode of Quantity:")
print(df["Quantity"].mode().tolist())

# Q4. Calculate the sample variance of UnitPrice.
print("\nUnitPrice Variance:")
print(df["UnitPrice"].var())

# Q5. Calculate the standard deviation of Quantity.
print("\nQuantity Standard Deviation:")
print(df["Quantity"].std())

# Q6. Calculate Q1, Q2, and Q3 for UnitPrice.
print("\nUnitPrice Quartiles:")
print(df["UnitPrice"].quantile([0.25, 0.50, 0.75]))

# Q7. Calculate the 90th, 95th, and 99th percentiles of Quantity.
print("\nQuantity Percentiles:")
print(df["Quantity"].quantile([0.90, 0.95, 0.99]))

# Q8. Compare mean and median of Quantity.
print("\nQuantity Mean vs Median:")
print("Mean:", df["Quantity"].mean())
print("Median:", df["Quantity"].median())

if df["Quantity"].mean() > df["Quantity"].median():
    print("Mean is greater than median.")
elif df["Quantity"].mean() < df["Quantity"].median():
    print("Mean is smaller than median.")
else:
    print("Mean and median are equal.")

# Q9. Calculate mean, median, variance, and standard deviation
# for both Quantity and UnitPrice.
print("\nStatistical Summary:")
print(
    df[["Quantity", "UnitPrice"]].agg(
        ["mean", "median", "var", "std"]
    )
)

# Q10. Find the 25th, 50th, 75th, and 90th percentiles for both Quantity and UnitPrice.
print("\nPercentile Summary:")
print(
    df[["Quantity", "UnitPrice"]].quantile(
        [0.25, 0.50, 0.75, 0.90]
    )
)

# independent challenge
# Challenge: Perform a statistical comparison of Quantity and UnitPrice.
# Your program must:
# 1. Calculate mean, median and mode.
# 2. Calculate variance and standard deviation.
# 3. Calculate Q1, Q2 and Q3.
# 4. Calculate the 90th and 99th percentiles.
# 5. Compare mean against median.
# 6. Identify which variable has a greater standard deviation.
# 7. Print a short analytical interpretation for each variable.

import pandas as pd

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

columns = ["Quantity", "UnitPrice"]

results = {}

for column in columns:
    data = df[column].dropna()

    results[column] = {
        "mean": data.mean(),
        "median": data.median(),
        "mode": data.mode().tolist(),
        "variance": data.var(),
        "std": data.std(),
        "Q1": data.quantile(0.25),
        "Q2": data.quantile(0.50),
        "Q3": data.quantile(0.75),
        "P90": data.quantile(0.90),
        "P99": data.quantile(0.99)
    }

    print(f"ANALYSIS OF {column}")

    for measure, value in results[column].items():
        print(f"{measure}: {value}")

    # Compare mean and median
    if data.mean() > data.median():
        print("\nInterpretation: Mean is greater than median.")
        print("The distribution may be positively skewed.")
    elif data.mean() < data.median():
        print("\nInterpretation: Mean is smaller than median.")
        print("The distribution may be negatively skewed.")
    else:
        print("\nInterpretation: Mean and median are equal.")

# Compare standard deviations
print("STANDARD DEVIATION COMPARISON")

quantity_std = results["Quantity"]["std"]
price_std = results["UnitPrice"]["std"]

print("Quantity Standard Deviation:", quantity_std)
print("UnitPrice Standard Deviation:", price_std)

if quantity_std > price_std:
    print("Quantity has a larger numerical standard deviation.")
elif price_std > quantity_std:
    print("UnitPrice has a larger numerical standard deviation.")
else:
    print("Both have equal numerical standard deviations.")

print("\nAnalysis completed.")


